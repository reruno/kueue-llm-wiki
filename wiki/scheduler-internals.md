---
type: Concept
title: Scheduler Internals
description: The Kueue scheduler runs a continuous scheduling cycle that snapshots the cluster state, assigns resource flavors to pending workloads, and admits or preempts them according to quota and fair-sharing rules.
tags: [developer-workflow]
sources:
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/flavorassigner.go
  - id: pkg-scheduler-logging.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/logging.go
  - id: pr-15444
    resource: https://github.com/kubernetes-sigs/kueue/pull/15444
  - id: pr-20053
    resource: https://github.com/kubernetes-sigs/kueue/pull/20053
  - id: pr-20054
    resource: https://github.com/kubernetes-sigs/kueue/pull/20054
  - id: pr-16078
    resource: https://github.com/kubernetes-sigs/kueue/pull/16078
  - id: pr-15829
    resource: https://github.com/kubernetes-sigs/kueue/pull/15829
  - id: pr-15844
    resource: https://github.com/kubernetes-sigs/kueue/pull/15844
  - id: pr-16167
    resource: https://github.com/kubernetes-sigs/kueue/pull/16167
  - id: pr-16290
    resource: https://github.com/kubernetes-sigs/kueue/pull/16290
  - id: pr-16130
    resource: https://github.com/kubernetes-sigs/kueue/pull/16130
  - id: issue-14792
    resource: https://github.com/kubernetes-sigs/kueue/issues/14792
  - id: pr-13956
    resource: https://github.com/kubernetes-sigs/kueue/pull/13956
  - id: pr-15432
    resource: https://github.com/kubernetes-sigs/kueue/pull/15432
  - id: pr-16765
    resource: https://github.com/kubernetes-sigs/kueue/pull/16765
  - id: pr-16766
    resource: https://github.com/kubernetes-sigs/kueue/pull/16766
  - id: pr-17069
    resource: https://github.com/kubernetes-sigs/kueue/pull/17069
  - id: pr-16466
    resource: https://github.com/kubernetes-sigs/kueue/pull/16466
  - id: issue-16443
    resource: https://github.com/kubernetes-sigs/kueue/issues/16443
  - id: pr-16658
    resource: https://github.com/kubernetes-sigs/kueue/pull/16658
  - id: issue-16661
    resource: https://github.com/kubernetes-sigs/kueue/issues/16661
  - id: pr-13616
    resource: https://github.com/kubernetes-sigs/kueue/pull/13616
  - id: pr-17010
    resource: https://github.com/kubernetes-sigs/kueue/pull/17010
  - id: pr-16479
    resource: https://github.com/kubernetes-sigs/kueue/pull/16479
  - id: pr-16492
    resource: https://github.com/kubernetes-sigs/kueue/pull/16492
  - id: pr-16527
    resource: https://github.com/kubernetes-sigs/kueue/pull/16527
  - id: pr-16672
    resource: https://github.com/kubernetes-sigs/kueue/pull/16672
  - id: pr-16682
    resource: https://github.com/kubernetes-sigs/kueue/pull/16682
  - id: pr-14520
    resource: https://github.com/kubernetes-sigs/kueue/pull/14520
  - id: pr-13668
    resource: https://github.com/kubernetes-sigs/kueue/pull/13668
  - id: issue-16405
    resource: https://github.com/kubernetes-sigs/kueue/issues/16405
  - id: issue-16486
    resource: https://github.com/kubernetes-sigs/kueue/issues/16486
  - id: pr-13844
    resource: https://github.com/kubernetes-sigs/kueue/pull/13844
  - id: pr-16521
    resource: https://github.com/kubernetes-sigs/kueue/pull/16521
  - id: pr-16858
    resource: https://github.com/kubernetes-sigs/kueue/pull/16858
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-17455
    resource: https://github.com/kubernetes-sigs/kueue/pull/17455
  - id: issue-16624
    resource: https://github.com/kubernetes-sigs/kueue/issues/16624
  - id: pr-17346
    resource: https://github.com/kubernetes-sigs/kueue/pull/17346
  - id: pr-17041
    resource: https://github.com/kubernetes-sigs/kueue/pull/17041
  - id: pr-17474
    resource: https://github.com/kubernetes-sigs/kueue/pull/17474
  - id: issue-17040
    resource: https://github.com/kubernetes-sigs/kueue/issues/17040
  - id: pr-17461
    resource: https://github.com/kubernetes-sigs/kueue/pull/17461
  - id: pr-17514
    resource: https://github.com/kubernetes-sigs/kueue/pull/17514
  - id: pr-17517
    resource: https://github.com/kubernetes-sigs/kueue/pull/17517
  - id: pr-17227
    resource: https://github.com/kubernetes-sigs/kueue/pull/17227
  - id: pr-17107
    resource: https://github.com/kubernetes-sigs/kueue/pull/17107
  - id: pr-17146
    resource: https://github.com/kubernetes-sigs/kueue/pull/17146
  - id: pr-17168
    resource: https://github.com/kubernetes-sigs/kueue/pull/17168
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-cache-scheduler-initial_sync.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/initial_sync.go
  - id: pkg-workload-flavor_scan_state.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/flavor_scan_state.go
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pr-17665
    resource: https://github.com/kubernetes-sigs/kueue/pull/17665
  - id: pr-17685
    resource: https://github.com/kubernetes-sigs/kueue/pull/17685
  - id: pr-17582
    resource: https://github.com/kubernetes-sigs/kueue/pull/17582
  - id: pr-17578
    resource: https://github.com/kubernetes-sigs/kueue/pull/17578
  - id: pr-17370
    resource: https://github.com/kubernetes-sigs/kueue/pull/17370
  - id: pr-17371
    resource: https://github.com/kubernetes-sigs/kueue/pull/17371
  - id: pr-17746
    resource: https://github.com/kubernetes-sigs/kueue/pull/17746
  - id: pr-17835
    resource: https://github.com/kubernetes-sigs/kueue/pull/17835
  - id: pr-17839
    resource: https://github.com/kubernetes-sigs/kueue/pull/17839
  - id: pr-17161
    resource: https://github.com/kubernetes-sigs/kueue/pull/17161
  - id: pr-17682
    resource: https://github.com/kubernetes-sigs/kueue/pull/17682
  - id: pr-17688
    resource: https://github.com/kubernetes-sigs/kueue/pull/17688
  - id: pr-16662
    resource: https://github.com/kubernetes-sigs/kueue/pull/16662
  - id: pr-17460
    resource: https://github.com/kubernetes-sigs/kueue/pull/17460
  - id: pr-17579
    resource: https://github.com/kubernetes-sigs/kueue/pull/17579
  - id: pr-17398
    resource: https://github.com/kubernetes-sigs/kueue/pull/17398
  - id: pr-17581
    resource: https://github.com/kubernetes-sigs/kueue/pull/17581
  - id: pr-17419
    resource: https://github.com/kubernetes-sigs/kueue/pull/17419
  - id: pkg-resources-resource_formatter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/resources/resource_formatter.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: issue-18801
    resource: https://github.com/kubernetes-sigs/kueue/issues/18801
  - id: pr-17962
    resource: https://github.com/kubernetes-sigs/kueue/pull/17962
  - id: pr-18180
    resource: https://github.com/kubernetes-sigs/kueue/pull/18180
  - id: pr-18271
    resource: https://github.com/kubernetes-sigs/kueue/pull/18271
  - id: pr-18750
    resource: https://github.com/kubernetes-sigs/kueue/pull/18750
  - id: pr-18823
    resource: https://github.com/kubernetes-sigs/kueue/pull/18823
  - id: pr-19963
    resource: https://github.com/kubernetes-sigs/kueue/pull/19963
  - id: issue-19962
    resource: https://github.com/kubernetes-sigs/kueue/issues/19962
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/manager.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pkg-util-tas-tas.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/tas/tas.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/workload.go
  - id: pkg-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/constants/constants.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/cache.go
  - id: site-content-en-community-contribution_guidelines-logging_policy.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/logging_policy.md
  - id: pkg-cache-scheduler-clusterqueue_snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue_snapshot.go
  - id: pr-19167
    resource: https://github.com/kubernetes-sigs/kueue/pull/19167
generated: { by: kueue-llm-wiki/agent, at: "2026-12-01T00:00:00Z" }
---

# Scheduler Internals

## The scheduling cycle

The scheduler runs as a single goroutine via `wait.UntilWithBackoff`. Each call to `schedule()` is one cycle. The cycle number is tracked in `schedulingCycle` for log correlation.[^pkg-scheduler-scheduler.go]

### Phase 0: wait for the initial cache sync (pr-16630)

