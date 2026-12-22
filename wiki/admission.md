---
type: Concept
title: Admission
description: "\"Admission\" is Kueue's term for releasing a workload to run. It's a two-phase process: first the scheduler reserves quota (`QuotaReserved`), then any configured admission-checks must return `Ready`, after which the Workload is `Admitted` and the integration controller unsuspends the underlying job."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15371
    resource: https://github.com/kubernetes-sigs/kueue/pull/15371
  - id: pr-16627
    resource: https://github.com/kubernetes-sigs/kueue/pull/16627
  - id: pr-17010
    resource: https://github.com/kubernetes-sigs/kueue/pull/17010
  - id: pr-12786
    resource: https://github.com/kubernetes-sigs/kueue/pull/12786
  - id: pr-16479
    resource: https://github.com/kubernetes-sigs/kueue/pull/16479
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-17041
    resource: https://github.com/kubernetes-sigs/kueue/pull/17041
  - id: pr-16728
    resource: https://github.com/kubernetes-sigs/kueue/pull/16728
  - id: pr-17147
    resource: https://github.com/kubernetes-sigs/kueue/pull/17147
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pr-17578
    resource: https://github.com/kubernetes-sigs/kueue/pull/17578
  - id: pr-17582
    resource: https://github.com/kubernetes-sigs/kueue/pull/17582
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18010
    resource: https://github.com/kubernetes-sigs/kueue/pull/18010
  - id: pr-18116
    resource: https://github.com/kubernetes-sigs/kueue/pull/18116
  - id: pr-18723
    resource: https://github.com/kubernetes-sigs/kueue/pull/18723
  - id: pr-18750
    resource: https://github.com/kubernetes-sigs/kueue/pull/18750
  - id: pr-18809
    resource: https://github.com/kubernetes-sigs/kueue/pull/18809
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go
  - id: pkg-workload-admissionchecks.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: keps-10076-quota-release-strategy-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/10076-quota-release-strategy/README.md
  - id: pkg-scheduler-scheduler.go-admit
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L1344
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/jobframework/reconciler.go#L794-L811
  - id: pkg-controller-jobs-job-job_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/jobs/job/job_controller.go#L168-L170
  - id: keps-10076-quota-release-strategy-README.md-L219
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/keps/10076-quota-release-strategy/README.md#L219
generated: { by: kueue-llm-wiki/claude, at: "2026-12-22T09:39:28Z" }
x-code-commit: "8b7997538b68123f0039f339fb33c8833a6cfacb"
---

# Admission

## The two phases

1. **Quota reservation.** The Kueue scheduler pops a pending Workload from the queue of a ClusterQueue ([queueing-strategy](queueing-strategy.md)). It checks that enough quota is free (nominal quota, or quota that it borrows, see [borrowing-and-lending](borrowing-and-lending.md)) and assigns a [resource-flavor](resource-flavor.md) to each resource of each PodSet. Then it writes `status.admission` and sets `QuotaReserved=True`. The Workload now uses quota, but the job stays suspended.
2. **AdmissionChecks.** If the ClusterQueue has `spec.admissionChecksStrategy.admissionChecks`, the controller of each check sets a state in `status.admissionChecks[]`:
   - `Ready`: the check passed.
   - `Retry`: the Workload controller evicts the Workload with reason `AdmissionCheck`. Kueue releases the quota and requeues the Workload after the backoff.
   - `Rejected`: the Workload controller sets the `DeactivationTarget` condition, so Kueue deactivates the Workload (terminal).

   See [admission-check](admission-check.md).
3. **Admitted.** When all checks are `Ready`, Kueue sets `Admitted=True`. The job integration then sets `.spec.suspend: false` on the job, or removes the scheduling gates for Pod-based integrations.

