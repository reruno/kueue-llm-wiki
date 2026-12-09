---
kind: issue
number: 4597
title: "High-Priority Workload Fails to Preempt Lower-Priority Workload Using Borrowed Resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/4597"
state: closed
state_reason: not_planned
author: "dora-zhang"
author_association: NONE
created: 2025-03-13T19:59:57Z
updated: 2025-11-16T02:08:17Z
closed: 2025-11-16T02:08:16Z
labels: ["kind/support", "lifecycle/rotten"]
milestone: null
assignees: ["xiongzubiao"]
participants: ["dora-zhang", "mimowo", "tenzen-y", "xiongzubiao"]
mentioned: ["gabesaba", "mimowo", "xiongzubiao"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4662]
reactions: 0
comments: 16
---

# Issue #4597: High-Priority Workload Fails to Preempt Lower-Priority Workload Using Borrowed Resources

## Description

**Problem Description**
I found a high-priority workload (`h1`) in ClusterQueue `cq-hi` cannot preempt a lower-priority workload (`m2`) in ClusterQueue `cq-med`, despite both being in the same cohort. The situation is as follows:
ClusterQueue `cq-med`:
   - Has reserved resources from ResourceFlavor `rf1`
   - Can borrow resources from ResourceFlavor `rf2`

ClusterQueue `cq-hi`:
  - Enabled to borrow from both `rf1` and `rf2`

**Steps to Reproduce**
1. Cluster Setup:

a. ResourceFlavors:
- rf1 (1 GPU)
- rf2 (1 GPU)

b. Create two ClusterQueues:
- cq-med
```
spec:
  cohort: common
  flavorFungibility:
    whenCanBorrow: Borrow
    whenCanPreempt: TryNextFlavor
  preemption:
    borrowWithinCohort:
      policy: LowerPriority
    reclaimWithinCohort: Any
    withinClusterQueue: LowerPriority
  queueingStrategy: BestEffortFIFO
  stopPolicy: None
  resourceGroups:
    - flavors:
        - name: rf1
          resources:
            - name: nvidia.com/gpu
              nominalQuota: 1  # Reserved 1 GPU
        - name: rf2
          resources:
            - name: nvidia.com/gpu
              nominalQuota: 0  # Enable borrow
```
- cq-high
```
spec:
  [omit same setting as cq-med]
  resourceGroups:
    - flavors:
        - name: rf1
          resources:
            - name: nvidia.com/gpu
              nominalQuota: 0  # Enable borrow
        - name: rf2
          resources:
            - name: nvidia.com/gpu
              nominalQuota: 0  # Enable borrow
```
2. Workload Setup:
- `m1`, `m2`: Each requests 1 GPU, medium priority
- `h1`: Requests 1 GPU, high priority

3. Execution Steps:
a. Submit workloads `m1` and `m2` to `cq-med`:
Result: Successfully scheduled
- `m1` occupies the reserved GPU from `rf1`
- `m2` occupies the borrowed GPU from `rf2`

b. Submit workload `h1` to `cq-high`:
Result: `h1` remains pending, unable to preempt lower-priority workloads
Error message:
`Warning  Pending  16m (x7 over 36m)  kueue-admission  couldn't assign flavors to pod set main: insufficient unused quota for nvidia.com/gpu in flavor rf1, 1 more needed, insufficient unused quota for nvidia.com/gpu in flavor rf2, 1 more needed`

**Expected vs Actual Results** 
•	I was expected: High-priority workload h1 should preempt lower-priority workloads `m2` to claim the GPU.
•	Actual: High-priority workload is stuck in Pending state.

**Questions** 
1.	Observation: When assigning a Flavor to workload `h1`, the code selects `rf1` as a candidate but not `rf2`.
a. Why is `rf1` preferred over `rf2` in this scenario?
b. Should the assignment logic prioritize borrowed resources (rf2) over reserved resources (rf1) when looking for preemption candidates?

2. I'm further looking into this function `PotentialAvailable`, I'm not quite clear how the potential available is calculated. How does Kueue handle resource visibility across `ClusterQueues` with shared `ResourceFlavors`?

