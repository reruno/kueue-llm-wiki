---
kind: issue
number: 8666
title: "LWS: Kueue creates single PodSet Workload even though multiple StatefulSets were created"
url: "https://github.com/kubernetes-sigs/kueue/issues/8666"
state: open
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-19T15:09:12Z
updated: 2026-08-30T16:39:02Z
closed: null
labels: ["kind/bug", "priority/important-soon", "lifecycle/rotten"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 19
---

# Issue #8666: LWS: Kueue creates single PodSet Workload even though multiple StatefulSets were created

## Description

**What happened**:

When I create a LeaderWorkerSet with only a worker template, but multiple sizes (`.spec.leaderWorkerTemplate.size`), Kueue creates a Workload with a single PodSet.

```shell
$ kubectl get statefulset
NAME                               READY   AGE
leaderworkerset-multi-template     1/1     1m
leaderworkerset-multi-template-0   3/3     1m
```

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: Workload
metadata:
  annotations:
    kueue.x-k8s.io/is-group-workload: "true"
  generation: 1
  name: leaderworkerset-leaderworkerset-multi-template-0-31821
  namespace: default
spec:
  active: true
  podSets:
  - count: 4
    name: main
    template: { ... }
    topologyRequest:
      podIndexLabel: leaderworkerset.sigs.k8s.io/worker-index
  priority: 0
  queueName: tas-user-queue
```

**What you expected to happen**:
I'm not sure if this is a valid report, but I guess that the expected Workload has 2 PodSets, separately.

**How to reproduce it (as minimally and precisely as possible)**:

1. Set up cluster, Kueue, and LWS operator (v0.7.0).
2. Enable LWS integration in Kueue Config ConfigMap
3. Set up ClusterQueue and LocalQueues
4. Deploy the following LWS in the following:

```yaml
apiVersion: leaderworkerset.x-k8s.io/v1
kind: LeaderWorkerSet
metadata:
  name: leaderworkerset-multi-template
  labels:
    kueue.x-k8s.io/queue-name: "user-queue"
spec:
  replicas: 1
  leaderWorkerTemplate:
    size: 4
    workerTemplate:
      spec:
        containers:
        - name: nginx
          image: nginxinc/nginx-unprivileged:1.27
          resources:
            limits:
              cpu: "100m"
            requests:
              cpu: "50m"
          ports:
          - containerPort: 8080
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): v1.35.0
- Kueue version (use `git describe --tags --dirty --always`): v0.15.2
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others: LWS v0.7.0

## Timeline

- 2026-01-19T15:09:13Z · @tenzen-y labels: added `kind/bug`

### 2026-01-19T15:10:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3768799863)

@mimowo I'm not sure if this is a bug, and I couldn't any discussions about this.

Let me also ping the LWS integratioin developers > @mbobrovskyi @vladikkuzn

### 2026-01-19T15:11:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3768803578)

If this is expected and no bug, I'm fine with closing this issue.

### 2026-01-19T15:12:46Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3768808180)

I think this is not a bug - the PodSet represents the entire LWS Group. LWS has this weird construction where one StatefulSet is to represent all leaders, across all groups. So there is always +1 StatefulSet compared to the number of Groups. In Kueue we represent Groups by Workloads.

### 2026-01-19T15:23:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3768857244)

> I think this is not a bug - the PodSet represents the entire LWS Group. LWS has this weird construction where one StatefulSet is to represent all leaders, across all groups. So there is always +1 StatefulSet compared to the number of Groups. In Kueue we represent Groups by Workloads.

I meant that, wondering if we should create the following Workload.

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: Workload
metadata:
  annotations:
    kueue.x-k8s.io/is-group-workload: "true"
  name: leaderworkerset-leaderworkerset-multi-template-0-31821
  namespace: default
spec:
  active: true
  podSets:
  - count: 1
    name: leader
    template: { ... }
  - count: 3
    name: worker
    template: { ... }
