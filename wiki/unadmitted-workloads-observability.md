---
type: Feature
title: Unadmitted workloads observability (tiered QuotaReserved reasons)
description: "With `UnadmittedWorkloadsObservability` (KEP-10852) a Workload without quota reservation reports a specific reason on `QuotaReserved=False` (`WaitingForQuota`, `NoMatchingFlavor`, `PendingEvaluation`, ...) instead of the generic `Pending`/`Inadmissible`, and two gauges count unadmitted Workloads per reason. **Beta and on by default from v0.20**; off by default on the release-0.18/0.19 branches (declared Beta there but default `false`, see below)."
tags: [admission-and-scheduling]
sources:
  - id: pr-15553
    resource: https://github.com/kubernetes-sigs/kueue/pull/15553
  - id: pr-15562
    resource: https://github.com/kubernetes-sigs/kueue/pull/15562
  - id: pr-15623
    resource: https://github.com/kubernetes-sigs/kueue/pull/15623
  - id: issue-15564
    resource: https://github.com/kubernetes-sigs/kueue/issues/15564
  - id: issue-15547
    resource: https://github.com/kubernetes-sigs/kueue/issues/15547
  - id: keps-10852-inadmissible-workloads-observability-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/10852-inadmissible-workloads-observability/README.md
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: pkg-metrics-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go
  - id: pr-13063
    resource: https://github.com/kubernetes-sigs/kueue/pull/13063
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-16483
    resource: https://github.com/kubernetes-sigs/kueue/pull/16483
  - id: pr-17093
    resource: https://github.com/kubernetes-sigs/kueue/pull/17093
  - id: pr-17294
    resource: https://github.com/kubernetes-sigs/kueue/pull/17294
  - id: issue-11843
    resource: https://github.com/kubernetes-sigs/kueue/issues/11843
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/flavorassigner.go
  - id: pr-16857
    resource: https://github.com/kubernetes-sigs/kueue/pull/16857
  - id: pkg-metrics-metrics.go-L1048
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/metrics/metrics.go#L1048
  - id: pkg-cache-queue-unadmitted_workloads.go-L57
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L57
  - id: pkg-cache-queue-unadmitted_workloads.go-L270
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L270
  - id: pkg-cache-queue-unadmitted_workloads.go-L306
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L306
  - id: pkg-cache-queue-unadmitted_workloads.go-L159
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L159
  - id: pr-17782
    resource: https://github.com/kubernetes-sigs/kueue/pull/17782
  - id: pkg-controller-core-workload_controller.go-L2864
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L2864
  - id: pkg-controller-core-workload_controller.go-L1770
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1770
  - id: apis-kueue-v1beta2-workload_types.go-L1205
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1205
  - id: pr-20416
    resource: https://github.com/kubernetes-sigs/kueue/pull/20416
  - id: pkg-scheduler-flavorassigner-assignment.go-L452
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/scheduler/flavorassigner/assignment.go#L452-L463
  - id: pr-12510
    resource: https://github.com/kubernetes-sigs/kueue/pull/12510
  - id: pkg-workload-admissionchecks.go-L67
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/workload/admissionchecks.go#L67-L84
generated: { by: kueue-llm-wiki/claude, at: "2026-12-25T09:43:25Z" }
x-code-commit: "48134195f871750f3274c47794605e682c3b5000"
---

# Unadmitted workloads observability (tiered QuotaReserved reasons)

## Gates and their status

| Gate | Stage | Effect |
|---|---|---|
| `UnadmittedWorkloadsObservability` | main's versioned spec: Alpha 0.19 (off), **Beta 0.20 (on)** | Tiered reasons on `QuotaReserved`/`Admitted`; `kueue_unadmitted_workloads` and `kueue_local_queue_unadmitted_workloads` metrics. |
| `UnadmittedWorkloadsExplicitStatus` | Alpha 0.19 (off); requires the gate above | Writes both `QuotaReserved=False` (`PendingEvaluation`) and `Admitted=False` (`NoReservation`) at the Workload's *first* reconcile. When off, new Workloads have no conditions, saving API writes under heavy load, and equivalence-hash bypass on creation is also skipped. |

