---
kind: issue
number: 4809
title: "StrictFIFO prevents borrowing when CQ has pending workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/4809"
state: closed
state_reason: not_planned
author: "yuvalaz99"
author_association: CONTRIBUTOR
created: 2025-03-27T15:14:46Z
updated: 2025-12-22T17:37:13Z
closed: 2025-12-22T17:37:12Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba", "mimowo", "yuvalaz99"]
mentioned: ["gabesaba", "yuvalaz99"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #4809: StrictFIFO prevents borrowing when CQ has pending workloads

## Description

**What happened**:

We have a CQ configured with a StrictFIFO queueing strategy.
This queue has a nominal quota that should be borrowed by another CQ when needed.

However, we've recently discovered that StrictFIFO is also affecting whether quota can be borrowed from this queue when there are pending workloads in it.

**Setup:**

Cohort Structure
--- Cohort Root (NM: 0m)
-------- ClusterQueue Guaranteed (NM: 200m)
-------- ClusterQueue BestEffort (NM: 0m)

**Event sequence leading to the Issue:**

1. Guaranteed1 (100m) -> Admitted
2. Guaranteed2 (200m) -> SchedulingGated (100m quota left)
3. BestEffort1 (100m) -> SchedulingGated. Workload have the status:
_"Workload no longer fits after processing another workload"_

**What you expected to happen**:

According to the [docs](https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#queueing-strategy)
> The queueing strategy determines how workloads are ordered in the ClusterQueue and how they are re-queued after an unsuccessful admission attempt.

We expected the queueing strategy to impact only the ordering of workloads within the queue.
We did not expect it to affect the ability of workloads from other CQs to borrow quota, which in our use case leads to major system underutilization.

This behavior is not documented anywhere. I'm wondering whether this is the expected behavior from your side?

**How to reproduce it (as minimally and precisely as possible)**:
( We are using in our setup pod integration )
1. Apply core configuration (cohorts, queues, and priority classes):
```
---
# Default Cohort
apiVersion: kueue.x-k8s.io/v1alpha1
kind: Cohort
metadata:
  name: default
---
# Guaranteed ClusterQueue
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "guaranteed"
spec:
  namespaceSelector: {}
  queueingStrategy: StrictFIFO
  preemption:
    reclaimWithinCohort: LowerPriority
    withinClusterQueue: Never
  cohort: default
  resourceGroups:
  - coveredResources: ["cpu"]
    flavors:
    - name: "default"
      resources:
      - name: "cpu"
        nominalQuota: "200m"
---
# Best-effort ClusterQueue
apiVersion: kueue.x-k8s.io/v1beta1
kind: ClusterQueue
metadata:
  name: "best-effort"
spec:
  namespaceSelector: {}
  preemption:
    reclaimWithinCohort: Never
    withinClusterQueue: Never
  cohort: default
  resourceGroups:
  - coveredResources: ["cpu"]
    flavors:
    - name: "default"
      resources:
      - name: "cpu"
        nominalQuota: "0m"
---
# LocalQueues
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  name: guaranteed
spec:
  clusterQueue: guaranteed
---
apiVersion: kueue.x-k8s.io/v1beta1
kind: LocalQueue
metadata:
  name: best-effort
spec:
  clusterQueue: best-effort
---
# Resource Flavor
apiVersion: kueue.x-k8s.io/v1beta1
kind: ResourceFlavor
metadata:
  name: default
---
```
2. Create guaranteed workloads:
```
# Workloads - Guaranteed
---
apiVersion: apps/v1
kind: Deployment
metadata:
 name: guaranteed-1
 labels: {app: guaranteed-1, kueue-job: "true", kueue.x-k8s.io/queue-name: guaranteed}
spec:
 replicas: 1
 selector:
   matchLabels: {app: guaranteed-1}
 template:
   metadata:
     labels: {app: guaranteed-1, kueue-job: "true", kueue.x-k8s.io/queue-name: guaranteed}
   spec:
     terminationGracePeriodSeconds: 1
     containers:
     - name: main
       image: registry.k8s.io/pause:3.9
       resources:
         requests:
           cpu: "100m"
---
apiVersion: apps/v1
kind: Deployment
metadata:
 name: guaranteed-2
 labels: {app: guaranteed-2, kueue-job: "true", kueue.x-k8s.io/queue-name: guaranteed}
spec:
 replicas: 1
 selector:
   matchLabels: {app: guaranteed-2}
 template:
   metadata:
     labels: {app: guaranteed-2, kueue-job: "true", kueue.x-k8s.io/queue-name: guaranteed}
   spec:
     terminationGracePeriodSeconds: 1
     containers:
     - name: main
       image: registry.k8s.io/pause:3.9
       resources:
         requests:
           cpu: "200m"
```
3. Create best-effort workload
```
# Workloads - Best Effort
apiVersion: apps/v1
kind: Deployment
metadata:
  name: best-effort-1
  labels: {app: best-effort, kueue-job: "true", kueue.x-k8s.io/queue-name: best-effort}
spec:
  replicas: 1
  selector:
    matchLabels: {app: best-effort}
  template:
    metadata:
      labels: {app: best-effort, kueue-job: "true", kueue.x-k8s.io/queue-name: best-effort}
    spec:
      terminationGracePeriodSeconds: 1
      containers:
      - name: main
        image: registry.k8s.io/pause:3.9
        resources:
          requests:
            cpu: "100m"
```
4. Expected pods status
```
NAME                                             READY   STATUS             RESTARTS          AGE
best-effort-1-789b74c4f5-2vppj                   0/1     SchedulingGated    0                 20s
guaranteed-1-7c77c5cffc-gcrp2                    1/1     Running            0                 28s
guaranteed-2-78fc659fd8-c6cpg                    0/1     SchedulingGated    0                 28s
```

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.30
- Kueue version (use `git describe --tags --dirty --always`): 0.10.2
- Cloud provider or hardware configuration: GCP
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-03-27T15:14:46Z · @yuvalaz99 labels: added `kind/bug`

### 2025-03-27T15:28:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-2758476891)

/assign @gabesaba 
who is already looking into it

- 2025-03-27T15:28:47Z · @k8s-ci-robot assigned @gabesaba
- 2025-03-28T10:48:26Z · @gabesaba referenced in PR [#4812](https://github.com/kubernetes-sigs/kueue/pull/4812)
- 2025-03-28T11:23:44Z · @gabesaba referenced in issue [#4105](https://github.com/kubernetes-sigs/kueue/issues/4105)
- 2025-03-28T11:35:20Z · @gabesaba referenced in PR [#4813](https://github.com/kubernetes-sigs/kueue/pull/4813)
- 2025-06-25T16:18:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3005377167)
- 2025-06-25T16:18:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-25T16:28:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3119225014)
- 2025-07-25T16:28:54Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-07-25T16:31:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3119249627)

/remove-lifecycle rotten

- 2025-07-25T16:31:19Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-07-25T16:39:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3119330432)

https://github.com/kubernetes-sigs/kueue/pull/4813 already addresses the issue when `preemption.reclaimWithinCohort: Any` is used, and it was cherrypicked to [0.11](https://github.com/kubernetes-sigs/kueue/pull/4822) and [0.10](https://github.com/kubernetes-sigs/kueue/pull/4823).

Solving the generic issue when `preemption.reclaimWithinCohort: LowerPriority`  is much trickier because when admitting best effort workloads we cannot be sure we will be able to reclaim back. 

@yuvalaz99 it will be helpful to know if the current status addresses your request, in which case we could close the issue, and defer fixing `preemption.reclaimWithinCohort: LowerPriority`  for later. wdyt?

- 2025-10-23T17:26:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3438234651)
- 2025-10-23T17:26:32Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-22T17:27:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3566908205)
- 2025-11-22T17:27:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-22T17:37:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3683080831)
- 2025-12-22T17:37:12Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-22T17:37:13Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4809#issuecomment-3683081406)