Additional information for crd configuration
resourceFlavor
```
#  kubectl get rf -o yaml
apiVersion: v1
items:
- apiVersion: kueue.x-k8s.io/v1beta1
  kind: ResourceFlavor
  metadata:
…
    name: ng1
    …
  spec:
    nodeLabels:
…
    tolerations:
    - effect: NoSchedule
      key: node.kubernetes.io/unschedulable
      operator: Exists
- apiVersion: kueue.x-k8s.io/v1beta1
  kind: ResourceFlavor
  metadata:
…
    name: ng2
…
  spec:
    nodeLabels:
      …
    tolerations:
    - effect: NoSchedule
      key: node.kubernetes.io/unschedulable
      operator: Exists
kind: List
metadata:
  resourceVersion: ""
```

ClusterQueue Configuration:
```
# kubectl get cq cq-med -o yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
….
  name: cq-med
  …
spec:
  cohort: memverge.ai
  flavorFungibility:
    whenCanBorrow: Borrow
    whenCanPreempt: TryNextFlavor
  namespaceSelector:
    matchLabels:
      project: cq-med
  preemption:
    borrowWithinCohort:
      policy: LowerPriority
    reclaimWithinCohort: Any
    withinClusterQueue: LowerPriority
  queueingStrategy: BestEffortFIFO
  resourceGroups:
  - coveredResources:
    - cpu
    - memory
    - nvidia.com/gpu
    flavors:
    - name: ng1
      resources:
      - name: cpu
        nominalQuota: "0"
      - name: memory
        nominalQuota: "0"
      - name: nvidia.com/gpu
        nominalQuota: "1"
    - name: ng2
      resources:
      - name: cpu
        nominalQuota: "0"
      - name: memory
        nominalQuota: "0"
      - name: nvidia.com/gpu
        nominalQuota: "0"
  stopPolicy: None
Status:
…
```

```
# kubectl get cq cq-hi -o yaml
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  ..
  name: cq-hi
  ..
spec:
  cohort: memverge.ai
  flavorFungibility:
    whenCanBorrow: Borrow
    whenCanPreempt: TryNextFlavor
  namespaceSelector:
    matchLabels:
      project: cq-hi
  preemption:
    borrowWithinCohort:
      policy: LowerPriority
    reclaimWithinCohort: Any
    withinClusterQueue: LowerPriority
  queueingStrategy: BestEffortFIFO
  resourceGroups:
  - coveredResources:
    - cpu
    - memory
    - nvidia.com/gpu
    flavors:
    - name: ng1
      resources:
      - name: cpu
        nominalQuota: "0"
      - name: memory
        nominalQuota: "0"
      - name: nvidia.com/gpu
        nominalQuota: "0"
    - name: ng2
      resources:
      - name: cpu
        nominalQuota: "0"
      - name: memory
        nominalQuota: "0"
      - name: nvidia.com/gpu
        nominalQuota: "0"
  stopPolicy: None
```

## Timeline

- 2025-03-13T19:59:57Z · @dora-zhang labels: added `kind/support`

### 2025-03-17T22:20:11Z · @xiongzubiao commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2731067018)

This seems a bug that can happen whenever 2+ resourceflavors are used, even there is only 1 queue (no borrowing). 

Considering the following simple ClusterQueue:
```
spec:
  preemption:
    withinClusterQueue: LowerPriority  # <== enable priority-based preemption
  namespaceSelector: {}
  resourceGroups:
  - coveredResources: ["cpu"]
    flavors:
    - name: rf1
      resources:
      - name: cpu
        nominalQuota: 1
    - name: rf2
      resources:
      - name: cpu
        nominalQuota: 1
```

Firstly let's submit two workloads (each requesting 1 cpu) one by one to this queue: 1) `wl-high` with high priority first. It will be assigned to `rf1`. 2) then `wl-low` with low priority will be assigned to `rf2`.

Now let's submit the third workload `wl-medium` with medium priority. It is expected that it can preempt `wl-low` and be assigned to `rf2`. But it doesn't happen, even in version v0.11.0-rc.0.

cc @gabesaba @mimowo

### 2025-03-17T23:01:59Z · @xiongzubiao commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2731142675)

I think this is because the tried flavor index is not properly tracked. 

