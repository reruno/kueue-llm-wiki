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
  - id: apis-kueue-v1beta2-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/constants.go
  - id: pkg-scheduler-flavorassigner-assignment.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/assignment.go
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pr-19154
    resource: https://github.com/kubernetes-sigs/kueue/pull/19154
  - id: pr-15263
    resource: https://github.com/kubernetes-sigs/kueue/pull/15263
  - id: issue-20868
    resource: https://github.com/kubernetes-sigs/kueue/issues/20868
  - id: issue-18521
    resource: https://github.com/kubernetes-sigs/kueue/issues/18521
  - id: issue-13974
    resource: https://github.com/kubernetes-sigs/kueue/issues/13974
  - id: pkg-cache-queue-cluster_queue.go-addfromlq-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L354-L374
  - id: issue-18653
    resource: https://github.com/kubernetes-sigs/kueue/issues/18653
  - id: pr-18654
    resource: https://github.com/kubernetes-sigs/kueue/pull/18654
  - id: pkg-cache-queue-cluster_queue.go-addfromlq-bb9d
    resource: https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/cache/queue/cluster_queue.go#L354-L382
  - id: pkg-cache-scheduler-clusterqueue.go-determineplanner-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go#L266-L277
  - id: pkg-scheduler-flavorassigner-flavorassigner.go-newpodsetassignment-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L409-L451
  - id: pkg-scheduler-refill.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/refill.go#L32-L36
  - id: CHANGELOG-CHANGELOG-0.20.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-controller-core-workload_controller.go-handleupdate-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L1711-L1920
  - id: pkg-cache-queue-cluster_queue.go-deferredmidcycle-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L576-L598
  - id: pkg-scheduler-scheduler.go-deferrefilledentry-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L649-L666
  - id: pkg-workload-workload.go-isadmissible-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go#L1391-L1394
  - id: pr-21405
    resource: https://github.com/kubernetes-sigs/kueue/pull/21405
  - id: pkg-scheduler-scheduler.go-requeueevents-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1578-L1613
  - id: pkg-util-wait-backoff.go-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/util/wait/backoff.go#L60-L115
  - id: pr-9697
    resource: https://github.com/kubernetes-sigs/kueue/pull/9697
  - id: pkg-scheduler-scheduler.go-eventf-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1337-L1714
  - id: pkg-workload-evict.go-eventf-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/evict.go#L375
  - id: pr-21481
    resource: https://github.com/kubernetes-sigs/kueue/pull/21481
  - id: issue-11480
    resource: https://github.com/kubernetes-sigs/kueue/issues/11480
  - id: pkg-scheduler-scheduler.go-patchadmission-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L1372-L1404
  - id: pkg-scheduler-scheduler.go-satisfy-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L1317-L1339
  - id: pkg-scheduler-preemption-preemption.go-issue-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/preemption.go#L563-L608
generated: { by: kueue-llm-wiki/claude, at: "2026-12-22T09:36:57Z" }
x-code-commit: "8b7997538b68123f0039f339fb33c8833a6cfacb"
---

# Scheduler Internals

## The scheduling cycle

The Kueue scheduler is one goroutine. `Scheduler.Start` starts it with `wait.UntilWithBackoff`, and each call of `Scheduler.schedule` is one cycle. The `schedulingCycle` counter numbers the cycles for the logs.[^pkg-scheduler-scheduler.go]

`schedule` returns a `SpeedSignal`. `KeepGoing` starts the next cycle at once and resets the backoff. `SlowDown` starts an exponential backoff (factor 2) from `initialBackoff` (1 ms) up to `maxBackoff` (10 ms). The doc comment of `UntilWithBackoff` names `initialBackoff` and `maxBackoff`, not fixed values.[^pkg-util-wait-backoff.go-8b79] History: PR #9697 (fixes issue #9716) lowered the cap from 100 ms to 10 ms. On a busy cluster, finished Workloads can cause requeue events each second. With a 100 ms cap, the scheduler could sleep for up to 10% of the time between these events. The PR measured 8% to 13% larger integration-test logs with the new cap.[^pr-9697]

This section follows one cycle through the code at commit `a3b839e5`. The phases 1 to 5 below match the numbered comments in `schedule`. Phase 6 is the `admit` part of comment 5, and phase 7 is comment 6.

Key types:

