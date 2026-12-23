---
type: Concept
title: Queueing strategy
description: "Each cluster-queue has a `queueingStrategy` of `StrictFIFO` or `BestEffortFIFO`. The strategy controls whether a head-of-queue workload that can't be admitted blocks the rest of the queue (Strict) or gets skipped while subsequent workloads are tried (BestEffort)."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-18271
    resource: https://github.com/kubernetes-sigs/kueue/pull/18271
  - id: pr-18592
    resource: https://github.com/kubernetes-sigs/kueue/pull/18592
  - id: pr-19011
    resource: https://github.com/kubernetes-sigs/kueue/pull/19011
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/cluster_queue.go
  - id: pkg-cache-queue-inadmissible_workloads.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/inadmissible_workloads.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/features/kube_features.go
  - id: pr-21179
    resource: https://github.com/kubernetes-sigs/kueue/pull/21179
  - id: pr-21068
    resource: https://github.com/kubernetes-sigs/kueue/pull/21068
  - id: pkg-cache-queue-manager.go-requeue-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/manager.go#L850-L958
  - id: pkg-cache-queue-cluster_queue.go-statuschanged-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L443-L459
  - id: pr-21325
    resource: https://github.com/kubernetes-sigs/kueue/pull/21325
  - id: pkg-cache-queue-cluster_queue.go-pushorupdate-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L403-L441
  - id: pkg-cache-queue-inadmissible_workloads.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/inadmissible_workloads.go#L176-L244
generated: { by: kueue-llm-wiki/claude, at: "2026-12-23T09:39:51Z" }
x-code-commit: "2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d"
---

# Queueing strategy

`spec.queueingStrategy` on the [cluster-queue](cluster-queue.md) is `StrictFIFO` or `BestEffortFIFO`. The default is `BestEffortFIFO`[^apis-kueue-v1beta2-clusterqueue_types.go]. The strategy changes only one thing: where a head that the scheduler did not admit goes back to. The order of the heap is the same for both strategies.

## Order inside a ClusterQueue