`Scheduler.Start` (a leader-elected Runnable) now blocks on `Cache.WaitForInitialSync(ctx)` before it launches the loop, then logs `Cache event handlers synced, starting the scheduling loop` at V(2) with the time waited. **Why**: controller-runtime's informer sync only means the informer store is full; the event handlers that fill Kueue's cache could still be walking the initial list when the scheduler took the lease. `AddClusterQueue` backfills only the queue being added and `isTASSynced` only checks that queue, so after a cold leader start a ClusterQueue could go active while ClusterQueues whose admitted Workloads occupy the same nodes (or the same Cohort quota) were still missing. TAS then double-booked nodes, and missing Cohort quota could cause over-admission followed by preemption storms (a reviewer reported 3k of 6k ClusterQueues in the cache when scheduling started)[^pr-16630][^issue-16624].

How the barrier works ([cache-architecture: Initial-sync barrier and Cohorts on every replica](cache-architecture.md#initial-sync-barrier-and-cohorts-on-every-replica)): the ClusterQueue, Cohort, ResourceFlavor, Workload and LocalQueue controllers, plus the TAS Topology and TAS ResourceFlavor controllers when TAS runs, wrap their `source.Kind` with `Cache.TrackInitialSync`. A Kind source reports synced only after its handler has returned for every object in the informer's initial list. There is no polling, no list comparison and no timeout of its own; a source that never syncs fails the manager through `CacheSyncTimeout`, which cancels the wait. Those controllers run on every replica (`NeedLeaderElection` false), so a warm follower is already synced when it takes the lease and does not wait. No feature gate[^pkg-cache-scheduler-initial_sync.go][^pkg-scheduler-scheduler.go].

Release note: "TAS: Fix double-booking of nodes when the scheduler starts before every ClusterQueue is in the cache..." Main merged 2026-10-19. Backports: pr-17455 (release-0.20, merged 2026-10-19) and pr-17582 (release-0.19, merged 2026-10-22). **Shipped in v0.20.3 (#17455) and v0.19.10** (the 0.19 changelog lists the entry as #16630)[^pr-16630][^pr-17455][^pr-17582][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

### Phase 1: Get heads

```go
headWorkloads := s.queues.Heads(ctx)  // blocks while queue is empty
```

`Heads()` returns one workload per ClusterQueue — the highest-priority workload at the front of each queue. All ready second-pass Workloads (delayed TAS assignment, failed-node replacement) are also included as additional heads[^pkg-scheduler-scheduler.go][^pkg-cache-queue-manager.go].

### Phase 2: Snapshot

```go
snapshot, err := s.cache.Snapshot(ctx, snapshotOpts...)
```

An immutable snapshot of all ClusterQueue/Cohort usage and quotas is taken. The scheduler works entirely against this snapshot — it does not re-read from the live cache during a cycle. If [admission-fair-sharing](admission-fair-sharing.md) is enabled, AFS penalties and consumed-resource data are injected into the snapshot here.[^pkg-scheduler-scheduler.go]

`Snapshot()` runs under the cache's **read lock** and must not mutate cache state. A TAS ClusterQueue whose TAS usage is not yet synced is therefore *skipped* rather than synced inline — see [cache-architecture: Snapshot is strictly read-only](cache-architecture.md#snapshot-is-strictly-read-only) ([PR #11286](https://github.com/kubernetes-sigs/kueue/pull/11286)).[^pkg-scheduler-scheduler.go]

### Phase 3: Nominate

```go
entries, inadmissibleEntries := s.nominate(ctx, headWorkloads, snapshot)
```

For each head workload, the FlavorAssigner runs (see below). Workloads that cannot fit (NoFit) are immediately moved to `inadmissibleEntries`. Workloads that can fit or preempt become `entries`.[^pkg-scheduler-scheduler.go]

### Phase 4: Iterator

```go
iterator := makeIterator(ctx, entries, s.workloadOrdering, fairsharing.Enabled(s.fairSharing))
```

The iterator orders `entries` for processing. With [fair-sharing](fair-sharing.md) disabled, entries are processed in priority+timestamp order. With fair sharing enabled, a `fairSharingIterator` interleaves ClusterQueues by weighted DRS share, so no single CQ monopolizes the cycle.[^pkg-scheduler-scheduler.go]

### Phase 5: processEntry (per workload)

For each entry the iterator yields, `processEntry` runs the admission pipeline:

1. **TAS unhealthy node check** — if topology assignment requires a failing node and mode is not Fit, the workload is evicted.
2. **NoFit** — skip immediately.
3. **Preemption gate** — if mode is Preempt and the workload has a closed preemption gate (MultiKueueOrchestratedPreemption), mark `preemptionGated` and return.
4. **Overlapping targets** — if this cycle already issued preemptions that overlap with this workload's targets, mark `skipped`.
5. **Fits check** — verify the snapshot still accommodates this workload (earlier admissions in this cycle may have consumed quota).
6. **Issue preemptions** (Preempt mode) — send delete requests to preemption targets; mark entry as pending.
7. **WaitForPodsReady** — block admission if the previous workload cycle left pods not ready.
8. **Admit** — write `status.admission` and the `QuotaReserved` condition (`Admitted` follows once AdmissionChecks pass); the job integration then sets `.spec.suspend = false`. Admission is **asynchronous** (`admissionRoutineWrapper.Run()` launches a goroutine; `admit` returns `nil` before `PatchAdmissionStatus` completes). On a write error the first-pass rollback uses `Cache.DeleteWorkloadIfUnchanged`, not an unconditional delete; see [scheduler-internals: Admission write errors keep a committed admission in the cache (pr-17041)](scheduler-internals.md#admission-write-errors-keep-a-committed-admission-in-the-cache-pr-17041).
9. **WorkloadSlice replacement** — for elastic jobs, finish the *old* slice. As of [PR #11195](https://github.com/kubernetes-sigs/kueue/pull/11195) (fixes #9015) this happens **inside `admit`'s success path**, after `PatchAdmissionStatus` succeeds — i.e. the old slice is finished only once the new (larger) slice is confirmed admitted. Doing it before admission could leave the old slice `Finished` while the new one failed to admit, leaking quota (the job keeps running unsuspended with no admitted slice holding quota). `admit` now takes the `oldWorkloadSlice *preemption.Target`. pr-16521 (behaviour-preserving; backports pr-16541/0.19, pr-16542/0.20) inlined the single-use `replaceOldWorkloadSlice` wrapper: the success path calls `replaceWorkloadSlice` directly when `ElasticJobsViaWorkloadSlices` is on and an old slice exists; a failure is only logged and recovery is left to the job reconciler, no admission rollback. See [elastic-jobs](elastic-jobs.md).
10. **Second-pass writes are fenced (TAS).** For a second pass (failed-node replacement, delayed topology assignment) the admission write now carries the entry's `resourceVersion` (strict patch) and the assume goes through `Cache.UpdateWorkloadIfUnchanged`; on Conflict the scheduler keeps the reservation, emits an `OutdatedScheduleCycle` warning event and requeues the second pass. First-pass writes are unchanged (#15761; backports pr-16858/0.20, pr-16859/0.19; v0.20.1). Details on [topology-aware-scheduling](topology-aware-scheduling.md).

[^pkg-scheduler-scheduler.go]

### Phase 6: Requeue

All entries not `assumed` (successfully admitted) or `evicted` are re-queued with appropriate reasons: `PendingPreemption`, `PreemptionFailed`, `NoFit`, `PreemptionNoCandidates`, `PreemptionGated`. The queue manager uses these reasons to decide delay and ordering. A preemption-gated entry writes `QuotaReserved=False` with reason `PreemptionGated` (not `AdmissionGated`, which the workload controller rewrote to `PendingEvaluation`), and its `QuotaReserved`/`resourceRequests` updates are no longer dropped when `BlockedOnPreemptionGates` is already set ([preemption: Preemption-gated Workloads report `PreemptionGated` (pr-16627)](preemption.md#preemption-gated-workloads-report-preemptiongated-pr-16627)).

**Scheduling-equivalence bulk requeue.** When the `SchedulingEquivalenceHashing` gate is on (**Beta, default on, since v0.18** — [PR #11097](https://github.com/kubernetes-sigs/kueue/pull/11097)), a Workload requeued to the inadmissible set carries its other scheduling-equivalent Workloads (same `SchedulingHash`) with it, so they aren't re-evaluated one-by-one. v0.18 **narrows** this to two requeue reasons only — `RequeueReasonNoFit` and `RequeueReasonPreemptionNoCandidates`. The earlier broad `!immediate` condition also bulk-moved `NamespaceMismatch` and `PreemptionGated` Workloads, which was wrong: it cross-contaminated namespace-mismatched Workloads and broke MultiKueue per-item processing ([issue #10005](https://github.com/kubernetes-sigs/kueue/issues/10005)). Side effect: a single Workload that needs ~100% of a CQ's quota now waits for the requeue batch (≈1s) or a capacity event, so its time-to-admission regresses.[^pkg-scheduler-scheduler.go]

### Inadmissible-workload requeue guard

`Manager.RequeueWorkload` is called from many places (eviction, condition flips, finished-cleanup). It must refuse to enqueue Workloads that have already become inadmissible — specifically, anything where `workload.IsAdmissible(&w)` is false (e.g. `Finished=True`, deactivated, owner gone). Without this guard, a Workload that is concurrently marked Finished can be re-added to the queue and then keep winning the fair-sharing tournament in subsequent cycles, blocking other Workloads from making progress (the scheduler skips it once it sees the Finished condition, but the head-slot is consumed). [PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014) tightens `RequeueWorkload` to drop inadmissible Workloads. Part of [issue #10901](https://github.com/kubernetes-sigs/kueue/issues/10901).

The same issue motivated the [failure-recovery](failure-recovery.md)-related FG **`FinishOrphanedWorkloads`** to be downgraded to Alpha in [PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010) (release note: "Fix the bug that Kueue may mark workloads as finished immediately after their creation, which could result in blocking the queues by such a workload"). The root cause is that `workload_controller` queries owners via `PartialObjectMetadata`, which has its own informer separate from the structured per-kind informer used by the JobReconciler — the JobReconciler can already see the JobSet and create the Workload before the metadata informer has caught up, so the workload controller sees an absent owner and finishes the Workload as orphaned. The structural fix landed in [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296) (`ReconcileGenericJob` only *finishes* an orphaned Workload under the proper conditions instead of finishing it right after owner creation), and the gate was re-graduated to **Beta, default-on at v0.18** as part of the same PR. See [workload-garbage-collection](workload-garbage-collection.md) and [feature-gates](feature-gates.md).

### Admitted workloads must leave `preemptionExpectations`

When the scheduler issues preemptions for a workload, it records the targets in an in-memory `preemptionExpectations` map and refuses to re-issue the same preemption until it has *observed* the eviction (this is what produces the "Preemption already issued, waiting for observation" head-of-line behaviour). Because admission is asynchronous (Phase 8), a subtle race existed ([issue #11480](https://github.com/kubernetes-sigs/kueue/issues/11480), fixed by [PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502) on main; manual cherry-picks [PR #11648](https://github.com/kubernetes-sigs/kueue/pull/11648)/0.17, [PR #11647](https://github.com/kubernetes-sigs/kueue/pull/11647)/0.16): the admission patch for a lower-priority workload `wl1` is written with Server-Side Apply and **omits** the `Evicted` condition, so a lagging admission goroutine from an earlier cycle could overwrite a concurrent eviction of `wl1` triggered by a higher-priority `wl2`. The consequences were severe and observed in production:

- **Stuck preemption / head-of-line blocking** — `wl1` keeps its quota reservation, `wl2`'s eviction is never observed in `preemptionExpectations`, so `wl2` waits indefinitely and the ClusterQueue stops admitting entirely.
- **Quota oversubscription** — alternatively, the goroutine admits an already-evicted workload with no quota check.

The fix guarantees that once a workload is Admitted it is removed from `preemptionExpectations` (a new `scheduler.WithPreemptionExpectations(...)` option wires this and is now required by the inadmissible integration suite). See [preemption](preemption.md).

## FlavorAssigner

The `flavorassigner.FlavorAssigner` runs during Phase 3. For each [workload](workload.md)'s PodSets, it evaluates ResourceGroups in the [cluster-queue](cluster-queue.md) and assigns a [resource-flavor](resource-flavor.md) to each resource.

### Assignment modes

| Mode | Meaning |
|---|---|
| `Fit` | Workload fits in unused quota without preemption, possibly by borrowing |
| `DeferredFit` | Fits once preemptions already issued this cycle complete; admission waits |
| `Preempt` | Workload can fit if some lower-priority workloads are preempted |
| `NoFit` | Workload cannot fit regardless |

The "representative mode" across all PodSets determines the entry's overall mode.[^pkg-scheduler-flavorassigner-flavorassigner.go]

### Flavor scoring

Within a ResourceGroup, flavors are tried in order. The assigner scores each flavor:
- Prefer flavors that don't require borrowing.
- Prefer flavors that don't require preemption.
- Within a tie, follow the order defined in the ClusterQueue's `resourceGroups[*].flavors` list.

The `FlavorFungibility` field (`whenCanPreempt`, `whenCanBorrow`) controls how aggressively the assigner searches beyond the first candidate.[^pkg-scheduler-flavorassigner-flavorassigner.go]

**`isPreferred` ordering (pr-13616, v0.20.0; backports pr-13896/0.19, pr-13903/0.18).** Comparison of two candidate flavors (`granularMode` = preemption mode + borrowing level) is: `noFit` is always worst; then a flavor whose preemption simulation found **no candidates** (`noPreemptionCandidates`) ranks below every viable mode; only then the configured preference applies. `BorrowingOverPreemption` (and the default) compares preemption mode first, then borrowing level; `PreemptionOverBorrowing` compares borrowing level first. Before the fix, `PreemptionOverBorrowing` let a no-candidates flavor at a shallower borrowing level beat a later flavor that **fits**, so the Workload stayed pending forever with idle quota (needs a two-level cohort to reproduce; in a flat cohort both flavors tie on level). Noted but not changed: the implementation compares the full `borrowingLevel` depth, so in a hierarchy `(Preempt, level 1)` still beats `(Fit, level 2)`, unlike the binary borrow key in the KEP/docs[^pr-13616][^pkg-scheduler-flavorassigner-flavorassigner.go].

**Borrowing Workloads may still preempt inside their own CQ (#16060).** `fitsResourceQuota` simulates preemption when the request fits nominal, the hierarchy allows reclaim, or `canPreemptWhileBorrowing()`; a last branch now also simulates it when `withinClusterQueue != Never` and returns `Preempt` only if candidates exist ([preemption: Fixed: classical preemption within a borrowing ClusterQueue (#16060)](preemption.md#fixed-classical-preemption-within-a-borrowing-clusterqueue-16060)).

### Zero-count PodSets: probe one pod per empty group (pr-15444, backports pr-16078/0.19, pr-16079/0.18)

A PodSet with `count: 0` (an elastic Job at `parallelism: 0`, a drained RayCluster worker group, fully reclaimed pods) has all-zero requests, so `fitsResourceQuota` said "0 fits" for every flavor and the **first flavor in the list won by position**. Its `nodeLabels` were then stamped into the pod template at unsuspend (elastic Jobs never re-suspend), and after scaling up the replacement slice fit neither flavor (`gpu` failed node affinity, `on-demand` failed capacity) and the Job was stuck forever (issue-14792.md; damage is in the template, so an already-stuck Job is not recovered). Current behaviour (`probeRequestsFor`, `raw/kueue/pkg/scheduler/flavorassigner/flavorassigner.go`):

- The probe is applied **per PodSet group, only when every PodSet of the group has count 0**: each flavor is checked against **one pod per PodSet** (per-pod requests; `pods` is set to the number of PodSets when the ClusterQueue has a `pods` resource group). If any PodSet in the group has a non-zero count, actual requests drive flavor selection and the zero-count members ride along.
- The probe compares against **potential capacity, not currently available quota** (a busy flavor is still fine for a PodSet not asking for anything yet), and the probe value never enters the request map, so accounted usage stays 0 and preemption is never reached.
- If no flavor passes the probe, assignment falls back to the pre-fix behaviour so workloads whose PodSets are all zero-count still get admitted; the assignment records `ZeroCountFlavorFallback`, which becomes a warning after quota reservation ("Assigned flavor X to zero-count PodSets [...] ... Review capacity and flavor constraints before scaling up.").
- PodSets missing from the assignment or the replaced slice in `TotalRequestsFor`/the replaced-slice flavor check are logged at V(1) (pr-16290; the same wave used V(2) for missing-PodSet scheduler logs, issue-16302.md).
- **Retries restart the probe (pr-16466, main; backports pr-17107/0.20 and pr-17146/0.19, shipped in v0.20.2 and v0.19.9).** With scan progress preservation on, a zero-count group that picked a suitable flavor while *another* PodSet blocked admission resumed **after** that flavor on retry and could fall back to a flavor with no capacity (issue-16443: flavors `large` (2 GPU) then `empty` (0 GPU); PodSet A count 0, B count 1; on retry A got `empty`, and A's later 0-to-1 scale-up stayed pending). Now, when `probeRequestsFor` returns a probe for the group (`zeroCount`), `findFlavorForPodSets` ignores `TriedFlavorsForGroup` and starts at the first flavor, for both the probe and the fallback, and it clears the group's tried set afterwards so a zero-count group never triggers extra retries while another PodSet is blocked. Groups containing a non-zero PodSet keep normal scan behaviour[^pr-16466][^pkg-scheduler-flavorassigner-flavorassigner.go].

### Flavor scan progress across cycles (`FlavorScanState`)

`workload.Info.FlavorScanState` (renamed from `LastAssignment` / `AssignmentClusterQueueState` by pr-15432, moved to `pkg/workload/flavor_scan_state.go` by pr-17069, backported to release-0.20 as pr-17168) records where the flavor search for each PodSet and resource stopped, so the next cycle continues with the next flavor instead of re-nominating the same one[^pr-15432][^pr-17069][^pkg-workload-flavor_scan_state.go].

Fields: `TriedFlavors []map[ResourceName]sets.Set[ResourceFlavorReference]` (per PodSet index, per resource), `AllocatableResourceGeneration` (CQ generation at scan time), `SchedulingCycle`, `SchedulingHash` (equivalence hash of the Workload shape). Helpers: `NewFlavorScanState`, `IsOutdated`, `MatchesSchedulingShape`, `PendingFlavors`, `TriedFlavorsForGroup`, `RecordPodSet`, `RestoreAfterRecompute`.

**Why it was needed (pr-13956, fixes #13658; v0.20.0).** On a busy cluster the progress was always lost before it could be used, so a Workload whose quota fit flavor A but whose topology could not be placed there was re-nominated to A forever and never tried B. Three things discarded it: (1) the staleness check dropped it whenever the CQ's `AllocatableResourceGeneration` advanced, which happens on every admission or eviction anywhere in the Cohort; (2) `markSkipped` cleared it when another Workload earlier in the cycle took the capacity or preemption targets; (3) any Workload update rebuilt `workload.Info` and dropped it. The log signature: "Re-computing the assignment as it doesn't fit for TAS" then `newMode: Preempt`, "no candidate workloads allowed for preemption", requeue `PreemptionNoCandidates`, every cycle[^pr-13956].

Gate **`FlavorFungibilityPreserveScanProgress`** (Beta, default on, v0.20; the PR text calls it `PreserveFlavorScanProgress`, the code name is authoritative)[^pkg-features-kube_features.go]. With it on:

- `IsOutdated(currentGen, currentCycle, currentHash)`: a shape change (`SchedulingHash` differs, when both hashes are known) is always outdated; otherwise state from the **current or immediately preceding** cycle is kept regardless of generation; older state falls back to `currentGen > AllocatableResourceGeneration`. The decision moved out of `FlavorAssigner.Assign` (which ran once per reduced count under partial admission and cleared the Workload's state as a side effect) into the scheduler's `getAssignments`.
- `markSkipped` keeps the state (in-cycle contention, not a verdict on the flavor), and the state survives a Workload update.
- Sites that still reset it to `nil` on purpose: `markPreemptionGated`, `markPreemptionOutcome` (after issuing preemptions), the flavor-migration eviction, the overlapping-preemption-targets deferral ("force a full re-evaluation ... could lock the workload into a suboptimal flavor"), the refill path that cannot act on its assignment, and the TAS in-cycle recompute, which restarts the scan pinned by `NominationMapping` and then calls `RestoreAfterRecompute(nominationScanState)` so the nomination's progress survives[^pkg-scheduler-scheduler.go].
- Limits called out in pr-13956: when the scan ends on the last flavor the state resets (there is nothing to preserve), and `noPreemptionCandidates` resets it *before* any fungibility policy is consulted, so no `flavorFungibility` setting helps in that case.

**Tried set instead of an index (pr-16766, fixes a follow-up of #13658; backports pr-17070/0.20, pr-17072/0.19).** The state used to be a scalar `LastTriedFlavorIdx`/`LastTriedFlavorIndexes`. Advancing it to the last inspected flavor broke `TryNextFlavor` in two ways: when every flavor needed borrowing (`whenCanBorrow: TryNextFlavor`) the scan walked to the end and reset to `-1`; and when a later flavor `Fit` while an earlier one needed borrowing, selecting the later one advanced past the earlier flavor, which was then skipped forever if TAS failed on the later one. Now only flavors that cannot fit (`NoFit`/`noPreemptionCandidates`) or that were selected as `bestAssignment` are added to the set; a scan resets when all current flavors are tried (`HasAll`, so a flavor removed from the CQ between cycles does not count) or the best mode is `noPreemptionCandidates` or worse[^pr-16766][^pkg-scheduler-flavorassigner-flavorassigner.go]. Test: `TestScheduleForPreserveFlavorScanProgress` (parameterized by pr-16765).

### PodSet groups are keyed by name, not position (pr-16658, fixes issue-16661)

PodSets that share a `podset-group-name` are assigned together. When group members are **non-adjacent** in the spec, admission/group order differs from spec order, and several flavor-assignment paths still paired PodSets by position, so (a) scan state was resumed for the wrong PodSet, leaving a Workload pending although an assignment fit, and (b) the TAS second pass used the wrong PodSet data and reordered the admission, so the webhook rejected every retry. The fix maps reordered PodSets back to spec indexes through `podset.SpecIndexes` and keys groups with `tas.GroupKeyForPodSet`, which prefixes the key (`group/` + group name, or `podset/` + PodSet name); the old scheme mixed decimal PodSet indexes and group names in one namespace, so a group named `"1"` collided with the ungrouped PodSet at index 1 and `orderedgroups.Insert` merged unrelated requests (issue-16661). Backports pr-16757 (0.20, v0.20.1) and pr-16760 (0.19, v0.19.8). Remaining positional pairing is tracked by #16266[^pr-16658][^issue-16661][^pkg-util-tas-tas.go]. TAS-side consequences are on [topology-aware-scheduling](topology-aware-scheduling.md).

### Preempt mode is also entered for `PreemptionConfig` ClusterQueues

`canPreemptWhileBorrowing()` is true if `borrowWithinCohort.policy != Never`, or fair sharing is on with `reclaimWithinCohort != Never`, **or** (Alpha `ConfigurablePreemptions`) the CQ references a `PreemptionConfig`. See [configurable-preemptions](configurable-preemptions.md).

### Second-pass seeding (multi-resource workloads)

`assignFlavors` runs in two passes for workloads that already hold a partial reservation: the first pass picks flavors from scratch; the second pass seeds the result with whatever the workload had previously reserved (used by ProvisioningRequests and TAS NodeHotSwap re-admission). The seed loop must copy **every** preexisting flavor for each PodSet — copying only the first one (the original behaviour) leaves the remaining resources unassigned, and they fall through to `fitsResourceQuota`, which double-counts the workload's own first-pass reservation. The result was that a multi-resource workload (e.g. CPU + memory) could fail second-pass admission for a resource it had already correctly reserved. Fixed in [PR #11005](https://github.com/kubernetes-sigs/kueue/pull/11005) (Fixes #9048); the TAS scheduler test harness was updated to seed reserved-but-not-admitted workloads into `cqCache` so the regression is observable in unit tests. See [topology-aware-scheduling: Multi-resource second-pass double-counting](topology-aware-scheduling.md#multi-resource-second-pass-double-counting).

## Quota tiers

The scheduler evaluates three tiers of capacity in order:

1. **Nominal** — quota the ClusterQueue owns outright; never needs borrowing or preemption.
2. **Borrowing** — unused nominal quota from other ClusterQueues in the same [cohort](cohort.md); requires borrowing.
3. **Preemption** — quota held by lower-priority workloads; requires evicting them.

If a workload can fit in tier 1 or 2 → `Fit`. If it needs tier 3 → `Preempt`. If none fit → `NoFit`.

## Quota arithmetic and integer-overflow safety

Quota arithmetic is done in `int64` (milli-units for CPU, absolute units otherwise). Several v0.18 fixes hardened this against wraparound, which was a real **quota-limit bypass**: when a sum or product overflowed `int64` it wrapped *negative*, and a negative value silently passes the "fits within quota" comparison, so an over-large Workload got admitted.

- **`flavorassigner.fitsResourceQuota`** ([PR #11137](https://github.com/kubernetes-sigs/kueue/pull/11137)): `assumedUsage + requestUsage` could overflow when two PodSets' combined requests exceed `MaxInt64`; replaced with an overflow-checked add (extracted to a `pkg/util` helper).
- **`resources.ResourceValue`** ([PR #11139](https://github.com/kubernetes-sigs/kueue/pull/11139)): converting a near-`MaxInt64` CPU quantity to milliCPU multiplies by 1000 and overflowed; now **clamps/saturates** to `math.MaxInt64`/`MinInt64` via `SafeMilliValue` (`pkg/util/math/math.go`).
- **`TotalRequests`** ([PR #11182](https://github.com/kubernetes-sigs/kueue/pull/11182)): per-pod-request × pod-count overflowed for a Workload with many pods; now uses a saturating multiply `SaturatingMul(a, b int64) int64` (overflow detected via `res/b != a`, returns `MaxInt64`/`MinInt64` by sign).

The strategic consolidation is the **`resources.Amount`** quota type ([PR #11156](https://github.com/kubernetes-sigs/kueue/pull/11156), fixes #9843) — quota *storage* flows through one type so per-site clamps become a type-enforced invariant. That type first saturated at an `Unlimited` sentinel; **pr-15026 (v0.20) made `Amount` exact** (`int64` while it fits, immutable `big.Int` otherwise; no sentinel). See [cache-architecture: Quota amounts are exact past int64 (pr-15026)](cache-architecture.md#quota-amounts-are-exact-past-int64-pr-15026).

**Correction (2026-10-21): workload requests are exact too.** This page said the request path kept saturating behaviour. pr-16479 (fixes issue-16405; backports pr-16549/0.20 in v0.20.1, pr-16671/0.19 in v0.19.8) moved both `resources.Requests` implementations (`MapRequests`, `SliceRequests`) and pending-resource totals onto `Amount`, so `Add`/`Sub`/`Mul`/`Divide` are exact past `int64`. Before, a Workload whose **total** (e.g. pod count times per-pod CPU) overflowed was recorded as `MaxInt64` and could be **admitted against a quota it did not fit**. In-range values still marshal as JSON numbers, so scheduling-equivalence hashes are unchanged; `SaturatingAdd/Sub/Mul` remain only for DRA capacity/counter code; a single non-CPU `Quantity` is still capped at what a `Quantity` holds[^pr-16479].

Related request-path changes in the same wave:

- **Partial admission scales from the per-pod request** (pr-14520, part of #14371; backport pr-16519 in v0.20.1). `PodSetResources.ScaledTo` used to divide the (possibly saturated) total by the old count; three pods of 4e18 against a 7e18 quota then admitted two pods "costing" 6148914691236517204. It now multiplies `PerPodRequests` by the new count; the admitted path (`totalRequestsFromAdmission`) still divides the admitted total. Because partial admission depends on `PerPodRequests`, `computeSchedulingHash`/`sameHashedRequests` now read it too (DRA charges only show up in the total, so two Workloads differing in per-pod DRA charges could otherwise share a hash)[^pr-14520].
- **`AmountFromQuantity` fast path** (pr-16492): a non-negative in-range Quantity uses `Value()`/`MilliValue()` (0 allocations, ~10 ns instead of ~150 ns); negative or out-of-range values use the decimal path. pr-16527 then avoided `Quantity.CmpInt64` for the range test, because for a huge exponent it builds 10^n: a ClusterQueue quota of `1e10000000` passes the webhooks and took ~1.6 s and 46 MB to convert; an `AsApproximateFloat64` estimate now routes such values to the decimal path. Both backported to 0.20 and 0.19 (pr-16496/pr-16495, pr-16571/pr-16580)[^pr-16492][^pr-16527].
- **Messages keep the unit** (pr-16682): `ExactAmountString` printed a CPU amount past the Quantity limit as raw milli digits without `m` (two times `MaxInt64` cores appeared as `18446744073709551614000`, reading as cores); the CPU fallback now keeps the `m` suffix[^pr-16682].
- Cleanups: `NewRequestsFromMap` builds `SliceRequests` directly when `VectorizedResourceRequests` is on (pr-16672; `BenchmarkSchedulerTAS` -22% allocations); concrete `MapRequests` uses outside `pkg/resources` were replaced by the `Requests` interface (pr-13668).

**Fixed: a PodSet total that a `Quantity` cannot hold is not admitted (pr-17195, fixes issue-16486).** The quota check uses the exact `Amount`, but the admitted PodSet total is written to `status.admission.podSetAssignments[].resourceUsage` as a `Quantity`. A `Quantity` holds at most `MaxInt64` in the unit it reports, so a non-CPU total above `MaxInt64`, or a CPU total above `MaxInt64` cores, was written back capped. The cache then rebuilt usage from the cap and under-counted. With an even Pod count, the capped (odd) value is not divisible by `count`, so the Workload webhook rejected the admission, and the scheduler retried it every cycle without setting a condition[^pr-17195][^apis-kueue-v1beta2-workload_types.go].

Now `FlavorAssigner.AssignFlavors` checks each resource group after a flavor fits:

- `unrecordableUsage(podSets, groupFlavors, formatter)` looks at every PodSet request whose resource got a flavor. It uses `ResourceFormatter.HoldsAmount(name, a)`, which is true iff `AmountFromQuantity(name, AmountQuantity(name, a))` equals `a`, i.e. the value survives the Quantity round trip. Totals the quota check already rejected never reach it. On failure the group gets a `NoFit` status with `noFitReason` **`UnrecordableResourceUsage`** and the message `resourceUsage cannot store the admitted total for <resource> (<exact amount>)`, and `groupFlavors` is cleared[^pkg-scheduler-flavorassigner-flavorassigner.go][^pkg-resources-resource_formatter.go].
- `downgradeUnrecordableFlavorAttempts` rewrites the flavor attempts that had fit as `NoFit`, clears `PreemptionPossibility`, and sets `NoFitReason` when `UnadmittedWorkloadsObservability` is on. Without this, `ResolveNoFitReason` (which skips `Fit` attempts and keeps the least severe reason within a group) could let a worse `NoFit` attempt replace the new reason.
- Severity order (`reasonSeverity`, least to most severe): `SimulationFailed` < `TopologyPlacementFailed` < `WaitingForQuota` < `ExceedsMaxQuota` < **`UnrecordableResourceUsage`** < `NoMatchingFlavor`.
- The Workload stays inadmissible with `QuotaReserved=False`, reason `UnrecordableResourceUsage` (a Warning event with the same reason), and `Admitted=False` `NoReservation`. With `UnadmittedWorkloadsObservability` off, the reason falls back to `Pending` (`UnadmittedWorkloadReasonWithFallback`) and the message is the same. The Workload controller lists the reason in `schedulerSetReasons`, so it keeps it until the next scheduler verdict. Representable totals are recorded exactly. `resourceRequests` on a pending Workload can still show the `MaxInt64` cap, because that status field is also a `Quantity`[^pr-17195][^pkg-controller-core-workload_controller.go][^pkg-workload-workload.go].

Release note: "Scheduler: Fixed a bug where a PodSet total past the largest Quantity was stored in `resourceUsage` as MaxInt64...". Main merged 2026-10-23. Backports pr-17665 (release-0.20) and pr-17685 (release-0.19) merged 2026-10-23, after v0.20.3 / v0.19.10, so they are pending the next patch[^pr-17195][^pr-17665][^pr-17685].

## `Admitted` event reports the real reservation wait time (pr-15829)

The `Admitted` event ("Admitted by ClusterQueue X, wait time since reservation was Ns") used to hardcode `0s`. It now computes `workload.QuotaReservedWaitTime`, the time since the `QuotaReserved` condition's `LastTransitionTime` (0 when the condition is missing). The admission-check metric behaviour is unchanged. This matters for Workloads that wait on [admission-check](admission-check.md)s between reservation and admission; the "Quota reserved ... wait time since queued" event is the separate queue-side number.

## AFS entry penalties are pushed only where they will be settled (pr-13844)

When a Workload is assumed, the scheduler pushes an [admission-fair-sharing](admission-fair-sharing.md) entry penalty for its LocalQueue and takes it back if the admission patch fails. `shouldApplyEntryPenalty(e)` now gates **both** the push and the rollback, so they always pair up. It returns true only if AFS is enabled, the ClusterQueue's `AdmissionScope.AdmissionMode` is `UsageBasedAdmissionFairSharing` (other CQs never settle a penalty, so it would inflate the LocalQueue's usage until restart and also defeat the LocalQueue reconciler's sampling-interval short-circuit), and the Workload does **not** already hold a quota reservation (a second pass for delayed topology or node replacement re-assumes an already-reserved Workload; one reservation contributes at most one push). Fixes #13495; backports pr-13851/0.19, pr-13853/0.18; v0.20.0[^pr-13844][^pkg-scheduler-scheduler.go]. Tests: `TestShouldApplyEntryPenalty`, `TestSecondPassDoesNotRepushEntryPenalty`, `TestFailedAdmissionWriteRemovesEntryPenalty`.

## Preemption target selection uses the assignment

Preemption target selection (`GetTargetsWithStrategy` -> `getTargets`; the public `GetTargets` was removed by pr-16537) sizes the preemptor from the flavor assignment (assigned PodSet counts and `pods` quota), not from the raw spec; see [preemption: Target selection sizes the preemptor from the assignment (v0.20, cherry-picked to 0.19/0.18)](preemption.md#target-selection-sizes-the-preemptor-from-the-assignment-v020-cherry-picked-to-019018).

## Inflight (popped) Workloads are tracked per Workload

`Manager.Heads` pops heads before the snapshot; the queue now records each popped Workload in an `inflight` map keyed by `workload.Reference` instead of a single slot per ClusterQueue (pr-15844). Behaviour is unchanged today; it enables popping more than one head per cycle for the fair-sharing refill KEP (issue-14596, open, `scheduler/refill.go` still has a `TODO(#14190)` for making it configurable). Inflight cleanup still happens inside `RequeueWorkload` ([cache-architecture: `RequeueWorkload` owns the inflight cleanup](cache-architecture.md#requeueworkload-owns-the-inflight-cleanup)).

## Fair-sharing iterator

When fair sharing is enabled, the iterator uses DRS (Dominant Resource Share) to order ClusterQueues. The queue with the lowest share (least over its nominal quota) gets to admit next. This prevents any single ClusterQueue from monopolizing borrowable capacity across a cycle. See [fair-sharing](fair-sharing.md) for the DRF algorithm details.

## Speed signal

The `schedule()` function returns `KeepGoing` if at least one workload was admitted, and `SlowDown` otherwise. The `wait.UntilWithBackoff` caller uses this to add a brief pause when no progress was made, reducing wasted CPU cycles.[^pkg-scheduler-scheduler.go]

## What triggers a new cycle

- A new workload enters the queue.
- A workload is evicted or preempted (freeing quota).
- A ClusterQueue's `nominalQuota` or `borrowingLimit` is updated.
- A ResourceFlavor is created/deleted.
- A cohort membership changes.
- A WaitForPodsReady timeout fires.

## Preemptor prioritization

Guarded by the Alpha, off-by-default `PrioritizePreemptorWorkloads` gate ([PR #13797](https://github.com/kubernetes-sigs/kueue/pull/13797), fixes #13662).

**The failure it fixes.** When a Workload needs the *combined* quota of several victims across a cohort, the victims rarely finish evicting at the same instant. Between the first victim releasing quota and the last one finishing, the preemptor holds no reservation and no lock on that quota, so:

1. victim `wlA` finishes evicting and frees quota;
2. the preemptor still cannot be admitted — it is waiting on `wlB`;
3. any workload with nominal capacity (or a favourable fair share) grabs the freed quota, including `wlA` itself being re-admitted;
4. the preemptor re-issues preemption against `wlA`; when `wlB` finishes, the same thing happens there.

The result is an unbounded eviction loop that never admits the preemptor.

**The mechanism.**

- **Preemptor tracking.** When preemption is issued, the ClusterQueue records the active `preemptorWorkload` together with the `.metadata.generation` it was evaluated at. `manager.Heads()` calls `cq.IsPreemptor(wl)` — which requires a **strict generation match** — and stamps `IsPreemptor: true` on the scheduler's `Head` struct.
- **Iterator ordering.** With the gate on, both `makeClassicalIterator` and the fair-sharing `entryComparer.less` sort `IsPreemptor == true` entries first.
- **Snapshot locking.** Being evaluated first means the preemptor runs `cq.AddUsage(usage)` in `processEntry` before anyone else, reserving its capacity **in the cycle snapshot** — even when `ReclaimWithinCohort: Any` (`CanAlwaysReclaim`) would otherwise let a reclaimer through. Interim workloads then fail `cq.Fits` and are skipped.

**TAS domains are locked too.** The same `AddUsage` call re-locks the preemptor's chosen topology domains in `TASFlavorSnapshot`, and the placement is stable across cycles because `updateAssignmentForTAS` simulates removal of the *remaining* targets (`SimulateWorkloadRemoval(targets)`) and `sortedDomains` breaks ties deterministically via `compareDomainLevelValues` (lexicographic over domain-hierarchy level values, e.g. `rack-1/node-1` before `rack-2/node-2`). An interim workload trying to claim those domains fails `FitsCheckNoTAS`. Pinned by integration coverage in [PR #14687](https://github.com/kubernetes-sigs/kueue/pull/14687) / [PR #14894](https://github.com/kubernetes-sigs/kueue/pull/14894) / [PR #14895](https://github.com/kubernetes-sigs/kueue/pull/14895).

Consistency of preemptor state between the queue snapshot and second-pass scheduling is still being tightened ([issue #14681](https://github.com/kubernetes-sigs/kueue/issues/14681), open).

## Recompute an assignment when preemption targets overlap

Phase 5 step 4 used to simply mark an entry `skipped` when its nomination-time preemption targets overlapped targets already claimed earlier in the same cycle. On a busy cluster a large "hero" Workload collided with earlier entries every cycle and never got scheduled (#13320). Under the **Beta** `RecomputeAssignmentUponPreemptionTargetsOverlap` gate the scheduler instead **recomputes** the assignment against the already-updated snapshot ([PR #14246](https://github.com/kubernetes-sigs/kueue/pull/14246), [PR #14248](https://github.com/kubernetes-sigs/kueue/pull/14248); original #13863). The TAS-specific counterpart is `TASRecomputeAssignmentWithinSchedulingCycle`, which now requires `TopologyAwareScheduling` to be enabled ([PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256)).

## Popped heads must survive a snapshot failure

`Manager.Heads` pops one head from every active ClusterQueue **plus** all ready second-pass Workloads *before* `cache.Snapshot()` runs. If `Snapshot()` returns an error the cycle used to return immediately, leaving those Workloads out of the queue until some unrelated event happened to requeue them — an indefinite stall.

[PR #13885](https://github.com/kubernetes-sigs/kueue/pull/13885) (fixes [issue #13884](https://github.com/kubernetes-sigs/kueue/issues/13884)) restores them on the error path:

- regular heads are requeued with the new reason `SnapshotFailed`;
- second-pass Workloads go back through the existing retry/backoff path.

The inflight cleanup was moved **into `Manager.RequeueWorkload`, before `info.Update` clears the source ClusterQueue**. That placement also fixes two pre-existing accounting bugs on the `requeueAndUpdate` path and on LocalQueue retargeting, where the *previous* ClusterQueue kept counting the Workload as pending after it moved.

Known trade-off, accepted in the PR: a *persistent* snapshot failure now produces a tight retry loop, because heads are requeued immediately and the scheduling-cycle slowdown is capped at 10 ms. A dedicated backoff for repeated snapshot failures was left as a follow-up.

Backported to **release-0.19** ([PR #14938](https://github.com/kubernetes-sigs/kueue/pull/14938)) and **release-0.18** ([PR #14939](https://github.com/kubernetes-sigs/kueue/pull/14939)), both merged 2026-08-31; the regression test lives in `scheduler_afs_test.go` ([PR #14956](https://github.com/kubernetes-sigs/kueue/pull/14956) and its branch variants [PR #14959](https://github.com/kubernetes-sigs/kueue/pull/14959), [PR #14960](https://github.com/kubernetes-sigs/kueue/pull/14960)).

## Scheduling-equivalence hash: what it does and does not include

The hash is computed over each PodSet's scheduling-relevant shape plus its effective `TotalRequests.Requests`. It deliberately **excludes** the PodSet `Name` when `SchedulingEquivalenceHashingIgnorePodSetName` is on (Beta/on from v0.20, Alpha/off on release-0.19) — flavor assignment never reads the name, but the Pod-group integration derives it from the client-settable `kueue.x-k8s.io/role-hash` annotation, so a client stamping a unique role hash per Workload produced one equivalence class per Workload and defeated the bulk-move optimization entirely ([PR #14784](https://github.com/kubernetes-sigs/kueue/pull/14784), part of #14534). PodSet **ordering** still matters, and the gate requires `SchedulingEquivalenceHashing`.

**Topology spreading is part of the hash**[^pr-19963] (fixes [issue #19962](https://github.com/kubernetes-sigs/kueue/issues/19962); merged to main 2026-11-30; cherry-picked as [PR #20053](https://github.com/kubernetes-sigs/kueue/pull/20053) to release-0.21 and [PR #20054](https://github.com/kubernetes-sigs/kueue/pull/20054) to release-0.20). Before the fix, with `TASTopologySpreading` and `SchedulingEquivalenceHashing` both on, two Workloads that differed only in their spreading group hashed identically. A placement failure for the first (`topology spreading excludes all topology domains at level: kubernetes.io/hostname`) moved *every* Workload with the same hash to inadmissible in a `BestEffortFIFO` ClusterQueue, including one from a different parent job that had a valid placement and was never tried. It reproduced on main and v0.20.8; with hashing disabled the second Workload was admitted. The hash now also covers the **resolved spreading selector, the Workload namespace and the PodSet group**, built from `Info.TopologySpreading` so it follows the same job-UID defaulting and PodSet-group inheritance as placement. Consequences: default-selector Workloads from different jobs (different `kueue.x-k8s.io/job-uid`) no longer share a hash, while Workloads with the *same explicit* `workloadLabelSelectors` still do; with spreading disabled the hash is unchanged. Any new input that changes a placement decision must be added to the scheduling hash, otherwise the bulk-requeue shortcut will skip Workloads it never evaluated.

Related open gaps: equivalence hashing interacts badly with `UsageBasedAdmissionFairSharing` ([issue #14231](https://github.com/kubernetes-sigs/kueue/issues/14231)), and the hash is recomputed unnecessarily on requeue ([issue #14604](https://github.com/kubernetes-sigs/kueue/issues/14604)).

**The replaced slice is part of the hash (pr-17161).** With `ElasticJobsViaWorkloadSlices` on, `computeSchedulingHash` adds `shape["replacementFor"]` from the annotation `kueue.x-k8s.io/workload-slice-replacement-for`, so a replacement slice is not treated as equivalent to an unrelated Workload of the same shape. It still returns a normal hash, not `SchedulingHashUnknown`. The PR description's `SchedulingHashUnknown` variant was reverted before merge because it broke `MatchesSchedulingShape` under `FlavorFungibilityPreserveScanProgress`. The `WorkloadSliceReplacementForAnnotation` constant moved to `pkg/constants`. Backports pr-17682 / pr-17688 are pending the next patch[^pkg-workload-workload.go][^pkg-constants-constants.go][^pr-17161]. Related: for a slice replacement the flavor assigner first credits the quota freed by shrinking PodSets (`groupShrinkingQuotaDeltas`, pr-16662; shipped v0.20.3 #17561 / v0.19.10 #17580). Details on [elastic-jobs](elastic-jobs.md).

**The hash is computed only for Infos that enter the queue (pr-17461).** Only the queue manager uses `Info.SchedulingHash`, but the scheduler cache, the unadmitted-condition resolver and the DRA checks in the Workload controller also build `workload.Info`s and paid for the hash on every Workload event. They now pass `workload.WithSkipSchedulingHash()`; in `make run-performance-scheduler` the hash work outside the queue dropped from 1.79 s to 0 (about 1.7% of Kueue CPU). Invariant from review: every `workload.Info` that enters the queue manager must have its hash computed for its current shape, so never use the option on an Info you add to or update in the queue manager. Backports pr-17514 (0.20) and pr-17517 (0.19), merged after v0.20.2 / v0.19.9, shipped in v0.20.3 / v0.19.10[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^pr-17461][^pkg-workload-workload.go][^pkg-cache-scheduler-cache.go].

## Admission write errors keep a committed admission in the cache (pr-17041)

`Scheduler.admit` assumes the Workload into the scheduler cache, then writes its admission status. The apiserver can commit that write while the client sees an error (timeout, connection reset). If the Workload's update event arrived **before** the rollback, the event replaced the assumed entry with the admitted Workload and the unconditional rollback then removed it; nothing re-added it, so the ClusterQueue under-counted usage until the Workload's next update (issue-17040). That divergence lets the scheduler over-admit against quota it thinks is free[^pr-17041][^issue-17040].

Now, for a first pass (or a NotFound error), the rollback calls `Cache.DeleteWorkloadIfUnchanged(log, cacheWl)`, which removes the entry only if the cache still holds the **same `resourceVersion`** the scheduler assumed (shared helper `clusterQueueForUnchangedWorkloadWithoutLock`, V(3) "Skipping cache operation as the workload resourceVersion differs"); watchers are notified only when it actually deleted. The second-pass branch already restored with `UpdateWorkloadIfUnchanged`. If the event arrives after the rollback, the Update handler re-adds the Workload as before. An earlier revision repaired the cache from the Workload reconciler instead; it was dropped because that Reconcile can run before the rollback, which is exactly the failing order[^pkg-scheduler-scheduler.go][^pkg-cache-scheduler-cache.go][^pr-17041]. Test: `TestSchedulerKeepsAdmittedWorkloadWhenCommittedAdmissionWriteReportsError`.

Main merged 2026-10-20. Backports: pr-17474 (release-0.20, merged 2026-10-20) and pr-17578 (release-0.19, manual after the automated pr-17476 was closed, merged 2026-10-21). **Shipped in v0.20.3 (#17474) and v0.19.10 (#17578)**[^pr-17041][^pr-17474][^pr-17578][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Scheduler progress logs are at V(3) (pr-17227)

A Workload waiting for preemption is retried every cycle (backoff capped at 10 ms), and each cycle logged eight progress lines at V(2): `Scheduling cycle starts`, `Obtained heads`, `Snapshot taken`, `Nomination done`, `Attempting to schedule workload`, `Workload re-queued`, `Workload processing done`, `Scheduling cycle complete`. One reported case was about 740 lines per second from a single preemptor. On main these eight messages are now **V(3)**, and the logging policy classifies scheduler-cycle progress as V(3). Release note marks it ACTION REQUIRED for dashboards built on those lines (raise verbosity to 3). Events and scheduling behaviour are unchanged. On the release branches the change shipped in **v0.20.3 / v0.19.10** (pr-17370 / pr-17371) behind the **Alpha, default-off** gate `LogLevelForSchedulerMainLoop`: those releases still log the eight messages at V(2) unless the gate is enabled. The gate does not exist on main, where the change is unconditional[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^pkg-features-kube_features.go][^pr-17227][^pkg-scheduler-scheduler.go][^site-content-en-community-contribution_guidelines-logging_policy.md].

## Scheduler, flavor-assignment and preemption logging alignment (pr-17746)

pr-17746 (part of #9801) aligns `pkg/scheduler` logs with the logging policy. It changes logs only: events and scheduling logic are unchanged. The main changes:

- Per-Workload records move from V(2) to V(3).
- `Cache event handlers synced, starting the scheduling loop` moves from V(2) to V(1).
- Repeated steps of flavor assignment, the tournament and the preemption target search move to V(5).
- `Workload successfully admitted and assigned flavors` is renamed to `Saved Workload admission status` and gains an `admitted` field, because the write may save only a quota reservation while admission checks are pending.
- Key renames: `queue` to `localQueue`, `preempted` to `preemptionTargets`, and `psName` / `resName` / `flavorName` to `podSet` / `resource` / `resourceFlavor`.

The full list is on [debugging-guide: Step 4: Check Kueue manager logs](debugging-guide.md#step-4-check-kueue-manager-logs). Release note: ACTION REQUIRED for dashboards and log queries; keep per-Workload scheduler messages with `-v=3`. Main merged 2026-10-27. Backports pr-17835 (release-0.20) and pr-17839 (release-0.19) merged 2026-10-27 and are pending the next patch[^pr-17746][^pr-17835][^pr-17839][^pkg-scheduler-scheduler.go].

## Workload-aware scheduling (`SchedulerLibraryIntegration`, Alpha)

Two pieces have shipped behind the Alpha, off-by-default `SchedulerLibraryIntegration` gate:

- Kueue stops filtering unready / `spec.unschedulable` nodes when building the TAS node cache and lets the scheduler library apply those checks ([PR #14203](https://github.com/kubernetes-sigs/kueue/pull/14203), [PR #14613](https://github.com/kubernetes-sigs/kueue/pull/14613)).
- Every Pod created by a Kueue-managed job is annotated `kueue.x-k8s.io/workload` with its Workload name, so preemption decisions can be mapped onto concrete Pods in the library's cluster cache ([PR #14551](https://github.com/kubernetes-sigs/kueue/pull/14551), [PR #14796](https://github.com/kubernetes-sigs/kueue/pull/14796)). Previously only `TopologyAwareScheduling` set this annotation. The name is resolved in order: explicit workload annotation → prebuilt-workload → pod group → workload slice.

### TAS-related scheduler changes in this batch (details on [topology-aware-scheduling](topology-aware-scheduling.md))

- The cycle-local `released` set (Workloads whose elastic-predecessor usage was already released in this cycle) is now on `ClusterQueueSnapshot`, not `Snapshot` (pr-17460)[^pkg-cache-scheduler-clusterqueue_snapshot.go].
- When several PodSets fail TAS placement, the reported PodSet is chosen deterministically, in alphabetical order (`TASAssignmentsResult.Failure()`, pr-17579). `TopologyPlacementFailed` is set through `assignment.ResolvePodSetFailure` even when another PodSet needs preemption (pr-17398).
- With `SchedulerLibraryIntegration` (Alpha), `UntrackPod` returns the node name, which feeds the `notifyFreedNode` requeue in `pkg/controller/tas/pod_usage_controller.go`, so a terminating Pod moves inadmissible Workloads back to the heap (pr-17581; shipped in v0.20.3 as #17608).
- With `SchedulerLibraryDeepIntegration` (Alpha) on, the Workload webhook rejects a new or changed `topologyRequest.preferred` (pr-17419).

## Flavor mode aggregation keeps preemption and borrowing separately (v0.21 main)

`findFlavorForPodSets` summarised a flavor's resources by keeping the "worst" mode via `isPreferred`, but `isPreferred` is the ranking used to compare *different flavors*. When one resource needs borrowing and another needs preemption in the same flavor, one requirement was lost: under `flavorFungibility.preference: PreemptionOverBorrowing` the flavor reported `Fit`, no victims were selected and the Workload stayed pending forever (cpu borrowed, memory needing preemption). Under the default `BorrowingOverPreemption` the merge lost information the other way (cpu `{preempt,0}` + memory `{fit,1}` became `{preempt,0}`), so with `whenCanBorrow: TryNextFlavor` + `whenCanPreempt: MayStopSearch` the scan stopped instead of moving on to a flavor that fits. A flavor now keeps two independent values: the worst preemption mode and the deepest borrowing level across its resources; `isPreferred` still orders flavors (`RepresentativeMode()` is `Preempt` in the mixed case)[^pr-18823] (fixes [issue #18801](https://github.com/kubernetes-sigs/kueue/issues/18801)).

## Flavor assignment must not write into Workload tolerations

The taint check used `append(podSpec.Tolerations, flavor.Spec.Tolerations...)`; with spare capacity this wrote into the Workload's backing array, which is shared with the informer cache. It now uses `slices.Concat`. No user-visible effect today, but `TestAssignFlavors` asserts `AssignFlavors` never mutates PodSet tolerations[^pr-17962].

## Deleted Workloads during a cycle are not errors

If a pending Workload is deleted while the cycle holds it (e.g. its gated Pod was deleted), the status update returns NotFound. `requeueAndUpdate` logs at V(3) and returns without recording a Warning event; `waitForPodsReadyIfNeeded` logs at V(3). Other errors still log at error level. The NotFound path in preemption is out of scope[^pr-18750].

## Timed requeue for preemption with no candidates yet

When candidate evaluation finds no eligible victims but skipped candidates may become eligible at a known time (time-based `PreemptionConfig` filters), the scheduler arms a delayed inadmissible retry: `Preemptor.TakeRetryAt()` accumulates the earliest retry timestamp across exhausted strategies (including `PreemptionOracle` flavor probes, `nativePlanner`, `wasPlanner`), and `Scheduler.requeueAndUpdate` calls `Manager.NotifyRetryInadmissibleAfter` (`workqueueRequeuer.AddAfter(max(delay, batchPeriod))`) when the entry is requeued with `PreemptionNoCandidates` or `NoFit`. The timestamp is recorded only when all strategies are exhausted without the caller stopping early, so successful preemptions leave no stale value; `getAssignments` always drains it. Details in [configurable-preemptions](configurable-preemptions.md)[^pr-18271].

## `retryAt` survives assignment recomputation (pr-19167)

During nomination `FlavorAssigner` can probe a flavor whose preemption candidates are not yet eligible and learn a `retryAt` deadline, then pick an alternate flavor with spare quota. If TAS placement fails on that flavor, `updateAssignmentIfNeeded` recomputes the assignment with `NominationMapping` pinned to the nominated flavor; that pass skips the earlier flavor and returns `retryAt = nil`, and `recordAssignment` used to overwrite the stored value with nil. The Workload was then requeued with `PreemptionNoCandidates` but no timed retry armed, and stayed inadmissible until an unrelated event. `recordAssignment` now keeps the **earliest non-nil** `retryAt` across in-cycle recomputations[^pr-19167].

## Related graduations on main (0.21)

`AssignQueueLabelsForPods` (Beta since v0.17) is GA; default unchanged[^pr-18180].

## Related pages

- [admission](admission.md)
- [cluster-queue](cluster-queue.md)
- [resource-flavor](resource-flavor.md)
- [cohort](cohort.md)
- [preemption](preemption.md)
- [fair-sharing](fair-sharing.md)
- [admission-fair-sharing](admission-fair-sharing.md)
- [topology-aware-scheduling](topology-aware-scheduling.md)
- [cache-architecture](cache-architecture.md)
- [workload](workload.md)
- [concurrent-admission](concurrent-admission.md) — Variant Workloads racing in the same scheduling cycle.
- [debugging-guide](debugging-guide.md) — translating scheduler decisions into operator-visible symptoms.

[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go)
[^pr-16630]: [PR #16630](https://github.com/kubernetes-sigs/kueue/pull/16630)
[^issue-16624]: [issue #16624](https://github.com/kubernetes-sigs/kueue/issues/16624)
[^pkg-cache-scheduler-initial_sync.go]: [`pkg/cache/scheduler/initial_sync.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/initial_sync.go)
[^pr-17455]: [PR #17455](https://github.com/kubernetes-sigs/kueue/pull/17455)
[^pr-17582]: [PR #17582](https://github.com/kubernetes-sigs/kueue/pull/17582)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/manager.go)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/flavorassigner.go)
[^pr-13616]: [PR #13616](https://github.com/kubernetes-sigs/kueue/pull/13616)
[^pr-16466]: [PR #16466](https://github.com/kubernetes-sigs/kueue/pull/16466)
[^pr-15432]: [PR #15432](https://github.com/kubernetes-sigs/kueue/pull/15432)
[^pr-17069]: [PR #17069](https://github.com/kubernetes-sigs/kueue/pull/17069)
[^pkg-workload-flavor_scan_state.go]: [`pkg/workload/flavor_scan_state.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/flavor_scan_state.go)
[^pr-13956]: [PR #13956](https://github.com/kubernetes-sigs/kueue/pull/13956)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-16766]: [PR #16766](https://github.com/kubernetes-sigs/kueue/pull/16766)
[^pr-16658]: [PR #16658](https://github.com/kubernetes-sigs/kueue/pull/16658)
[^issue-16661]: [issue #16661](https://github.com/kubernetes-sigs/kueue/issues/16661)
[^pkg-util-tas-tas.go]: [`pkg/util/tas/tas.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/tas/tas.go)
[^pr-16479]: [PR #16479](https://github.com/kubernetes-sigs/kueue/pull/16479)
[^pr-14520]: [PR #14520](https://github.com/kubernetes-sigs/kueue/pull/14520)
[^pr-16492]: [PR #16492](https://github.com/kubernetes-sigs/kueue/pull/16492)
[^pr-16527]: [PR #16527](https://github.com/kubernetes-sigs/kueue/pull/16527)
[^pr-16682]: [PR #16682](https://github.com/kubernetes-sigs/kueue/pull/16682)
[^pr-17195]: [PR #17195](https://github.com/kubernetes-sigs/kueue/pull/17195)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^pkg-resources-resource_formatter.go]: [`pkg/resources/resource_formatter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/resources/resource_formatter.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/workload.go)
[^pr-17665]: [PR #17665](https://github.com/kubernetes-sigs/kueue/pull/17665)
[^pr-17685]: [PR #17685](https://github.com/kubernetes-sigs/kueue/pull/17685)
[^pr-13844]: [PR #13844](https://github.com/kubernetes-sigs/kueue/pull/13844)
[^pr-19963]: [PR #19963](https://github.com/kubernetes-sigs/kueue/pull/19963)
[^pkg-constants-constants.go]: [`pkg/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/constants/constants.go)
[^pr-17161]: [PR #17161](https://github.com/kubernetes-sigs/kueue/pull/17161)
[^pr-17461]: [PR #17461](https://github.com/kubernetes-sigs/kueue/pull/17461)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/cache.go)
[^pr-17041]: [PR #17041](https://github.com/kubernetes-sigs/kueue/pull/17041)
[^issue-17040]: [issue #17040](https://github.com/kubernetes-sigs/kueue/issues/17040)
[^pr-17474]: [PR #17474](https://github.com/kubernetes-sigs/kueue/pull/17474)
[^pr-17578]: [PR #17578](https://github.com/kubernetes-sigs/kueue/pull/17578)
[^pr-17227]: [PR #17227](https://github.com/kubernetes-sigs/kueue/pull/17227)
[^site-content-en-community-contribution_guidelines-logging_policy.md]: [`site/content/en/community/contribution_guidelines/logging_policy.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/logging_policy.md)
[^pr-17746]: [PR #17746](https://github.com/kubernetes-sigs/kueue/pull/17746)
[^pr-17835]: [PR #17835](https://github.com/kubernetes-sigs/kueue/pull/17835)
[^pr-17839]: [PR #17839](https://github.com/kubernetes-sigs/kueue/pull/17839)
[^pkg-cache-scheduler-clusterqueue_snapshot.go]: [`pkg/cache/scheduler/clusterqueue_snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue_snapshot.go)
[^pr-18823]: [PR #18823](https://github.com/kubernetes-sigs/kueue/pull/18823)
[^pr-17962]: [PR #17962](https://github.com/kubernetes-sigs/kueue/pull/17962)
[^pr-18750]: [PR #18750](https://github.com/kubernetes-sigs/kueue/pull/18750)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
[^pr-19167]: [PR #19167](https://github.com/kubernetes-sigs/kueue/pull/19167)
[^pr-18180]: [PR #18180](https://github.com/kubernetes-sigs/kueue/pull/18180)