If the ClusterQueue has no AdmissionChecks, the same status write of the scheduler sets `QuotaReserved=True` and `Admitted=True`. `Scheduler.prepareWorkload` ([`pkg/scheduler/scheduler.go:1417`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go#L1417)) calls `workload.SetQuotaReservation`, and calls `workload.SyncAdmittedCondition` when all required checks are `Ready`[^pkg-scheduler-scheduler.go].

## State machine

The diagram shows the main conditions of a Workload. Each box is a state that the conditions describe, not a field. The full lifecycle is on [workload-lifecycle](workload-lifecycle.md).

```mermaid
stateDiagram-v2
    [*] --> Pending: Workload created
    Pending --> Reserved: scheduler writes status.admission (QuotaReserved=True)
    Pending --> Admitted: no AdmissionChecks (one write sets both conditions)
    Reserved --> Admitted: all AdmissionChecks Ready
    Reserved --> Evicted: Retry check, preemption
    Admitted --> Evicted: preemption, PodsReadyTimeout, Retry check, ClusterQueue stop policy
    Evicted --> Pending: job inactive, quota released, Requeued=True after backoff
    Reserved --> Inactive: Rejected check
    Evicted --> Inactive: backoffLimitCount reached, spec.active=false
    Admitted --> Finished: job completes
    Finished --> [*]
```

- `Pending`: no `QuotaReserved=True`. With `UnadmittedWorkloadsObservability` (Beta, on), the reason of `QuotaReserved=False` tells why ([unadmitted-workloads-observability](unadmitted-workloads-observability.md)).
- `Evicted`: the `Evicted` condition is `True`. Kueue suspends the job. It releases the quota when `IsActive()` of the job returns false. Each integration defines `IsActive()`. For a `batch/v1` Job, it is `status.active != 0`[^pkg-controller-jobframework-reconciler.go][^pkg-controller-jobs-job-job_controller.go]. See [When quota is released](#when-quota-is-released).
- `Pending` to `Admitted` in one step: if no AdmissionCheck applies to the Workload, the scheduler sets `QuotaReserved=True` and `Admitted=True` in the same status write. `prepareWorkload` calls [`SyncAdmittedCondition`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go#L39) when [`HasAllRequiredChecks`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go#L142) is true[^pkg-workload-admissionchecks.go]. If a delayed TAS topology request is still pending, `Admitted` stays `False` with the reason `PendingDelayedTopologyRequests` until the second pass ends.
- `Inactive`: `spec.active: false`. The scheduler ignores the Workload until a user sets `spec.active` back to `true`.

Too many evictions lead to deactivation: `waitForPodsReady.requeuingStrategy.backoffLimitCount` ([issue #2174](https://github.com/kubernetes-sigs/kueue/issues/2174)).

## What the scheduler does in one cycle

The full walk with code links is on [scheduler-internals: The scheduling cycle](scheduler-internals.md#the-scheduling-cycle). In short:

1. Pop one head from each active ClusterQueue, plus the ready second-pass Workloads.
2. Take a snapshot of the cache.
3. For each head, compute a flavor assignment with a mode (`Fit`, `Preempt`, `DeferredFit`, `NoFit`), the TAS placement, and the preemption targets. The fit check uses exact request totals, also past `int64` (pr-16479), so a Workload that is too large cannot fit under a smaller quota.
4. Order the heads (classical order, or the fair-sharing tournament).
5. For each head: if it fits, reserve the quota (`admit`). If it needs preemption and has targets, evict the targets and requeue the head with reason `PendingPreemption`. The head is admitted in a later cycle, after the targets release their quota.
6. Requeue the other heads. The [queueing-strategy](queueing-strategy.md) decides if a head goes back to the heap (`StrictFIFO`) or to the inadmissible set (`BestEffortFIFO`).

The scheduling loop is one goroutine in the Kueue manager. The admission status write runs in a new goroutine, and `IssuePreemptions` evicts at most 8 targets in parallel. TAS increases the cost of each cycle ([issue #10037](https://github.com/kubernetes-sigs/kueue/issues/10037)).

Two consistency guarantees added in October 2026. Both are in v0.21.0 and v0.20.3. Only pr-16630 is also in v0.19.10[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]:

- The first cycle runs only after the event handlers that fill the cache processed their initial lists. So a new leader no longer admits against a partial view of ClusterQueues, Cohorts and admitted Workloads (pr-16630). See [scheduler-internals: Phase 0: wait for the initial cache sync (pr-16630)](scheduler-internals.md#phase-0-wait-for-the-initial-cache-sync-pr-16630).
- If the API server committed an admission write but the client saw an error, the Workload no longer leaves the cache (pr-17041). See [scheduler-internals: Admission write errors keep a committed admission in the cache (pr-17041)](scheduler-internals.md#admission-write-errors-keep-a-committed-admission-in-the-cache-pr-17041).

## When a Workload cannot be admitted

Common reasons surfaced in events:

- No flavor has enough quota, no preemption can free it, and borrowing is capped.
- The required ResourceFlavor or Topology doesn't exist / isn't labeled on any node.
- An AdmissionCheck is failing (e.g. ProvisioningRequest still pending).
- The ClusterQueue is `stopPolicy: Hold` (or `HoldAndDrain`, which also evicts admitted Workloads; since pr-16728 that includes Workloads whose LocalQueue is held or deleted, [cluster-queue: Stop policies](cluster-queue.md#stop-policies)).
- The ClusterQueue is inactive because its Cohort hierarchy has a cycle (`CohortCycleDetected`, [cohort: Cycles in the Cohort hierarchy](cohort.md#cycles-in-the-cohort-hierarchy)).
- Preemption is needed but the Workload's preemption gate is closed: `QuotaReserved=False` reason `PreemptionGated` (was `AdmissionGated` before pr-16627; [preemption: Preemption-gated Workloads report `PreemptionGated` (pr-16627)](preemption.md#preemption-gated-workloads-report-preemptiongated-pr-16627)).
- A PodSet total fits quota but is too large to store in `podSetAssignments[].resourceUsage` (a `Quantity`): `QuotaReserved=False` reason `UnrecordableResourceUsage` (main, pr-17195; before, the capped value was written and the admission could be retried forever, see [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety)).
- `workload.ValidateAdmissibility` rejected the candidate — most commonly `resources didn't satisfy LimitRange constraints`, i.e. the effective requests violate a namespace LimitRange `max`/`min`. This rejection leaves the requeue reason at `RequeueReasonGeneric` and, under BestEffortFIFO, used not to recover when the LimitRange was relaxed; LimitRange create/update/delete events now retry the namespace's inadmissible Workloads; see [workload-resource-adjustment](workload-resource-adjustment.md).

With `UnadmittedWorkloadsObservability` (Beta/on in v0.20) each of these is reported as a distinct `QuotaReserved=False` reason (`WaitingForQuota`, `NoMatchingFlavor`, `ExceedsMaxQuota`, `Misconfigured`, `Suspended`, `AdmissionGated`, ...) rather than `Pending`; see [unadmitted-workloads-observability](unadmitted-workloads-observability.md).

Events are attached to the Workload for each of these cases. The `Admitted` event's message reports the real wait time since quota reservation (pr-15829), not `0s`. The [metrics](metrics.md) surface also exposes pending counts, admission attempts, and preemption counts.

## Wait after quota reservation

Between `QuotaReserved` and `Admitted` a Workload may wait for AdmissionChecks; Admission Fair Sharing counts that reserved usage by default since v0.20 ([admission-fair-sharing: Accounting anchor: quota reservation, not admission (v0.20, Beta)](admission-fair-sharing.md#accounting-anchor-quota-reservation-not-admission-v020-beta)). On 0.18/0.19 (and v0.20 with the anchor gate off) the AFS entry penalty is settled on the transition into `Admitted`, including `QuotaReserved -> Admitted` since pr-12786. After `Admitted`, the [wait-for-pods-ready](wait-for-pods-ready.md) timers run.

## When quota is released

**Correction (2026-10-21)**: this section said quota release is governed by the Configuration field `scheduling.quotaReleaseStrategy` ([PR #13224](https://github.com/kubernetes-sigs/kueue/pull/13224), KEP-6143). That field was **reverted by pr-15371** before v0.20 and does not exist at this snapshot. KEP-10076 designs a per-integration replacement (`.integrations.frameworkConfigs[].quotaReleaseStrategy`). This is KEP design, not implemented: the code has no such field or feature gate[^keps-10076-quota-release-strategy-README.md]. Quota is therefore released per each integration's existing behaviour. On eviction, `reconcileEvicted` stops the job, and clears the reservation when `job.IsActive()` returns false[^pkg-controller-jobframework-reconciler.go]. Each integration defines `IsActive()`. For a `batch/v1` Job, `IsActive()` reads only `status.active`[^pkg-controller-jobs-job-job_controller.go]. Kueue does not look at the Pods of the Job. The Kubernetes Job controller does not count terminating Pods in `status.active`, so Kueue can release the quota while Pods still terminate. KEP-10076 records the same behaviour for `batch/job`[^keps-10076-quota-release-strategy-README.md-L219]. A webhook-rejected `reclaimablePods` decrease used to stop it before that step and leave quota reserved forever (fixed by pr-17147, v0.20.2 / v0.19.9; [workload: `reclaimablePods` must not block eviction (pr-17147, fixes issue-14811)](workload.md#reclaimablepods-must-not-block-eviction-pr-17147-fixes-issue-14811)). See [cluster-queue: Configuration: `scheduling.quotaReleaseStrategy` (removed before v0.20)](cluster-queue.md#configuration-schedulingquotareleasestrategy-removed-before-v020)[^pr-15371].

## Admission is not the same as "checks passed"

Two conditions that used to be able to disagree, both now fixed:

- An AdmissionCheck flipping to `Rejected` **while an eviction was in flight** was dropped, leaving `Admitted=True` beside a `Rejected` check ([PR #14309](https://github.com/kubernetes-sigs/kueue/pull/14309)). See [admission-check: A `Rejected` check during an in-flight eviction](admission-check.md#a-rejected-check-during-an-in-flight-eviction).
- A Workload deactivated with a derived `DeactivatedDueTo<Cause>` reason stayed stuck after reactivation because its `Requeued` condition was never transitioned ([PR #14874](https://github.com/kubernetes-sigs/kueue/pull/14874)). See [workload: Reactivation matches deactivation reasons by prefix](workload.md#reactivation-matches-deactivation-reasons-by-prefix).

## Fixes in v0.21.0

These fixes are in the v0.21.0 release[^CHANGELOG-CHANGELOG-0.21.md].

- **Evict before admission-check retry backoff.** On a delayed AdmissionCheck retry the Workload controller recorded `requeueAt` and returned early *before* eviction, so quota and topology reservations were held for the whole delay. The backoff is now applied only after the reservation is released: the eviction path suspends the Job and releases reservations once it is inactive, other Workloads can use the capacity, and the original cannot reserve again until the backoff expires (restores KEP-3258 ordering)[^pr-18116].
- **Deleted Workload mid-cycle**: NotFound on the scheduler's status write gives only a V(3) log line ("Workload not admitted because it was deleted"). It gives no error log and no Warning event[^pr-18750][^pkg-scheduler-scheduler.go-admit].
- **Admission-time resource checks**: Pod-type LimitRange `max` vs limits[^pr-18723] and missing DeviceClass[^pr-18809] keep a Workload inadmissible instead of admitting it and failing at Pod creation.
- **Workload already created**: when the informer has not seen a just-created Workload, the Job reconciler gets `AlreadyExists` and now returns without error or requeue (the Workload create event requeues the Job)[^pr-18010].

## Related pages

- [workload-lifecycle](workload-lifecycle.md) — all states of a Workload, from creation to the end.
- [admission-check](admission-check.md) — pluggable gates.
- [queueing-strategy](queueing-strategy.md) — how the scheduler picks the next candidate.
- [preemption](preemption.md) — how admission displaces lower-priority workloads.
- [workload](workload.md) — the object whose conditions track this state machine.
- [workload-resource-adjustment](workload-resource-adjustment.md) — what requests admission actually evaluates, and where they come from.

[^pr-15371]: [PR #15371](https://github.com/kubernetes-sigs/kueue/pull/15371)
[^pr-18116]: [PR #18116](https://github.com/kubernetes-sigs/kueue/pull/18116)
[^pr-18750]: [PR #18750](https://github.com/kubernetes-sigs/kueue/pull/18750)
[^pr-18723]: [PR #18723](https://github.com/kubernetes-sigs/kueue/pull/18723)
[^pr-18809]: [PR #18809](https://github.com/kubernetes-sigs/kueue/pull/18809)
[^pr-18010]: [PR #18010](https://github.com/kubernetes-sigs/kueue/pull/18010)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go)
[^pkg-workload-admissionchecks.go]: [`pkg/workload/admissionchecks.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [CHANGELOG-0.20.md, v0.20.3 (#17455, #17474)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L476-L480)
[^CHANGELOG-CHANGELOG-0.19.md]: [CHANGELOG-0.19.md, v0.19.10 (#16630)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L347)
[^CHANGELOG-CHANGELOG-0.21.md]: [CHANGELOG-0.21.md, v0.21.0](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^keps-10076-quota-release-strategy-README.md]: [KEP-10076](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/10076-quota-release-strategy/README.md#L45)
[^pkg-scheduler-scheduler.go-admit]: [`Scheduler.admit` in `pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go#L1344)
[^pkg-controller-jobframework-reconciler.go]: [`JobReconciler.reconcileEvicted` in `pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/jobframework/reconciler.go#L794-L811)
[^pkg-controller-jobs-job-job_controller.go]: [`Job.IsActive` in `pkg/controller/jobs/job/job_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/controller/jobs/job/job_controller.go#L168-L170)
[^keps-10076-quota-release-strategy-README.md-L219]: [KEP-10076, Integration Release Behavior Summary](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/keps/10076-quota-release-strategy/README.md#L219)
