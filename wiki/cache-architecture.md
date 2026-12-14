---
type: Concept
title: Cache Architecture
description: "Kueue's in-memory cache stores the live state of ClusterQueues, Cohorts, and admitted workloads; the scheduler takes an immutable per-cycle snapshot of this cache to make admission decisions without holding locks."
tags: [developer-workflow]
sources:
  - id: pkg-cache-scheduler
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler
  - id: pkg-cache-hierarchy
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/hierarchy
  - id: pkg-cache-queue
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue
  - id: pr-16375
    resource: https://github.com/kubernetes-sigs/kueue/pull/16375
  - id: pr-16438
    resource: https://github.com/kubernetes-sigs/kueue/pull/16438
  - id: pr-16360
    resource: https://github.com/kubernetes-sigs/kueue/pull/16360
  - id: pr-16479
    resource: https://github.com/kubernetes-sigs/kueue/pull/16479
  - id: pr-16492
    resource: https://github.com/kubernetes-sigs/kueue/pull/16492
  - id: pr-16527
    resource: https://github.com/kubernetes-sigs/kueue/pull/16527
  - id: pr-16738
    resource: https://github.com/kubernetes-sigs/kueue/pull/16738
  - id: pr-15040
    resource: https://github.com/kubernetes-sigs/kueue/pull/15040
  - id: pr-15107
    resource: https://github.com/kubernetes-sigs/kueue/pull/15107
  - id: pr-16382
    resource: https://github.com/kubernetes-sigs/kueue/pull/16382
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-17455
    resource: https://github.com/kubernetes-sigs/kueue/pull/17455
  - id: issue-16624
    resource: https://github.com/kubernetes-sigs/kueue/issues/16624
  - id: pr-17346
    resource: https://github.com/kubernetes-sigs/kueue/pull/17346
  - id: pr-17404
    resource: https://github.com/kubernetes-sigs/kueue/pull/17404
  - id: pr-17407
    resource: https://github.com/kubernetes-sigs/kueue/pull/17407
  - id: pr-17041
    resource: https://github.com/kubernetes-sigs/kueue/pull/17041
  - id: issue-17040
    resource: https://github.com/kubernetes-sigs/kueue/issues/17040
  - id: pr-17461
    resource: https://github.com/kubernetes-sigs/kueue/pull/17461
  - id: pr-17414
    resource: https://github.com/kubernetes-sigs/kueue/pull/17414
  - id: pr-17416
    resource: https://github.com/kubernetes-sigs/kueue/pull/17416
  - id: pr-17417
    resource: https://github.com/kubernetes-sigs/kueue/pull/17417
  - id: pr-17448
    resource: https://github.com/kubernetes-sigs/kueue/pull/17448
  - id: pr-17452
    resource: https://github.com/kubernetes-sigs/kueue/pull/17452
  - id: issue-17412
    resource: https://github.com/kubernetes-sigs/kueue/issues/17412
  - id: pr-16728
    resource: https://github.com/kubernetes-sigs/kueue/pull/16728
  - id: pr-16340
    resource: https://github.com/kubernetes-sigs/kueue/pull/16340
  - id: pkg-cache-scheduler-initial_sync.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/initial_sync.go
  - id: pkg-cache-scheduler-candidate_order_cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/candidate_order_cache.go
  - id: pkg-controller-core-cohort_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/cohort_controller.go
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/manager.go
  - id: pkg-cache-queue-pending_workloads.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/pending_workloads.go
  - id: pr-17578
    resource: https://github.com/kubernetes-sigs/kueue/pull/17578
  - id: pr-17582
    resource: https://github.com/kubernetes-sigs/kueue/pull/17582
  - id: pr-17856
    resource: https://github.com/kubernetes-sigs/kueue/pull/17856
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: issue-17637
    resource: https://github.com/kubernetes-sigs/kueue/issues/17637
  - id: issue-17956
    resource: https://github.com/kubernetes-sigs/kueue/issues/17956
  - id: issue-18396
    resource: https://github.com/kubernetes-sigs/kueue/issues/18396
  - id: pr-17957
    resource: https://github.com/kubernetes-sigs/kueue/pull/17957
  - id: pr-18397
    resource: https://github.com/kubernetes-sigs/kueue/pull/18397
  - id: pr-18592
    resource: https://github.com/kubernetes-sigs/kueue/pull/18592
  - id: pr-18662
    resource: https://github.com/kubernetes-sigs/kueue/pull/18662
  - id: pr-18748
    resource: https://github.com/kubernetes-sigs/kueue/pull/18748
  - id: pr-18806
    resource: https://github.com/kubernetes-sigs/kueue/pull/18806
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/cache.go
  - id: pr-13571
    resource: https://github.com/kubernetes-sigs/kueue/pull/13571
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go
  - id: pr-15026
    resource: https://github.com/kubernetes-sigs/kueue/pull/15026
  - id: pkg-resources-amount.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/resources/amount.go
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/cluster_queue.go
  - id: pr-20113
    resource: https://github.com/kubernetes-sigs/kueue/pull/20113
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pr-19384
    resource: https://github.com/kubernetes-sigs/kueue/pull/19384
  - id: pkg-cache-scheduler-cache.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go
  - id: pkg-cache-scheduler-clusterqueue.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go
  - id: pkg-cache-queue-manager.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go
  - id: pkg-cache-queue-cluster_queue.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go
  - id: pkg-cache-queue-inadmissible_workloads.go-272f3f31
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/inadmissible_workloads.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: pkg-debugger-debugger.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/debugger/debugger.go
  - id: pr-20355
    resource: https://github.com/kubernetes-sigs/kueue/pull/20355
  - id: pr-19068
    resource: https://github.com/kubernetes-sigs/kueue/pull/19068
  - id: pkg-cache-scheduler-snapshot.go-inactive-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L381-L600
  - id: pkg-controller-core-workload_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/workload_controller.go#L880-L900
  - id: pkg-controller-core-cohort_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/cohort_controller.go#L213-L298
  - id: pkg-cache-queue-cluster_queue.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L552-L605
  - id: pkg-workload-workload.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workload/workload.go#L1312-L1331
  - id: pkg-cache-scheduler-workload_slice_tracker.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/workload_slice_tracker.go#L38-L47
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T13:58:34Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# Cache Architecture