```

### 2026-01-19T15:31:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3768897386)

ahh, I see, yes. I think:
- Kueue Workload represents LWS Group
- Kueue Workload should have two PodSets: one for leaders, one for workers. 

Thanks for raising, maybe @mbobrovskyi knows. I think it might be an older attempt to make co-scheduling for TAS working before we had the proper PodSet grouping introduced which allows to co-scheduler leader and workers.

### 2026-01-19T16:12:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769146693)

> ahh, I see, yes. I think:
> 
> * Kueue Workload represents LWS Group
> * Kueue Workload should have two PodSets: one for leaders, one for workers.
> 
> Thanks for raising, maybe [@mbobrovskyi](https://github.com/mbobrovskyi) knows. I think it might be an older attempt to make co-scheduling for TAS working before we had the proper PodSet grouping introduced which allows to co-scheduler leader and workers.

yes, exactly. let's wait for input from @mbobrovskyi

### 2026-01-19T16:23:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769195812)

/priority important-soon

- 2026-01-19T16:23:41Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-19T16:33:32Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769243945)

> Thanks for raising, maybe @mbobrovskyi knows. I think it might be an older attempt to make co-scheduling for TAS working before we had the proper PodSet grouping introduced which allows to co-scheduler leader and workers.

Yeah, exactly. We had some issues with TAS here: https://github.com/kubernetes-sigs/kueue/pull/4146#pullrequestreview-2614585453

I’m not sure whether it has been fixed yet.

### 2026-01-19T16:44:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769307270)

Also this https://github.com/kubernetes-sigs/kueue/pull/4023#discussion_r1930244087 and this https://github.com/kubernetes-sigs/kueue/pull/4023#discussion_r1930246572 for context.

### 2026-01-19T17:30:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769484166)

I think this issues should be largely solved now with the PodSet Grouping approach. Still, we need to be careful during transition time.

### 2026-01-19T18:45:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769691731)

/assign

- 2026-01-19T18:45:40Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-19T19:56:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-3769914882)

> > Thanks for raising, maybe [@mbobrovskyi](https://github.com/mbobrovskyi) knows. I think it might be an older attempt to make co-scheduling for TAS working before we had the proper PodSet grouping introduced which allows to co-scheduler leader and workers.
> 
> Yeah, exactly. We had some issues with TAS here: [#4146 (review)](https://github.com/kubernetes-sigs/kueue/pull/4146#pullrequestreview-2614585453)
> 
> I’m not sure whether it has been fixed yet.

Thank you for inputting the context.

> I think this issues should be largely solved now with the PodSet Grouping approach. Still, we need to be careful during transition time.

I think so too.
Another PoV to fix this issue is that we should leave the backward compatibility.
Even if we start a new Workload pattern for this LWS case, we should avoid disruptions to the existing LWS.

I think that we should keep the previous Workload creation mechanism for a while (e.g., 2 minor releases)
@mimowo Any thoughts on backward compatibility?

- 2026-01-19T21:33:44Z · @mbobrovskyi referenced in PR [#8676](https://github.com/kubernetes-sigs/kueue/pull/8676)

### 2026-03-06T08:23:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-4010287283)

Actually, on the second thought I'm no longer sure about the change, because:
1. as experiments by @mbobrovskyi show we would need custom code to provide backwards compatiblity
2. when TAS is used it also requires users to change their LWS instances to add the "podset-group" annotation - so I'm worried here
3. I see no benefit for the users to change the single Podset -> multiple PodSets model here

- 2026-06-04T09:21:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-4620783878)
- 2026-06-04T09:21:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-04T09:39:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-4881495217)
- 2026-07-04T09:39:55Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-08-03T20:08:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-5171178304)

@tenzen-y I would consider because this is risky and I cannot see a benefit to end users: https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-4010287283. Let me know if you consider this still worth addressing.

### 2026-08-29T22:33:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-5465269629)

> [@tenzen-y](https://github.com/tenzen-y) I would consider because this is risky and I cannot see a benefit to end users: [#8666 (comment)](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-4010287283). Let me know if you consider this still worth addressing.

@mbobrovskyi @mimowo I'm ok with closing this issue for now, and revisit here when we face use case.
I have no strong use cases for this Workload structure changes.

I just worried if we make miss consideration based on this non-standardized Workload creation way.
Because we keep adding new features to assume the single PodSet construction way, but this case is far from that.

### 2026-08-30T05:22:19Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-5466897549)

I can try to create a PR that allows migrating old PodSet versions to the new one behind a feature gate as well. We already merged lws_controller and lws_pod_controller together, so I think it should be much easier to fix this now.

@tenzen-y @mimowo WDYT?

### 2026-08-30T16:39:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8666#issuecomment-5469937350)

> I can try to create a PR that allows migrating old PodSet versions to the new one behind a feature gate as well. We already merged lws_controller and lws_pod_controller together, so I think it should be much easier to fix this now.

Thanks @mbobrovskyi. I prefer to do that. Let us know what @mimowo thinks.
