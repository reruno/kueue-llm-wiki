---
kind: issue
number: 5998
title: "Wrong pods count when TAS enabled and pods quota in CQ"
url: "https://github.com/kubernetes-sigs/kueue/issues/5998"
state: closed
state_reason: completed
author: "and-1"
author_association: NONE
created: 2025-07-16T17:02:19Z
updated: 2026-12-08T13:16:43Z
closed: 2026-12-08T13:16:42Z
labels: ["kind/bug", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "and-1", "ichekrygin", "mimowo", "pajakd", "tenzen-y"]
mentioned: ["ichekrygin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #5998: Wrong pods count when TAS enabled and pods quota in CQ

## Description

**What happened**:
When TopologyAwareScheduling is true and set pods quota in CQ i can't reach full pods capacity of node

**What you expected to happen**:
full pod capacity can be reached

**How to reproduce it (as minimally and precisely as possible)**:
1. Enable TopologyAwareScheduling in kueue config
2. Create CQ with pods quota
```
...
resourceGroups:
  - coveredResources:
    - cpu
    - memory
    - pods
    flavors:
    - name: default
      resources:
      - name: cpu
        nominalQuota: 100
      - name: memory
        nominalQuota: 100Gi
      - name: pods
        nominalQuota: 100
...
```
3. Create flavor default and add one node to it
4. Create deployment with cpu - 100m, memory - 100Mi and replicas - 100

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.29
- Kueue version (use `git describe --tags --dirty --always`): v0.12.4

## Timeline

- 2025-07-16T17:02:20Z · @and-1 labels: added `kind/bug`

### 2025-07-31T02:15:28Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3138346900)

cc/ @ichekrygin ^

### 2025-07-31T16:27:32Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3140588018)

Haven't gotten a chance to play around with this issue yet. But @ichekrygin mentioned that he noticed some overhead shaved off the top. Perhaps try incrementally decreasing your cpu and memory needs in `deployment with cpu - 100m, memory - 100Mi and replicas - 100`

So something like... 99 replicas, then 98 replicas. Alternatively, try decreasing to cpu/memory per pod. But TAS probably looks at actual node utilization before scheduling. So this means, even though you've virtually declared 100 CPU and 100Gi memory of nominal quota, that may not be the actual reality of availability on the underlying nodes.

### 2025-07-31T16:31:49Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3140604218)

I believe I ran into a similar issue while working in a kind cluster. One important detail to note is that when Kueue is running with TAS enabled, it evaluates the available capacity of individual nodes by subtracting the resource requests of all pods running on that node, not just those managed by Kueue. This can lead to unexpected behavior in environments like kind, where nodes often have non-Kueue-managed system pods consuming resources. I think it worth double-checking.

- 2025-10-29T17:21:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3462769640)
- 2025-10-29T17:21:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-28T17:23:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3589990026)
- 2025-11-28T17:23:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-01T07:10:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3594921779)

/remove-lifecycle rotten

- 2025-12-01T07:10:16Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-03-01T07:46:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3979433591)
- 2026-03-01T07:46:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-01T08:34:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-3979495236)

/remove-lifecycle stale

- 2026-03-01T08:34:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-05-04T21:12:05Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-4374517449)

To float this up again... yeah it is sort of an odd experience to have something like this:
- 8 CPU CQ quota
- 1 CPU is taken up by system pods
- meaning only 7 is ever schedulable 

It can be mitigated by Kueue node metrics somewhat to help users with workload sizing. But... the paradigm to start off with is odd. 

Not sure whether or not it should be solved in Kueue or in business logic. But... something to think about for sure.

### 2026-05-04T21:14:49Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-4374532775)

/priority important-longterm

- 2026-05-04T21:14:51Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-10-17T15:25:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-6235719869)
- 2026-10-17T15:25:16Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-16T16:05:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-6921757601)
- 2026-11-16T16:05:58Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-12-08T13:16:34Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-7518150506)

This issue was fixed by #12006 (commit `fbc717fcb`, *"TAS: Use PodSpec resources for node capacity tracking"*).

#### Root cause in `v0.12.4`
In `v0.12.4`, `totalRequestsFromAdmission` (`pkg/workload/workload.go`) populated `TopologyDomainRequests.SinglePodRequests` from `psa.ResourceUsage`. When `pods` was included in `ClusterQueue.spec.resourceGroups[].coveredResources`, `psa.ResourceUsage` contained `pods: count`, so `SinglePodRequests` carried `pods: 1`. `TASFlavorCache.updateUsage` (`pkg/cache/scheduler/tas_flavor.go`) then added `corev1.ResourcePods: tr.Count` a second time on top of `tr.TotalRequests()`, double-counting pods in TAS capacity tracking.

#### Verification on `main` (`05af04a9e`)
Since #12006 derives `SinglePodRequests` directly from `PodSpec` (`resources.NewRequestsFromPodSpec`), `pods` is no longer double-counted. Reproducing the scenario from this issue (1 node with `cpu=100`, `memory=100Gi`, `pods=100`; ClusterQueue with `coveredResources: [cpu, memory, pods]` and `nominalQuota: pods=100`; 100 single-pod workloads requesting `100m` CPU / `100Mi` memory) admits all **100 / 100** workloads.

*(Note: on a live cluster with non-Kueue system pods running on the node, TAS intentionally subtracts those non-TAS pods from available node capacity, so the maximum number of user pods will still reflect the remaining node allocatable capacity.)*

*AI disclosure: Root-cause verification and this comment were prepared with AI assistance.*

/close

- 2026-12-08T13:16:42Z · @kubernetes-prow closed this (completed)
- 2026-12-08T13:16:43Z · @kubernetes-prow (bot): @pajakd: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5998#issuecomment-7518154300)