| Type | File | Role |
| :--- | :--- | :--- |
| `Scheduler` | [`pkg/scheduler/scheduler.go:84`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L84) | Holds the queue manager, the cache, the `Preemptor`, the workload ordering and the cycle counter. |
| `qcache.Head` | [`pkg/cache/queue/manager.go:1058`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/manager.go#L1058) | One popped `workload.Info`, its ClusterQueue, and `IsPreemptor`. |
| `schdcache.Snapshot` | [`pkg/cache/scheduler/snapshot.go:321`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L321) | A copy of the quota, usage, Cohort tree and TAS state for one cycle. |
| `entry` | [`pkg/scheduler/scheduler.go:926`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L926) | A head plus its `flavorassigner.Assignment`, preemption targets, status and requeue reason. |
| `flavorassigner.FlavorAssigner` | [`pkg/scheduler/flavorassigner/flavorassigner.go:239`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L239) | Picks a ResourceFlavor for each resource of each PodSet group. |
| `assignment.Planner` | [`pkg/scheduler/assignment/planner.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/planner.go) | Adds the topology assignment and the preemption targets to the flavor assignment. |
| `preemption.Preemptor` | [`pkg/scheduler/preemption/preemption.go:67`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/preemption.go#L67) | Finds the preemption targets and evicts them. |

```mermaid
flowchart TD
    A["Manager.Heads<br/>(blocks while all heaps are empty)"] --> B["Cache.Snapshot"]
    B -- error --> R0["requeueHeadsAfterSnapshotError<br/>reason SnapshotFailed"]
    B --> C["nominate: for each head<br/>getAssignments = FlavorAssigner + Planner"]
    C -- "validation or assignment error" --> I["inadmissibleEntries"]
    C --> D["makeIterator<br/>classical or fair sharing"]
    D --> E["processEntry for each entry"]
    E -- "NoFit, skipped, gated" --> F["requeueAndUpdate"]
    E -- "Preempt with targets" --> P["IssuePreemptions<br/>reason PendingPreemption"]
    E -- "Fit" --> G["admit: assume in cache,<br/>then patch status in a goroutine"]
    P --> F
    I --> F
    G --> H["entry status assumed"]
```

### Phase 0: wait for the initial cache sync (pr-16630)

`Scheduler.Start` ([`pkg/scheduler/scheduler.go:269`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L269)) is a leader-elected Runnable. It blocks on `Cache.WaitForInitialSync(ctx)` ([`pkg/cache/scheduler/initial_sync.go:46`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/initial_sync.go#L46)) before it starts the loop. Then it logs `Cache event handlers synced, starting the scheduling loop` at V(1) with the wait time.

**Why**: the informer sync of controller-runtime only means that the informer store is full. The event handlers that fill the Kueue cache could still process the initial list when the scheduler took the lease. `AddClusterQueue` backfills only the queue that it adds, and `isTASSynced` only checks that queue. So after a cold leader start, a ClusterQueue could become active while other ClusterQueues were still missing, although their admitted Workloads used the same nodes or the same Cohort quota. TAS then double-booked nodes, and missing Cohort quota could cause over-admission and then preemption storms. A reviewer saw 3k of 6k ClusterQueues in the cache when scheduling started[^pr-16630][^issue-16624].

How the barrier works ([cache-architecture: Initial-sync barrier and Cohorts on every replica](cache-architecture.md#initial-sync-barrier-and-cohorts-on-every-replica)): the ClusterQueue, Cohort, ResourceFlavor, Workload and LocalQueue controllers wrap their `source.Kind` with `Cache.TrackInitialSync`. When TAS runs, the TAS Topology and TAS ResourceFlavor controllers do the same. A Kind source reports synced only after its handler returned for each object in the initial list of the informer. The barrier has no polling, no list comparison and no timeout of its own. A source that never syncs fails the manager through `CacheSyncTimeout`, which cancels the wait. Those controllers run on every replica (`NeedLeaderElection` false), so a warm follower is already synced when it takes the lease and does not wait. No feature gate[^pkg-cache-scheduler-initial_sync.go][^pkg-scheduler-scheduler.go].

Release note: "TAS: Fix double-booking of nodes when the scheduler starts before every ClusterQueue is in the cache...". Main merged 2026-10-19. Backports: pr-17455 (release-0.20) and pr-17582 (release-0.19). **Shipped in v0.20.3 (#17455) and v0.19.10** (the 0.19 changelog lists the entry as #16630)[^pr-16630][^pr-17455][^pr-17582][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

### Phase 1: get the heads from the queue manager

`schedule` ([`pkg/scheduler/scheduler.go:381`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L381)) calls `s.queues.Heads(ctx)` ([line 393](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L393)). `Manager.Heads` ([`pkg/cache/queue/manager.go:1074`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/manager.go#L1074)) holds the manager lock and waits on a condition variable while no heap has a Workload. An empty result means that the context is done, and the cycle returns.

`Manager.heads` ([`pkg/cache/queue/manager.go:1095`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/manager.go#L1095)) builds the list in this order:

1. All ready second-pass Workloads (delayed TAS assignment, failed-node replacement), from `secondPassQueue.takeAllReady()`.
2. One head from the heap of each **active** ClusterQueue (`ClusterQueue.Pop`). An inactive ClusterQueue gives no head.

The heap order inside one ClusterQueue is on [queueing-strategy](queueing-strategy.md). `newHead` sets `IsPreemptor` when the ClusterQueue records this Workload, at the same generation, as its active preemptor. `ClusterQueue.Pop` records the Workload as inflight (one entry for each Workload, pr-15844). `takePopped` removes the copy of the Workload from its LocalQueue[^pkg-cache-queue-manager.go].

### Phase 2: take the snapshot

The cycle calls `s.cache.Snapshot(ctx, ...)` ([`pkg/scheduler/scheduler.go:407`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L407)). With [admission-fair-sharing](admission-fair-sharing.md) on, the option `WithAfsUsageLedger` adds the AFS usage. Then `s.preemptor.SnapshotPreemptionLimits()` copies the state of the PreemptionLimits for this cycle. The scheduler reads only this snapshot during the cycle. It changes the snapshot in memory (`AddUsage`, simulated removals), but never the cache.[^pkg-scheduler-scheduler.go]

`Cache.Snapshot` ([`pkg/cache/scheduler/snapshot.go:321`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L321)) runs under the **read lock** of the cache and must not change cache state. So it skips a TAS ClusterQueue whose TAS usage is not synced yet, and does not sync it inline. See [cache-architecture: Snapshot is strictly read-only](cache-architecture.md#snapshot-is-strictly-read-only) ([PR #11286](https://github.com/kubernetes-sigs/kueue/pull/11286)).

If `Snapshot` returns an error, `requeueHeadsAfterSnapshotError` ([line 472](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L472)) puts each popped head back. A second-pass Workload goes back to the second-pass queue. Each other head is requeued with reason `SnapshotFailed`. The cycle returns `SlowDown`. See [Popped heads must survive a snapshot failure](#popped-heads-must-survive-a-snapshot-failure).

### Phase 3: nominate (flavor assignment and preemption targets)

`nominate` ([`pkg/scheduler/scheduler.go:1032`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1032)) makes one `entry` for each head and splits the heads into `entries` and `inadmissibleEntries`:

1. `dropIfAlreadyAccounted` ([line 1054](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1054)) drops a head that the cache already has and that does not need a second pass. It releases the inflight claim.
2. `nominateWorkload` ([line 1067](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1067)) puts the head in `inadmissibleEntries` if one of these is true, in this order:
   - The Workload has a `Retry` or `Rejected` AdmissionCheck (reason `PendingEvaluation`).
   - The ClusterQueue is inactive (`Suspended`) or not in the snapshot (`Misconfigured`).
   - `workload.ValidateAdmissibility` fails: missing namespace, namespace selector mismatch (requeue reason `NamespaceMismatch`), invalid resources, or a LimitRange violation. An internal error skips the status update.
   - `getAssignments` returns an error (`AssignmentError`).
3. Otherwise the head is an entry, **also when its mode is `NoFit`**. `processEntry` skips a `NoFit` entry later, in Phase 5.

`getAssignments` ([line 1886](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1886)) calls `computeAssignmentPlan` ([line 1910](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1910)), which does this:

1. It clears `FlavorScanState` if `IsOutdated` says so ([Flavor scan progress across cycles](#flavor-scan-progress-across-cycles-flavorscanstate)).
2. It makes a `FlavorAssigner` and a planner. `plannerfactory.NewPlanner` ([`pkg/scheduler/assignment/plannerfactory/planner_factory.go:34`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/plannerfactory/planner_factory.go#L34)) selects the planner from the ClusterQueue `AssignmentPlanner`: `KueueNative` (default), `KubeSchedulerShallowIntegration`, or `KubeSchedulerDeepIntegration` (the WAS planner). `determinePlanner` sets `AssignmentPlanner`. Only the Alpha gate `SchedulerLibraryDeepIntegration` makes Kueue read the ClusterQueue annotation `kueue.x-k8s.io/scheduling-assignment-planner`; without the annotation the planner is `KueueNative`. With only the Alpha gate `SchedulerLibraryIntegration`, each ClusterQueue uses `KubeSchedulerShallowIntegration` and Kueue ignores the annotation. With neither gate, the planner is `KueueNative`[^apis-kueue-v1beta2-constants.go][^pkg-cache-scheduler-clusterqueue.go-determineplanner-a3b8].
3. `FlavorAssigner.AssignFlavors` ([`pkg/scheduler/flavorassigner/flavorassigner.go:295`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L295)) computes the quota-only assignment. See [FlavorAssigner](#flavorassigner).
4. `planner.Plan` adds the rest. For `KueueNative`, `nativePlanner.Plan` ([`pkg/scheduler/assignment/native/native.go:59`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/native/native.go#L59)) runs `AssignTopology` (TAS), and in `Preempt` mode it gets the targets with `Preemptor.GetPreemptionStrategyIterator` and `GetTargetsWithStrategy` ([`pkg/scheduler/preemption/preemption.go:307`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/preemption.go#L307)). The `Preemptor` uses `fairPreemptionStrategy` when fair sharing is on, else `classicalPreemptionStrategy`. See [preemption](preemption.md).
5. If the plan cannot fit (`Plan.CanFit` is false) and the PodSets have a usable `minCount`, a `PodSetReducer` searches for the largest counts that fit ([line 1937](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1937)). This is [partial admission](glossary.md).
6. With `UnadmittedWorkloadsObservability`, `ResolveNoFitReason` records why the Workload does not fit.

`Plan.CanFit` is true for `Fit`, and for `Preempt` only when the plan has at least one target. `getAssignments` always drains `Preemptor.TakeRetryAt()`, so a `retryAt` from a skipped flavor does not leak into the next Workload.

### Phase 4: order the entries

`makeIterator` ([`pkg/scheduler/scheduler.go:1455`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1455)) returns one of two iterators:

- **Classical** (fair sharing off): `makeClassicalIterator` sorts the entries once with `compareEntries` ([line 1487](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1487)).
- **Fair sharing** (fair sharing on): `fairSharingIterator` ([`pkg/scheduler/fair_sharing_iterator.go:50`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/fair_sharing_iterator.go#L50)) groups the entries by ClusterQueue and sorts each group with `compareEntries`. Each `pop` runs `runTournament` ([line 162](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/fair_sharing_iterator.go#L162)) again on the current snapshot. At each Cohort level the child with the lowest DRS after the admission wins. See [fair-sharing](fair-sharing.md).

`compareEntries` puts an entry first when it wins the first rule that differs:

| Rule | Classical (`compareEntries`) | Fair sharing tournament (`entryComparer.less`) |
| :--- | :--- | :--- |
| 1 | Already has a quota reservation (second pass) | (second pass order comes from `compareEntries` inside the ClusterQueue) |
| 2 | `IsPreemptor`, with the Alpha `PrioritizePreemptorWorkloads` gate | `IsPreemptor`, same gate |
| 3 | Does not borrow (`Assignment.Borrows()` is lower) | Not borrowing on its flavors, with `FairSharingPrioritizeNonBorrowing` |
| 4 | Higher effective priority, with `PrioritySortingWithinCohort` (Beta, on) | Lower DRS |
| 5 | Older queue-order timestamp (FIFO) | Higher effective priority, then FIFO |

With the Alpha `FairSharingRefill` gate, the fair-sharing iterator can also take more Workloads during the cycle. `newRefillPass` ([`pkg/scheduler/refill.go:65`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/refill.go#L65)) is nil for the classical iterator and when `blockAdmission` of WaitForPodsReady is on. After each fresh admission, `tryRefill` ([line 133](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/refill.go#L133)) pops the next Workload of the same ClusterQueue with `Manager.PopFrom`, nominates it, and pushes it into the tournament. The budget is 8 Workloads for each cycle (`defaultRefillBudget`). A refilled entry is admitted only on `Fit`; other modes go to the next cycle.

### Phase 5: process each entry

The loop calls `processEntry` ([`pkg/scheduler/scheduler.go:506`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L506)) for each entry that the iterator returns. The checks run in this order. The first check that applies ends the processing of the entry.

1. **Concurrent Admission variant.** `skipForAdmittedVariant` ([line 613](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L613)) skips a Variant when a more favorable sibling is admitted, or when a less favorable sibling is admitted and migration is not allowed. See [concurrent-admission](concurrent-admission.md).
2. **Recompute when needed.** `updateAssignmentIfNeeded` ([line 1102](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1102)) checks the assignment against the snapshot, which earlier entries changed. It computes the assignment again in three cases: the preemption targets overlap targets that an earlier entry took (`RecomputeAssignmentUponPreemptionTargetsOverlap`, Beta, on), the targets exceed the remaining PreemptionLimits (`ConfigurablePreemptionLimits`, Alpha), or TAS no longer fits (`TASRecomputeAssignmentWithinSchedulingCycle`, Beta, on). An overlap recompute that gives `Fit` becomes `DeferredFit`, because it assumed that the earlier preemptions are complete.
3. **Refilled entry.** `deferRefilledEntry` ([line 638](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L638)) defers a refilled entry whose mode is not `Fit`.
4. **Failed TAS node replacement.** With `TASFailedNodeReplacementFailFast` (Beta, on), a Workload with an unhealthy node whose mode is not `Fit` is evicted (`handleFailedTASReplacement`). `tryDeferFailedTASReplacement` ([line 754](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L754)) can defer it instead, if in-flight evictions will free a placement. The deferral needs the gate `TASNodeReplacementDeferFailFastWhenUsefulInflightEvictions` (Beta, on in 0.21) and a positive `waitForPodsReady.recoveryTimeout`. It simulates the removal of the Workloads that are `Evicted` but still hold usage, and does not book the recomputed usage in the snapshot. Details: [topology-aware-scheduling](topology-aware-scheduling.md#node-replacement-fixes-v021-main)[^pr-15263].
5. **`NoFit`.** The entry gets requeue reason `NoFit` and the `NoFitReason` of the assignment.
6. **`Preempt` that cannot preempt.** `blockPreempt` ([line 660](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L660)) stops the entry if it has no targets (reason `PreemptionNoCandidates`), or if its preemption gate is closed (reason `PreemptionGated`, with `ConcurrentAdmission` or `MultiKueueOrchestratedPreemption`). Without targets, `reserveCapacityForUnreclaimablePreempt` can still book quota in the snapshot, so that lower-priority Workloads in other ClusterQueues of the Cohort do not take it.
7. **`DeferredFit`.** `deferUntilPreemptionsComplete` ([line 680](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L680)) books the usage in the snapshot and requeues with reason `PendingPreemption`.
8. **Overlap or no longer fits.** `skipOverlappingOrNoLongerFits` ([line 716](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L716)) skips the entry if its targets overlap the targets of an earlier entry, or if it does not fit the snapshot after the earlier entries.
9. **Book the usage.** The entry adds its targets to `preemptedWorkloads`. `bookUsage` ([line 999](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L999)) adds its usage to the snapshot (`Snapshot.AddUsage`). For a WorkloadSlice replacement, it also releases the usage of the old slice.
10. **Issue preemptions.** In `Preempt` mode, `issuePreemptions` ([line 862](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L862)) calls `Preemptor.IssuePreemptions` ([`pkg/scheduler/preemption/preemption.go:513`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/preemption.go#L513)). It evicts at most 8 targets in parallel (`parallelPreemptions`) with `workload.Evict` and reason `Preempted`. It does not delete them. A target that is already evicted, or whose eviction the `preemptionExpectations` store did not observe yet, counts as preempted and gets no second write. The entry is requeued with reason `PendingPreemption` (or `PreemptionFailed` if all writes failed). The Workload is not admitted in this cycle.
11. **WaitForPodsReady.** With `blockAdmission`, `waitForPodsReadyIfNeeded` ([line 881](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L881)) unsets the quota reservation with reason `WaitingForPodsReady` and blocks the loop until all admitted Workloads are `PodsReady`. A second-pass Workload does not wait.
12. **Flavor migration.** For a Concurrent Admission Variant with an admitted, less favorable sibling, `issueMigration` ([line 842](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L842)) evicts the sibling with `Evicted` reason `FlavorMigration` (event `EvictedDueToFlavorMigration`), and the entry waits with reason `PendingMigration`.
13. **Admit.** `admit` runs (Phase 6).

### Phase 6: admit (assume, then the API update)

`admit` ([`pkg/scheduler/scheduler.go:1293`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1293)) does not make the Workload `Admitted` in all cases. It does these steps:

1. It builds `kueue.Admission` with the ClusterQueue and `Assignment.ToAPI` (the PodSetAssignments).
2. `assumeWorkload` ([line 1425](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1425)) applies `prepareWorkload` to a copy and adds the copy to the cache (`AddOrUpdateWorkload`). A second pass uses `UpdateWorkloadIfUnchanged` instead. The entry status becomes `assumed`. With AFS, it pushes the entry penalty ([AFS entry penalties are pushed only where they will be settled](#afs-entry-penalties-are-pushed-only-where-they-will-be-settled-pr-13844)).
3. `prepareWorkload` ([line 1417](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1417)) calls `workload.SetQuotaReservation` (`status.admission` and `QuotaReserved=True`). If the Workload already has all the required AdmissionChecks `Ready`, it also sets `Admitted=True`. Else the [admission-check](admission-check.md) controllers and the Workload controller set `Admitted` later.
4. `admissionRoutineWrapper.Run` writes the status **in a new goroutine**: `patchWorkloadAdmission` ([line 1362](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1362)) calls `workloadpatching.PatchAdmissionStatus`. `admit` returns `nil` before the write completes. A first pass uses retry on conflict and a loose apply. A second pass sends the `resourceVersion` (strict patch, no retry).
5. If the write succeeds, the goroutine satisfies the preemption expectation of the Workload, records the metrics and the `QuotaReserved` and `Admitted` events, and logs `Saved Workload admission status`. For an elastic job it then finishes the old WorkloadSlice with `replaceWorkloadSlice`.
6. If the write fails, the goroutine rolls back the cache. A first pass (or NotFound) uses `Cache.DeleteWorkloadIfUnchanged`, and a second pass uses `UpdateWorkloadIfUnchanged`. Then it removes the AFS entry penalty and calls `requeueAndUpdate`. See [Admission write errors keep a committed admission in the cache (pr-17041)](#admission-write-errors-keep-a-committed-admission-in-the-cache-pr-17041).

The job integration unsuspends the Job only after `Admitted=True` ([admission](admission.md)).

Details from PRs:

- **WorkloadSlice replacement after the admission write (PR #11195, fixes #9015).** The scheduler finishes the *old* slice only after `PatchAdmissionStatus` of the new slice succeeds. If it finished the old slice first and the new slice failed to admit, the job kept running unsuspended with no admitted slice that holds quota, so quota leaked. pr-16521 (no behaviour change; backports pr-16541/0.19, pr-16542/0.20) inlined the wrapper `replaceOldWorkloadSlice`. A failure only logs, and the job reconciler does the recovery. See [elastic-jobs](elastic-jobs.md).
- **Second-pass writes are fenced (TAS).** For a second pass (failed-node replacement, delayed topology assignment), the write carries the `resourceVersion` of the entry, and the assume uses `Cache.UpdateWorkloadIfUnchanged`. On Conflict the scheduler keeps the reservation, emits an `OutdatedScheduleCycle` warning event and requeues the second pass. First-pass writes do not change (#15761; backports pr-16858/0.20, pr-16859/0.19; v0.20.1). See [topology-aware-scheduling](topology-aware-scheduling.md).

### Phase 7: requeue what was not admitted

After the loop, `finishEntry` ([`pkg/scheduler/scheduler.go:493`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L493)) looks at each entry, the refilled entries and the inadmissible entries. An `assumed` or `evicted` entry needs nothing more. All other entries go to `requeueAndUpdate` ([line 1546](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1546)):

1. A nominated entry with no reason gets `FailedAfterNomination`.
2. `QueueSecondPassIfNeeded` returns a second-pass Workload to the second-pass queue, with a `SecondPassFailed` event.
3. `Manager.RequeueWorkload` ([`pkg/cache/queue/manager.go:840`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/manager.go#L840)) puts the Workload back. `ClusterQueue.RequeueIfNotPresent` ([`pkg/cache/queue/cluster_queue.go:851`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L851)) decides if the requeue is "immediate" (back to the heap) or not (to `inadmissibleWorkloads`). See the table on [queueing-strategy](queueing-strategy.md#what-happens-to-a-head-that-is-not-admitted).
4. If the Workload was requeued, has a `retryAt` and has reason `NoFit`, `PreemptionNoCandidates` or generic, it arms a timed retry (`qcache.NotifyRetryInadmissibleAfter`).
5. For a `notNominated`, `skipped` or `preemptionGated` entry, it writes `QuotaReserved=False` with the reason and message, updates `resourceRequests`, and records a Warning event with the same reason. A `preemptionGated` entry also gets the `BlockedOnPreemptionGates` condition.

Both Warning events (`SecondPassFailed` and the event with the condition reason) pass the truncated message as an argument to the fixed format `"%s"`. Before PR #21405, the message itself was the format string, so a literal `%s` in it showed as `%!s(MISSING)` in the event.[^pkg-scheduler-scheduler.go-requeueevents-354e][^pr-21405]

Known limitation: other `Eventf` calls on main still use a dynamic message as the format string, with no arguments. In `scheduler.go` these are the `ZeroCountFlavorFallback`, `QuotaReserved` and `Replaced` (old WorkloadSlice) events[^pkg-scheduler-scheduler.go-eventf-354e]. In `workload/evict.go`, the eviction event of `reportEvictedWorkload` does the same[^pkg-workload-evict.go-eventf-354e]. A `%` in such a message (for example in an object name or a flavor message) is misformatted. PR #21481 proposes a fix with the fixed format `"%s"`[^pr-21481].

Requeue reasons that the scheduler sets: `NoFit`, `PreemptionNoCandidates`, `PreemptionGated`, `PendingPreemption`, `PreemptionFailed`, `PendingMigration`, `NamespaceMismatch`, `FailedAfterNomination`, `SnapshotFailed`, `DeferredMidCycle`, and the generic reason `""` ([`pkg/cache/queue/cluster_queue.go:58`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L58-L72)).

`deferRefilledEntry` sets `DeferredMidCycle` for a refilled entry that is not `Fit`. A BestEffortFIFO ClusterQueue requeues this reason immediately. The reason does not clear the preemptor record of the ClusterQueue, because the deferral did not evaluate the Workload (PR #19934)[^pkg-cache-queue-cluster_queue.go-deferredmidcycle-354e][^pkg-scheduler-scheduler.go-deferrefilledentry-354e].

A preemption-gated entry writes `QuotaReserved=False` with reason `PreemptionGated` (not `AdmissionGated`, which the Workload controller rewrote to `PendingEvaluation`). Its `QuotaReserved` and `resourceRequests` updates are no longer dropped when `BlockedOnPreemptionGates` is already set ([preemption: Preemption-gated Workloads report `PreemptionGated` (pr-16627)](preemption.md#preemption-gated-workloads-report-preemptiongated-pr-16627)).

**Scheduling-equivalence bulk requeue.** With the `SchedulingEquivalenceHashing` gate (**Beta, default on, since v0.18**, [PR #11097](https://github.com/kubernetes-sigs/kueue/pull/11097)), a Workload that goes to the inadmissible set takes the other Workloads with the same `SchedulingHash` with it. This applies only in `BestEffortFIFO` ClusterQueues. v0.18 limits it to two requeue reasons: `NoFit` and `PreemptionNoCandidates`. The earlier broad `!immediate` condition also bulk-moved `NamespaceMismatch` and `PreemptionGated` Workloads. That was wrong: it mixed namespace-mismatched Workloads and broke MultiKueue per-item processing ([issue #10005](https://github.com/kubernetes-sigs/kueue/issues/10005)). Side effect: a single Workload that needs about 100% of the quota of a ClusterQueue now waits for the requeue batch (about 1 s) or a capacity event, so its time to admission is longer.[^pkg-scheduler-scheduler.go]

### Speed signal

`schedule` returns `KeepGoing` if at least one entry ended `assumed` or `evicted`, and `SlowDown` otherwise. It also returns `SlowDown` after a snapshot error. `UntilWithBackoff` ([`pkg/util/wait/backoff.go:63`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/wait/backoff.go#L63)) runs the next cycle at once after `KeepGoing`. After `SlowDown` it waits with an exponential backoff from 1 ms (`initialBackoff`) to 10 ms (`maxBackoff`)[^pkg-util-wait-backoff.go-8b79].

The loop does not wait for events. `Manager.Heads` blocks only when no active ClusterQueue has a Workload in its heap. These events move inadmissible Workloads back to the heaps, so that they get a head slot again: a Workload finishes, becomes inactive, is deleted, or goes back to pending (for example, after its eviction completes and the job reconciler clears its quota reservation), the priority or the reclaimable Pods of an admitted Workload change, an elastic Workload scales down, ClusterQueue or Cohort quota changes, a ResourceFlavor or Topology changes, a LimitRange or PreemptionConfig changes, the backoff of a Workload expires, or a timed retry (`retryAt`) fires.

The write of `Evicted=True` alone does not move the inadmissible Workloads. The eviction of an admitted Workload is an update from admitted to admitted, and `handleUpdate` puts it in the `default` case. Only the transitions above call `QueueAssociatedInadmissibleWorkloadsAfter`[^pkg-controller-core-workload_controller.go-handleupdate-354e].

### Inadmissible-workload requeue guard

`Manager.RequeueWorkload` is called from many places (eviction, condition flips, finished-cleanup). It must refuse to enqueue Workloads that have already become inadmissible — specifically, anything where `workload.IsAdmissible(&w)` is false. On main, `IsAdmissible` is false when the Workload has a deletion timestamp (since PR #21023), has an admission gate, is finished, is inactive, has a quota reservation, is on hold, or has `WaitingForReplacementPods=True`[^pkg-workload-workload.go-isadmissible-354e]. `IsAdmissible` does not check the owner of the Workload. Without this guard, a Workload that is concurrently marked Finished can be re-added to the queue and then keep winning the fair-sharing tournament in subsequent cycles, blocking other Workloads from making progress (the scheduler skips it once it sees the Finished condition, but the head-slot is consumed). [PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014) tightens `RequeueWorkload` to drop inadmissible Workloads. Part of [issue #10901](https://github.com/kubernetes-sigs/kueue/issues/10901).

The same issue motivated the [failure-recovery](failure-recovery.md)-related FG **`FinishOrphanedWorkloads`** to be downgraded to Alpha in [PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010) (release note: "Fix the bug that Kueue may mark workloads as finished immediately after their creation, which could result in blocking the queues by such a workload"). The root cause is that `workload_controller` queries owners via `PartialObjectMetadata`, which has its own informer separate from the structured per-kind informer used by the JobReconciler — the JobReconciler can already see the JobSet and create the Workload before the metadata informer has caught up, so the workload controller sees an absent owner and finishes the Workload as orphaned. The structural fix landed in [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296) (`ReconcileGenericJob` only *finishes* an orphaned Workload under the proper conditions instead of finishing it right after owner creation), and the gate was re-graduated to **Beta, default-on at v0.18** as part of the same PR. See [workload-garbage-collection](workload-garbage-collection.md) and [feature-gates](feature-gates.md).

### Admitted workloads must leave `preemptionExpectations`

When the scheduler issues preemptions for a workload, it records the targets in an in-memory `preemptionExpectations` map and refuses to re-issue the same preemption until it has *observed* the eviction (this is what produces the "Preemption already issued, waiting for observation" head-of-line behaviour). Because admission is asynchronous (Phase 6), a subtle race exists ([issue #11480](https://github.com/kubernetes-sigs/kueue/issues/11480)): the admission patch for a lower-priority workload `wl1` is written with Server-Side Apply and **omits** the `Evicted` condition, so a lagging admission goroutine from an earlier cycle could overwrite a concurrent eviction of `wl1` triggered by a higher-priority `wl2`. A first-pass admission write uses a loose apply with retry on conflict[^pkg-scheduler-scheduler.go-patchadmission-8b79]. The issue describes two scenarios[^issue-11480]:

- **Stuck preemption / head-of-line blocking** (scenario 1) — `wl1` keeps its quota reservation, `wl2`'s eviction is never observed in `preemptionExpectations`, so `wl2` waits indefinitely and the ClusterQueue stops admitting entirely. The issue author observed this scenario in production. [PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502) fixed it on main (cherry-picks [PR #11648](https://github.com/kubernetes-sigs/kueue/pull/11648)/0.17, [PR #11647](https://github.com/kubernetes-sigs/kueue/pull/11647)/0.16).
- **Quota oversubscription** (scenario 2) — the late admission write lands after the eviction and admits an already-evicted workload with no quota check. The issue author reproduced this scenario, but did not observe it in production. PR #11502 does not fix it. The fix only clears the preemption expectation. Nothing on main stops a late first-pass admission write after an eviction[^pkg-scheduler-scheduler.go-patchadmission-8b79]. [PR #19291](https://github.com/kubernetes-sigs/kueue/pull/19291) proposes strict first-pass admission writes. It is not confirmed that this closes scenario 2.

The fix clears the preemption expectation of a Workload when its admission patch (the quota reservation) succeeds. It does not wait for `Admitted`: with AdmissionChecks, the clear happens before the Workload is `Admitted`. If the patch returns an error, the expectation stays, also when the API server committed the patch (for example, a timeout)[^pkg-scheduler-scheduler.go-satisfy-8b79]. Other places also clear the expectation: `Preemptor.IssuePreemptions` (the target is already evicted, the eviction write fails, or the target has no quota reservation)[^pkg-scheduler-preemption-preemption.go-issue-8b79], `Manager` when it pushes the Workload to a queue, and `WorkloadReconciler.handleDelete`. A `scheduler.WithPreemptionExpectations(...)` option passes the store to the scheduler. See [preemption](preemption.md).

## FlavorAssigner

The `flavorassigner.FlavorAssigner` runs in Phase 3, and again when Phase 5 computes an assignment again. It groups the PodSets (PodSets with the same `podset-group-name` are one group) and, for each group and each resource, picks a [resource-flavor](resource-flavor.md) from the ResourceGroup of the [cluster-queue](cluster-queue.md) that covers the resource. TAS placement and preemption targets are not part of `AssignFlavors`: the planner adds them (Phase 3).

### Assignment modes

`FlavorAssignmentMode` ([`pkg/scheduler/flavorassigner/assignment.go:644`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/assignment.go#L644)) has four values, from the worst to the best:

| Mode | Meaning | Who sets it |
|---|---|---|
| `NoFit` | The Workload cannot fit, also with preemption. Or it must preempt while it borrows, and the policy does not allow that. | `FlavorAssigner` |
| `Preempt` | The quota allows the Workload, if Kueue preempts other Workloads. The policy can still find no candidates. | `FlavorAssigner` |
| `DeferredFit` | The Workload fits, but it must wait in this cycle, for example for preemptions that an earlier entry issued, or for Pods of released TAS reservations. | The scheduler (`updateAssignmentIfNeeded`, `tryDeferFailedTASReplacement`) and `nativePlanner` (residual TAS Pods) |
| `Fit` | The Workload fits in unused quota without preemption. It can borrow. | `FlavorAssigner` |

`Assignment.RepresentativeMode()` is the worst mode of all PodSets, unless the scheduler sets the mode directly with `SetRepresentativeMode`[^pkg-scheduler-flavorassigner-assignment.go].

Inside the assigner, a finer `granularMode` keeps the preemption mode (`noFit`, `noPreemptionCandidates`, `preempt`, `reclaim`, `fit`) and the borrowing level (0 means no borrowing; a higher value means quota from a Cohort higher in the tree). `fitsResourceQuota` ([`pkg/scheduler/flavorassigner/flavorassigner.go:1333`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L1333)) computes it for one flavor and resource:

1. If the request goes above the maximum capacity of the ClusterQueue and its Cohorts, the result is `noFit`.
2. If the request fits in `Available` (unused nominal quota plus what the Cohort can lend), the result is `fit` with the borrowing level.
3. Else, if the request fits in the nominal quota, or the hierarchy allows reclaim, or `canPreemptWhileBorrowing()` is true, the preemption oracle simulates preemption (`SimulatePreemption`) and gives `preempt`, `reclaim` or `noPreemptionCandidates`.
4. Else, if `withinClusterQueue` is not `Never`, the oracle simulates preemption inside the ClusterQueue. The result is a preempt mode only if it finds candidates.
5. Else the result is `noFit`.

### Flavor scoring

`findFlavorForPodSets` ([`pkg/scheduler/flavorassigner/flavorassigner.go:874`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L874)) walks the flavors of the ResourceGroup in the order of `resourceGroups[*].flavors`. It skips a flavor that the scan state marks as tried, or whose taints, node labels or `NominationMapping` do not match. For each other flavor it evaluates all the resources of the group, and keeps the worst preemption mode and the deepest borrowing level.

With the `FlavorFungibility` gate (Beta, on by default since v0.5), `updateBestAssignment` stops at the first flavor for which `shouldTryNextFlavor` ([line 1240](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L1240)) is false. It is true in these cases:

- The mode is `noFit` or `noPreemptionCandidates`.
- The flavor needs preemption, and `whenCanPreempt` is `TryNextFlavor` (the default).
- The flavor needs borrowing, and `whenCanBorrow` is `TryNextFlavor`. The default `whenCanBorrow` is `MayStopSearch`.

If the scan reaches the end, the best flavor by `isPreferred` wins. So with the defaults, the scan stops at the first flavor that fits (also with borrowing), and it uses the best preempt flavor only if no flavor fits[^apis-kueue-v1beta2-clusterqueue_types.go][^pkg-scheduler-flavorassigner-flavorassigner.go].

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

**Known problems with StrictFIFO heads.** A StrictFIFO ClusterQueue requeues its head immediately for each reason except `NamespaceMismatch` ([cluster_queue.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/cluster_queue.go#L851-L855)). Thus, the head is evaluated again in each cycle, also after an ordinary `NoFit`.
- With `FlavorFungibilityPreserveScanProgress` on, `IsOutdated` returns `false` for state from the current or the preceding cycle before it compares `AllocatableResourceGeneration` ([flavor_scan_state.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/workload/flavor_scan_state.go#L81-L101)). `markSkipped` keeps the state. A StrictFIFO head that is evaluated in each cycle therefore always has state that is one cycle old. [Issue #20868](https://github.com/kubernetes-sigs/kueue/issues/20868) reports a head on v0.20.7 that skipped its first flavor for more than 3 hours, with free quota on that flavor; a controller restart cleared the in-memory state. The `QuotaReserved` message named only the second flavor. The reporter's workaround is to set `FlavorFungibilityPreserveScanProgress: false`. A contributor reproduced the skip of a tried flavor after an attempt that ends in `NoFit`, but not the indefinite part ([comment](https://github.com/kubernetes-sigs/kueue/issues/20868#issuecomment-7573452476)). [PR #20882](https://github.com/kubernetes-sigs/kueue/pull/20882) proposes a fix[^issue-20868].
- [Issue #18521](https://github.com/kubernetes-sigs/kueue/issues/18521) reports that a StrictFIFO head with an unchanged `NoFit` goes back to the active heap and is evaluated again about every 10 ms (the global backoff cap). Each attempt can record the same `Pending` event. A BestEffortFIFO queue moves such a Workload to the inadmissible stage after one attempt. [PR #18522](https://github.com/kubernetes-sigs/kueue/pull/18522) proposes a fix[^issue-18521].
- **Requeue backoff when a queue is added (issue-18653, fixed by pr-18654).** `ClusterQueue.AddFromLocalQueue` calls `backoffWaitingTimeExpired` for each Workload of the LocalQueue. If the backoff did not expire, it puts the Workload in the inadmissible set, unless the ClusterQueue already tracks it. Only a Workload whose backoff expired goes to the active heap with `PushActiveIfNotPresent`[^pkg-cache-queue-cluster_queue.go-addfromlq-bb9d][^pr-18654]. History: before PR #18654, `AddFromLocalQueue` did not check `status.requeueState.requeueAt`[^pkg-cache-queue-cluster_queue.go-addfromlq-a3b8]. `PushOrUpdate` checks the backoff only for Workloads that are not in the heap yet, so a later event did not correct it. Thus, after a restart of kueue-controller-manager, a Workload evicted for `PodsReadyTimeout` could be admitted again before its `requeueAt`. The reporter saw a re-admission 8 minutes early[^issue-18653].
- [Issue #13974](https://github.com/kubernetes-sigs/kueue/issues/13974) asked to replace the index-based scan state with an explicit model. It was closed as mostly done: the tried set (above) replaced the index[^issue-13974].

### PodSet groups are keyed by name, not position (pr-16658, fixes issue-16661)

PodSets that share a `podset-group-name` are assigned together. When group members are **non-adjacent** in the spec, admission/group order differs from spec order, and several flavor-assignment paths still paired PodSets by position, so (a) scan state was resumed for the wrong PodSet, leaving a Workload pending although an assignment fit, and (b) the TAS second pass used the wrong PodSet data and reordered the admission, so the webhook rejected every retry. The fix maps reordered PodSets back to spec indexes through `podset.SpecIndexes` and keys groups with `tas.GroupKeyForPodSet`, which prefixes the key (`group/` + group name, or `podset/` + PodSet name); the old scheme mixed decimal PodSet indexes and group names in one namespace, so a group named `"1"` collided with the ungrouped PodSet at index 1 and `orderedgroups.Insert` merged unrelated requests (issue-16661). Backports pr-16757 (0.20, v0.20.1) and pr-16760 (0.19, v0.19.8). Issue #16266 reported the remaining positional pairing; PR #17052 closed it, and the job start now matches PodSet admission info by name[^pr-16658][^issue-16661][^pkg-util-tas-tas.go]. TAS-side consequences are on [topology-aware-scheduling](topology-aware-scheduling.md).

### Preempt mode is also entered for `PreemptionConfig` ClusterQueues

`canPreemptWhileBorrowing()` is true if `borrowWithinCohort.policy != Never`, or fair sharing is on with `reclaimWithinCohort != Never`, **or** (Alpha `ConfigurablePreemptions`) the CQ references a `PreemptionConfig`. See [configurable-preemptions](configurable-preemptions.md).

### Second-pass seeding (multi-resource workloads)

A Workload that already holds a quota reservation can take a second scheduling pass (delayed topology assignment, or TAS failed-node replacement). With `TopologyAwareScheduling` on, `newPodSetAssignment` seeds each PodSet assignment of that pass with the flavors that the Workload already reserved, in mode `Fit`[^pkg-scheduler-flavorassigner-flavorassigner.go-newpodsetassignment-a3b8]. The seed loop must copy **every** preexisting flavor for each PodSet — copying only the first one (the original behaviour) leaves the remaining resources unassigned, and they fall through to `fitsResourceQuota`, which double-counts the workload's own first-pass reservation. The result was that a multi-resource workload (e.g. CPU + memory) could fail second-pass admission for a resource it had already correctly reserved. Fixed in [PR #11005](https://github.com/kubernetes-sigs/kueue/pull/11005) (Fixes #9048); the TAS scheduler test harness was updated to seed reserved-but-not-admitted workloads into `cqCache` so the regression is observable in unit tests. See [topology-aware-scheduling: Multi-resource second-pass double-counting](topology-aware-scheduling.md#multi-resource-second-pass-double-counting).

## Quota tiers

For one flavor and resource, the assigner compares the request with three amounts, in this order:

1. **Nominal quota**: the quota that the ClusterQueue owns. A fit here is `Fit` with borrowing level 0.
2. **Borrowable quota**: unused quota that the [cohort](cohort.md) tree can lend, within `borrowingLimit` and the `lendingLimit` of the lenders. A fit here is `Fit` with a borrowing level above 0.
3. **Quota that preemption can free**: quota that other Workloads use. The preemption policies of the ClusterQueue (`withinClusterQueue`, `reclaimWithinCohort`, `borrowWithinCohort`) or fair sharing decide which Workloads are candidates. If the simulation finds candidates, the mode is `Preempt`.

If none of these is possible, the mode is `NoFit`. See [borrowing-and-lending](borrowing-and-lending.md) and [preemption](preemption.md).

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

Release note: "Scheduler: Fixed a bug where a PodSet total past the largest Quantity was stored in `resourceUsage` as MaxInt64...". Main merged 2026-10-23. Backports pr-17665 (release-0.20) and pr-17685 (release-0.19) merged 2026-10-23, after v0.20.3 / v0.19.10. They shipped in v0.20.4 (#17665) and v0.19.11 (#17685)[^pr-17195][^pr-17665][^pr-17685][^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8].

## `Admitted` event reports the real reservation wait time (pr-15829)

The `Admitted` event ("Admitted by ClusterQueue X, wait time since reservation was Ns") used to hardcode `0s`. It now computes `workload.QuotaReservedWaitTime`, the time since the `QuotaReserved` condition's `LastTransitionTime` (0 when the condition is missing). The admission-check metric behaviour is unchanged. This matters for Workloads that wait on [admission-check](admission-check.md)s between reservation and admission; the "Quota reserved ... wait time since queued" event is the separate queue-side number.

## AFS entry penalties are pushed only where they will be settled (pr-13844)

When a Workload is assumed, the scheduler pushes an [admission-fair-sharing](admission-fair-sharing.md) entry penalty for its LocalQueue and takes it back if the admission patch fails. `shouldApplyEntryPenalty(e)` now gates **both** the push and the rollback, so they always pair up. It returns true only if AFS is enabled, the ClusterQueue's `AdmissionScope.AdmissionMode` is `UsageBasedAdmissionFairSharing` (other CQs never settle a penalty, so it would inflate the LocalQueue's usage until restart and also defeat the LocalQueue reconciler's sampling-interval short-circuit), and the Workload does **not** already hold a quota reservation (a second pass for delayed topology or node replacement re-assumes an already-reserved Workload; one reservation contributes at most one push). Fixes #13495; backports pr-13851/0.19, pr-13853/0.18; v0.20.0[^pr-13844][^pkg-scheduler-scheduler.go]. Tests: `TestShouldApplyEntryPenalty`, `TestSecondPassDoesNotRepushEntryPenalty`, `TestFailedAdmissionWriteRemovesEntryPenalty`.

## Preemption target selection uses the assignment

Preemption target selection (`GetTargetsWithStrategy` -> `getTargets`; the public `GetTargets` was removed by pr-16537) sizes the preemptor from the flavor assignment (assigned PodSet counts and `pods` quota), not from the raw spec; see [preemption: Target selection sizes the preemptor from the assignment (v0.20, cherry-picked to 0.19/0.18)](preemption.md#target-selection-sizes-the-preemptor-from-the-assignment-v020-cherry-picked-to-019018).

## Inflight (popped) Workloads are tracked per Workload

`Manager.Heads` pops heads before the snapshot; the queue now records each popped Workload in an `inflight` map keyed by `workload.Reference` instead of a single slot per ClusterQueue (pr-15844). This lets the fair-sharing refill (issue-14596) pop more than one head of a ClusterQueue in one cycle: with the Alpha `FairSharingRefill` gate, `Manager.PopFrom` checks out the next Workload mid-cycle (Phase 4). The budget of 8 is a constant; `scheduler/refill.go` has a `TODO(#14190)` to make it configurable[^pkg-scheduler-refill.go-a3b8]. Inflight cleanup still happens inside `RequeueWorkload` ([cache-architecture: `RequeueWorkload` owns the inflight cleanup](cache-architecture.md#requeueworkload-owns-the-inflight-cleanup)).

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

[Issue #14681](https://github.com/kubernetes-sigs/kueue/issues/14681) asked for consistent preemptor state between the queue snapshot and second-pass scheduling. [PR #14815](https://github.com/kubernetes-sigs/kueue/pull/14815) closed it: `Manager.heads` now builds the heads of the second-pass queue and of the ClusterQueues with the same `newHead`, so both get `IsPreemptor`[^pkg-cache-queue-manager.go].

## Recompute an assignment when preemption targets overlap

The overlap check of Phase 5 (item 8) used to mark an entry `skipped` when its nomination-time preemption targets overlapped targets already claimed earlier in the same cycle. On a busy cluster a large "hero" Workload collided with earlier entries every cycle and never got scheduled (#13320). Under the **Beta** `RecomputeAssignmentUponPreemptionTargetsOverlap` gate the scheduler instead **recomputes** the assignment against the already-updated snapshot (Phase 5, item 2) ([PR #14246](https://github.com/kubernetes-sigs/kueue/pull/14246), [PR #14248](https://github.com/kubernetes-sigs/kueue/pull/14248); original #13863). The TAS-specific counterpart is `TASRecomputeAssignmentWithinSchedulingCycle`, which now requires `TopologyAwareScheduling` to be enabled ([PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256)).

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

Related known gap: equivalence hashing interacts badly with `UsageBasedAdmissionFairSharing` ([issue #14231](https://github.com/kubernetes-sigs/kueue/issues/14231)). History: [issue #14604](https://github.com/kubernetes-sigs/kueue/issues/14604) reported that the hash was computed again on requeue. [PR #14958](https://github.com/kubernetes-sigs/kueue/pull/14958) closed it: `Info.Update` reuses the hash when the UID, the `resourceVersion` and the effective requests do not change.

**The replaced slice is part of the hash (pr-17161).** With `ElasticJobsViaWorkloadSlices` on, `computeSchedulingHash` adds `shape["replacementFor"]` from the annotation `kueue.x-k8s.io/workload-slice-replacement-for`, so a replacement slice is not treated as equivalent to an unrelated Workload of the same shape. It still returns a normal hash, not `SchedulingHashUnknown`. The PR description's `SchedulingHashUnknown` variant was reverted before merge because it broke `MatchesSchedulingShape` under `FlavorFungibilityPreserveScanProgress`. The `WorkloadSliceReplacementForAnnotation` constant moved to `pkg/constants`. Backports pr-17682 / pr-17688 shipped in v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8][^pkg-workload-workload.go][^pkg-constants-constants.go][^pr-17161]. Related: for a slice replacement the flavor assigner first credits the quota freed by shrinking PodSets (`groupShrinkingQuotaDeltas`, pr-16662; shipped v0.20.3 #17561 / v0.19.10 #17580). Details on [elastic-jobs](elastic-jobs.md).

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

The full list is on [debugging-guide: Step 4: Check Kueue manager logs](debugging-guide.md#step-4-check-kueue-manager-logs). Release note: ACTION REQUIRED for dashboards and log queries; keep per-Workload scheduler messages with `-v=3`. Main merged 2026-10-27. Backports pr-17835 (release-0.20) and pr-17839 (release-0.19) merged 2026-10-27 and shipped in v0.20.4 and v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8][^pr-17746][^pr-17835][^pr-17839][^pkg-scheduler-scheduler.go].

## Workload-aware scheduling (`SchedulerLibraryIntegration`, Alpha)

The full description is on [workload-aware-scheduling](workload-aware-scheduling.md).


Two pieces have shipped behind the Alpha, off-by-default `SchedulerLibraryIntegration` gate:

- Kueue stops filtering unready / `spec.unschedulable` nodes when building the TAS node cache and lets the scheduler library apply those checks ([PR #14203](https://github.com/kubernetes-sigs/kueue/pull/14203), [PR #14613](https://github.com/kubernetes-sigs/kueue/pull/14613)).
- Every Pod created by a Kueue-managed job is annotated `kueue.x-k8s.io/workload` with its Workload name, so preemption decisions can be mapped onto concrete Pods in the library's cluster cache ([PR #14551](https://github.com/kubernetes-sigs/kueue/pull/14551), [PR #14796](https://github.com/kubernetes-sigs/kueue/pull/14796)). Previously only `TopologyAwareScheduling` set this annotation. The name is resolved in order: explicit workload annotation → prebuilt-workload → pod group → workload slice.

### TAS-related scheduler changes in this batch (details on [topology-aware-scheduling](topology-aware-scheduling.md))

- The cycle-local `released` set (Workloads whose elastic-predecessor usage was already released in this cycle) is now on `ClusterQueueSnapshot`, not `Snapshot` (pr-17460)[^pkg-cache-scheduler-clusterqueue_snapshot.go].
- When several PodSets fail TAS placement, the reported PodSet is chosen deterministically, in alphabetical order (`TASAssignmentsResult.Failure()`, pr-17579). `TopologyPlacementFailed` is set through `assignment.ResolvePodSetFailure` even when another PodSet needs preemption (pr-17398).
- With `SchedulerLibraryIntegration` (Alpha), `UntrackPod` returns the node name, which feeds the `notifyFreedNode` requeue in `pkg/controller/tas/pod_usage_controller.go`, so a terminating Pod moves inadmissible Workloads back to the heap (pr-17581; shipped in v0.20.3 as #17608).
- pr-17419 made the Workload webhook reject a new or changed `topologyRequest.preferred` while `SchedulerLibraryDeepIntegration` (Alpha) is on. PR #19154 removed that check. Now a ClusterQueue that uses the WAS planner reports an assignment error for a preferred topology, and a `KueueNative` ClusterQueue admits the Workload[^pr-19154].

## Flavor mode aggregation keeps preemption and borrowing separately (v0.21 main)

`findFlavorForPodSets` summarised a flavor's resources by keeping the "worst" mode via `isPreferred`, but `isPreferred` is the ranking used to compare *different flavors*. When one resource needs borrowing and another needs preemption in the same flavor, one requirement was lost: under `flavorFungibility.preference: PreemptionOverBorrowing` the flavor reported `Fit`, no victims were selected and the Workload stayed pending forever (cpu borrowed, memory needing preemption). Under the default `BorrowingOverPreemption` the merge lost information the other way (cpu `{preempt,0}` + memory `{fit,1}` became `{preempt,0}`), so with `whenCanBorrow: TryNextFlavor` + `whenCanPreempt: MayStopSearch` the scan stopped instead of moving on to a flavor that fits. A flavor now keeps two independent values: the worst preemption mode and the deepest borrowing level across its resources; `isPreferred` still orders flavors (`RepresentativeMode()` is `Preempt` in the mixed case)[^pr-18823] (fixes [issue #18801](https://github.com/kubernetes-sigs/kueue/issues/18801)).

## Flavor assignment must not write into Workload tolerations

The taint check used `append(podSpec.Tolerations, flavor.Spec.Tolerations...)`; with spare capacity this wrote into the Workload's backing array, which is shared with the informer cache. It now uses `slices.Concat`. No user-visible effect today, but `TestAssignFlavors` asserts `AssignFlavors` never mutates PodSet tolerations[^pr-17962].

## Deleted Workloads during a cycle are not errors

If a pending Workload is deleted while the cycle holds it (e.g. its gated Pod was deleted), the status update returns NotFound. `requeueAndUpdate` logs at V(3) and returns without recording a Warning event; `waitForPodsReadyIfNeeded` logs at V(3). Other errors still log at error level. The NotFound path in preemption is out of scope[^pr-18750].

## Timed requeue for preemption with no candidates yet

When candidate evaluation finds no eligible victims but skipped candidates may become eligible at a known time (time-based `PreemptionConfig` filters), the scheduler arms a delayed inadmissible retry: `Preemptor.TakeRetryAt()` accumulates the earliest retry timestamp across exhausted strategies (including `PreemptionOracle` flavor probes, `nativePlanner`, `wasPlanner`), and `Scheduler.requeueAndUpdate` calls the package function `qcache.NotifyRetryInadmissibleAfter` (`AddAfter(max(delay, batchPeriod))` on the inadmissible requeuer) when the entry is requeued with `PreemptionNoCandidates`, `NoFit` or the generic reason. The timestamp is recorded only when all strategies are exhausted without the caller stopping early, so successful preemptions leave no stale value; `getAssignments` always drains it. Details in [configurable-preemptions](configurable-preemptions.md)[^pr-18271].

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
- [workload-aware-scheduling](workload-aware-scheduling.md) — the planners of the scheduler library integration.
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
[^pr-21405]: [PR #21405](https://github.com/kubernetes-sigs/kueue/pull/21405)
[^pkg-util-wait-backoff.go-8b79]: [`pkg/util/wait/backoff.go#L60-L115`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/util/wait/backoff.go#L60-L115)
[^issue-11480]: [Issue #11480](https://github.com/kubernetes-sigs/kueue/issues/11480)
[^pkg-scheduler-scheduler.go-patchadmission-8b79]: [`pkg/scheduler/scheduler.go` (`patchWorkloadAdmission`)](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L1372-L1404)
[^pkg-scheduler-scheduler.go-satisfy-8b79]: [`pkg/scheduler/scheduler.go` (`admit`)](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L1317-L1339)
[^pkg-scheduler-preemption-preemption.go-issue-8b79]: [`pkg/scheduler/preemption/preemption.go` (`IssuePreemptions`)](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/preemption.go#L563-L608)
[^pr-9697]: [PR #9697](https://github.com/kubernetes-sigs/kueue/pull/9697)
[^pkg-scheduler-scheduler.go-eventf-354e]: [`pkg/scheduler/scheduler.go#L1337-L1714`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1337-L1714)
[^pkg-workload-evict.go-eventf-354e]: [`pkg/workload/evict.go#L375`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/evict.go#L375)
[^pr-21481]: [PR #21481](https://github.com/kubernetes-sigs/kueue/pull/21481)
[^pkg-scheduler-scheduler.go-requeueevents-354e]: [`pkg/scheduler/scheduler.go` L1578-L1613](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1578-L1613)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
[^pr-19167]: [PR #19167](https://github.com/kubernetes-sigs/kueue/pull/19167)
[^pr-18180]: [PR #18180](https://github.com/kubernetes-sigs/kueue/pull/18180)
[^apis-kueue-v1beta2-constants.go]: [`apis/kueue/v1beta2/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/constants.go)
[^pkg-scheduler-flavorassigner-assignment.go]: [`pkg/scheduler/flavorassigner/assignment.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/assignment.go)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/clusterqueue_types.go)
[^pr-19154]: [PR #19154](https://github.com/kubernetes-sigs/kueue/pull/19154)
[^pr-15263]: [PR #15263](https://github.com/kubernetes-sigs/kueue/pull/15263)
[^issue-20868]: [Issue #20868](https://github.com/kubernetes-sigs/kueue/issues/20868)
[^issue-18521]: [Issue #18521](https://github.com/kubernetes-sigs/kueue/issues/18521)
[^issue-13974]: [Issue #13974](https://github.com/kubernetes-sigs/kueue/issues/13974)
[^pkg-cache-queue-cluster_queue.go-addfromlq-a3b8]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L354-L374)
[^issue-18653]: [Issue #18653](https://github.com/kubernetes-sigs/kueue/issues/18653)
[^pr-18654]: [PR #18654](https://github.com/kubernetes-sigs/kueue/pull/18654)
[^pkg-cache-queue-cluster_queue.go-addfromlq-bb9d]: [`pkg/cache/queue/cluster_queue.go` (`AddFromLocalQueue`)](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/cache/queue/cluster_queue.go#L354-L382)
[^pkg-cache-scheduler-clusterqueue.go-determineplanner-a3b8]: [`pkg/cache/scheduler/clusterqueue.go` (`determinePlanner`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go#L266-L277)
[^pkg-scheduler-flavorassigner-flavorassigner.go-newpodsetassignment-a3b8]: [`pkg/scheduler/flavorassigner/flavorassigner.go` (`newPodSetAssignment`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L409-L451)
[^pkg-scheduler-refill.go-a3b8]: [`pkg/scheduler/refill.go` (`defaultRefillBudget`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/refill.go#L32-L36)
[^CHANGELOG-CHANGELOG-0.20.md-a3b8]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.4)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md-a3b8]: [`CHANGELOG/CHANGELOG-0.19.md` (v0.19.11)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-controller-core-workload_controller.go-handleupdate-354e]: [`pkg/controller/core/workload_controller.go` (`handleUpdate`, `shouldRequeueInadmissibleWorkloads`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L1711-L1920)
[^pkg-cache-queue-cluster_queue.go-deferredmidcycle-354e]: [`pkg/cache/queue/cluster_queue.go` (`requeueIfNotPresent`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L576-L598)
[^pkg-scheduler-scheduler.go-deferrefilledentry-354e]: [`pkg/scheduler/scheduler.go` (`deferRefilledEntry`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L649-L666)
[^pkg-workload-workload.go-isadmissible-354e]: [`pkg/workload/workload.go` (`IsAdmissible`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go#L1391-L1394)
