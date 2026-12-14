---
type: Feature
title: Workload Garbage Collection
description: "An optional retention policy that Kueue uses to automatically delete finished or deactivated Workload objects after a configurable delay, reducing etcd storage and Kueue's memory footprint."
tags: [operator-tooling]
sources:
  - id: keps-1618-optional-gc-of-workloads-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/1618-optional-gc-of-workloads/README.md
  - id: keps-1618-optional-gc-of-workloads-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/1618-optional-gc-of-workloads/kep.yaml
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: pkg-controller-core-core.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/core.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go
  - id: pkg-workload-evict.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go
  - id: site-data-featuregates-removed_feature_list.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/data/featuregates/removed_feature_list.yaml
  - id: pkg-controller-admissionchecks-multikueue-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pr-11181
    resource: https://github.com/kubernetes-sigs/kueue/pull/11181
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:53:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Workload Garbage Collection

> **Stage: Stable** since v0.17 (Beta in v0.13)[^keps-1618-optional-gc-of-workloads-kep.yaml]. The `ObjectRetentionPolicies` feature gate was removed after v0.19 (Alpha in v0.12, Beta and on from v0.13, GA from v0.17), so the feature has no gate now[^site-data-featuregates-removed_feature_list.yaml].

## Problem

By default Kueue never deletes its own [workload](workload.md) objects. On busy clusters, finished Workloads accumulate indefinitely: they consume etcd storage and are loaded into Kueue's in-memory cache on startup, increasing memory usage and slowing initialization.[^keps-1618-optional-gc-of-workloads-README.md]

## Solution

The Kueue `Configuration` API has an `objectRetentionPolicies` section[^keps-1618-optional-gc-of-workloads-README.md]. Two different controllers apply its two fields:

| Field | Controller | Code | What it deletes |
| :--- | :--- | :--- | :--- |
| `afterFinished` | Workload reconciler | `reconcileFinished` ([`pkg/controller/core/workload_controller.go:651`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L651)) | the Workload |
| `afterDeactivatedByKueue` | job reconciler of the integration | `handleWorkloadAfterDeactivatedPolicy` ([`pkg/controller/jobframework/reconciler.go:1087`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1087)) | the job, with background propagation |

`core.SetupControllers` gives only `afterFinished` to the Workload reconciler (`workloadRetention`). `cmd/kueue/app/server.go` gives the policy to the job reconcilers through `jobframework.WithObjectRetentionPolicies`, which reads only `afterDeactivatedByKueue`[^pkg-controller-core-core.go][^pkg-controller-jobframework-reconciler.go].

## Configuration

```yaml
apiVersion: config.kueue.x-k8s.io/v1beta2
kind: Configuration
objectRetentionPolicies:
  workloads:
    afterFinished: 10m        # delete 10 minutes after a Workload finishes
    afterDeactivatedByKueue: 1h   # delete 1 hour after Kueue deactivates a Workload
```