## Overview

Kueue has two distinct caches:

| Cache | Package | Purpose |
|---|---|---|
| **Scheduler cache** | `pkg/cache/scheduler` | Tracks admitted workloads and quota usage per ClusterQueue/Cohort |
| **Queue manager** | `pkg/cache/queue` | Tracks pending workloads and their queue assignments |

Both are in memory. The event handlers of the core controllers fill them from the controller-runtime informers, before the request goes into the work queue[^pkg-cache-scheduler][^pkg-controller-core-workload_controller.go]. The Workload `Reconcile` also adds a Workload to the queue manager in two cases. It adds a pending Workload after its backoff ends (`reconcileBackoff`). It adds a DRA-preprocessed Workload with its DRA options (`queueDRAPreprocessedWorkload`), or adds it to the scheduler cache if it is not admissible[^pkg-controller-core-workload_controller.go-a3b8]. `cmd/kueue/app/server.go` creates the cache first and gives it to the queue manager as its `StatusChecker` ([controller-manager: Caches and queues](controller-manager.md#caches-and-queues)).

The Workload reconciler routes each Workload by its status ([workload-lifecycle: Event handlers](workload-lifecycle.md#event-handlers-keep-the-cache-and-the-queues-current)):

- A pending, admissible Workload goes to the queue manager.
- A Workload with a quota reservation goes to the scheduler cache.
- A finished or inactive Workload leaves both. The queue manager keeps only its key in a finished set.

## Scheduler cache

The `Cache` struct ([`pkg/cache/scheduler/cache.go:163`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go#L163)) holds the state of Workloads with a quota reservation[^pkg-cache-scheduler-cache.go-272f3f31]. Main fields:

| Field | Content |
| :--- | :--- |
| `hm` | `hierarchy.Manager[*clusterQueue, *cohort]`: the ClusterQueue and Cohort tree |
| `resourceFlavors`, `admissionChecks` | the ResourceFlavors and AdmissionChecks that the cache knows |
| `workloadAssignedQueues` | the ClusterQueue of each Workload with a quota reservation |
| `podsReadyTracking`, `podsReadyCond` | `waitForPodsReady.blockAdmission`: the condition variable that `WaitForPodsReady` waits on |
| `tasCache` | TAS topology and node state |
| `initialSync` | the channels of the sources that `TrackInitialSync` wraps |

Each internal `clusterQueue` ([`pkg/cache/scheduler/clusterqueue.go:59`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go#L59)) has `Workloads` (Workloads with a reservation), `WorkloadsNotReady`, `AdmittedUsage`, `resourceNode` (quota and usage for the Cohort tree), `Status` (`pending`, `active` or `terminating`, the `kueue_cluster_queue_status` metric) and `AllocatableResourceGeneration`. The cache increments the generation when an admitted Workload leaves or the resource groups change[^pkg-cache-scheduler-clusterqueue.go-272f3f31].

With `waitForPodsReady.blockAdmission: true`, `podsReadyTracking` is on. Then `Cache.WaitForPodsReady` blocks the scheduler while any ClusterQueue has a Workload in `WorkloadsNotReady`[^pkg-cache-scheduler-cache.go-272f3f31]. See [wait-for-pods-ready](wait-for-pods-ready.md).

### Snapshot

At the start of each scheduling cycle, the scheduler calls `cache.Snapshot()` to get an immutable copy:

```go
snapshot, err := s.cache.Snapshot(ctx, snapshotOpts...)
```

The snapshot contains `ClusterQueueSnapshot` and `CohortSnapshot` objects — deep copies of the live cache state at a point in time. All flavor assignment and quota arithmetic during the cycle operates on the snapshot, not the live cache. This means:
- No locks needed during scheduling.
- Quota updates between two cycles are picked up in the next cycle's snapshot.
- The snapshot can diverge from etcd for one cycle, which is intentional.

[^pkg-cache-scheduler]

### Snapshot is strictly read-only

`Snapshot()` is taken while holding only the cache **read lock**, so it must never mutate cache state. [PR #11286](https://github.com/kubernetes-sigs/kueue/pull/11286) (cherry-picked to release-0.16 / release-0.17) made this contract explicit after a TAS bug: the snapshot path used to call the *mutating* `ensureTASIsSynced()` while holding the read lock. The fix removes that call from the read path; the per-ClusterQueue TAS usage sync is now the exclusive responsibility of the **write-lock** paths (`Cache.AddOrUpdateTopology` / `AddOrUpdateResourceFlavor` → `updateClusterQueues` → `cq.UpdateWithFlavors` → `updateQueueStatus` → `ensureTASIsSynced`).

A ClusterQueue that cannot be scheduled this cycle is *skipped* via a `skipInactiveCQReason()` helper that returns one of:

- `inactiveCQReasonNotActive` — CQ is not Active.
- `inactiveCQReasonHasCycle` — CQ's cohort hierarchy contains a cycle.
- `inactiveCQReasonTASUsageNotSynced` — **new**; returned when `features.Enabled(features.TopologyAwareScheduling) && len(cq.tasFlavors) > 0 && !cq.isTASSynced`.

The order of the checks matters. `skipInactiveCQReason` checks the cycle and the TAS sync first, and `NotActive` last. A ClusterQueue that is only `NotActive` (for example `stopPolicy: Hold`, a deleted ClusterQueue that its finalizer holds, or a missing ResourceFlavor) goes into `InactiveClusterQueueSets`, so the scheduler does not admit from it. But since [PR #19068](https://github.com/kubernetes-sigs/kueue/pull/19068), `recordInactiveClusterQueues` returns these ClusterQueues, and `snapshotActiveClusterQueues` keeps them in the snapshot tree. Thus, preemption can reclaim the quota that their admitted Workloads borrow. A ClusterQueue with a cycle or unsynced TAS usage stays out of the tree[^pr-19068][^pkg-cache-scheduler-snapshot.go-inactive-a3b8]. See [preemption](preemption.md#an-inactive-clusterqueue-keeps-its-borrowed-quota-reclaimable-pr-19068-fixes-issue-19064).

Edge case: under [multikueue](multikueue.md) the `Topology` object is created on the *management* cluster, so on a worker `isTASSynced` could otherwise stay false and silently exclude the CQ.

### Hierarchy manager

The `pkg/cache/hierarchy` package provides a generic `Manager[CQ, C]` type that models the ClusterQueue ↔ Cohort tree. It is used by both the scheduler cache and the queue manager. Key types:

- `ClusterQueue[C]`: a ClusterQueue node; knows its parent Cohort (if any).
- `Cohort[CQ, C]`: a Cohort node; references its member ClusterQueues and parent Cohort (for hierarchical cohorts).
- `Manager[CQ, C]`: owns the map of all nodes; enforces parent-child invariants; detects cycles in the hierarchy.

[^pkg-cache-hierarchy]

### Cycle detection

When a Cohort's parent is set or changed, the hierarchy manager checks for cycles (a Cohort being its own ancestor).[^pkg-cache-hierarchy]

**Correction (2026-10-21)**: a cycle is *not* rejected. The cache applies the new parent and returns `ErrCohortHasCycle`; ClusterQueues under the cycle go `Active=False` with reason `CohortCycleDetected`, their usage is updated on their own node only (the recursive ancestor walk would not terminate), and ancestor usage is rebuilt once the cycle is resolved (#13774, backports pr-16375/pr-16376). Since pr-16438 the Cohort reconciler also records the cyclic parent in the **queue manager**, which tolerates cycles, so the two hierarchies stay identical when another Cohort later resolves the cycle. See [cohort: Cycles in the Cohort hierarchy](cohort.md#cycles-in-the-cohort-hierarchy)[^pr-16375][^pr-16438][^pkg-cache-scheduler-cache.go].

**Ordering invariant (fixed by pr-13571, v0.20).** The cache registers a ClusterQueue in the hierarchy manager (`hm.AddClusterQueue`) before it fills the scheduler-cache state. Before the fix, an `updateClusterQueue` that failed part-way left a cached ClusterQueue with a nil `NamespaceSelector`. `MatchingClusterQueues` then dereferenced it on the next Namespace event, and the manager panicked (issue #13553). Two paths reached that state: `updateCohortTreeResources` returned `ErrCohortHasCycle` before the selector was set, or `LabelSelectorAsSelector` failed on a bad selector. Now `updateClusterQueue` sets the selector before the fallible Cohort step, and a new ClusterQueue starts with `labels.Nothing()`[^pr-13571][^pkg-cache-scheduler-cache.go-272f3f31]. If you add a fallible step to `updateClusterQueue`, put it after the selector.

## Initial-sync barrier and Cohorts on every replica

**Who fills the cache, and on which replica.** The ClusterQueue, ResourceFlavor, Topology and (since pr-17346) **Cohort** controllers update the scheduler cache and the queue manager from their **event handlers**, and these controllers run on every replica (`NeedLeaderElection: false`); `Reconcile` itself runs only on the leader through `WithLeadingManager`[^pkg-controller-core-cohort_controller.go].

**Cohorts (pr-17346, part of issue-16624).** Before, a Cohort reached the cache only from `Reconcile`. On a follower, the leader-aware reconciler requeues by the lease duration, and winning the election does not wake those items, so a warm follower took the lease **without its explicit Cohorts and their quota** for up to one lease duration: borrowing ClusterQueues could not admit, subtrees were detached from their parent, and missing Cohort quota could trigger extra preemptions. Now `Create`, `Update` (only when `spec` or the effective Cohort resource groups changed, or, with `DynamicQuotaOrchestration`, when the effective quota state changed) and `Delete` handlers call `addOrUpdateCohortInMemory` / `removeCohortInMemory`[^pkg-controller-core-cohort_controller.go-a3b8]. `addOrUpdateCohortInMemory` treats `ErrCohortHasCycle` like `Reconcile` does: the cache keeps the cyclic parent and the queue manager records it too; any other error skips the queue manager update (V(3) "Skipped the queue manager update for the Cohort in the event handler") and is left to `Reconcile`, which repeats the same idempotent update, notifies ClusterQueues, writes status and metrics. A two-manager failover integration suite (`test/integration/singlecluster/controller/failover`) checks that the new leader admits from Cohort quota right away (pr-16630, which first carried this change, measured 29 s on main versus under 1 s, with a 30 s lease). Backports pr-17404 (0.20) and pr-17407 (0.19, manual: 0.19 has no quota-status check in the update handler), merged 2026-10-19, after v0.20.2 / v0.19.9; **shipped in v0.20.3 (#17404) and v0.19.10** (the 0.19 changelog lists it as #17346)[^pr-17346][^pr-17407][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

**Barrier (pr-16630, fixes issue-16624).** `Cache.TrackInitialSync(src)` wraps a controller's `source.SyncingSource` and registers a `ready` channel; the wrapper's `WaitForSync` closes it once the wrapped source has synced, which for `source.Kind` means its handler returned for every object of the informer's initial list. `Cache.WaitForInitialSync(ctx)` waits on all channels (returns at once if none are tracked, or with `ctx.Err()`). Tracked sources: ClusterQueue, Cohort, ResourceFlavor, Workload, LocalQueue, and the TAS Topology / ResourceFlavor sources when TAS runs. `Scheduler.Start` calls it before starting the loop ([scheduler-internals: Phase 0: wait for the initial cache sync (pr-16630)](scheduler-internals.md#phase-0-wait-for-the-initial-cache-sync-pr-16630)). Invariant for contributors: a new controller whose event handlers add objects that affect scheduling decisions to the cache must wrap its source with `TrackInitialSync` before the manager starts[^pkg-cache-scheduler-initial_sync.go].

## Queue manager

The queue manager (`Manager`, [`pkg/cache/queue/manager.go:155`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go#L155)) holds the pending Workloads[^pkg-cache-queue][^pkg-cache-queue-manager.go-272f3f31]:

- `localQueues` and `workloadAssignedQueues` map each Workload to its LocalQueue. `hm` is a second ClusterQueue and Cohort tree, of the queue `ClusterQueue` type.
- Each `ClusterQueue` ([`pkg/cache/queue/cluster_queue.go:171`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go#L171)) has a `PendingWorkloads` with an `active` heap, an `inadmissible` map and the `inflight` (popped) Workloads.
- `Heads()` pops one Workload from each active ClusterQueue for the next scheduling cycle.

**Heap order.** `queueOrderingFunc` and `baseCompareFunc` ([`pkg/cache/queue/cluster_queue.go:869`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go#L869)) compare two Workloads in this order[^pkg-cache-queue-cluster_queue.go-272f3f31]:

1. With Admission Fair Sharing, the Workload of the LocalQueue with the lower weighted usage comes first ([admission-fair-sharing](admission-fair-sharing.md)). `queueOrderingFunc` does this check before `baseCompareFunc`, so it comes before the sticky check[^pkg-cache-queue-cluster_queue.go-a3b8].
2. The sticky preemptor Workload comes first (see below).
3. The higher effective priority comes first.
4. The earlier queue-order timestamp comes first. `GetQueueOrderTimestamp` uses the eviction time after a `PodsReadyTimeout` when `requeuingStrategy.timestamp: Eviction`, and the eviction time after an eviction by an AdmissionCheck. When `PrioritySortingWithinCohort` (Beta, on by default) is off, it uses the time of an `InCohortReclaimWhileBorrowing` preemption plus 1 ms. Else it uses the creation time[^pkg-workload-workload.go-a3b8].
5. The UID breaks a tie.

Fair Sharing (DRS) does not change the heap order. It acts in the scheduler and in preemption ([fair-sharing](fair-sharing.md)).

**Preemptor Workload.** When a Workload is requeued with `PendingPreemption` or `PendingMigration`, the ClusterQueue stores it in `pw`. With `BestEffortFIFO`, it is sticky: it stays at the head until its preemptions complete, so that later Workloads do not take the freed quota. See [preemption: Preemptor tracking on the ClusterQueue](preemption.md#preemptor-tracking-on-the-clusterqueue).

**Requeue reasons.** The scheduler gives a `RequeueReason` when it puts a head back. In `RequeueIfNotPresent` ([`pkg/cache/queue/cluster_queue.go:850`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go#L850)), the reason decides between the active heap and the inadmissible map[^pkg-cache-queue-cluster_queue.go-272f3f31]:

| Queueing strategy | Back to the active heap at once | To the inadmissible map |
| :--- | :--- | :--- |
| `StrictFIFO` | all reasons except `NamespaceMismatch` | `NamespaceMismatch` |
| `BestEffortFIFO` | `FailedAfterNomination`, `SnapshotFailed`, `PendingPreemption`, `PendingMigration`, `PreemptionFailed` | `NoFit`, `PreemptionNoCandidates`, `PreemptionGated`, `NamespaceMismatch`, generic |

A Workload also goes to the inadmissible map if `Requeued=False` or its `requeueState.requeueAt` is in the future (`backoffWaitingTimeExpired`). A Workload of the right column goes back to the active heap if its backoff expired and one of these is true: an inadmissible requeue ran after the last pop (`queueInadmissibleCycle >= popCycle`), or its flavor scan has pending flavors[^pkg-cache-queue-cluster_queue.go-a3b8]. With `SchedulingEquivalenceHashing`, a `NoFit` or `PreemptionNoCandidates` Workload also moves all pending Workloads with the same scheduling hash to the inadmissible map.

**Inadmissible requeuer.** Events that can free capacity (a Workload finishes, a ClusterQueue, Cohort or ResourceFlavor changes) call `notifyClusterQueue` or `notifyCohort` on the `workqueueRequeuer` ([`pkg/cache/queue/inadmissible_workloads.go:296`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/inadmissible_workloads.go#L296)). It waits one batch period, then moves the inadmissible Workloads of the ClusterQueue or of the whole root Cohort back to the active heap. Events in the wait join the same requeue. The batch period is 1 s by default. Since pr-19384 (KEP-16450, merged 2026-11-24, v0.21), `inadmissibleWorkloadRequeuer.batchPeriod` sets it, from above 0 s to 10 min, behind the `ConfigurableInadmissibleWorkloadRequeuer` gate (Beta, on)[^pr-19384][^pkg-cache-queue-inadmissible_workloads.go-272f3f31]. A longer period lets the scheduler reach Workloads deeper in a large `BestEffortFIFO` queue. `cmd/kueue/app/server.go` adds the requeuer to the manager as a runnable.

## Consistency with etcd

Both caches are filled from controller-runtime informer caches, not from direct API calls. The flow:

1. An object (Workload, ClusterQueue, and so on) is created, updated or deleted.
2. The API server notifies the informer.
3. The informer calls the event handler of the controller. The handler updates the in-memory cache or queue, then puts a request in the work queue.
4. `Reconcile` runs later (on the leader only) and writes the status of the object.

There is a brief window where the in-memory cache lags behind etcd. For quota accounting, this means Kueue may transiently over-admit by one workload if two admission cycles fire in rapid succession before a quota-consuming write is reconciled. This is mitigated by the expectations store (used by preemption) which tracks in-flight changes.[^pkg-scheduler-scheduler.go]

**Conditional cache mutations.** Rollbacks and second-pass writes that race with informer events must not clobber a newer cached version. `Cache.UpdateWorkloadIfUnchanged` (second pass) and, since pr-17041, `Cache.DeleteWorkloadIfUnchanged` (admission-write rollback) act only if the cached Workload's `resourceVersion` equals the one passed in; otherwise they skip at V(3). This fixes issue-17040, where an admission committed by the apiserver but reported to the client as an error was dropped from the cache, under-counting ClusterQueue usage until the next Workload update. Shipped in v0.20.3 (#17474) and v0.19.10 (#17578). See [scheduler-internals: Admission write errors keep a committed admission in the cache (pr-17041)](scheduler-internals.md#admission-write-errors-keep-a-committed-admission-in-the-cache-pr-17041)[^pkg-cache-scheduler-cache.go][^pr-17041].

**Infos built by the cache skip the scheduling hash.** The cache appends `workload.WithSkipSchedulingHash()` to its Info options (pr-17461; v0.20.3 / v0.19.10 as #17514 / #17517); only Infos that enter the queue manager compute the hash ([scheduler-internals: Scheduling-equivalence hash: what it does and does not include](scheduler-internals.md#scheduling-equivalence-hash-what-it-does-and-does-not-include)).

## Snapshot vs. live cache divergence

During the cycle the scheduler books usage on the snapshot (`cq.AddUsage`). `s.admit()` then **assumes** the Workload into the live cache synchronously, before the asynchronous admission patch. If the patch fails, the assumed entry is rolled back conditionally (see *Conditional cache mutations* above). The Workload's update event later replaces the assumed entry[^pkg-scheduler-scheduler.go].

## Quota amounts are exact past int64 (pr-15026)

Quota quantities in the scheduler cache are `resources.Amount` (`pkg/resources/amount.go`, introduced by pr-11156). The **first** design (`Amount{value int64}` with `Unlimited = MaxInt64` as a sentinel, saturating add/sub) is **gone**. Since pr-15026 (fixes issue-14105; v0.20) `Amount` is an **exact integer**: an `int64` (`small`) while the value fits, otherwise an immutable `*big.Int` (`large`), and back to `int64` when a result returns to range, so equal amounts are always stored the same way. `math.MaxInt64` is now an ordinary amount and nothing manufactures an infinity, so add/remove of usage is reversible at any magnitude[^pr-15026][^pkg-resources-amount.go].

Why it changed: with the sentinel, a workload whose usage reached `MaxInt64` was indistinguishable from "unlimited"; adding it, then a 7-unit workload, then removing the first left usage at `-7` (`Sub(Unlimited, Unlimited)` was defined as bounded zero). The queue then believed 7 units fewer were in use than ever were until a restart (issue-14105.md).

Rules to keep when touching accounting code:

- **`Amount` is uncomparable** (`_ [0]func()`): `==` and use as a map key are compile errors. Use `Equal`/`Cmp`. `resources.Unlimited` and `Amount.Int64()` no longer exist; an amount leaves the package as a `Quantity` via `AmountQuantity` or as text via `String`. Structs with unexported fields in cached types still need an `Equal` method because `equality.Semantic.DeepEqual` panics on them (`ResourceQuota.Equal`).
- The stored `big.Int` never leaves `pkg/resources` and is **never mutated**; that is what makes the shallow map clones in `resourceNode.Clone` and `FlavorResourceQuantities.Clone` safe when snapshots share it with the cache. The `int64` path allocates nothing (measured `UpdateFlavorUsage` -2.9%, `ResourceNodeClone` +19.6% and 1.46 to 1.84 KiB, large fair-share ratio 3 to 17 allocs).
- `AmountFromQuantity` reads the decimal the `Quantity` holds (not `Value()`/`MilliValue()`, which overflow; at the smallest `int64` milli `MilliValue` returns zero). The API boundary applies the resource's scale **before** narrowing: a Quantity holds at most `MaxInt64` in the unit it reports (cores for CPU), so up to `MaxInt64` cores (about 9.2x10^21 milli) are representable and reportable; past that the value is capped with its sign. The same bound applies on the way in, so `8Ei` and `9223372036854775808` are one quota. `10P` of CPU is `10^19` milli, no longer reported as `9223372036854775807m`.
- `updateFlavorUsage` adds/subtracts `Amount`s; `FlavorResourceQuantities.ToResourceList` sums flavors and converts each total once (`FlattenFlavors` was removed); the fair-sharing ratio uses the exact operands.

Behaviour changes operators can observe ([borrowing-and-lending](borrowing-and-lending.md), [metrics](metrics.md)):

- **Oversized limits.** `1E` nominal with a `10P` `lendingLimit` used to turn both into `Unlimited` (nothing stayed local); now `990P` stays local. A `borrowingLimit` past `int64` used to equal everything the Cohort had spare; now it bounds what the ClusterQueue can reach. An *unset* limit is still unset.
- **Metrics** report `+Inf` for an amount at or past `MaxInt64`, as before; for CPU the threshold moved from `MaxInt64/1000` cores to `MaxInt64` milli (0.807 cores apart).
- **Fair sharing** was otherwise unchanged by pr-15026: a share that underflowed to zero still read as within quota, and `weightedShare` still went through `int64(math.Ceil(...))`. The saturating conversion and the underflow floor came later (pr-16487, pr-16528; see [fair-sharing: Weighted share edge cases (v0.20.1 / v0.19.8)](fair-sharing.md#weighted-share-edge-cases-v0201--v0198)).

**Correction (2026-10-21)**: the workload-request side is no longer saturating. Since pr-16479 (v0.20.1/v0.19.8) `MapRequests` and `SliceRequests` store `Amount`, so totals stay exact past `int64` and quota fit checks see the real total; `AmountFromQuantity` keeps in-range non-negative values on an allocation-free `int64` path (pr-16492) and routes far-exponent values to the decimal path without building 10^n (pr-16527). The API boundary had one more cap: a non-CPU `resourceUsage` past `MaxInt64` was written as `MaxInt64` (issue-16486). pr-17195 (merged 2026-10-23, v0.21) fixed it: the scheduler now sets `QuotaReserved=False` with reason `UnrecordableResourceUsage` when a PodSet total cannot be stored[^pr-17195]. See [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety) and [workload-resource-adjustment](workload-resource-adjustment.md).

## Per-cycle candidate-order cache in the snapshot (pr-16340)

`Snapshot.CandidateOrder()` lazily creates a `CandidateOrderCache` (`pkg/cache/scheduler/candidate_order_cache.go`) that lives only as long as the snapshot. It memoizes, per ClusterQueue, the CQ's Workloads sorted by the classical preemption ordering, and is reused while the CQ's current Workloads are a subset of the cached set (in-cycle mutations only remove and restore existing snapshot Workloads). Gate `ClassicalPreemptionCandidateOrderCache` (Beta/on at 0.21 on main; Alpha/off in the 0.20/0.19 backports). See [preemption: Classical preemption reuses a per-cycle candidate ordering (`ClassicalPreemptionCandidateOrderCache`)](preemption.md#classical-preemption-reuses-a-per-cycle-candidate-ordering-classicalpreemptioncandidateordercache).

## Per-Cohort lendable capacity is cached (#15955)

`resourceNode.Lendable` is maintained by `updateCohortLendable` alongside `SubtreeQuota` on every Cohort mutation and copied into `CohortSnapshot`; fair-sharing DRS reads the parent's `Lendable` instead of walking the tree per candidate (`computeLendable` is the fresh derivation, used by tests to assert the stored value stays in sync, including across `DeleteCohort`). Shipped v0.19.7/v0.18.11 via pr-16361/pr-16360[^pr-16360]. `CohortSnapshot` also gained `Borrowing(fr)` (= `BorrowingWith(fr, 0)`, i.e. `SubtreeQuota[fr] < Usage[fr]`) and `DRS` gained `IsBorrowingOnAny(frs)` for contested-resource pruning in fair-sharing preemption (pr-16738).

## Effective resource groups (DQO, Alpha)

With `DynamicQuotaOrchestration` on and `status.effectiveQuotas` set, the cache builds ClusterQueue and Cohort quotas from `resourcegroups.EffectiveResourceGroups(cq)` / `EffectiveCohortResourceGroups(cohort)` (`pkg/util/resourcegroups/effective.go`) instead of `spec.resourceGroups`; the same helper is used by the pending-workloads view, ClusterQueue metrics, the ResourceFlavor and ClusterQueue/Cohort controllers' change predicates, admission-check flavor lists and ConcurrentAdmission. Webhooks, MultiKueue quota automation, kueueviz and the importer still read `spec`[^pr-15040][^pr-15107]. See [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

Minor (queue manager, `pkg/cache/queue`): `newClusterQueue`/`newClusterQueueImpl` no longer take an unused `client.Client`, left over after pr-16241 stopped reading LocalQueues during sorts (#16309; backports pr-16382/0.19, pr-16383/0.18).

## Queue manager: per-LocalQueue pending counts (pr-17414, pr-17448)

`reportLQPendingWorkloads` (the LocalQueue pending-workloads metric) used to scan every pending Workload of the ClusterQueue to count one LocalQueue, under the queue manager lock, on every add, delete, pop and requeue, so draining N Workloads cost O(N^2). In `make run-performance-scheduler` it took 9.0% of Kueue CPU, more than `schedule` (6.1%)[^issue-17412]. Now `PendingWorkloads` keeps a `localQueueCounts` structure updated in the same helpers as the scheduling-hash counts (`addActive`, `removeActive`, `updateActive`, `addInadmissible`, `updateInadmissible`, ...); `ClusterQueue.PendingInLocalQueue(lqRef)` returns the active and inadmissible counts, and with `CustomMetricLabels` `PendingBreakdownInLocalQueue(lqRef)` returns per-LocalQueue `LabelValsTracker`s (pr-17448: `reportLQPendingWorkloads` went from 31.6% to 2.7% of Kueue CPU with one custom label). Both take only the `localQueueCounts` lock, so metric reports do not contend on the ClusterQueue lock[^pkg-cache-queue-cluster_queue.go][^pkg-cache-queue-pending_workloads.go][^pr-17414][^pr-17448]. Backports: pr-17416 (0.20) and pr-17417 (0.19) for pr-17414; pr-17452 (0.20) for pr-17448; all merged 2026-10-19, after v0.20.2 / v0.19.9, and shipped in v0.20.3 (#17416, #17452) and v0.19.10 (#17417). Metric semantics are on [metrics](metrics.md).

## Queue manager: ClusterQueue lookup for reserved Workloads (pr-16728)

`Manager.ClusterQueueNameForWorkloadWithoutLock` (used by `ClusterQueueForWorkload`) now returns `status.admission.clusterQueue` for a Workload that holds a quota reservation, instead of resolving its LocalQueue, because that LocalQueue may be held or deleted; the bool result reports whether that ClusterQueue is cached. Unreserved Workloads still resolve through `localQueues`. `ClusterQueueForWorkloadWithoutLock` (where a pending Workload should be queued) still goes through the LocalQueue. This is what lets `HoldAndDrain` reach admitted Workloads of held or deleted LocalQueues ([cluster-queue: Stop policies](cluster-queue.md#stop-policies))[^pkg-cache-queue-manager.go][^pr-16728].

## Custom-label store: Workload entries are owned by the cache (pr-17856)

With `CustomMetricLabels`, the scheduler cache stores a Workload's custom-label values when it adds or updates the Workload (`pkg/cache/scheduler/clusterqueue.go`) and deletes them on removal. The scheduler's admission report runs after the status write returns and used to `Store` the values again, which could undo a delete or relabel the cache had already processed. It now derives the values from the admitted object (`MakeValsSet` + `CombineLabelValues`) and never writes the store[^pr-17856][^pkg-scheduler-scheduler.go]. Metric effects are on [metrics](metrics.md).

## Queue manager: inflight and LocalQueue weights

The queue manager keeps popped ("inflight") Workloads keyed by `workload.Reference` per ClusterQueue rather than a single slot (pr-15844; dump includes inflight state), and a per-ClusterQueue `lqWeights` map (default `1.0`) used by both the heap comparator and the visibility snapshot; `Snapshot()` clones it under the read lock ([fair-sharing: LocalQueue weight lookup: one cached path for heap and snapshot (AFS ordering)](fair-sharing.md#localqueue-weight-lookup-one-cached-path-for-heap-and-snapshot-afs-ordering)). `PopFrom` and `HasQueuedWorkloads` share one helper for "look up the ClusterQueue and check it is active" (pr-15994). The queue cache also feeds `kueue_unadmitted_workloads` ([unadmitted-workloads-observability](unadmitted-workloads-observability.md)).

## `Cache.ClusterQueueForLocalQueue` (pr-20113)

Resolves a LocalQueue to its ClusterQueue from the scheduler cache. Unlike the queue manager, which removes LocalQueues with `stopPolicy` `Hold`/`HoldAndDrain`, the cache still has them. Job webhooks use it for `managedBy` defaulting so held queues are handled[^pr-20113] (see [multikueue](multikueue.md)).

## Debugging cache state

The `pkg/debugger` package dumps the in-memory state. Send `SIGUSR2` to the manager process. `Dumper.DumpAll` then logs a cache snapshot and the queue manager state. It is not an HTTP endpoint[^pkg-debugger-debugger.go]. Use it when the view of the scheduler does not agree with `kubectl get clusterqueue -o yaml`.

## Cached TAS topology trees

With `TASCacheTopologyTree` (Beta/on from v0.20) the cache holds an **immutable topology tree per TAS flavor** and hands it to successive scheduler snapshots instead of rebuilding it each cycle. Mutable scheduling state stays in the snapshot, so concurrently created snapshots remain isolated; invalidation is driven by semantic node changes only (labels, taints, allocatable, `spec.unschedulable`, Ready state). Since PR #20355, `Cache.Snapshot` takes one immutable `nodesSnapshot` of the TAS node cache, and all TAS parts of the cycle read the same nodes (see [topology-aware-scheduling: One node snapshot for each scheduling cycle](topology-aware-scheduling.md#one-node-snapshot-for-each-scheduling-cycle-pr-20355))[^pr-20355]. Measured −71.7% CPU and −61.0% allocated bytes on a 2,500-node / 15-flavor benchmark. See [topology-aware-scheduling: Cached topology trees (`TASCacheTopologyTree`)](topology-aware-scheduling.md#cached-topology-trees-tascachetopologytree) ([PR #13819](https://github.com/kubernetes-sigs/kueue/pull/13819)).

## `RequeueWorkload` owns the inflight cleanup

Inflight bookkeeping is cleared **inside `Manager.RequeueWorkload`, before `info.Update` clears the source ClusterQueue** ([PR #13885](https://github.com/kubernetes-sigs/kueue/pull/13885)). Doing it there rather than at the call sites also fixes the `requeueAndUpdate` path and LocalQueue retargeting, where the previous ClusterQueue kept counting a moved Workload as pending. See [scheduler-internals: Popped heads must survive a snapshot failure](scheduler-internals.md#popped-heads-must-survive-a-snapshot-failure).

## Elastic workload slices are charged once (pr-18397)

During elastic scale-up the cache charged the ClusterQueue for both the replacement slice (from assumption) and the slice it replaces (until that slice's `Finished` update arrived), so usage could exceed what the job runs and even the quota, and the scheduler admitted/preempted against the inflated number. The cache now charges each *chain* of slices once; a slice covered by another slice of its chain is not charged. A chain is identified by namespace, controller and the `kueue.x-k8s.io/workload-slice-name` annotation carried by every slice; a `workloadSliceTracker` keeps the slices, and the larger of two slices covers the smaller[^pr-18397] (fixes [issue #18396](https://github.com/kubernetes-sigs/kueue/issues/18396)). The tracker runs only with `ElasticJobsViaWorkloadSlices`. A slice that uses TAS is not in a chain, so the cache charges it separately[^pkg-cache-scheduler-workload_slice_tracker.go-a3b8].

## Deleting an assumed Workload still notifies its ClusterQueue

An assumed Workload's reservation exists only in the scheduler cache. If it is deleted after its LocalQueue, `handleDelete` used to notify watchers with the informer object (no reservation), and `ClusterQueueReconciler.requestCQForWL` needs the LocalQueue to find the ClusterQueue, so the CQ was never requeued. `Cache.ForgetWorkload` now returns the cached Workload it removed, and `handleDelete` notifies with that copy (call moved from a `defer`, which would have evaluated its argument early, to the last line)[^pr-18662] (fixes [issue #17637](https://github.com/kubernetes-sigs/kueue/issues/17637)).

## Queue manager liveness and backoff

- **Namespace lookup failures.** The inadmissible-Workload requeue worker could silently skip a failed Namespace lookup, consuming the notification and leaving an eligible Workload pending (informer-backed `NotFound` can be a transient cache miss). Failures including `NotFound` are now retried while the worker context lives, with per-request exponential delay 5 s up to 2 min (reset after a successful pass); the 1 s batching is unchanged; Workload backoff is checked before fetching the Namespace; eligible Workloads in other ClusterQueues/Cohort children still progress[^pr-18592].
- **Cohort reconcile fan-out.** A CQ event requeued its ancestor Cohorts, every Cohort reconcile notified every CQ below it, and each CQ status write is a CQ event, so the sweep never ended in busy trees (~900 CQs: one status write cost ~900 reconciles). `CohortReconciler` now keeps a set of Cohorts whose CQs the next reconcile notifies; entries are added on Cohort create or spec/quota change and, with fair sharing, on CQ create/delete/spec-or-quota change (`clusterQueueSpecOrQuotaUpdated`, moved to `helpers.go`; the ClusterQueue-to-Cohort channel carries old and new CQ). A Cohort requeued by a CQ status write only refreshes its own status and metrics. With fair sharing `NotifyCohortUpdate` enqueues the whole tree (`cache.ClusterQueuesInCohortTree`), because the weighted share divides by the tree's lendable quota; before, other branches' `status.fairSharing.weightedShare` went stale[^pr-17957] (fixes [issue #17956](https://github.com/kubernetes-sigs/kueue/issues/17956)).
- **Parent Workloads under ConcurrentAdmission.** The Parent is not queued; each Variant is. `variantParentCounts` (per status active/inadmissible/inflight, updated beside `schedulingHashCounts`) lets `Pending()` subtract Variants beyond the first per Parent, so ClusterQueue `status.pendingWorkloads` and `kueue_pending_workloads` count one per Parent (a Parent is active if any Variant is active or inflight). `PendingBreakdown()` (custom labels) and the Visibility API are unchanged[^pr-18748]. For LocalQueues the Parent could still enter items via restart ordering (`addLocalQueueLocked`), a Parent event before its ClusterQueue exists (ClusterQueue-policy lookup missed it), and eviction requeue through `AddOrUpdateWorkloadWithoutLock`; the Parent-label check moved into `AddOrUpdateWorkloadWithoutLock`, with ClusterQueue policy as fallback for a not-yet-labelled Parent[^pr-18806].

## Related pages

- [workload-resource-adjustment](workload-resource-adjustment.md) — the effective-resource view stored in `workload.Info`.
- [scheduler-internals](scheduler-internals.md)
- [cluster-queue](cluster-queue.md)
- [cohort](cohort.md)
- [admission](admission.md)
- [workload](workload.md)
- [performance-and-scale](performance-and-scale.md)
- [controller-manager](controller-manager.md) — where the cache, the queue manager and the requeuer are created.
- [workload-lifecycle](workload-lifecycle.md) — the Workload event handlers that fill both.

[^pkg-cache-scheduler]: [`pkg/cache/scheduler`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler)
[^pkg-cache-hierarchy]: [`pkg/cache/hierarchy`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/hierarchy)
[^pr-16375]: [PR #16375](https://github.com/kubernetes-sigs/kueue/pull/16375)
[^pr-16438]: [PR #16438](https://github.com/kubernetes-sigs/kueue/pull/16438)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/cache.go)
[^pr-13571]: [PR #13571](https://github.com/kubernetes-sigs/kueue/pull/13571)
[^pkg-controller-core-cohort_controller.go]: [`pkg/controller/core/cohort_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/cohort_controller.go)
[^pr-17346]: [PR #17346](https://github.com/kubernetes-sigs/kueue/pull/17346)
[^pr-17407]: [PR #17407](https://github.com/kubernetes-sigs/kueue/pull/17407)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-cache-scheduler-initial_sync.go]: [`pkg/cache/scheduler/initial_sync.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/initial_sync.go)
[^pkg-cache-queue]: [`pkg/cache/queue`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go)
[^pr-17041]: [PR #17041](https://github.com/kubernetes-sigs/kueue/pull/17041)
[^pr-15026]: [PR #15026](https://github.com/kubernetes-sigs/kueue/pull/15026)
[^pkg-resources-amount.go]: [`pkg/resources/amount.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/resources/amount.go)
[^pr-16360]: [PR #16360](https://github.com/kubernetes-sigs/kueue/pull/16360)
[^pr-15040]: [PR #15040](https://github.com/kubernetes-sigs/kueue/pull/15040)
[^pr-15107]: [PR #15107](https://github.com/kubernetes-sigs/kueue/pull/15107)
[^issue-17412]: [issue #17412](https://github.com/kubernetes-sigs/kueue/issues/17412)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/cluster_queue.go)
[^pkg-cache-queue-pending_workloads.go]: [`pkg/cache/queue/pending_workloads.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/pending_workloads.go)
[^pr-17414]: [PR #17414](https://github.com/kubernetes-sigs/kueue/pull/17414)
[^pr-17448]: [PR #17448](https://github.com/kubernetes-sigs/kueue/pull/17448)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/manager.go)
[^pr-16728]: [PR #16728](https://github.com/kubernetes-sigs/kueue/pull/16728)
[^pr-17856]: [PR #17856](https://github.com/kubernetes-sigs/kueue/pull/17856)
[^pr-20113]: [PR #20113](https://github.com/kubernetes-sigs/kueue/pull/20113)
[^pr-18397]: [PR #18397](https://github.com/kubernetes-sigs/kueue/pull/18397)
[^pr-18662]: [PR #18662](https://github.com/kubernetes-sigs/kueue/pull/18662)
[^pr-18592]: [PR #18592](https://github.com/kubernetes-sigs/kueue/pull/18592)
[^pr-17957]: [PR #17957](https://github.com/kubernetes-sigs/kueue/pull/17957)
[^pr-18748]: [PR #18748](https://github.com/kubernetes-sigs/kueue/pull/18748)
[^pr-18806]: [PR #18806](https://github.com/kubernetes-sigs/kueue/pull/18806)
[^pr-17195]: [PR #17195](https://github.com/kubernetes-sigs/kueue/pull/17195)
[^pr-19384]: [PR #19384](https://github.com/kubernetes-sigs/kueue/pull/19384)
[^pkg-cache-scheduler-cache.go-272f3f31]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go)
[^pkg-cache-scheduler-clusterqueue.go-272f3f31]: [`pkg/cache/scheduler/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go)
[^pkg-cache-queue-manager.go-272f3f31]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go)
[^pkg-cache-queue-cluster_queue.go-272f3f31]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go)
[^pkg-cache-queue-inadmissible_workloads.go-272f3f31]: [`pkg/cache/queue/inadmissible_workloads.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/inadmissible_workloads.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^pkg-debugger-debugger.go]: [`pkg/debugger/debugger.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/debugger/debugger.go)
[^pr-20355]: [PR #20355](https://github.com/kubernetes-sigs/kueue/pull/20355)
[^pr-19068]: [PR #19068](https://github.com/kubernetes-sigs/kueue/pull/19068)
[^pkg-cache-scheduler-snapshot.go-inactive-a3b8]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L381-L600)
[^pkg-controller-core-workload_controller.go-a3b8]: [`pkg/controller/core/workload_controller.go` (`queueDRAPreprocessedWorkload`; `reconcileBackoff` at L1078)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/workload_controller.go#L880-L900)
[^pkg-controller-core-cohort_controller.go-a3b8]: [`pkg/controller/core/cohort_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/cohort_controller.go#L213-L298)
[^pkg-cache-queue-cluster_queue.go-a3b8]: [`pkg/cache/queue/cluster_queue.go` (`requeueIfNotPresent`; `queueOrderingFunc` at L906)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L552-L605)
[^pkg-workload-workload.go-a3b8]: [`pkg/workload/workload.go` (`GetQueueOrderTimestamp`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workload/workload.go#L1312-L1331)
[^pkg-cache-scheduler-workload_slice_tracker.go-a3b8]: [`pkg/cache/scheduler/workload_slice_tracker.go` (`sliceChainOf`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/workload_slice_tracker.go#L38-L47)
