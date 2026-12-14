---
type: Feature
title: Workload Maximum Execution Time
description: "Kueue can enforce a maximum wall-clock execution time for any job type by automatically deactivating the workload once the cumulative admitted time exceeds `spec.maximumExecutionTimeSeconds`."
tags: [operator-tooling]
sources:
  - id: keps-3125-maximum-execution-time-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3125-maximum-execution-time/README.md
  - id: keps-3125-maximum-execution-time-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3125-maximum-execution-time/kep.yaml
  - id: pr-14449
    resource: https://github.com/kubernetes-sigs/kueue/pull/14449
  - id: pr-13420
    resource: https://github.com/kubernetes-sigs/kueue/pull/13420
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: pr-18218
    resource: https://github.com/kubernetes-sigs/kueue/pull/18218
  - id: issue-18217
    resource: https://github.com/kubernetes-sigs/kueue/issues/18217
  - id: pr-18489
    resource: https://github.com/kubernetes-sigs/kueue/pull/18489
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: pkg-workload-admissionchecks.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go
  - id: pkg-workload-evict.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go
  - id: pkg-scheduler-preemption-config-filters-time_filters.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/filters/time_filters.go
  - id: issue-19931
    resource: https://github.com/kubernetes-sigs/kueue/issues/19931
  - id: pkg-controller-jobframework-validation.go-maxexec
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L362-L374
  - id: pr-19932
    resource: https://github.com/kubernetes-sigs/kueue/pull/19932
  - id: apis-kueue-v1beta2-workload_types.go-maxexec
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L79-L86
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:22:21Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Workload Maximum Execution Time

> **Stage: Stable** — GA in v0.19 (Beta since v0.9). No feature gate; the feature is always on.[^keps-3125-maximum-execution-time-kep.yaml]

## Motivation

Different job CRDs have inconsistent or missing deadline fields (`batch/Job` has `spec.activeDeadlineSeconds`; JobSet has no equivalent). Kueue provides a uniform, job-agnostic API for maximum execution time, equivalent to `-t` in SLURM.[^keps-3125-maximum-execution-time-README.md]

## API

### Setting the limit

Use the job label to propagate the limit from a job to its workload:

```
kueue.x-k8s.io/max-exec-time-seconds: "3600"
```

The job framework reads this label at workload creation time and sets `spec.maximumExecutionTimeSeconds` (an `int32`, seconds) on the [workload](workload.md).[^keps-3125-maximum-execution-time-README.md]

### Workload fields

```yaml
spec:
  maximumExecutionTimeSeconds: 3600   # total budget in seconds

status:
  accumulatedPastExecutionTimeSeconds: 1200   # time spent admitted in previous cycles
```

[^keps-3125-maximum-execution-time-README.md]

## How enforcement works

Kueue counts the admitted time across eviction and re-admission cycles[^keps-3125-maximum-execution-time-README.md]:

1. **When `Admitted` goes from `True` to `False`** (for any reason, for example an eviction and the release of the quota): `workload.SyncAdmittedCondition` ([`pkg/workload/admissionchecks.go:39`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go#L39)) adds the seconds since the last `Admitted=True` transition to `status.accumulatedPastExecutionTimeSeconds`[^pkg-workload-admissionchecks.go].
2. **While admitted**: `reconcileMaxExecutionTime` ([`pkg/controller/core/workload_controller.go:1226`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L1226)) computes the remaining time as `spec.maximumExecutionTimeSeconds − accumulatedPastExecutionTimeSeconds − (now − Admitted.lastTransitionTime)`. It runs only for an active Workload with `Admitted=True` and the field set. It is part of `reconcileQuotaReserved`[^pkg-controller-core-workload_controller.go].
3. **While the remaining time is above 0**: `Reconcile` returns `RequeueAfter` with the remaining time. If the PodsReady timeout needs an earlier recheck, the earlier time wins.
4. **When the remaining time is 0 or less**: the reconciler sets the `DeactivationTarget` condition with reason `MaximumExecutionTimeExceeded`, removes `accumulatedPastExecutionTimeSeconds` (it becomes absent, not 0), and records a Warning event `MaximumExecutionTimeExceeded`.
5. **Next reconciles**: `reconcileActive` sets `spec.active: false`. Then `reconcileInactive` evicts the Workload with reason `DeactivatedDueToMaximumExecutionTimeExceeded` and removes `DeactivationTarget`. The eviction event is `EvictedDueToDeactivatedDueToMaximumExecutionTimeExceeded`[^pkg-controller-core-workload_controller.go][^pkg-workload-evict.go].

The `IsActive` check in step 2 matters: a deactivated Workload keeps `Admitted=True` until the job reconciler releases the quota. Without the check, every reconcile in that window would target the Workload again and repeat the warning event[^pkg-controller-core-workload_controller.go]. See [workload-lifecycle: Deactivation](workload-lifecycle.md#deactivation).

## Outcome: deactivation, not re-queue

When the time limit expires the workload is **deactivated**, meaning `spec.active` is set to `false`. The job is suspended but stays in the system. This is different from preemption, which puts the workload back in the pending queue. Cluster admins or external tools must reactivate or delete the Workload or the job by hand[^keps-3125-maximum-execution-time-README.md]. The `afterDeactivatedByKueue` retention policy can delete such jobs automatically, because the eviction reason starts with `DeactivatedDueTo` ([workload-garbage-collection](workload-garbage-collection.md)).

## Webhook validation

The API server rejects workloads with `maximumExecutionTimeSeconds ≤ 0`. The CRD schema sets `Minimum=1` on the field. No Kueue webhook checks this field.[^apis-kueue-v1beta2-workload_types.go-maxexec] The KEP says that the webhook does this check.[^keps-3125-maximum-execution-time-README.md]

**Correction (2026-10-21)**: the field is not immutable after creation. A CRD CEL rule on the Workload makes `spec.maximumExecutionTimeSeconds` immutable **only while the Workload is `Admitted=True`** in both the old and new object (an absent field compares as 0); a Workload that has reserved quota but is not yet admitted, or one that was evicted, may still change it. This matches KEP-3125 ("immutable, while the workload is admitted") and `reconcileMaxExecutionTime`, which enforces the limit only once admitted. The rejection message was corrected by pr-14449 to `maximumExecutionTimeSeconds is immutable while the workload is admitted` (it used to say "while workload quota reserved")[^pr-14449][^apis-kueue-v1beta2-workload_types.go].

## Interaction with preemption

If a workload is preempted before its budget expires, the elapsed time is accumulated. On re-admission, the remaining budget is smaller. A workload that is preempted many times will eventually exhaust its budget even if each individual run was short.[^keps-3125-maximum-execution-time-README.md]

The same accumulator feeds the execution-time filters of [configurable-preemptions](configurable-preemptions.md) (Alpha): `cumulativeExecutionDuration` adds the past seconds and the current admitted time[^pkg-scheduler-preemption-config-filters-time_filters.go].

## Debugging

Check `status.accumulatedPastExecutionTimeSeconds` to see how much time has been consumed across cycles. Fleet-wide, `kueue_execution_time_seconds` / `kueue_local_queue_execution_time_seconds` (v0.20) observe the same accumulator plus the final admitted segment when a Workload finishes, so they show how close finished jobs ran to their budget[^pr-13420] (see [metrics](metrics.md)). A Warning event with reason `MaximumExecutionTimeExceeded` indicates that the budget expired (followed by an `EvictedDueToDeactivatedDueToMaximumExecutionTimeExceeded` eviction event).

## Label value is bounded by int32 (pr-18218)

For the `kueue.x-k8s.io/max-exec-time-seconds` job label, the creation webhook now rejects values above 2147483647 (`should be less than or equal to 2147483647`). Before, a larger value passed validation (`strconv.Atoi`) but the reader `MaximumExecutionTimeSecondsForObject` parses 32 bits, so the Workload silently got no `maximumExecutionTimeSeconds` and the job ran unlimited. Non-numeric and non-positive errors are unchanged; objects that already exist are unaffected[^pr-18218][^issue-18217]. On update, the same value check runs when a suspended job changes the label (see the next section).[^pkg-controller-jobframework-validation.go-maxexec]

Per-admission run-duration limits (pr-18489) were closed without merging and are not part of the shipped behaviour[^pr-18489].

## Label changes on a suspended job (issue-19931)

`validateUpdateForMaxExecTime` makes the `kueue.x-k8s.io/max-exec-time-seconds` label immutable while the job runs. While the old and the new job are both suspended, the label can change. Then the function checks the new value with `validateCreateForMaxExecTime`. It checks only a changed value, so a job that already has an invalid value stays updatable.[^pkg-controller-jobframework-validation.go-maxexec]

History: before PR #19932, the update path did not check the new value for all job types. A suspended Pod, AppWrapper or Kubeflow job could change the label to an invalid value. `MaximumExecutionTimeSecondsForObject` then ignored the label, and the job ran without a limit.[^issue-19931][^pr-19932]

## Related pages

- [workload](workload.md)
- [admission](admission.md)
- [preemption](preemption.md)
- [feature-gates](feature-gates.md)
- [gang-scheduling](gang-scheduling.md)
- [metrics](metrics.md) — execution-time histograms.
- [api-versions](api-versions.md) — the CEL message fix.
- [workload-lifecycle](workload-lifecycle.md) — the deactivation steps.
- [workload-garbage-collection](workload-garbage-collection.md) — `afterDeactivatedByKueue`.

[^keps-3125-maximum-execution-time-kep.yaml]: [`keps/3125-maximum-execution-time/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3125-maximum-execution-time/kep.yaml)
[^keps-3125-maximum-execution-time-README.md]: [`keps/3125-maximum-execution-time/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/3125-maximum-execution-time/README.md)
[^pr-14449]: [PR #14449](https://github.com/kubernetes-sigs/kueue/pull/14449)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^pr-13420]: [PR #13420](https://github.com/kubernetes-sigs/kueue/pull/13420)
[^pr-18218]: [PR #18218](https://github.com/kubernetes-sigs/kueue/pull/18218)
[^issue-18217]: [issue #18217](https://github.com/kubernetes-sigs/kueue/issues/18217)
[^pr-18489]: [PR #18489](https://github.com/kubernetes-sigs/kueue/pull/18489)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^pkg-workload-admissionchecks.go]: [`pkg/workload/admissionchecks.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/admissionchecks.go)
[^pkg-workload-evict.go]: [`pkg/workload/evict.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go)
[^pkg-scheduler-preemption-config-filters-time_filters.go]: [`pkg/scheduler/preemption/config/filters/time_filters.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/filters/time_filters.go)
[^issue-19931]: [Issue #19931](https://github.com/kubernetes-sigs/kueue/issues/19931)
[^pkg-controller-jobframework-validation.go-maxexec]: [`pkg/controller/jobframework/validation.go#L362-L374`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L362-L374)
[^pr-19932]: [PR #19932](https://github.com/kubernetes-sigs/kueue/pull/19932)
[^apis-kueue-v1beta2-workload_types.go-maxexec]: [`apis/kueue/v1beta2/workload_types.go#L79-L86`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L79-L86)