- `afterFinished`: the time after the `lastTransitionTime` of `Finished=True`.
- `afterDeactivatedByKueue`: the time after the `lastTransitionTime` of the `Evicted` condition, for a Workload with `spec.active: false` that Kueue deactivated. "Deactivated by Kueue" means that the `Evicted` reason starts with `DeactivatedDueTo` (`IsEvictedDueToDeactivationByKueue`). Kueue makes this reason for four causes: `MaximumExecutionTimeExceeded`, `RequeuingLimitExceeded` (the `waitForPodsReady` backoff limit), `AdmissionCheck` (a `Rejected` check), and `EvictedOnManagerCluster`. MultiKueue sets the last cause on the remote Workload in the worker cluster, after an eviction on the manager cluster[^pkg-controller-core-workload_controller.go][^pkg-controller-admissionchecks-multikueue-workload.go]. A user who sets `spec.active: false` makes the plain reason `Deactivated`, which the policy ignores[^pkg-workload-evict.go][^pkg-controller-jobframework-reconciler.go]. See [workload-lifecycle: Deactivation](workload-lifecycle.md#deactivation).
- `0s` deletes at once.
- An absent field turns off that deletion. This is the default.
- Startup validation rejects a negative duration for either field[^pkg-config-validation.go].

## Behavior details

1. **Startup**: the code has no separate scan. The initial list of the informer makes a create event for each Workload, and `Reconcile` runs for each one. `reconcileFinished` deletes a Workload whose window is over, and returns `RequeueAfter` with the remaining time for the others[^pkg-controller-core-workload_controller.go]. The KEP calls this the startup scan[^keps-1618-optional-gc-of-workloads-README.md].
2. **Run time**: `reconcileFinished` is step 4 of `Reconcile`. For a finished Workload, it always ends the pass. If `afterFinished` is set, it requeues the Workload until the window is over, then calls `workload.Delete` and records the event `Deleted` ("Deleted finished workload due to elapsed retention") on the Workload.
3. **Finalizers**: `workload.Delete` ([`pkg/workload/workload.go:1655`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1655)) removes the `kueue.x-k8s.io/resource-in-use` finalizer first, then deletes. It removes only the Kueue finalizer. A finalizer of another controller still keeps the object until that controller removes it[^pkg-workload-workload.go].
4. **Deactivated jobs**: the job reconciler deletes the job when the `afterDeactivatedByKueue` window is over, records the event `Deleted` ("Deleted job: deactivation retention period expired") on the job, and finalizes the job. Else it requeues the job for the remaining time[^pkg-controller-jobframework-reconciler.go].

## Gotcha: WorkloadSlices stuck after retention (v0.18 fix)

KEP-1618 assumed finished Workloads carry no finalizers, so the GC path called `client.Delete()` directly. **WorkloadSlices** (added later, for [elastic-jobs](elastic-jobs.md)) broke that assumption: a slice is finished by the *scheduler* (`replaceWorkloadSlice → workload.Finish`), which sets the `Finished` condition but does **not** remove the `resource-in-use` finalizer (only the job-reconciler finalize path does). So when the retention window elapsed, Kubernetes set `deletionTimestamp` but the object stuck forever ([PR #11181](https://github.com/kubernetes-sigs/kueue/pull/11181), fixes [issue #11130](https://github.com/kubernetes-sigs/kueue/issues/11130)).

The fix introduces a `workload.Delete(ctx, c, wl) (bool, error)` helper[^pr-11181] that **removes the finalizer first, then deletes**. If deletion is already in progress (`DeletionTimestamp` set), removing the finalizer alone lets Kubernetes finish cleanup, so it returns `false` (no second delete) and the GC path only emits the "Deleted" event when a delete was actually requested. The fix was cherry-picked to the release branches as [PR #11307](https://github.com/kubernetes-sigs/kueue/pull/11307) (release-0.16) and [PR #11308](https://github.com/kubernetes-sigs/kueue/pull/11308) (release-0.17), shipping in v0.16.9 / v0.17.4.

## Related: don't *finish* a Workload right after creation

A sibling bug in the "finishing" path (not retention): with the **`FinishOrphanedWorkloads`** gate enabled, the workload controller could mark a Workload `Finished` within milliseconds of its owner Job/JobSet being created — a race between the JobReconciler's structured informer and the workload-controller's `PartialObjectMetadata` informer — which then blocked the queue. [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296) makes `ReconcileGenericJob` finish an orphaned Workload only under the proper conditions and re-graduated the gate to Beta/default-on. See [feature-gates](feature-gates.md) and [scheduler-internals: Admitted workloads must leave preemptionExpectations](scheduler-internals.md#admitted-workloads-must-leave-preemptionexpectations).

## Cascade deletion warning

When `afterDeactivatedByKueue` expires, Kueue deletes the owning job (Job, JobSet, and so on) with background propagation. The garbage collector then deletes its dependents (Pods, Services, the Workload). `afterFinished` deletes only the Workload. Make sure that deactivated jobs are no longer necessary before you set `afterDeactivatedByKueue`[^keps-1618-optional-gc-of-workloads-README.md][^pkg-controller-jobframework-reconciler.go].

## Risk: slow startup with many expired objects

If a large number of Workloads have expired retention windows when Kueue starts, the initial reconciliation loop will issue many delete API calls. This can delay Kueue's readiness and increase kube-apiserver load. Consider raising `clientQPS` or enabling the feature gradually.[^keps-1618-optional-gc-of-workloads-README.md]

## Related pages

- [workload](workload.md)
- [admission](admission.md)
- [workload-max-execution-time](workload-max-execution-time.md)
- [preemption](preemption.md)
- [workload-lifecycle](workload-lifecycle.md) — the Workload reconciler steps and deactivation.

[^keps-1618-optional-gc-of-workloads-kep.yaml]: [`keps/1618-optional-gc-of-workloads/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/1618-optional-gc-of-workloads/kep.yaml)
[^keps-1618-optional-gc-of-workloads-README.md]: [`keps/1618-optional-gc-of-workloads/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/1618-optional-gc-of-workloads/README.md)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^pkg-controller-core-core.go]: [`pkg/controller/core/core.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/core.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go)
[^pkg-workload-evict.go]: [`pkg/workload/evict.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go)
[^site-data-featuregates-removed_feature_list.yaml]: [`site/data/featuregates/removed_feature_list.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/data/featuregates/removed_feature_list.yaml)
[^pkg-controller-admissionchecks-multikueue-workload.go]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/workload.go#L1035)
[^pr-11181]: [PR #11181](https://github.com/kubernetes-sigs/kueue/pull/11181)