pr-15562 and pr-15623 (fixing issue-15564.md) only clean up the gate's declared stage on main: the gate had been mislabelled Beta on the release-0.18/0.19 branches while defaulting off. The maintainers discussed backporting it as Alpha; the result is a metadata correction, not a behaviour change[^pr-15562][^issue-15564].

## Reason tiers on `QuotaReserved=False`

Precedence, strongest first (KEP README, `workload_types.go`):

1. **Workload-wide** (evaluated before any flavor): `Deactivated`, `OnHold` (quota intentionally released, e.g. StatefulSet scale-to-zero), `Misconfigured` (missing LocalQueue/ClusterQueue, invalid namespace selector, admissibility validation failure such as LimitRange violations), `NoMatchingFlavor`, `Suspended` (queue inactive or stop policy), `AdmissionGated` (see [admission-gated-by-annotation](admission-gated-by-annotation.md)), `WaitingForPodsReady` (blockAdmission, see [wait-for-pods-ready](wait-for-pods-ready.md)).
2. **Nominated flavor**: `ExceedsMaxQuota`, `WaitingForQuota`, `TopologyPlacementFailed` (TAS only), `WaitingForPreemptedWorkloads`, and since v0.21.0 `UnrecordableResourceUsage` (pr-17195: a PodSet total that fits quota but cannot be stored in `resourceUsage`, see [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety)). With several PodSet groups the most severe reason among the evaluated groups wins. The flavor assigner's severity order, least to most severe: `SchedulingSimulationFailed` < `TopologyPlacementFailed` < `WaitingForQuota` < `ExceedsMaxQuota` < `UnrecordableResourceUsage` < `NoMatchingFlavor`[^pkg-scheduler-flavorassigner-flavorassigner.go].
3. **`PendingEvaluation`**: active in the queue, not yet evaluated by the scheduler.

`TopologyPlacementFailed` versus `WaitingForQuota` when there is no preemption target: since PR #20416, a TAS Workload whose quota fits, but whose topology placement fails, reports `TopologyPlacementFailed`. Before, it reported `WaitingForQuota`. `Assignment.BlockedPreemptionReason` still returns `WaitingForQuota` when the quota does not fit, also when earlier entries of the cycle or preemption victims hold that quota[^pr-20416][^pkg-scheduler-flavorassigner-assignment.go-L452]. See [topology-aware-scheduling](topology-aware-scheduling.md).

The tier list above comes from the KEP. The workload controller code uses a different order: `Deactivated`, `OnHold`, the queue blockers (`Misconfigured` or `Suspended` for a missing or inactive LocalQueue or ClusterQueue), the namespace selector and admissibility checks (`Misconfigured`), `AdmissionGated`, the equivalence-hash bypass, and then the kept scheduler reasons. The controller does not set `NoMatchingFlavor`. The scheduler sets it[^pkg-controller-core-workload_controller.go-L2864].

History: PR #12510 (v0.19, part of #10852) added this reason resolution to the workload controller. Its release note names `Misconfigured`, `Suspended` and `AdmissionGated` as examples. The PR also changed the controller so that it keeps a more specific quota reason from the scheduler and does not replace it with a generic `Pending` reason. It covers missing, inactive and on-hold queues, and gated admission[^pr-12510].