During the first scheduling iteration, although both resourceflavors are evaluated, the first flavor is selected: `"Flavors":{"cpu":{"Name":"rf1","Mode":1,"TriedFlavorIdx":-1}}`. Later when searching the preemption targets, the potential target `wl-low` can't be selected because it is running on the second flavor `rf2`. And because `TriedFlavorIdx` is `-1`, the future scheduling iterations will start searching from flavor `rf1` again, and end up selecting `rf1` again...

I think the `TriedFlavorIdx` should be 0 after the 1st iteration because it was the first flavor that was selected. In this way, the 2nd iteration will skip flavor `rf1` and start from `rf2`. An assignment of `rf2` will be returned, and the preemption candidate `ws-low` will be properly preempted.

### 2025-03-17T23:27:18Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2731181155)

/assign

- 2025-03-17T23:27:20Z · @k8s-ci-robot assigned @xiongzubiao
- 2025-03-17T23:54:13Z · @xiongzubiao referenced in PR [#4662](https://github.com/kubernetes-sigs/kueue/pull/4662)

### 2025-03-18T07:44:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2731978127)

@xiongzubiao Thank you for the investigation and the PR. I will check it. In the meanwhile can you also check you face the problem when using `flavorFungibility.whenCanPreempt: Preempt`.

### 2025-03-18T07:57:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2732009855)

> [@xiongzubiao](https://github.com/xiongzubiao) Thank you for the investigation and the PR. I will check it. In the meanwhile can you also check you face the problem when using `flavorFungibility.whenCanPreempt: Preempt`.

If `{"flavorFungibility": {"whenCanPreempt": "Preempt"}}` resolves this situation, this is expected behavior, I guess.
As we can see https://github.com/kubernetes-sigs/kueue/tree/main/keps/582-preempt-based-on-flavor-order,  flavorFungibility aims to resolve such requirements.

### 2025-03-18T20:12:22Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2734596964)

The problem is gone if using `flavorFungibility.whenCanPreempt: Preempt`. But we prefer using `flavorFungibility.whenCanPreempt: TryNextFlavor` to avoid unnecessary preemption in the first flavor when the next flavor has enough resources.

I think this is a valid use case that, when none of the flavors can fit the workload, `flavorFungibility.whenCanPreempt: TryNextFlavor` should allow to preempt the candidates not just in the first flavor.

### 2025-03-19T09:20:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2735856850)

I see, this makes sense. 

My suggestion was mostly in case you are looking for a workaround.

However I agree I've if TryNextFlavor is used and we exhaust options then we Preempt.

Still I think we should start with extending the test coverage at the scheduler_test level, so that we don't break the other scenario by the refactoring.

### 2025-03-19T16:57:18Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2737398047)

> Still I think we should start with extending the test coverage at the scheduler_test level, so that we don't break the other scenario by the refactoring.

Agreed! Is there anyone working #4663 ?

### 2025-03-19T17:04:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2737417208)

I think no, noone is assigned

### 2025-03-20T06:26:23Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2739339656)

> The problem is gone if using `flavorFungibility.whenCanPreempt: Preempt`. But we prefer using `flavorFungibility.whenCanPreempt: TryNextFlavor` to avoid unnecessary preemption in the first flavor when the next flavor has enough resources.
> 
> I think this is a valid use case that, when none of the flavors can fit the workload, `flavorFungibility.whenCanPreempt: TryNextFlavor` should allow to preempt the candidates not just in the first flavor.

I think this is a useful feature, actually that can improve cluster resource usage. However, I would like to take it as a new feature so that we can avoid breaking in the existing environment since there is `TryNextFlavor` since first Preemption support.

We might want to add new fungibility, `PreemptAfterTryNextFlavor` or something. In any case, let's add functional test cases, first.

- 2025-06-18T08:08:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2983150967)
- 2025-06-18T08:08:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-18T23:53:09Z · @xiongzubiao commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-2986066552)

/remove-lifecycle stale

- 2025-06-18T23:53:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-17T00:48:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-3300804475)
- 2025-09-17T00:48:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-17T01:35:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-3413458114)
- 2025-10-17T01:35:06Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-16T02:08:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-3537380565)
- 2025-11-16T02:08:16Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-16T02:08:17Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4597#issuecomment-3537380707)
