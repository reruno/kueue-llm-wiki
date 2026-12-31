---
kind: issue
number: 5257
title: "[Discussion]: In Place Pod Resizing and Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/5257"
state: open
author: "kannon92"
author_association: MEMBER
created: 2025-05-15T14:46:08Z
updated: 2026-12-30T15:02:39Z
closed: null
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gshaibi", "iholder101", "kannon92", "mimowo", "mwysokin", "natasha41575", "tallclair", "tenzen-y"]
mentioned: ["iholder101", "kannon92", "mimowo", "mwielgus", "mwysokin", "natasha41575", "tallclair", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 32
---

# Issue #5257: [Discussion]: In Place Pod Resizing and Kueue

## Description

Kubernetes has a feature called in place pod resizing which would relax immutability of pods. Users can be able to resize pods for core resources.

I think this could be a potential way to bypass Kueue quota.

Imagine the following scenario:

a) User admits a workload with low memory/cpu requests.
b) workload is admitted and scheduled.
c) User resizes workload to much larger memory/cpu request.
d) Workload will use more resources than Kueue admitted.

This is maybe less of a concern for cpu/memory but I think this could be a bigger issue if/when in place provides support for extended resources (people could get more gpus than Kueue allows).

#### Short Term Fixes

We could document that in place pod resizing and Kueue will not play nice together and recommend disabling resize resource for batch-users?

#### Long Term Fixes

Maybe Kueue should be aware of resizing requests and evict the workload and readmit?

## Timeline

### 2025-05-15T14:46:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884097995)

cc @tallclair as in place pod SME.

### 2025-05-15T14:48:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884107750)

Thank you for opening this issue. I know this feature was graduated to Beta in 1.33. So, we absolutely need to consider this.
This is similar requirements with DynamicJob supports in Kueue, I guess.

### 2025-05-15T14:49:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884108411)

/kind discussion

- 2025-05-15T14:49:05Z · @k8s-ci-robot (bot): @tenzen-y: The label(s) `kind/discussion` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884108599)

### 2025-05-15T14:49:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884109572)

/kind feature

- 2025-05-15T14:49:20Z · @k8s-ci-robot labels: added `kind/feature`

### 2025-05-15T15:10:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884185600)

cc @mwielgus @mwysokin

### 2025-05-15T15:14:47Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884201029)

@kannon92 @tenzen-y @mimowo What if we re-adjust and the proposed long-term fix would become a middle-term one and a proper long-term fix would be in-place quota adjustment to reflect the pod resize request?

Would that be even possible considering the current implementation of quota assignment?

### 2025-05-15T15:21:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884223285)

> What if we re-adjust and the proposed long-term fix would become a middle-term one and a proper long-term fix would be in-place quota adjustment to reflect the pod resize request?

Indeed, evicting and re-admitting the workload might be already working (could you check @kannon92 ?). I think it would work, because Kueue has a generic mechanism of comparing the recorded PodTemplate (at the moment of admission) in the workload object with the PodTemplate when the job is running. If there are changes, the workload gets evicted to prevent changes post admitting.

I also think that the long-term solution would be to somehow adjust quota without preempting the workload. Scale down looks relatively easy.

### 2025-05-15T15:24:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2884231971)

So to be clear, this would only impact naked pod integration ATM. I don't think workloads (Job, Deployment, StatefulSet) have relaxed the immutability of PodTemplate.

I thought we wouldn't reschedule pod workloads? If a pod gets evicted then it would not be recreated unless it was part of workload?

