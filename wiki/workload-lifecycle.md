---
type: Concept
title: Workload Lifecycle
description: The states of a Workload (pending, quota reserved, admitted, finished, evicted, requeued, deactivated), the conditions that mark them, the component that writes each condition, and what the Workload reconciler does on each event.
tags: [admission-and-scheduling]
sources:
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go
  - id: pkg-workload-evict.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/evict.go
  - id: pkg-workload-admissionchecks.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/admissionchecks.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/preemption.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/reconciler.go
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go
  - id: pkg-controller-core-core.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/core.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/features/kube_features.go#L1280
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:35:55Z" }
x-code-commit: "354e0027ed279b81d332a8688f1045f579cae25e"
---

# Workload Lifecycle

A [workload](workload.md) goes through a small set of states. Conditions in `status.conditions` mark each state. Several components write these conditions: the Kueue scheduler, the job reconciler of the integration, and the Workload reconciler. This page maps the states to the conditions and the writers. It also describes the Workload reconciler, `pkg/controller/core/workload_controller.go`. For the detail of each step, see [admission](admission.md), [preemption](preemption.md) and [wait-for-pods-ready](wait-for-pods-ready.md).

## The status string

`workload.Status` ([`pkg/workload/workload.go:95`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go#L95)) reduces the conditions to one of four strings. It examines them in this order[^pkg-workload-workload.go]:

| Status | Rule |
| :--- | :--- |
| `finished` | `Finished=True` |
| `admitted` | `Admitted=True` |
| `quotaReserved` | `QuotaReserved=True` |
| `pending` | all other cases |

The event handlers of the Workload reconciler compare the old and the new status string to decide how to update the cache and the queues. Eviction, requeueing and deactivation are not status strings. Other conditions and `spec.active` mark them.

## States

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Pending: job reconciler creates the Workload
    Pending --> QuotaReserved: scheduler sets QuotaReserved=True
    Pending --> Admitted: scheduler, when no AdmissionCheck applies
    QuotaReserved --> Admitted: Workload reconciler, all checks Ready
    QuotaReserved --> Evicted: Evicted=True
    Admitted --> Evicted: Evicted=True
    Evicted --> Pending: job reconciler stops the job and releases quota
    Admitted --> Finished: job reconciler sets Finished=True
    Finished --> [*]: Workload reconciler deletes it after afterFinished
```

In this diagram, "Evicted" means `Evicted=True` while `QuotaReserved=True`. After the release of the quota, `Evicted=True` stays on the pending Workload until the next quota reservation. `SetQuotaReservation` then sets `Evicted`, `Preempted` and `BlockedOnPreemptionGates` to `False`[^pkg-workload-workload.go].

| State | Conditions and fields | Meaning |
| :--- | :--- | :--- |
| Pending | `QuotaReserved` absent or `False`; the reason tells why (`WaitingForQuota`, `NoMatchingFlavor`, `Misconfigured`, `Suspended`, `AdmissionGated`, ...) | The Workload waits in the queue manager. See [unadmitted-workloads-observability](unadmitted-workloads-observability.md). |
| Quota reserved | `QuotaReserved=True`, `status.admission` set, `Admitted=False` | The quota is charged. The job is still suspended. AdmissionChecks or delayed TAS requests are not ready. |
| Admitted | `Admitted=True` | The job reconciler unsuspends the job. The PodsReady timers start. |
| Evicted | `Evicted=True` with a reason | Kueue takes the quota back. The job reconciler stops the job, then releases the reservation. |
| Requeued | `Requeued` condition | `Requeued=False` keeps a pending Workload out of the active heap. `Requeued=True` lets it compete again. |
| Deactivated | `spec.active: false` | Kueue evicts the Workload and does not requeue it. |
| Finished | `Finished=True` with `Succeeded`, `Failed`, `OutOfSync`, `OwnerNotFound`, `WorkloadSliceReplaced`, ... | Terminal. The quota is free. |

## Conditions and their writers

The condition types are in [`apis/kueue/v1beta2/workload_types.go:1029`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go#L1029)[^apis-kueue-v1beta2-workload_types.go].

| Condition | Set to `True` by | Set to `False` or cleared by |
| :--- | :--- | :--- |
| `QuotaReserved` | Scheduler, `prepareWorkload` → `SetQuotaReservation` ([`pkg/scheduler/scheduler.go:1437`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1437)) | Scheduler (reasons on a failed attempt); Workload reconciler (`markUnadmitted` for a missing or stopped queue, and other pending reasons with `UnadmittedWorkloadsObservability`, see step 11 below); job reconciler after an eviction (`ReleaseQuotaAfterEviction`) |
| `Admitted` | Scheduler, in the same write as the reservation when the Workload has all required checks; else the Workload reconciler, `syncAdmittedCondition` | `SyncAdmittedCondition`, which every release of the reservation calls |
| `Evicted` | Preemptor (`workload.Evict`, reason `Preempted`); Workload reconciler (`PodsReadyTimeout`, `AdmissionCheck`, `ClusterQueueStopped`, `LocalQueueStopped`, `Deactivated`); other controllers (for example `NodeFailures`) | `SetQuotaReservation` on the next reservation |
| `Preempted` | Preemptor, with the trigger as the reason | `SetQuotaReservation` |
| `Requeued` | Job reconciler at quota release, for `Preempted` and `NodeFailures` only; Workload reconciler after backoff, reactivation or a queue restart | Job reconciler at quota release, for all other eviction reasons, and for a Workload that one running Pod owns (gate `SkipReassignmentForPodOwnedWorkloads`); Workload reconciler at quota release for a Workload without an owner (the same eviction reasons), and when it rejects a DRA Workload (reason `Inadmissible`) |
| `PodsReady` | Job reconciler (`reconcilePodsReadyCondition`) | Job reconciler (`WaitForStart`, `WaitForRecovery`, `WaitForScheduling`) |
| `PodsScheduled` | Unscheduled Pods tracker (Alpha) | The same tracker |
| `DeactivationTarget` | Workload reconciler (maximum execution time, requeuing limit, rejected check); MultiKueue on a worker (`EvictedOnManagerCluster`) | Workload reconciler, when it evicts or consumes the target |
| `Finished` | Job reconciler: `reconcileFinishedJob` (`Succeeded`, `Failed`), `reconcileSuspendedJob` after a permanent start error (`FailedToStart`), `ensurePrebuiltWorkloadInSync` (`OutOfSync`); Workload reconciler for an orphan (`OwnerNotFound`); scheduler for a replaced slice (`replaceWorkloadSlice`); MultiKueue and ConcurrentAdmission mirror the remote or Variant result | Never cleared |

Sources: [^pkg-scheduler-scheduler.go][^pkg-scheduler-preemption-preemption.go][^pkg-workload-evict.go][^pkg-controller-jobframework-reconciler.go][^pkg-controller-core-workload_controller.go].

## Eviction and requeueing

Eviction has two steps, done by two components[^pkg-workload-evict.go][^pkg-controller-jobframework-reconciler.go]:

1. A component calls `workload.Evict` ([`pkg/workload/evict.go:158`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/evict.go#L158)). It sets `Evicted=True`, resets the AdmissionChecks to `Pending`, clears the cluster nomination, records the event `EvictedDueTo<Reason>` and increments the eviction metrics. The quota stays reserved.
2. The job reconciler stops the job. When no Pods are active, `clearAdmissionAfterEviction` ([`pkg/controller/jobframework/reconciler.go:976`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/reconciler.go#L976)) calls `ReleaseQuotaAfterEviction`. That function sets `QuotaReserved=False`, clears `status.admission` and sets `Requeued`.

`IsRequeuedOnEviction` ([`pkg/workload/evict.go:233`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/evict.go#L233)) returns `true` only for `Preempted` and `NodeFailures`. For these reasons, the Workload competes again at once. One exception applies in `clearAdmissionAfterEviction`: with the `SkipReassignmentForPodOwnedWorkloads` gate (Beta, on by default since 0.19), the job reconciler sets `Requeued=False` for a Workload that one Pod owns, when the Pod is not suspended. The Workload ends with its Pod[^pkg-controller-jobframework-reconciler.go][^pkg-features-kube_features.go]. For the other reasons, `Requeued=False` holds the Workload, and the Workload reconciler releases it later:

| Eviction reason | What sets `Requeued=True` |
| :--- | :--- |
| `PodsReadyTimeout` | Workload reconciler, `BackoffFinished`, after `requeueState.requeueAt`. The backoff is `backoffBaseSeconds * 2^(n-1)`, capped at `backoffMaxSeconds`. |
| `AdmissionCheck` (Retry) | Workload reconciler, `BackoffFinished`, after the retry time of the checks |
| `Deactivated...` | Workload reconciler, `Reactivated`, when `spec.active` becomes `true` again |
| `LocalQueueStopped`, `ClusterQueueStopped` | Workload reconciler, `LocalQueueRestarted` or `ClusterQueueRestarted`, when the stop policy returns to `None` |

The queue manager reads the condition in `backoffWaitingTimeExpired` ([`pkg/cache/queue/cluster_queue.go:499`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L499)). If `Requeued=False` or `requeueAt` is in the future, the Workload goes to the inadmissible list, not to the active heap[^pkg-cache-queue-cluster_queue.go]. A Workload without an owner has no job reconciler, so the Workload reconciler releases its quota itself (`reconcileEvictedWithoutOwner`).

## Deactivation

Deactivation sets `spec.active: false`. A user can do it. Kueue does it in two steps[^pkg-controller-core-workload_controller.go]:

1. A check sets the `DeactivationTarget` condition with a cause: `MaximumExecutionTimeExceeded`, `RequeuingLimitExceeded` (too many `PodsReadyTimeout` evictions), or `AdmissionCheck` (a check is `Rejected`).
2. On the next reconcile, `reconcileActive` patches `spec.active: false`. Then `reconcileInactive` evicts with reason `DeactivatedDueTo<Cause>` and removes `DeactivationTarget`.

`IsEvictedDueToDeactivationByKueue` matches the `DeactivatedDueTo` prefix. The `afterDeactivatedByKueue` retention policy uses it. See [workload-garbage-collection](workload-garbage-collection.md) and [workload-max-execution-time](workload-max-execution-time.md).

## The Workload reconciler

`NewWorkloadReconciler` gets the queue manager, the scheduler cache, an event recorder and the options from `core.SetupControllers`: the `waitForPodsReady` timeouts and backoff, the `afterFinished` retention, the role tracker, preemption expectations, custom labels, AFS, and the DRA mapper[^pkg-controller-core-core.go]. `SetupWithManager` ([`pkg/controller/core/workload_controller.go:2169`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L2169)) builds the controller[^pkg-controller-core-workload_controller.go]:

- The Workload source goes through `cache.TrackInitialSync`, so the scheduler waits until the handler processed the initial list.
- `NeedLeaderElection: false`: the event handlers run on every replica. `WithLeadingManager` makes `Reconcile` write only on the leader.
- Other watches: `LimitRange` and `RuntimeClass` (retry pending Workloads in the namespace), `ClusterQueue` and `LocalQueue` (reconcile their Workloads), a channel for DRA events, and, with `KueueDRAIntegration`, `DeviceClass` and `ResourceClaimTemplate`.

### Event handlers: keep the cache and the queues current

The handlers run before the request goes into the work queue. They update the in-memory state directly. `Reconcile` does not update it[^pkg-controller-core-workload_controller.go].

| Event | Handler | Action |
| :--- | :--- | :--- |
| Create | `handleCreate` ([`:1633`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L1633)) | A finished Workload goes to the finished set. An admissible Workload goes to the queue manager. All others go to the scheduler cache. DRA Workloads wait for `Reconcile`. |
| Update | `handleUpdate` ([`:1711`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L1711)) | Finished or inactive: remove from the queue and the cache, then requeue the inadmissible Workloads of the ClusterQueue. Pending to pending: update the queue entry, or remove it if the Workload is not admissible (for example, on hold, gated, inactive or deleted). Pending to reserved or admitted: move from the queue to the cache. Reserved or admitted to pending: remove from the cache, requeue at once if no backoff is left. Other updates: refresh the cache entry. |
| Delete | `handleDelete` ([`:1670`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L1670)) | Forget the Workload in the cache (also an assumed one) and in the queues, mark the preemption expectation as observed, and requeue the inadmissible Workloads. |

Each handler then notifies the watchers: the LocalQueue and ClusterQueue reconcilers.

### `Reconcile`: one pass in a fixed order

`Reconcile` ([`pkg/controller/core/workload_controller.go:470`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L470)) calls a chain of steps. Each step returns `done`. The first step that returns `done=true` ends the pass. Most steps return `done=true` when they write or fail, and the write starts a new reconcile. Some steps continue after a write: `pruneOrphanedPreemptionGateStates` and `syncAdmittedCondition` end the pass only when the patch fails. `reconcileRequeueAtUpdate` ends the pass each time that a retry time is due, also when the patch changes nothing[^pkg-controller-core-workload_controller.go].

1. `finalizeOrphanedWorkload`: for a Workload without an owner, finish it with `OwnerNotFound` (gate `FinishOrphanedWorkloads`) and remove the finalizer.
2. `pruneOrphanedPreemptionGateStates`: remove gate states whose gate is gone (`MultiKueueOrchestratedPreemption`).
3. `setConcurrentAdmissionParentLabel`: mark a Parent Workload (`ConcurrentAdmission`).
4. `reconcileFinished`: stop for a finished Workload. If `afterFinished` is set, requeue until it expires, then delete the Workload.
5. `reconcileRequeueAtUpdate`: copy the retry time of the AdmissionChecks into `requeueState.requeueAt`.
6. `reconcileDRA`: for a pending Workload with DRA, resolve the claims, or reject the Workload when DRA is off and `KueueDRARejectWorkloadsWhenDRADisabled` is on.
7. If active, `reconcileActive`: apply a `DeactivationTarget`, wait for the backoff, complete a partial preemption, and set `Requeued=True` after reactivation or backoff. If inactive, `reconcileInactive`: evict with `Deactivated` and clear `requeueState`.
8. `reconcileEvictedWithoutOwner`: release the quota of an evicted Workload without an owner.
9. `setRequeuedConditionForLocalQueue` and `mayUpdateConditionForAdmissionGatedBy`.
10. `setRequeuedConditionForClusterQueue` and `reconcileSyncAdmissionChecks`: add or remove `status.admissionChecks` entries to match the ClusterQueue.
11. `syncAdmittedCondition`: for a Workload without a reservation, write the `QuotaReserved=False` reason of a missing or stopped queue. With the `UnadmittedWorkloadsObservability` gate (Beta, on by default since 0.20), it also writes `Deactivated`, `Misconfigured` (failed admissibility), `AdmissionGated`, a cached no-fit reason, or `PendingEvaluation`[^pkg-features-kube_features.go]. It keeps the scheduler reasons (see below). For a Workload with a reservation, set `Admitted` from the checks and the delayed topology requests.
12. `queueDRAPreprocessedWorkload`: queue a DRA Workload with its resolved resources.
13. `reconcileQuotaReserved`, when `QuotaReserved=True`: evict or deactivate on a `Retry` or `Rejected` check, evict on a `HoldAndDrain` queue, then run the PodsReady timeout and the maximum execution time. It returns the earlier of the two recheck times as `RequeueAfter`.

The scheduler keeps some `QuotaReserved=False` reasons that only it can compute (`schedulerSetReasons`, [`pkg/controller/core/workload_controller.go:99`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L99)). The reconciler does not overwrite them until the next scheduling attempt. `Suspended` and `Misconfigured` are not in the set, because the reconciler must clear them when the queue comes back[^pkg-controller-core-workload_controller.go].

## Execution time accounting

`SyncAdmittedCondition` ([`pkg/workload/admissionchecks.go:39`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/admissionchecks.go#L39)) adds the admitted time to `status.accumulatedPastExecutionTimeSeconds` when `Admitted` goes from `True` to `False`[^pkg-workload-admissionchecks.go]. `reconcileMaxExecutionTime` compares that sum and the current admitted time with `spec.maximumExecutionTimeSeconds`. See [workload-max-execution-time](workload-max-execution-time.md).

## Related pages

- [admission](admission.md) — how the scheduler reserves quota and admits.
- [preemption](preemption.md) — how the preemptor picks and evicts victims.
- [wait-for-pods-ready](wait-for-pods-ready.md) — the PodsReady timeouts and backoff.
- [admission-check](admission-check.md) — check states and their effect.
- [workload](workload.md) — the Workload object.
- [workload-garbage-collection](workload-garbage-collection.md)
- [workload-max-execution-time](workload-max-execution-time.md)
- [cache-architecture](cache-architecture.md) — what the event handlers update.
- [controller-manager](controller-manager.md) — where the reconciler is set up.

[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go)
[^pkg-workload-evict.go]: [`pkg/workload/evict.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/evict.go)
[^pkg-workload-admissionchecks.go]: [`pkg/workload/admissionchecks.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/admissionchecks.go)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go)
[^pkg-scheduler-preemption-preemption.go]: [`pkg/scheduler/preemption/preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/preemption.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/reconciler.go)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go#L1280`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/features/kube_features.go#L1280)
[^pkg-controller-core-core.go]: [`pkg/controller/core/core.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/core.go)