`Admitted=False` uses `NoReservation`, `UnsatisfiedAdmissionChecks`, `PendingDelayedTopologyRequests`; the hybrid `NoReservationUnsatisfiedChecks` is deliberately not used. This is true only when the gate is on. When the gate is off, the code still sets `NoReservationUnsatisfiedChecks` for a Workload without a reservation and with checks that are not ready. It also sets `UnsatisfiedChecks` instead of `UnsatisfiedAdmissionChecks`[^pkg-workload-admissionchecks.go-L67]. The API marks the legacy reasons `Pending` and `Waiting` as deprecated. It does not mark `Inadmissible` as deprecated, and the code still uses `Inadmissible` when the gate is off[^apis-kueue-v1beta2-workload_types.go-L1205]. With the gate off, `requeueAndUpdate` collapses every scheduler verdict to `Pending`.

Controller behaviour (`resolveGranularUnadmittedQuotaReservedCondition`, `schedulerSetReasons`): the workload controller keeps scheduler-set reasons (`WaitingForQuota`, `NoMatchingFlavor`, `ExceedsMaxQuota`, `UnrecordableResourceUsage` (v0.21.0, pr-17195), `TopologyPlacementFailed`, `WaitingForPreemptedWorkloads`, `WaitingForPodsReady`, `PendingEvaluation`, `SchedulingSimulationFailed`, `PreemptionGated`) until the next scheduler cycle, but deliberately re-evaluates `Suspended` and `Misconfigured` so they can return to `PendingEvaluation` once the blockage is fixed. A Workload whose scheduling hash is in the no-fit set is given the recorded no-fit reason with message "Bypassed scheduling evaluation because an equivalent workload recently failed"; this can leave a stale reason until a cluster event clears the hashes ([scheduler-internals: Scheduling-equivalence hash: what it does and does not include](scheduler-internals.md#scheduling-equivalence-hash-what-it-does-and-does-not-include)).

## Metrics

`kueue_unadmitted_workloads{cluster_queue, reason, underlying_cause, replica_role, ...custom labels}` and `kueue_local_queue_unadmitted_workloads{name, namespace, cluster_queue, reason, underlying_cause, ...}` are gauges. The queue manager updates them only when the gate is on[^pkg-metrics-metrics.go-L1048]. See [metrics](metrics.md).

The queue manager keeps one status for each tracked Workload in `unadmittedWorkloads`, and counts for each ClusterQueue and each LocalQueue[^pkg-cache-queue-unadmitted_workloads.go-L57]:

- **Which Workloads count.** `getUnadmittedWorkloadStatus` skips Variant Workloads, and Workloads that are admitted, finished or being deleted[^pkg-cache-queue-unadmitted_workloads.go-L270].
- **`reason`.** It is the reason of the `Admitted` condition, for example `NoReservation` or `UnsatisfiedAdmissionChecks`. If the Workload has no `Admitted` condition yet (the `UnadmittedWorkloadsExplicitStatus` gate is off), the reason is `NoReservation`.
- **`underlying_cause`.** It is the reason of `QuotaReserved=False`, for example `WaitingForQuota`. It is `PendingEvaluation` if the condition is missing. It is empty if `QuotaReserved` is `True`, for example while AdmissionChecks are pending[^pkg-cache-queue-unadmitted_workloads.go-L306].
- **ClusterQueue series.** The manager reports a series only if the ClusterQueue resolves and exists. The status of a Workload whose ClusterQueue is missing stays in memory, and `resyncCQMetrics` reports it when the ClusterQueue appears[^pkg-cache-queue-unadmitted_workloads.go-L159].
- **LocalQueue series.** The manager reports a series only when LocalQueue metrics are on and the LocalQueue exists.

**Correction (2026-12-09)**: this page previously said that the gauges count Workloads with missing queues. A Workload whose LocalQueue or ClusterQueue does not exist has a tracked status, but it is in no series until the queue exists. `kueue_pending_workloads` counts only the `active` and `inadmissible` entries of existing ClusterQueues.

## Dependent behaviour: ConcurrentAdmission variants (pr-15553)

[concurrent-admission](concurrent-admission.md) uses the `PendingEvaluation` reason to tell "the scheduler has not looked at this Variant yet" from "the scheduler evaluated it and no preemption is needed". The check used to test only for the *presence* of a `QuotaReserved` condition, and `PendingEvaluation` (stamped when the controller clears a Variant's admission after eviction, or on a Variant's first reconcile) counted as "evaluated", so the preemption gate opened on a less favorable Variant and locked out the preferred one for `preemptionTimeout` (5 minutes). Fixed by treating `PendingEvaluation` as not evaluated (issue-15547.md). Caveat noted in the PR: with the observability gate disabled the distinction does not exist (everything collapses to `Pending`), and widening the check to `Pending` would stop any Variant from ever being ungated; the interaction between the two gates was left as a separate decision.

## Graduation to Beta/on (pr-13063, v0.20.0)

pr-13063 (merged 2026-08-03, shipped in v0.20.0) flipped `UnadmittedWorkloadsObservability` to default-on. Review notes that matter for later work[^pr-13063]:

- The maintainers deliberately **split** it from `UnadmittedWorkloadsExplicitStatus`: the observability gate only changes condition reasons and metrics, while explicit status adds API writes at the first reconcile and needs a release of scale evidence first. `UnadmittedWorkloadsExplicitStatus` therefore stays Alpha/off.
- At Beta, tests should be **adjusted to the new behaviour rather than pinning the gate off**, so that GA graduation is a mechanical change (a GA gate cannot be disabled). A side effect surfaced in a TAS second-pass test: each `QuotaReserved=False` status update triggers `WorkloadReconciler.Update`, which calls `QueueSecondPassIfNeeded` with iteration 0 and registers an extra backoff timer, so second-pass wake-ups can exceed one per backoff interval.
- Unit tests for controllers now expect `PendingEvaluation` where they used to expect `Pending`.

## Reasons added after the first version

Read from `apis/kueue/v1beta2/workload_types.go` at the snapshot and the v0.20 changelogs:

- **`DRAResourcesUnresolved`** — set on `QuotaReserved=False` and on `Requeued=False` when the Workload's DRA resources cannot be resolved (with this gate on); the `underlying_cause` label of the unadmitted metrics changes accordingly (#16123, v0.20.0). Since pr-16857 (v0.21.0) the Workload controller also emits a **Warning event** whose reason is the `Requeued` reason, `DRAResourcesUnresolved`, and whose message is the (truncated) resolution error, for example a DeviceClass missing from `deviceClassMappings`. With the gate off, the condition and event reason fall back to `Inadmissible` (`draConditionReasonsWithLegacyFallback`)[^pr-16857][^pkg-controller-core-workload_controller.go]. See [dra](dra.md).
- **`AssignmentError`** — Kueue failed to build an assignment because of an unexpected downstream error.
- **`PreemptionGated`** — a Workload blocked by a closed preemption gate used to keep a stale `QuotaReserved` condition and `status.resourceRequests` and showed `AdmissionGated`; since v0.20.1 (#16699) it reports `PreemptionGated` on `QuotaReserved` (the separate `BlockedOnPreemptionGates` condition also uses `PreemptionGated`). See [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md).

- **`SchedulingSimulationFailed`** — since v0.21.0 (pr-16483, merged 2026-10-16): with the Alpha `SchedulerLibraryDeepIntegration` gate, the scheduler-library planner reports this reason when its scheduling simulation cannot place the Workload's Pods[^apis-kueue-v1beta2-workload_types.go][^pr-16483]. See [topology-aware-scheduling](topology-aware-scheduling.md).

## Logging of reason changes (pr-17093)

The workload controller logs each `QuotaReserved` reason change as `Workload status updated` with `reason` and `message` at **V(3)**, and only **after** the status write succeeds, so a failed write does not produce a misleading log line. DRA validation failures no longer log an error on every reconcile. pr-17093 renamed the `queue`/`prevQueue` log keys to `localQueue`/`prevLocalQueue` and added the namespace (`klog.KRef(namespace, name)`). Later, pr-17782 renamed `prevLocalQueue` to `previousLocalQueue`. On main, the keys are `localQueue` and `previousLocalQueue`[^pr-17782][^pkg-controller-core-workload_controller.go-L1770]. A follow-up (pr-17294) replaced the Warning Events that pr-17093 had added for these transitions with logs, before either was released[^pr-17093][^pr-17294][^pkg-controller-core-workload_controller.go]. Backported to release-0.20 (pr-17332) and release-0.19 (pr-17410) after v0.20.2 / v0.19.9, so the log-key rename reaches users in the next patch releases.

## A `reason` label on `kueue_pending_workloads`?

issue-11843 asked for one; it was closed in favour of this feature's `kueue_unadmitted_workloads` gauges, which already carry `reason` and `underlying_cause`[^issue-11843]. Use those for per-cause alerting.

## Related pages

- [admission](admission.md) — where reasons are produced.
- [metrics](metrics.md)
- [debugging-guide](debugging-guide.md) — how to read the reason.
- [feature-gates](feature-gates.md)

[^pr-15562]: [PR #15562](https://github.com/kubernetes-sigs/kueue/pull/15562)
[^issue-15564]: [issue #15564](https://github.com/kubernetes-sigs/kueue/issues/15564)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/flavorassigner.go)
[^pr-13063]: [PR #13063](https://github.com/kubernetes-sigs/kueue/pull/13063)
[^pr-16857]: [PR #16857](https://github.com/kubernetes-sigs/kueue/pull/16857)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^pr-16483]: [PR #16483](https://github.com/kubernetes-sigs/kueue/pull/16483)
[^pr-17093]: [PR #17093](https://github.com/kubernetes-sigs/kueue/pull/17093)
[^pr-17294]: [PR #17294](https://github.com/kubernetes-sigs/kueue/pull/17294)
[^issue-11843]: [issue #11843](https://github.com/kubernetes-sigs/kueue/issues/11843)
[^pkg-metrics-metrics.go-L1048]: [`pkg/metrics/metrics.go#L1048`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/metrics/metrics.go#L1048)
[^pkg-cache-queue-unadmitted_workloads.go-L57]: [`pkg/cache/queue/unadmitted_workloads.go#L57`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L57)
[^pkg-cache-queue-unadmitted_workloads.go-L270]: [`pkg/cache/queue/unadmitted_workloads.go#L270`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L270)
[^pkg-cache-queue-unadmitted_workloads.go-L306]: [`pkg/cache/queue/unadmitted_workloads.go#L306`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L306)
[^pkg-cache-queue-unadmitted_workloads.go-L159]: [`pkg/cache/queue/unadmitted_workloads.go#L159`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/unadmitted_workloads.go#L159)
[^pr-17782]: [PR #17782](https://github.com/kubernetes-sigs/kueue/pull/17782)
[^pr-12510]: [PR #12510](https://github.com/kubernetes-sigs/kueue/pull/12510)
[^pkg-controller-core-workload_controller.go-L2864]: [`pkg/controller/core/workload_controller.go#L2864`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L2864)
[^pkg-controller-core-workload_controller.go-L1770]: [`pkg/controller/core/workload_controller.go#L1770`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1770)
[^apis-kueue-v1beta2-workload_types.go-L1205]: [`apis/kueue/v1beta2/workload_types.go#L1205`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1205)
[^pr-20416]: [PR #20416](https://github.com/kubernetes-sigs/kueue/pull/20416)
[^pkg-scheduler-flavorassigner-assignment.go-L452]: [`pkg/scheduler/flavorassigner/assignment.go#L452` (`BlockedPreemptionReason`)](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/scheduler/flavorassigner/assignment.go#L452-L463)
[^pkg-workload-admissionchecks.go-L67]: [`pkg/workload/admissionchecks.go#L67`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/workload/admissionchecks.go#L67-L84)