- 2025-05-18T12:27:12Z · @iholder101 referenced in kubernetes/kubernetes issue [#131835](https://github.com/kubernetes/kubernetes/issues/131835)

### 2025-05-20T20:58:09Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2895815824)

@iholder101 brought this up to sig-node on May 20th.

The best summary of this is https://github.com/kubernetes/kubernetes/issues/131835#issuecomment-2893651171.

### 2025-05-21T03:25:47Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-2896450113)

@mimowo is correct. It looks like kueue removes a pod if spec is different from what it expects.

reproduction:

```yaml
apiVersion: v1
kind: Pod
metadata:
  generateName: kueue-sleep-
  labels:
    kueue.x-k8s.io/queue-name: user-queue
spec:
  containers:
  - name: nginx
    image: registry.k8s.io/nginx-slim:0.27
    ports:
      - containerPort: 80
    resources:
      requests:
        cpu: "100m"
        memory: "1G"
    resizePolicy:
    - resourceName: cpu
      restartPolicy: NotRequired # Default, but explicit here
    - resourceName: memory
      restartPolicy: RestartContainer
  restartPolicy: OnFailure
```

Using kubernetes 1.33 with kubectl 1.33,

Pod is scheduled and running.

I then run `kubectl patch pod kueue-sleep-cj6vh --subresource resize --patch '{"spec":{"containers":[{"name":"nginx", "resources":{"requests":{"memory":"2G"}, "limits":{"memory":"2G"}}}]}}'`

I see the following events:

```
2s          Normal    Created                   pod/kueue-sleep-cj6vh                  Created container: nginx
2s          Normal    Started                   pod/kueue-sleep-cj6vh                  Started container nginx
3s          Normal    Killing                   pod/kueue-sleep-cj6vh                  Container nginx resize requires restart
2s          Normal    Stopped                   pod/kueue-sleep-cj6vh                  No matching Workload; restoring pod templates according to existent Workload
2s          Normal    DeletedWorkload           pod/kueue-sleep-cj6vh                  Deleted not matching Workload: default/pod-kueue-sleep-cj6vh-52863
2s          Normal    Killing                   pod/kueue-sleep-cj6vh                  Stopping container nginx
```

Pod is killed after the resize and not admitted. So it sounds like we handle this actually!  Neat!

- 2025-08-19T04:05:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3199131832)
- 2025-08-19T04:05:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-19T18:45:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3201830900)

/remove-lifecycle stale

- 2025-08-19T18:45:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-03T22:38:54Z · @tallclair commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3251029892)

/cc @natasha41575

- 2025-12-02T23:03:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3604305834)
- 2025-12-02T23:03:29Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-01T23:38:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3704235051)
- 2026-01-01T23:38:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-01T00:27:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3829833935)
- 2026-02-01T00:27:42Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-01T00:27:43Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3829834139)

### 2026-02-02T06:01:53Z · @iholder101 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3833101026)

FYI that this is closed and the in-place feature is GAed in 1.35.
Were there any developments on this issue?

### 2026-02-02T12:50:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-3834936573)

Other than my research into that Kueue evicts pods if they change after being admitted, nothing else has been done.

### 2026-05-05T19:26:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4382327532)

/reopen

- 2026-05-05T19:26:12Z · @k8s-ci-robot reopened this
- 2026-05-05T19:26:13Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4382328187)

### 2026-05-05T19:40:58Z · @natasha41575 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4382424651)

Sorry if this has already been discussed and I missed it, but does kueue need to always evict the pod? Can kueue do something along the lines of seeing the resize request as a "new" admission request; if it fits the current quota it stays; otherwise it can be evicted?

- 2026-06-04T20:20:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4625787248)
- 2026-06-04T20:20:49Z · @k8s-ci-robot closed this (not_planned)
- 2026-06-04T20:20:50Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4625787892)

### 2026-06-24T16:50:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4791644978)

/reopen

- 2026-06-24T16:50:10Z · @kubernetes-prow reopened this
- 2026-06-24T16:50:11Z · @kubernetes-prow (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4791645723)
- 2026-06-24T16:50:43Z · @kannon92 referenced in kubernetes/enhancements PR [#6169](https://github.com/kubernetes/enhancements/pull/6169)

### 2026-06-25T18:31:33Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4802955990)

@mimowo called out an edge case for this for workloads if pods are modified underneath a workload controller.

https://gist.github.com/kannon92/19077d8cf352ef51299bcde2152f4715

### 2026-06-30T16:41:26Z · @tallclair commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-4845841822)

/remove-lifecycle rotten

- 2026-06-30T16:41:29Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-08-05T12:07:05Z · @gshaibi referenced in gshaibi/KAI-Scheduler issue [#100](https://github.com/gshaibi/KAI-Scheduler/issues/100)

### 2026-09-01T13:47:45Z · @gshaibi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-5494958925)

Following [kubernetes/kubernetes#131835](https://github.com/kubernetes/kubernetes/issues/131835), I've drafted a [KEP outline](https://docs.google.com/document/d/1xlXgVAGK48HDillOHAdAtIiYLdfErZlJKWXyeM5QYFw/edit?usp=sharing) for resize gates - a hold on pod resource growth that an external controller admits before the kubelet actuates it.

Would that fit your need for admit-if-fits on resizes? Would Kueue plan to leverage it if it lands?

- 2026-11-30T14:26:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-7281367793)
- 2026-11-30T14:26:10Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-12-30T15:02:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5257#issuecomment-8224994900)
- 2026-12-30T15:02:38Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