Each ClusterQueue in the queue manager has a heap of pending Workloads and a set of inadmissible Workloads. In each cycle the scheduler pops one head from the heap of each active ClusterQueue ([scheduler-internals: Phase 1](scheduler-internals.md#phase-1-get-the-heads-from-the-queue-manager)).

`baseCompareFunc` ([`pkg/cache/queue/cluster_queue.go:901`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/cluster_queue.go#L901)) orders the heap. A Workload comes first when it wins the first rule that differs:

1. It is the sticky preemptor of the ClusterQueue (`BestEffortFIFO` only, see below).
2. It has the higher effective priority: `spec.priority` plus `spec.priorityBoost` when the Alpha `PriorityBoost` gate is on (`priority.EffectivePriority`). See [workload-priority](workload-priority.md).
3. It has the older queue-order timestamp. `workload.Ordering.GetQueueOrderTimestamp` ([`pkg/workload/workload.go:1317`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/workload/workload.go#L1317)) is the creation time, with these exceptions:
   - After an eviction by `PodsReadyTimeout`, it is the eviction time, if `waitForPodsReady.requeuingStrategy.timestamp` is `Eviction` (the default).
   - After an eviction by an AdmissionCheck, it is the eviction time.
   - With `PrioritySortingWithinCohort` off, a Workload preempted by reclaim while it borrowed uses the preemption time plus 1 ms.
4. It has the lower UID (a stable tie-break).

With [admission-fair-sharing](admission-fair-sharing.md) on, `queueOrderingFunc` ([line 937](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/cluster_queue.go#L937)) first compares the usage of the LocalQueues, divided by their weights. The Workload of the LocalQueue with the lower usage comes first. Then the rules above apply[^pkg-cache-queue-cluster_queue.go].

**Sticky preemptor.** In a `BestEffortFIFO` ClusterQueue, a head that issued preemptions (requeue reason `PendingPreemption` or `PendingMigration`) becomes sticky. It stays at the front of the heap until it is admitted, becomes unschedulable, or is deleted. Without this, the Workloads that the scheduler skipped could take the head slot back while the preemptions complete (Kueue#6929, Kueue#7101). In a `StrictFIFO` ClusterQueue the preemptor is recorded, but it is not sticky[^pkg-cache-queue-cluster_queue.go].

## What happens to a head that is not admitted

The scheduler requeues each head that it did not admit with a requeue reason ([scheduler-internals: Phase 7](scheduler-internals.md#phase-7-requeue-what-was-not-admitted)). `ClusterQueue.RequeueIfNotPresent` ([`pkg/cache/queue/cluster_queue.go:881`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/cluster_queue.go#L881)) decides if the requeue is "immediate":

| Strategy | Immediate requeue reasons | Other reasons |
| :--- | :--- | :--- |
| `StrictFIFO` | All reasons except `NamespaceMismatch` | `NamespaceMismatch` |
| `BestEffortFIFO` | `FailedAfterNomination`, `DeferredMidCycle`, `SnapshotFailed`, `PendingPreemption`, `PendingMigration`, `PreemptionFailed` | `NoFit`, `PreemptionNoCandidates`, `PreemptionGated`, `NamespaceMismatch`, and the generic reason |

`DeferredMidCycle` marks a Workload that the scheduler popped in the middle of a cycle (currently for the fair sharing refill) and deferred to the next cycle. This requeue does not clear the preemptor record of the Workload[^pkg-cache-queue-cluster_queue.go].

Then `requeueIfNotPresent` ([line 576](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/cluster_queue.go#L576)) does this:

1. If the backoff of the Workload (`status.requeueState.requeueAt`) expired, and one of these is true, it puts the Workload back in the heap: the requeue is immediate, a "move inadmissible Workloads" event came after the pop (`queueInadmissibleCycle >= popCycle`), or the flavor scan still has flavors to try (`FlavorScanState.PendingFlavors()`).
2. Else it puts the Workload in `inadmissibleWorkloads`. There it does not compete for the head slot. An event that can free capacity moves it back (`NotifyRetryInadmissible`, which runs `queueInadmissibleWorkloads`)[^pkg-cache-queue-inadmissible_workloads.go], for example a finished or evicted Workload, a change of quota, ResourceFlavor, Topology, LimitRange or PreemptionConfig, or a timed retry.
3. With `SchedulingEquivalenceHashing` (Beta, on) and reason `NoFit` or `PreemptionNoCandidates`, `handleInadmissibleHash` moves all heap Workloads with the same scheduling hash to `inadmissibleWorkloads` too. It does this only in a `BestEffortFIFO` ClusterQueue.

## StrictFIFO

In a `StrictFIFO` ClusterQueue the scheduler requeues a head that it did not admit at once to the heap. The heap order puts it at the front again, so the same Workload is the head in the next cycle. A Workload behind it with the same or a lower priority does not get a head slot, even if it fits. A new Workload with a higher priority can still go in front of it.

Tradeoff: a big Workload that the quota cannot hold now can block the ClusterQueue. Later changes (preemption while borrowing, reclaim within the Cohort) do not remove this "the head blocks" property.

Known sharp edge: "StrictFIFO prevents borrowing when CQ has pending workloads" ([issue #4809](https://github.com/kubernetes-sigs/kueue/issues/4809)). This is the intended behaviour, but operators do not expect it.

## BestEffortFIFO

In a `BestEffortFIFO` ClusterQueue a head that cannot fit (`NoFit`, `PreemptionNoCandidates`) goes to `inadmissibleWorkloads`. So the next Workload in the heap becomes the head in the next cycle. The heap order (priority, then timestamp) stays the same for the Workloads that are in the heap. This gives more throughput in a full ClusterQueue, but a small Workload can be admitted before a larger Workload that waits.

This is usually the better strategy for mixed Workloads, and it is the default.

## Immutability

`spec.queueingStrategy` was made immutable early on ([issue #434](https://github.com/kubernetes-sigs/kueue/issues/434)); after user confusion ([issue #1877](https://github.com/kubernetes-sigs/kueue/issues/1877)) it became mutable again in v0.7 (#1934). The only remaining restriction is that `StrictFIFO` is rejected when `concurrentAdmissionPolicy` is set ([concurrent-admission](concurrent-admission.md)).

## Flaky-test heritage

StrictFIFO tests are often timing-sensitive — "should schedule workloads by their priority strictly" ([issue #678](https://github.com/kubernetes-sigs/kueue/issues/678)) and related cohort+StrictFIFO flakes ([issue #2020](https://github.com/kubernetes-sigs/kueue/issues/2020)) are recurring. This reflects the tight race between preemption, quota release, and head-of-queue re-consideration.

## Requeue behaviour fixes (v0.21 main)

- **Inadmissible retry after Namespace lookup failure.** The requeue worker retries failed Namespace lookups (incl. `NotFound`) with 5 s to 2 min exponential delay instead of dropping the notification[^pr-18592].
- **PreemptionConfig changes retry inadmissible Workloads.** Creating, deleting or editing a referenced `PreemptionConfig` retries the inadmissible Workloads of the ClusterQueues that reference it (see [configurable-preemptions](configurable-preemptions.md))[^pr-19011]. PreemptionConfig is part of the `ConfigurablePreemptions` feature gate (Alpha, off by default)[^pkg-features-kube_features.go].
- **A status change during the checkout makes the requeue immediate.** While the scheduler evaluates a Workload (inflight), `ClusterQueue.PushOrUpdate` skips its updates. `Manager.requeueWorkloadLocked` then reads the newest Workload and puts it back. Before it replaces `info.Obj`, it calls `admissibilityStatusChanged(info.Obj, &w)`. This is true when `reclaimablePods`, `requeueState`, the `Evicted` or `Requeued` condition changed, or when the preemption gate opened (`HasClosedPreemptionGate` went from true to false). Status updates do not change `metadata.generation`, so `LastEvaluatedGeneration` cannot find them. If the result is true (or DRA requests were refreshed), and the reason is not `NamespaceMismatch`, the Workload goes back to the heap (immediate). Else `RequeueIfNotPresent` applies the table above[^pkg-cache-queue-manager.go-requeue-354e][^pkg-cache-queue-cluster_queue.go-statuschanged-354e]. PR #21179 added the preemption-gate case (issue #21082). Before it, a Workload whose gate opened while inflight went to `inadmissibleWorkloads` in a `BestEffortFIFO` ClusterQueue (reason `PreemptionGated` is not immediate). The update event was already used, so the Workload stayed there until an unrelated cluster event[^pr-21179]. PR #21325 then moved the check into the shared helper `admissibilityStatusChanged` and added the other status fields. The same race applied to them: a change of `reclaimablePods`, `requeueState`, `Evicted` or `Requeued` during the checkout could leave the Workload inadmissible[^pr-21325].
- **`PushOrUpdate` uses the same helper.** An update of a Workload in `inadmissibleWorkloads` stays in place only when the generation did not change after the last evaluation, the spec is equal, `admissibilityStatusChanged` is false and the DRA requests did not change. Else the Workload leaves the inadmissible map. Only a gate that opens counts as a change. A gate that closes keeps the Workload inadmissible. Before PR #21325, any change of the gate state moved the Workload out[^pkg-cache-queue-cluster_queue.go-pushorupdate-354e][^pkg-cache-queue-cluster_queue.go-statuschanged-354e][^pr-21325].
- **One Namespace read for each requeue pass.** `queueInadmissibleWorkloadsWithRetry` checks the `namespaceSelector` of the ClusterQueue for each eligible Workload. It gets the Namespace labels from a `namespaceLookup` that the pass shares across a standalone ClusterQueue or a full Cohort tree. A failed read is also shared until the next pass. A Workload still in backoff is skipped before the lookup. The manager lock is held during the scan[^pkg-cache-queue-inadmissible_workloads.go-354e]. PR #21068 added the shared lookup. Before it, the worker read the same Namespace once for each Workload. The PR benchmark with 5,000 Workloads in 10 Namespaces went from 5,000 reads to 10 reads for each pass[^pr-21068].
- **Timed retry** for entries with reason `PreemptionNoCandidates`, `NoFit` or the generic reason, when candidates become eligible at a known time. The scheduler calls `NotifyRetryInadmissibleAfter` with the `retryAt` time from the `ConfigurablePreemptions` evaluator[^pr-18271][^pkg-scheduler-scheduler.go].

## Related pages

- [cluster-queue](cluster-queue.md) — where the strategy is declared.
- [preemption](preemption.md) — what the scheduler falls back to when head-of-queue can't fit.
- [workload-priority](workload-priority.md) — how priorities affect queue order.
- [fair-sharing](fair-sharing.md) — an orthogonal option that changes *which CQ* goes next, not *which workload within a CQ*.

[^pr-18592]: [PR #18592](https://github.com/kubernetes-sigs/kueue/pull/18592)
[^pr-19011]: [PR #19011](https://github.com/kubernetes-sigs/kueue/pull/19011)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/apis/kueue/v1beta2/clusterqueue_types.go#L130)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/cluster_queue.go)
[^pkg-cache-queue-inadmissible_workloads.go]: [`pkg/cache/queue/inadmissible_workloads.go`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/cache/queue/inadmissible_workloads.go#L196-L262)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L1575-L1576)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/features/kube_features.go#L1614-L1616)
[^pr-21179]: [PR #21179](https://github.com/kubernetes-sigs/kueue/pull/21179)
[^pr-21068]: [PR #21068](https://github.com/kubernetes-sigs/kueue/pull/21068)
[^pr-21325]: [PR #21325](https://github.com/kubernetes-sigs/kueue/pull/21325)
[^pkg-cache-queue-cluster_queue.go-pushorupdate-354e]: [`pkg/cache/queue/cluster_queue.go` (`PushOrUpdate`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L403-L441)
[^pkg-cache-queue-manager.go-requeue-354e]: [`pkg/cache/queue/manager.go` (`requeueWorkloadLocked`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/manager.go#L850-L958)
[^pkg-cache-queue-cluster_queue.go-statuschanged-354e]: [`pkg/cache/queue/cluster_queue.go` (`admissibilityStatusChanged`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L443-L459)
[^pkg-cache-queue-inadmissible_workloads.go-354e]: [`pkg/cache/queue/inadmissible_workloads.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/inadmissible_workloads.go#L176-L244)
