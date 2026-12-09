---
kind: issue
number: 4571
title: "TAS: workloads with nodeSelectors are scheduled by TAS, but not kube-scheduler"
url: "https://github.com/kubernetes-sigs/kueue/issues/4571"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-12T14:49:03Z
updated: 2025-04-24T10:34:37Z
closed: 2025-04-24T10:34:37Z
labels: ["kind/bug"]
milestone: null
assignees: ["mwysokin"]
participants: ["mbobrovskyi", "mimowo", "mwysokin", "PBundyra", "tenzen-y"]
mentioned: ["mbobrovskyi", "mwielgus", "mwysokin", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4989]
reactions: 1
comments: 14
---

# Issue #4571: TAS: workloads with nodeSelectors are scheduled by TAS, but not kube-scheduler

## Description

**What happened**:

When using explicit nodeSelectors in the Job / Workload spec the pods might not be able to scheduled by kube-scheduler, even though they are scheduled by TAS.

**What you expected to happen**:

TAS will restrict the set of considered leaf domains (nodes) only to those which match the specified node selectors.
Similarly, as we restrict the set of considered nodes based on taints and tolerations.

**How to reproduce it (as minimally and precisely as possible)**:

Create the TAS setup:

```yaml
kind: ResourceFlavor
apiVersion: kueue.x-k8s.io/v1beta1
metadata:
  name: "tas-flavor"
spec:
  nodeLabels:
    kubernetes.io/os: "linux"
  topologyName: "default"
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "tas-cluster-queue"
spec:
  namespaceSelector: {} # match all.
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "tas-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 200 
      - name: "memory"
        nominalQuota: 200Gi
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  namespace: "default"
  name: "tas-user-queue"
spec:
  clusterQueue: "tas-cluster-queue"
---
apiVersion: kueue.x-k8s.io/v1alpha1
kind: Topology
metadata:
  name: "default"
spec:
  levels:
  - nodeLabel: "kubernetes.io/hostname"
```
2. create a Job with a node selector, eg.

```yaml
apiVersion: batch/v1
kind: Job 
metadata:
  generateName: tas-sample-small-required-host-
  labels:
    kueue.x-k8s.io/queue-name: tas-user-queue
spec:
  parallelism: 2
  completions: 2
  completionMode: Indexed
  template:
    metadata:
      annotations:
        kueue.x-k8s.io/podset-required-topology: "kubernetes.io/hostname"
    spec:
      nodeSelector:
        kubernetes.io/hostname: "kind-worker3"
      containers:
      - name: dummy-job
        image: gcr.io/k8s-staging-perf-tests/sleep:v0.1.0
        args: ["1800s"]
        resources:
          requests:
            cpu: "1" 
            memory: "200Mi"
      restartPolicy: Never
```

Result, the workload is scheduled, but the pods remain suspended;

```
> k get pods -owide
NAME                                           READY   STATUS            RESTARTS   AGE     IP       NODE     NOMINATED NODE   READINESS GATES
tas-sample-small-required-host-t29tv-0-fldzf   0/1     SchedulingGated   0          4m35s   <none>   <none>   <none>           <none>
tas-sample-small-required-host-t29tv-1-2d97m   0/1     SchedulingGated   0          4m35s   <none>   <none>   <none>           <none>
```

**Anything else we need to know?**:

We already solve the similar problem for taints and tolerations. PTAL: https://github.com/kubernetes-sigs/kueue/blob/843e4df0a871cb83d0e1ed0b26bbe6f65e171a06/pkg/cache/tas_flavor_snapshot.go#L621-L628

## Timeline

- 2025-03-12T14:49:03Z · @mimowo labels: added `kind/bug`

### 2025-03-12T14:49:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2718154051)

cc @PBundyra @tenzen-y @mwysokin @mwielgus @mbobrovskyi

### 2025-03-13T00:26:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2719432459)

Is this not related to kube-scheduler? It looks like we forgot to clear the schedulingGate after TAS scheduling, right?

### 2025-03-13T06:57:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720166040)

I think in this case the topology_ungater was confused and didn't unschedule, because the node selector on workload was pointing to "kind-worker3" while TAS assigned "kind-worker". Ideally, the TAS assignment is correct and would only consider "kind-worker3" as the "matching" node. We already do such filtering for taints.

Also, consider more generic case, where you have a TAS nodepool, and a user wants to split it into two parts "A" and "B". To achieve this when may add labels to node, say "part: A", and "part: B". Then, add the nodeSelectors to the workloads.
For, example, a workload targeting part "A" has the selector "part: A", but currently TAS may assign it to "part B", because it considers the entire nodepool without any filtering.

