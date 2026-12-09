---
kind: issue
number: 3474
title: "Set `Requeued` condition, and unset `QuotaReserved` condition on eviction in Workload Reconciler"
url: "https://github.com/kubernetes-sigs/kueue/issues/3474"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2024-11-06T10:09:23Z
updated: 2025-11-09T10:06:11Z
closed: 2025-11-09T10:06:10Z
labels: ["kind/feature", "kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["Horiodino", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["horiodino"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #3474: Set `Requeued` condition, and unset `QuotaReserved` condition on eviction in Workload Reconciler

## Description

**What would you like to be cleaned**:
Currently the `Requeued`, and `QuotaReserved` conditions are set by the [jobframework reconciler](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/reconciler.go#L451-L471)

Ideally this logic should be moved to the Workload Controller to simplify logic, ease maintenance and adding new features, and avoid unpredictable race conditions. The logic should be atomic with eviction

**Why is this needed**:

## Timeline

- 2024-11-06T10:09:23Z · @PBundyra labels: added `kind/cleanup`

### 2024-11-06T10:09:51Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2459200497)

/kind feature

- 2024-11-06T10:09:54Z · @k8s-ci-robot labels: added `kind/feature`

### 2024-11-06T10:14:42Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2459211493)

I agree it would be cleaner, but for that we need to figure out how solve the dependency issue on the Job, as currently workload controller is Job-agnostic: https://github.com/kubernetes-sigs/kueue/blob/e5dd891432f61c4a418e69405c840110553c07b0/pkg/controller/jobframework/reconciler.go#L458

### 2024-11-06T18:25:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2460486297)

As far as I know, during introducing this mechanism, we evaluated this proposed solution. But, we declined that based on the  Michal mentioned reason. I guess that we need to introduce another mechanism or a lot of refactoring...

- 2025-02-04T19:00:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2634815843)
- 2025-02-04T19:00:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-04T20:17:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2634970972)

/remove-lifecycle stale

- 2025-02-04T20:17:27Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-03-03T14:17:29Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2694544155)

If this is open, i would like to take it forward.

### 2025-03-03T15:58:00Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2694850142)

Hi @Horiodino, great! Thanks for expressing interest. As this issue requires a lot of changes, please let us know in advance how to plan to tackle this

### 2025-03-06T13:58:50Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2703929828)

Is there any diagram or documentation for the JobFramework and Workload? Also, can you point me to where the Workload Reconciler is implemented?

### 2025-03-10T09:04:53Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2709873253)

Unfortunately we don't have any diagram. Here's the Workload's reconciler implementation: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L137

### 2025-03-12T12:31:59Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2717736976)

1. Use Workload Conditions/Spec Fields: The `WorkloadReconciler` uses `workload.IsActive(&wl)` to determine job activity by checking `wl.Spec.Active` and the absence of the `WorkloadFinished` condition. The `JobFramework Reconciler` updates `wl.Spec.Active` to `false` when stopping a job (e.g., in `stopJob`) or setting `WorkloadFinished`. On eviction, the `WorkloadReconciler` sets `WorkloadEvicted` and may reset admission, implicitly assuming `wl.Spec.Active` reflects job state. Replace direct calls to `job.IsActive()` with checks against `wl.Spec.Active` and conditions like `WorkloadFinished`. Ensure `JobFramework Reconciler` reliably syncs job state to `wl.Spec.Active`, reducing dependency on direct job queries.

2. Introduce Job State Field in Workload Status: Add a new field, `Status.JobActive`, to `kueue.Workload`. The `JobFramework Reconciler` sets `wl.Status.JobActive = job.IsActive()` during reconciliation. The `WorkloadReconciler` checks `wl.Status.JobActive` rather than calling `job.IsActive()`. Decouples job state checks from job-specific logic, centralizing status management within `Workload`. Enhances readability and traceability of job state. Update the `kueue.Workload` spec to include `Status.JobActive`. Ensure the `JobFramework Reconciler` sets this field during state transitions. Adjust `workload.IsActive()` to use `Status.JobActive`.

3. Event-Driven Job State Notification: Leverage event-based communication between `JobFramework Reconciler` and `WorkloadReconciler`. The `WorkloadReconciler` already has support for notifications through `WorkloadUpdateWatcher` (via `NotifyWorkloadUpdate`). Add a watcher mechanism in `WorkloadReconciler` to receive job state change events. The `JobFramework Reconciler` triggers `NotifyWorkloadUpdate` when job state changes (e.g., active to inactive). Introduce a new event type for job state changes. Extend `WorkloadReconciler` to handle job state events and update workload conditions accordingly.

Wdyt folks?

- 2025-06-10T13:01:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2959113037)
- 2025-06-10T13:01:17Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-12T08:22:10Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-2965615336)

/remove-lifecycle stale

- 2025-06-12T08:22:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-10T08:45:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-3273952848)
- 2025-09-10T08:45:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-10T09:30:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-3389067556)
- 2025-10-10T09:30:28Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-09T10:06:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-3507888620)
- 2025-11-09T10:06:10Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-09T10:06:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3474#issuecomment-3507888739)
