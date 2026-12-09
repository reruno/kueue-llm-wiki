---
kind: issue
number: 7059
title: "Create a mechanism for updating comparer function for ClusterQueue's heap"
url: "https://github.com/kubernetes-sigs/kueue/issues/7059"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2025-09-29T15:25:59Z
updated: 2026-02-26T16:52:09Z
closed: 2026-02-26T16:52:08Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #7059: Create a mechanism for updating comparer function for ClusterQueue's heap

## Description

**What would you like to be cleaned**:
Every ClusterQueue uses a heap structure to order Workloads that are submitted to it. Every heap needs to have a way to compare two Workloads and decide which one is greater. We use `lessFunc` to do so, which we [initiate only once](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/queue/cluster_queue.go#L119) upon creation of a ClusterQueue.

After we introduced AdmissionFairSharing, the heap comparer is not static anymore - it changes and the heap itself requires rebuilding. This happens in two scenarios:
1) When scheduler takes [a head of a CQ that has a pending AFS penalty](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/queue/cluster_queue.go#L341)
2) When LQ controller updates [LQ's resource usage](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/localqueue_controller.go#L182-L185)

Right now, less function references those changes in two ways:
Ad 1. It references `afsEntryPenalties` that residues in the `queue.Manager` and is [updated on admitting a Workload by scheduler](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L637)
Ad 2. It [fetches](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/workload/workload.go#L325) the information about LQ's resource usage from the controller-runtime informer  

Both of these approach are suboptimal for a couple of reasons (cleanliness/maintenance/algorithm correctness) and I'd like to replace it with something else.

The solution I propose is as following:
1. Store in `queue.ClusterQueue` all the parameters that are necessary to create a lessFunc from scratch. Those are the ones that are currently in the [signature of the function](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/queue/cluster_queue.go#L466), but with a map (could be named something along the lines: `AFSLQUsage`) that maps lqKey to LQ's resource usage, instead of context `ctx` and client `c`.
2. Each time, before rebuilding the heap, update the maps (`AFSPenalty`, `AFSLQUsage`, and potentially other in the future) and update the lessFunc, building it based on parameters that are present in `queue.Manager`   

**Why is this needed**:
Cleanliness, maintenance, algorithm correctness
Related issue: https://github.com/kubernetes-sigs/kueue/issues/6710

## Timeline

- 2025-09-29T15:26:01Z · @PBundyra labels: added `kind/cleanup`
- 2025-12-28T15:52:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7059#issuecomment-3694844044)
- 2025-12-28T15:52:48Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-27T16:51:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7059#issuecomment-3806316442)
- 2026-01-27T16:51:53Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-26T16:52:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7059#issuecomment-3967857947)
- 2026-02-26T16:52:08Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-26T16:52:09Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7059#issuecomment-3967858610)