### 2025-03-13T09:06:11Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720504540)

Don't we have a similar issue when a workload has toleration assigned? In the code snippet you provided in the description we take into account tolerations, but those come from the resource flavor, not the job definition itself

### 2025-03-13T09:15:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720529294)

> Don't we have a similar issue when a workload has toleration assigned? 

We had originally, but it was solved by the code snippet, I attached to show how it was solved. I think for node labels, we could analogously keep the node labels in the leafDomains, and for each workload check if it is matching. This way we can constrain the subset of leaf domains.

> In the code snippet you provided in the description we take into account tolerations, but those come from the resource flavor, not the job definition itself

It takes both places into account. When calling the function we append the tolerations here: https://github.com/kubernetes-sigs/kueue/blob/843e4df0a871cb83d0e1ed0b26bbe6f65e171a06/pkg/cache/tas_flavor_snapshot.go#L425

### 2025-03-13T09:37:54Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720594876)

Ah right, I missed `podSetTolerations`

### 2025-03-13T10:01:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720664073)

> I think in this case the topology_ungater was confused and didn't unschedule, because the node selector on workload was pointing to "kind-worker3" while TAS assigned "kind-worker". Ideally, the TAS assignment is correct and would only consider "kind-worker3" as the "matching" node. We already do such filtering for taints.
> 
> Also, consider more generic case, where you have a TAS nodepool, and a user wants to split it into two parts "A" and "B". To achieve this when may add labels to node, say "part: A", and "part: B". Then, add the nodeSelectors to the workloads. For, example, a workload targeting part "A" has the selector "part: A", but currently TAS may assign it to "part B", because it considers the entire nodepool without any filtering.

In that case, I think we can take A. we support all scheduling directives like nodeSelector, topologySpread, and so on B. we make Pod scheduling directives and TAS topology requirements as mutually exclusive, which means they can specify TAS topology only when they do not specify nodeSelector and so one manually.

I think B. is the easier way. In case of nodeSelector, we might be able to support it in TAS, but I guess users continue request full scheduling simulation rather than nodeSelector. So, for 0.11, we might want to take approach B. But, in the next and after the next release, we expand supporting scheduling directive step by step.

### 2025-03-13T10:07:48Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720684327)

Right, the north star for TAS is to make sure that all scheduling directives are supported. In other words, whenever TAS makes an assignment, then kube-scheduler is compatible with it. 

I think the best way to achieve full compatibility is to vendor kube-scheduler helper functions for checking the conditions. 

However, until then, supporting just nodeSelectors seems like a low hanging fruit, similarly as we did for taints.

### 2025-03-13T10:13:26Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720701744)

> Right, the north star for TAS is to make sure that all scheduling directives are supported. In other words, whenever TAS makes an assignment, then kube-scheduler is compatible with it.
> 
> I think the best way to achieve full compatibility is to vendor kube-scheduler helper functions for checking the conditions.
> 
> However, until then, supporting just nodeSelectors seems like a low hanging fruit, similarly as we did for taints.

IIUC, kube-scheduler has ClusterAutoscaler contacting package. But in the case of Kueue, I do not think that we can do that.
For now, let's support only nodeSelector by ourselves. 
After that, let's investigate which kube-scheduler codes must be exposed as staging for us, and propose it to sig-scheduling meeting.

I guess we need to do a lot of effort...

### 2025-03-13T10:17:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2720715164)

Yeah, vendoring kube-scheduler will be a lot of effort on its own, ticketed as: https://github.com/kubernetes-sigs/kueue/issues/3755. So, I'm thinking before that we can support nodeSelector by ourselves.

### 2025-03-26T14:45:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2754691825)

/assign

- 2025-03-26T14:45:23Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-04-15T21:47:19Z · @mwysokin referenced in PR [#4989](https://github.com/kubernetes-sigs/kueue/pull/4989)

### 2025-04-15T21:49:06Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2807603725)

@mbobrovskyi I had a free evening and decided to take a stab at this issue. Since you originally were interested in it it'd be really great if you could take a look at my attempt https://github.com/kubernetes-sigs/kueue/pull/4989 🙏

### 2025-04-18T09:42:50Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2815091980)

/unassign

- 2025-04-18T09:42:52Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2025-04-18T14:59:45Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4571#issuecomment-2815601559)

/assign

- 2025-04-18T14:59:47Z · @k8s-ci-robot assigned @mwysokin
- 2025-04-24T10:34:37Z · @k8s-ci-robot closed this (completed)
