---
type: Concept
title: Job Framework Interface
description: "The Kueue job framework defines the `GenericJob` interface and base reconciler that any new job type must implement to get full Kueue integration — suspend/resume lifecycle, quota accounting, condition propagation, and webhook scaffolding — for free."
tags: [integrations]
sources:
  - id: keps-369-job-interface-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/369-job-interface/README.md
  - id: pkg-controller-jobframework-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/interface.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: pr-16370
    resource: https://github.com/kubernetes-sigs/kueue/pull/16370
  - id: pr-16436
    resource: https://github.com/kubernetes-sigs/kueue/pull/16436
  - id: pr-16460
    resource: https://github.com/kubernetes-sigs/kueue/pull/16460
  - id: pr-16461
    resource: https://github.com/kubernetes-sigs/kueue/pull/16461
  - id: pr-16470
    resource: https://github.com/kubernetes-sigs/kueue/pull/16470
  - id: pr-13375
    resource: https://github.com/kubernetes-sigs/kueue/pull/13375
  - id: pr-16773
    resource: https://github.com/kubernetes-sigs/kueue/pull/16773
  - id: pr-16774
    resource: https://github.com/kubernetes-sigs/kueue/pull/16774
  - id: pr-16779
    resource: https://github.com/kubernetes-sigs/kueue/pull/16779
  - id: pr-16881
    resource: https://github.com/kubernetes-sigs/kueue/pull/16881
  - id: pr-16972
    resource: https://github.com/kubernetes-sigs/kueue/pull/16972
  - id: pr-16973
    resource: https://github.com/kubernetes-sigs/kueue/pull/16973
  - id: pr-13775
    resource: https://github.com/kubernetes-sigs/kueue/pull/13775
  - id: pr-12948
    resource: https://github.com/kubernetes-sigs/kueue/pull/12948
  - id: pr-16994
    resource: https://github.com/kubernetes-sigs/kueue/pull/16994
  - id: pr-17529
    resource: https://github.com/kubernetes-sigs/kueue/pull/17529
  - id: pr-17530
    resource: https://github.com/kubernetes-sigs/kueue/pull/17530
  - id: issue-16736
    resource: https://github.com/kubernetes-sigs/kueue/issues/16736
  - id: pr-15412
    resource: https://github.com/kubernetes-sigs/kueue/pull/15412
  - id: issue-15400
    resource: https://github.com/kubernetes-sigs/kueue/issues/15400
  - id: pr-17053
    resource: https://github.com/kubernetes-sigs/kueue/pull/17053
  - id: pkg-controller-jobframework-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/defaults.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-controller-jobframework-multikueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/multikueue.go
  - id: pr-17420
    resource: https://github.com/kubernetes-sigs/kueue/pull/17420
  - id: pr-17738
    resource: https://github.com/kubernetes-sigs/kueue/pull/17738
  - id: pr-16612
    resource: https://github.com/kubernetes-sigs/kueue/pull/16612
  - id: pr-16982
    resource: https://github.com/kubernetes-sigs/kueue/pull/16982
  - id: pr-17843
    resource: https://github.com/kubernetes-sigs/kueue/pull/17843
  - id: pr-17869
    resource: https://github.com/kubernetes-sigs/kueue/pull/17869
  - id: issue-16974
    resource: https://github.com/kubernetes-sigs/kueue/issues/16974
  - id: pr-16754
    resource: https://github.com/kubernetes-sigs/kueue/pull/16754
  - id: pr-17816
    resource: https://github.com/kubernetes-sigs/kueue/pull/17816
  - id: pr-18520
    resource: https://github.com/kubernetes-sigs/kueue/pull/18520
  - id: issue-18419
    resource: https://github.com/kubernetes-sigs/kueue/issues/18419
  - id: pr-18010
    resource: https://github.com/kubernetes-sigs/kueue/pull/18010
  - id: pr-18329
    resource: https://github.com/kubernetes-sigs/kueue/pull/18329
  - id: pr-18218
    resource: https://github.com/kubernetes-sigs/kueue/pull/18218
  - id: pr-18803
    resource: https://github.com/kubernetes-sigs/kueue/pull/18803
  - id: pr-18600
    resource: https://github.com/kubernetes-sigs/kueue/pull/18600
  - id: keps-369-job-interface-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/369-job-interface/kep.yaml
  - id: pkg-controller-jobs-rayjob-rayjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayjob/rayjob_controller.go
  - id: pkg-controller-jobframework-base_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/base_webhook.go
  - id: pkg-controller-jobframework-integrationmanager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/integrationmanager.go
  - id: pr-13114
    resource: https://github.com/kubernetes-sigs/kueue/pull/13114
  - id: pr-15652
    resource: https://github.com/kubernetes-sigs/kueue/pull/15652
  - id: pr-13573
    resource: https://github.com/kubernetes-sigs/kueue/pull/13573
  - id: pr-15851
    resource: https://github.com/kubernetes-sigs/kueue/pull/15851
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-19088
    resource: https://github.com/kubernetes-sigs/kueue/pull/19088
  - id: pr-19270
    resource: https://github.com/kubernetes-sigs/kueue/pull/19270
  - id: pr-19306
    resource: https://github.com/kubernetes-sigs/kueue/pull/19306
  - id: issue-19269
    resource: https://github.com/kubernetes-sigs/kueue/issues/19269
  - id: issue-19305
    resource: https://github.com/kubernetes-sigs/kueue/issues/19305
  - id: pr-20113
    resource: https://github.com/kubernetes-sigs/kueue/pull/20113
  - id: pr-16221
    resource: https://github.com/kubernetes-sigs/kueue/pull/16221
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
---

# Job Framework Interface

> **Stage: Stable** — KEP 369.[^keps-369-job-interface-kep.yaml]

## Purpose

Without a common framework, every new job type would need to re-implement: detecting when Kueue admits/evicts the job, toggling `.spec.suspend`, managing finalizers, propagating status conditions, and webhook boilerplate. The `jobframework` package provides all of this generically.[^keps-369-job-interface-README.md]

## The GenericJob interface

Every integration must implement `GenericJob` (defined in `pkg/controller/jobframework/interface.go`):

| Method | Purpose |
|---|---|
| `Object()` | Returns the job as a `client.Object` |
| `IsSuspended()` | Returns whether the job is currently suspended |
| `Suspend()` | Suspends the job (sets `spec.suspend=true` or equivalent) |
| `RunWithPodSetsInfo(podSetsInfo)` | Unsuspends the job; injects node affinity and pod counts from the admission |
| `RestorePodSetsInfo(podSetsInfo)` | Removes the injected node affinity (called on eviction) |
| `Finished(ctx)` | Reports whether the job has completed and what condition to set |
| `PodSets(ctx)` | Returns `[]kueue.PodSet` describing how many pods the job needs per role |
| `IsActive()` | Returns true if any pods are running |
| `PodsReady(ctx, c, options ...PodsReadyOption)` | Returns true when all pods are in Ready state; for elastic jobs only the Pods admitted by the Workload slice passed via `WithWorkload` count (see below) |
| `GVK()` | Returns the GroupVersionKind of the job type |

[^pkg-controller-jobframework-interface.go]

> **Signature change (action-required, [PR #11310](https://github.com/kubernetes-sigs/kueue/pull/11310)).** Removing global state from the TrainJob reconciler required passing the controller-runtime `client.Client` explicitly into several `GenericJob` methods rather than capturing it in package-level state. As of this change, `RunWithPodSetsInfo`, `PodSets`, `PodsReady`, and `ReclaimablePods` (the last on `JobWithReclaimablePods`) all take the client as an argument. This is a job-framework interface change that affects **every** integration, not just TrainJob — in-house/out-of-tree integrations must update their method signatures when upgrading.

> **Signature change (action-required, [PR #16754](https://github.com/kubernetes-sigs/kueue/pull/16754), merged on main 2026-10-27; backport pr-17816 to release-0.20 pending next patch).** `GenericJob.PodsReady` is now `PodsReady(ctx context.Context, c client.Client, options ...PodsReadyOption) bool`. The reconciler calls it as `job.PodsReady(ctx, c, WithWorkload(wl))`. Implementations read the slice with `PodsReadyWorkload(options...)`, which returns the last Workload set and `nil` if none was. Per the doc comment, an elastic job must count only the Pods admitted by the latest admitted Workload slice. It must ignore the Pods of a pending scale-up, such as scheduling-gated Pods. While a replacement slice is pending, Kueue records `PodsReady` on the admitted slice and evaluates the PodsReady timeout there. Out-of-tree integrations must add the variadic parameter[^pkg-controller-jobframework-interface.go][^pkg-controller-jobframework-reconciler.go][^pr-16754]. See [wait-for-pods-ready](wait-for-pods-ready.md) and [elastic-jobs](elastic-jobs.md).

## Optional interfaces

Additional optional interfaces enable specific features:

| Interface | Feature |
|---|---|
| `JobWithReclaimablePods` | Elastic jobs: report completed pods so quota can be reclaimed |
| `JobWithCustomStop` | Custom stop logic (beyond simple suspend toggle) |
| `JobWithFinalize` | Custom cleanup after job finishes |
| `JobWithSkip` | Skip reconciliation in certain states |
| `JobWithPriorityClass` | Read priority class from a job-specific field |
| `JobWithCustomValidation` | Custom webhook create/update validation |
| `JobWithManagedBy` | MultiKueue: the job has a `spec.managedBy` field for multi-cluster dispatch |
| `JobWithCustomQueueNameChange` | Override the default handling when the job's `queue-name` label changes (see below) |
| `JobWithOnHold` | `IsOnHold()`: the job asks for its Workload's quota to be released without requeueing (see below) |

[^pkg-controller-jobframework-interface.go]

### `JobWithCustomQueueNameChange` (serving workloads)

```go
type JobWithCustomQueueNameChange interface {
    CustomQueueNameChange(ctx context.Context, c client.Client, wl *kueue.Workload) error
}
```

Added in [PR #11191](https://github.com/kubernetes-sigs/kueue/pull/11191) (documented in [PR #11215](https://github.com/kubernetes-sigs/kueue/pull/11215)). The base reconciler normally syncs/reverts the Workload's `queue-name` to match the job. For **serving workloads** — long-running, non-completing integrations, specifically **LeaderWorkerSet** and **StatefulSet** (both managed through the Pod controller) — that generic handling raced with manual queue-name edits and could **revert** a deliberate label change at the Workload-object level. A job type that implements `JobWithCustomQueueNameChange` opts out of the generic path; the integration's own `CustomQueueNameChange` decides what to do. When the queue-name does change, the reconciler now also logs structured `oldQueueName`/`newQueueName` fields ([PR #11148](https://github.com/kubernetes-sigs/kueue/pull/11148)).

### `JobWithOnHold`

`IsOnHold() bool`. In `ReconcileGenericJob` the on-hold check runs right after the Workload-deletion branch and **before** the finished check. If the job is on hold and its Workload holds quota, the reconciler sets `QuotaReserved=False` with reason **`OnHold`** (`kueue.WorkloadOnHold`) and returns. The quota is released and the Workload is not requeued. `RayJob` implements it as `status.jobDeploymentStatus == ValidationFailed`. StatefulSet uses the same reason for scale-to-zero from its own reconciler[^pkg-controller-jobframework-interface.go][^pkg-controller-jobframework-reconciler.go][^pkg-controller-jobs-rayjob-rayjob_controller.go]. A *pending* Workload that turns `OnHold` is removed from the scheduling queue (`DeleteWorkload`), so it does not leave a stale queue entry. This fix (#12929) shipped in v0.19.0 and v0.18.3, with a release-0.17 backport ([PR #12948](https://github.com/kubernetes-sigs/kueue/pull/12948))[^pr-12948][^CHANGELOG-CHANGELOG-0.19.md].

### MultiKueue adapter interfaces

A MultiKueue adapter (`IntegrationCallbacks.MultiKueueAdapter`) implements `MultiKueueAdapter`: `SyncJob` (returns `deferred bool, err`), `DeleteRemoteObject`, `IsJobManagedByKueue` and `GVK`. Optional interfaces, all in `pkg/controller/jobframework/multikueue.go`:

| Interface | Purpose |
|---|---|
| `MultiKueueWatcher` | `GetEmptyList`, `WorkloadKeysFor`: watch remote objects and map them to manager Workloads |
| `MultiKueueLocalJobWatcher` | `NewEmptyLocalJob`: watch the manager job so spec edits sync promptly (see [multikueue: Manager-side gate `MultiKueueRemoteSpecSync`](multikueue.md#manager-side-gate-multikueueremotespecsync)) |
| `MultiKueueLocalStatusResetter` | `ResetLocalStatus`: clear the status copied from a remote object off a local object that stays in place while its Workload is requeued. It may run on every reconcile, so it must not write when there is nothing to reset, and a missing object is not an error. Only the single-Pod adapter implements it ([PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420); see [multikueue: Manager-side status reset after a requeue (`MultiKueueLocalStatusResetter`)](multikueue.md#manager-side-status-reset-after-a-requeue-multikueuelocalstatusresetter)) |
| `MultiKueueMultiWorkloadAdapter` | `GetExpectedWorkloadCount`, `GetWorkloadIndex`: the job creates one Workload per component and they share one remote object. The reconciler then keeps that remote object until the last component Workload leaves the cluster ([PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612); see [multikueue: Remote cleanup for jobs with several Workloads (LeaderWorkerSet)](multikueue.md#remote-cleanup-for-jobs-with-several-workloads-leaderworkerset)). Only LeaderWorkerSet implements it |

[^pkg-controller-jobframework-multikueue.go]

## The base reconciler

`JobReconciler` (`pkg/controller/jobframework/reconciler.go`) wraps a `GenericJob` and handles:

1. **Finalizer management**: creates the Workload with the `kueue.x-k8s.io/resource-in-use` finalizer and removes it from the Workload when the job is finished or gone.
2. **Workload creation**: creates a `Workload` from `PodSets()` when the job is first observed.
3. **Suspend/unsuspend**: calls `Suspend()` when the workload is evicted; calls `RunWithPodSetsInfo()` when admitted — injecting flavor-assigned node affinities.
4. **Condition propagation**: copies the workload's `Admitted`/`Evicted`/`Finished` conditions to the job.
5. **Deactivation**: sets `spec.active=false` on the workload when the job exceeds its backoff limit.

[^pkg-controller-jobframework-reconciler.go]

### A Namespace missing from the cache requeues the job

After the finalize branch, `ReconcileGenericJob` reads the job's Namespace to apply `managedJobsNamespaceSelector`. On `NotFound` it used to log "Namespace not found; skipping selector check" and return `ctrl.Result{}, nil`. Nothing requeued the job, so a job seen by the job informer before the Namespace informer had seen its namespace stayed suspended with **no Workload** until another event or the next informer resync. This affects every jobframework integration, not only PaddleJob. The PaddleJob integration test hit it when a job was created right after its namespace ([issue #16974](https://github.com/kubernetes-sigs/kueue/issues/16974)). The early return dates from #7493, the Beta graduation of `ManagedJobsNamespaceSelectorAlwaysRespected`. #13021 made the check unconditional when it graduated the gate to GA. Since [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982) the `NotFound` error is returned, so controller-runtime requeues with backoff. `ignoreUnretryableError` does not swallow it. The API server does not create objects in a namespace that does not exist, so a missing Namespace means the cache is behind. A namespace that is really being deleted deletes its jobs first, and their reconcile takes the finalize path, which runs before this read[^pr-16982][^pkg-controller-jobframework-reconciler.go]. Releases: `main` (merged 2026-10-27), release-0.20 ([PR #17843](https://github.com/kubernetes-sigs/kueue/pull/17843)) and release-0.19 ([PR #17869](https://github.com/kubernetes-sigs/kueue/pull/17869)). Neither is in v0.20.3 / v0.19.10[^pr-17843][^pr-17869].

## Webhook scaffolding

`BaseWebhook` provides mutating and validating webhook handlers that every integration gets for free:

- **Defaulting**: injects `kueue.x-k8s.io/queue-name` from namespace default (when a `default` LocalQueue exists); ensures `spec.suspend=true` if the job has a queue label but is not yet admitted.
- **Validation on create**: validates the queue-name label format (a valid LocalQueue name), prebuilt-workload, max-exec-time and related annotations; it does not check that the LocalQueue exists.
- **Validation on update**: the queue label is immutable while the job is not suspended; a changed non-empty value on a suspended job is format-validated (see below).

[^pkg-controller-jobframework-base_webhook.go]

## Integration registration

A new integration registers through `IntegrationManager.RegisterIntegration()` (wired from `pkg/controller/jobs/jobs.go`). The batch Job does:

```go
m.RegisterIntegration(FrameworkName /* "batch/job" */, jobframework.IntegrationCallbacks{
    SetupIndexes:      SetupIndexes,
    NewJob:            NewJob,
    NewReconciler:     NewReconciler,
    SetupWebhook:      SetupWebhook,
    JobType:           &batchv1.Job{},
    MultiKueueAdapter: &multiKueueAdapter{},
})
```

The integration manager enumerates all registered integrations to wire up controllers and webhooks during manager startup.[^pkg-controller-jobframework-integrationmanager.go]

## How PodSets map to quota

`PodSets()` returns a list of `kueue.PodSet` objects, each with:
- `name`: a logical role (e.g. `driver`, `executor`, `leader`, `worker`).
- `count`: how many pods.
- `template`: a `PodTemplateSpec` — Kueue reads the resource requests from here.

Kueue sums the resource requests across all pods in each PodSet and tracks them as quota usage. When the workload is admitted, `RunWithPodSetsInfo()` injects node affinities (from the assigned ResourceFlavor's node labels/taints) back into the job's pod template.

## Writing a new integration (checklist)

1. Implement `GenericJob` for your CRD type.
2. Implement optional interfaces as needed (especially `JobWithReclaimablePods` for elastic jobs, `JobWithManagedBy` for MultiKueue support).
3. Create a `BaseWebhook` wrapping your type; register it with the webhook server.
4. Register through `IntegrationManager.RegisterIntegration()` (wired from `pkg/controller/jobs/jobs.go`).
5. Add integration tests under `test/integration/controller/jobs/yourkind/`.

## Mutate third-party CRDs with a merge patch, not `Update`

An integration that vendors a third-party CRD's Go types must not call `client.Update` on the job object. `Update` sends a **full replace** of the object as the *vendored* struct sees it, so any field the cluster's newer CRD has and the vendored struct lacks is silently dropped. The observed failure was TrainJobs stuck unadmitted because Kueue overwrote the older TrainJob scheme with the vendored one on admission ([PR #14836](https://github.com/kubernetes-sigs/kueue/pull/14836), [issue #14722](https://github.com/kubernetes-sigs/kueue/issues/14722)).

Use `clientutil.Patch` (JSON merge patch via `client.MergeFrom`) in `RunWithPodSetsInfo` and `Stop`, matching what `RestorePodSetsInfo` already did. A merge patch carries only the fields that actually changed, so unmodelled fields are never touched. The same hazard applies to MultiKueue's remote-job creation ([issue #14837](https://github.com/kubernetes-sigs/kueue/issues/14837), open).

## Ownership markers, not names

When a reconciler resolves a Workload from a **client-supplied** label or annotation (pod-group name, prebuilt-workload name, slice name), the name alone is not an identity. Require a second condition Kueue stamps itself — the `kueue.x-k8s.io/is-group-workload` marker plus an owner-reference *shape* check, in the pod-group case — and apply it on **every** path that reaches the lookup, including the finalize path that runs before the queue-name and namespace-selector checks. See [integration-plain-pod: PodGroup Workload adoption is guarded by `is-group-workload`](integration-plain-pod.md#podgroup-workload-adoption-is-guarded-by-is-group-workload) ([PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)).

## `RestorePodSetsInfo` takes a context

`RestorePodSetsInfo` now receives `context.Context` (mirroring `RunWithPodSetsInfo`). **ACTION REQUIRED for in-house integrations:** pass the context when calling or implementing it. Integrations that guard on the pod set count (JobSet, MPIJob, Kubeflow Trainer, SparkApplication, RayJob, RayCluster, RayService) return `false` and skip the restore when the job's pod set count does not match the admitted Workload (for example after a worker group is added to a running RayCluster), and now log that at V(2) with expected and actual counts[^pr-13114] (the guard itself is [PR #13025](https://github.com/kubernetes-sigs/kueue/pull/13025), backported in [PR #13111](https://github.com/kubernetes-sigs/kueue/pull/13111)). Per the interface contract, `RestorePodSetsInfo` returns whether it changed anything so callers such as `clientutil.Patch` can skip no-op patches; TrainJob's `Stop` relies on this to stay idempotent[^pr-15652] (see [integration-trainjob](integration-trainjob.md)).

## `FindMatchingWorkloads` only considers Workloads the job controls

`FindMatchingWorkloads` lists Workloads through the owner-reference field index, which matches **all** ownerReferences of the job's GVK, including non-controller ones. The reconciler used to treat every listed Workload as its own, causing a nil-pointer dereference in `EquivalentToWorkload` (a permanent reconcile error loop for that job), deletion of Workloads controlled by other objects (`toDelete` path) and spec overwrite of foreign Workloads for suspended jobs (`toUpdate` path). It now skips (V(2) log) any listed Workload not controlled by this job before the equivalence check. The UID is deliberately **not** compared there, so stale-UID cleanup through `FinishOrphanedWorkloads` still works; `EquivalentToWorkload` also got a nil guard on the controller owner reference. Pod-group Workloads are controller-less by design and use their own equivalence check, so they are unaffected[^pr-13573] (backports [PR #15526](https://github.com/kubernetes-sigs/kueue/pull/15526), [PR #15527](https://github.com/kubernetes-sigs/kueue/pull/15527)).

## Defaulting must respect `managedJobsNamespaceSelector`

**The LocalQueue path (#13375, v0.20.0).** Before this fix, the Job and `BaseWebhook` `Default()` methods applied the default `queue-name` without checking `managedJobsNamespaceSelector`, so a Job in an *excluded* namespace got `kueue.x-k8s.io/queue-name: default` and was then suspended. Only the Pod webhook checked the selector first. The check now lives in `IntegrationManager.ApplyDefaultLocalQueue` itself, so every integration that calls it is covered: Job, Deployment, JobSet, LWS, MPIJob, Ray*, SparkApplication, StatefulSet, TrainJob and the Kubeflow jobs. It runs only after the cheap eligibility checks: a default LocalQueue exists, the object has no queue name, and its owner is not managed by Kueue. Only then is the Namespace read through the unexported helper `namespaceMatchesSelector`, and a read error is returned from the webhook. Jobs in excluded namespaces are left unchanged. The CHANGELOG lists this only for v0.20.0; no backport entry appears[^pr-13375][^pkg-controller-jobframework-defaults.go][^CHANGELOG-CHANGELOG-0.20.md].

`ApplyDefaultLocalQueue` and `ApplyDefaultWorkloadPriorityClass` both check the namespace selector before mutating and return a Namespace read error from the webhook rather than swallowing it; every Job webhook passes the configured selector through, and the Pod webhook passes `nil` because it already enforced the selector. See [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)[^pr-15851].

## Child jobs: `SkipChildJobSuspension`

A *non-top-level* job is one whose ancestor is a Kueue-managed job, for example a JobSet's child `batch/v1 Job` or a RayJob's RayCluster. For such a job, `ReconcileGenericJob` returns right after the namespace-selector check. Historically it first **suspended the child** if the child was not finished and not suspended and no unfinished ancestor Workload could be found (`shouldSuspendChildJob` → `getLatestNotFinishedWorkloadForObject(ancestor)`, with special cases for workload slicing). This dates from early integrations. Every supported parent controller (JobSet, Kubeflow Trainer v2, KubeRay ≥ 1.7) now suspends or deletes its own children, so the code mostly generated extra API traffic[^pr-16370][^pkg-controller-jobframework-reconciler.go].

It is also **racy with elastic Workload slices under MultiKueue** (Ray autoscaling). Suppose a worker scales W0 → W1 → W2. Slice W1 is already finished, while W2 does not yet have an owner reference to the worker-side RayJob. In that window the ancestor lookup returns nil, and the generic reconciler suspends the running child RayCluster, even though W2 is already admitted.

- Gate **`SkipChildJobSuspension`**: when enabled, `shouldSuspendChildJob` returns `false` and the child's lifecycle is left to the ancestor's controller. When disabled, the old behaviour applies. #16370 introduced it as Beta and on; #16436 downgraded it to **Alpha, off by default** (versioned 0.20) "to have more time to evaluate". Graduation to Beta is tracked in issue-16457 (open)[^pr-16436][^pkg-features-kube_features.go].
- Backports: release-0.19 ([PR #16460](https://github.com/kubernetes-sigs/kueue/pull/16460), **v0.19.8**) and release-0.18 ([PR #16461](https://github.com/kubernetes-sigs/kueue/pull/16461)), both Alpha/off, with the gate version adjusted to the branch[^pr-16460][^CHANGELOG-CHANGELOG-0.19.md].
- **Dependency**: `MultiKueueRayInTreeAutoscaling` now requires `MultiKueue`, `ElasticJobsViaWorkloadSlices` **and `SkipChildJobSuspension`**. Startup validation rejects the combination if the last one is disabled or omitted ([PR #16470](https://github.com/kubernetes-sigs/kueue/pull/16470), v0.20.1 via pr-16814). **Action required** if you enable Ray in-tree autoscaling under MultiKueue[^pr-16470][^pkg-features-kube_features.go].
- RayService caveat raised in review: KubeRay < 1.7 relied on Kueue to suspend a RayService's child. With KubeRay ≥ 1.7, suspending a RayService deletes its children[^pr-16370]. See [integration-rayjob: RayService suspend uses the top-level `spec.suspend` (KubeRay ≥ 1.7)](integration-rayjob.md#rayservice-suspend-uses-the-top-level-specsuspend-kuberay--17).

## Internal labels and annotations are never inherited

Some Kueue labels and annotations are read by controllers that **trust** them. A configuration could ask for these keys to be copied from the Job or Pod onto its Workload, either through `integrations.labelKeysToCopy` or as `CustomMetricLabels` sources. That let a job author forge them. #14227 makes `WithLabelKeysToCopy` / `WithAnnotationsToCopy` drop these keys whatever the configuration says. Every path that copies metadata onto a Workload reads its keys from these two options, including the pod group and the LWS adapter[^pr-16773][^pkg-controller-jobframework-reconciler.go]:

- labels (`nonInheritableLabels`): `kueue.x-k8s.io/multikueue-origin`, `kueue.x-k8s.io/concurrent-admission-parent`, `kueue.x-k8s.io/job-uid`;
- annotations (`nonInheritableAnnotations`): `component-workload-index`, `job-owner-gvk`, `job-owner-name`, `priority-boost`, `workload-allowed-resource-flavors`, `workload-slice-name`, `workload-slice-replacement-for`, `is-group-workload` (all `kueue.x-k8s.io/`).

What the keys protect: `multikueue-origin` marks a Workload as MultiKueue-placed for the worker watch, the GC and `ValidateRemoteObjectOwnership`. `priority-boost` feeds effective priority. `job-owner-*` are read by MultiKueue ahead of the owner reference. MultiKueue's remote copy is built by `cloneForCreate`, not from these options, so it is unaffected. `job-uid` is filtered too, but integrations write the real owner UID right after building the Workload. Shipped in **v0.20.1 (pr-16773) and v0.19.8 (pr-16774)**.

The configuration is still **accepted**, because refusing it would break existing setups. Instead, since #16779 the manager logs any `labelKeysToCopy` entries that `NonInheritableLabelsIn` reports, once at startup at Info level (v0.20.1 pr-16874, v0.19.8 pr-16878). #16881 removed the log mention from the API field comment and added a "keep in sync" note on the two lists. Workload-scoped custom metric sources are not checked, because a metric naming an internal key reports the Workload's own value[^pr-16779][^pr-16881][^CHANGELOG-CHANGELOG-0.20.md]. Copying annotations generally is now supported by `integrations.annotationKeysToCopy` (see below).

### `integrations.annotationKeysToCopy` (Beta, gate `AnnotationKeysToCopy`, v0.21; pr-19088, fixes issue-16471)

A list of annotation keys that Kueue copies from the job into the Workload **at creation**, for every integration; it mirrors `labelKeysToCopy`. Validation rejects keys that are not qualified names and keys in the `kueue.x-k8s.io` domain or its subdomains. The set builder lives in `jobframework.KeysToCopy`: with `CustomMetricLabels` on it adds the Workload-sourced metric sources, then removes reserved keys and logs them once at startup. `NewWorkload` and the pod-group path no longer check `CustomMetricLabels` themselves; they copy the set they receive. With the gate off the field is ignored. A `labelKeysToCopy` case for LeaderWorkerSet was added as its prerequisite[^pr-19088].

### Jobs outside `managedJobsNamespaceSelector` are neither suspended nor handed to MultiKueue

Since `ManagedJobsNamespaceSelectorAlwaysRespected` went GA (v0.19) the job reconciler skips every job in a non-matching namespace, with or without a queue-name label. Two webhook defaults still ignored the selector[^pr-19270][^pr-19306][^issue-19269][^issue-19305] (backported to 0.19/0.20):

- `ApplyDefaultForSuspend` suspended any job that had a queue name, so such a job (for example in `kube-system` with the default selector) stayed suspended forever. It now leaves jobs in unmanaged namespaces alone. `WorkloadShouldBeSuspended` itself is unchanged: StatefulSet, Deployment and LeaderWorkerSet use it in their own reconcilers, and a queued StatefulSet outside the selected namespaces is still managed.
- `ApplyDefaultForManagedBy` set `spec.managedBy: kueue.x-k8s.io/multikueue` when the LocalQueue's ClusterQueue had a MultiKueue AdmissionCheck, so nothing dispatched the job and its own controller ignored it. It now takes the context, client and selector, reads the Namespace only when it would otherwise set `managedBy`, and returns that read's error. It resolves the ClusterQueue through the scheduler cache (`Cache.ClusterQueueForLocalQueue`, which keeps held LocalQueues) rather than the queue manager, so a job created while its LocalQueue is `Hold`/`HoldAndDrain` still gets `managedBy`[^pr-20113] (see [multikueue](multikueue.md), section on held LocalQueues).


## A finished prebuilt Workload is not adopted

A job that names a prebuilt Workload (`kueue.x-k8s.io/prebuilt-workload-name`) is matched in the prebuilt branch of `ensureOneWorkload`. That branch already ignored a Workload controlled by another object. It did not check whether the Workload was finished. If a deleted predecessor had left a finished Workload with that name, a new job adopted it and was finalized at once: the Workload finalizer was removed and the job kept running **unmanaged and without a quota reservation** ([issue #16736](https://github.com/kubernetes-sigs/kueue/issues/16736)).

[PR #16994](https://github.com/kubernetes-sigs/kueue/pull/16994) adds a second guard right after the controller check[^pkg-controller-jobframework-reconciler.go]:

- `workloadfinish.IsFinished(wl) && !workloadOwnedBy(wl, job)` → log `"WARNING: The prebuilt workload is already finished"` at V(2) and return no Workload. The job is then stopped with the usual missing-workload message and `ErrPrebuiltWorkloadNotFound`, the same path as a missing prebuilt Workload. The leftover Workload is not modified.
- A finished Workload that the job **does** own is still returned, so normal completion is unchanged: the job is finalized and the Workload finalizer is removed.
- The check is in the shared branch, so it covers every integration that supports prebuilt Workloads, including composable jobs, before `EnsureWorkloadOwnedByAllMembers` / `EnsurePrebuiltWorkloadOwnership` adds owner references.

Releases: `main` (merged 2026-10-20), release-0.20 (pr-17529) and release-0.19 (pr-17530), merged 2026-10-21, after v0.20.2 / v0.19.9. The automated cherry-picks (pr-17506, pr-17507) were closed and replaced by manual ones[^pr-17529][^pr-17530]. The refusal emits no event, only the V(2) log. Issue-17542 asks for a Warning event (open).

## `kueue.x-k8s.io/workload` is always set on the PodTemplate

When a job starts, `getPodSetsInfoFromStatus` builds each PodSet's `PodSetInfo` from the admission, and `RunWithPodSetsInfo` merges it into the Pod template. Since [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412) (fixes issue-15400; `main` only, merged 2026-10-19, not backported) the info **always** carries the annotation `kueue.x-k8s.io/workload: <workload name>`. Before, it was added only if `TopologyAwareScheduling` or `SchedulerLibraryIntegration` was enabled, or `WaitForPodsReadyUnscheduledTimeout` was enabled together with pod-scheduled tracking. The function lost its `annotateWorkload` parameter[^pkg-controller-jobframework-reconciler.go][^pr-15412].

TAS, the scheduler-library (WAS) simulator, unscheduled-Pod tracking, the TAS node controller and the workload-slice Pod index all look Pods up by this annotation. With the write unconditional, out-of-tree consumers can rely on it whatever gates are set. The TAS KEP was updated to describe it as a generic Kueue annotation[^issue-15400][^pr-15412].

## Single-Pod Workloads: eviction depends on `IsSuspended()`

`clearAdmissionAfterEviction(ctx, job, wl)` now takes the job. With `SkipReassignmentForPodOwnedWorkloads`, a Workload that `workload.OwnedBySinglePod` matches is parked (`Requeued=False`) after preemption or node-failure eviction **only if `!job.IsSuspended()`**. A suspended (still gated) Pod's Workload is requeued. When quota is already released, the function also repairs Workloads that an older version parked in that state[^pkg-controller-jobframework-reconciler.go][^pr-17053]. Only the Pod integration matches `OwnedBySinglePod`. See [integration-plain-pod: Single-Pod Workloads evicted while still gated are requeued](integration-plain-pod.md#single-pod-workloads-evicted-while-still-gated-are-requeued).

## Queue-name format is validated on update

`ValidateJobOnUpdate` now validates a **changed, non-empty** `kueue.x-k8s.io/queue-name`. Before, webhooks that do not re-run `ValidateJobOnCreate` on update (Pod, AppWrapper, and the Kubeflow jobs served by `BaseWebhook`) let a suspended job switch to a valid label value that is not a valid LocalQueue name, such as `Bad_Queue`. The reconciler then failed to update `spec.queueName` on every retry. Unchanged values are not re-validated, so a job already stored with an invalid name stays updatable. Integrations that also re-run create validation (Job, JobSet, MPIJob, Ray, Spark, TrainJob) now put the error into the `field.ErrorList` twice. `ToAggregate()` deduplicates it, so users see it once (#16221). Shipped in **v0.20.2** (pr-16972) and **v0.19.9** (pr-16973)[^pr-16973][^pr-16221][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

The serving integrations (StatefulSet, LeaderWorkerSet) have a separate, stricter rule: a queue-name change is rejected while a Workload holds quota, even when no replica is Ready. They share `ValidateQueueNameUpdate(old, new, isSuspended, hasQuotaReservation)`. The callback runs only when the name changes to a non-empty value while the object counts as suspended. The helper reads from the cache and is not atomic with quota reservation[^pkg-controller-jobframework-validation.go]. See [integration-statefulset: Queue changes are rejected while the Workload holds quota](integration-statefulset.md#queue-changes-are-rejected-while-the-workload-holds-quota) and [integration-leaderworkerset](integration-leaderworkerset.md).

## Priority lookup takes an event recorder

`ExtractPriority` and `PrepareWorkloadPriority` now take an `events.EventRecorder`, so that a missing WorkloadPriorityClass can be reported on the object (see [workload-priority: Missing WorkloadPriorityClass: Warning event](workload-priority.md#missing-workloadpriorityclass-warning-event)). `ExtractPriority` stays exported. **Out-of-tree integrations that call these helpers must pass a recorder**[^pr-13775].

## `ReconcileGenericJob` is split into step helpers (pr-18520)

`ReconcileGenericJob` (about 315 lines) was broken into helpers so it reads as an ordered list of steps (about 115 lines), mirroring the workload controller breakdown in #17811. Helpers that can end reconciliation return `(done bool, result ctrl.Result, err error)` and the call site is `if done { return result, err }`. `reconcileChildJob` and `reconcileSuspendedJob` always end reconciliation, so their condition stays at the call site and they return `(ctrl.Result, error)`. No behaviour change; the old numbered step comments were dropped because helper names carry the order[^pr-18520][^issue-18419].

## `AlreadyExists` on Workload create is not an error (pr-18010)

When the informer cache lags behind a just-created Workload, `handleJobWithNoWorkload` gets `AlreadyExists` from `Create`. The reconciler returns success without requeue and relies on the Workload create event (Workload watch) to requeue the Job. This applies to jobs with workload slices too, since the same-second slice ordering is fixed (#12931)[^pr-18010].

## Queue name and priority are written in one Workload update (pr-18329)

When a suspended job changes both `kueue.x-k8s.io/queue-name` and the WorkloadPriorityClass label, the framework used to persist the new priority first and the new queue in a second update. A watcher (the scheduler) could see the new priority in the old queue, reserve quota there, and then the queue change is forbidden (`spec.queueName` is immutable once quota is reserved), so the Workload could be admitted through the old queue. Now the eligible queue-name mutation is prepared in memory and sent in the same update that persists the resolved priority fields[^pr-18329].

- Scope: generic job-framework path, including compatible workload slices. Atomic per Workload object, not across slices. No API field or gate.
- Queue preparation is skipped for running, finished, on-hold, deleting, admitted or quota-reserved Workloads. An evicted Workload is eligible once its quota is released, even while `Evicted=True`; one that still holds quota keeps its queue. An illegal queue move must not block a legal priority update on a reserved Workload.
- Queue-only changes keep the old handler path. Custom queue-name handlers keep their separate update unless they implement the new write-free preparation interface; the Pod integration opts in and keeps its serving-pod-group exception. The exported variadic `UpdateWorkloadPriority` keeps its priority-only contract (LeaderWorkerSet callers).
- Multi-workload priority resolution still happens once per batch: retained reserved slices keep their queue, eligible pending slices get queue and priority together.

## `max-exec-time-seconds` is bounded to int32 (pr-18218)

The shared create validation rejects values above 2147483647; see [integration-batchjob: `max-exec-time-seconds` label is bounded by int32 (pr-18218)](integration-batchjob.md#max-exec-time-seconds-label-is-bounded-by-int32-pr-18218)[^pr-18218].

## DNS-safe generated names (pr-18803)

Generated names that cut a prefix to a length limit and append `-<hash>` could end in `.` before the dash (`.-`), which is not a valid DNS subdomain, so the API server returned 422 for the Workload (or ProvisioningRequest). `utilstrings.TruncateNamePrefix` cuts and then drops trailing dots. It is used by `GenerateWorkloadNameWithExtra` (and `GetWorkloadNameForVariant` via `generateWorkloadNameWithHash`), `GenerateWorkloadNamePrefix` (so prefix matching still holds), `limitObjectNameWithReservedSuffix` (ProvisioningRequest and PodTemplate names) and `virtualPodName`[^pr-18803].

## AppWrapper keeps TAS annotations in `podSetInfos`, so `PodSets` must mirror them (pr-18600)

For implicit TAS (TAS-only ClusterQueue, no TAS annotations on the job) `FromAssignment` adds `kueue.x-k8s.io/podset-unconstrained-topology: "true"` to the PodSetInfo, and `expectedRunningPodSets` mirrors it as `TopologyRequest.Unconstrained` (since #14585). Integrations that merge PodSetInfos into the Pod template see it in `PodSets`; AppWrapper stores them in `spec.components[].podSetInfos`, so `EquivalentToWorkload` reported a mismatch and the AppWrapper was suspended right after start, again and again (a prebuilt Workload was finished `OutOfSync`). `AppWrapper.PodSets` now sets `Unconstrained` when the matching PodSetInfo has the annotation, under the same condition as `FromAssignment`; both use `IsUnconstrainedByDefault` from `pkg/util/tas`. Lesson for new integrations: if you do not merge PodSetInfos into the template, `PodSets` must reproduce what `expectedRunningPodSets` derives[^pr-18600].

## Related pages

- [integrations](integrations.md)
- [workload](workload.md)
- [admission](admission.md)
- [webhooks](webhooks.md)
- [elastic-jobs](elastic-jobs.md)
- [multikueue](multikueue.md)
- [local-queue-defaulting](local-queue-defaulting.md)
- [testing-integration](testing-integration.md)
- [workload-priority](workload-priority.md)
- [integration-statefulset](integration-statefulset.md)
- [integration-rayjob](integration-rayjob.md)

[^keps-369-job-interface-kep.yaml]: [`keps/369-job-interface/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/369-job-interface/kep.yaml)
[^keps-369-job-interface-README.md]: [`keps/369-job-interface/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/369-job-interface/README.md)
[^pkg-controller-jobframework-interface.go]: [`pkg/controller/jobframework/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/interface.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^pr-16754]: [PR #16754](https://github.com/kubernetes-sigs/kueue/pull/16754)
[^pkg-controller-jobs-rayjob-rayjob_controller.go]: [`pkg/controller/jobs/rayjob/rayjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayjob/rayjob_controller.go)
[^pr-12948]: [PR #12948](https://github.com/kubernetes-sigs/kueue/pull/12948)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-controller-jobframework-multikueue.go]: [`pkg/controller/jobframework/multikueue.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/multikueue.go)
[^pr-16982]: [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982)
[^pr-17843]: [PR #17843](https://github.com/kubernetes-sigs/kueue/pull/17843)
[^pr-17869]: [PR #17869](https://github.com/kubernetes-sigs/kueue/pull/17869)
[^pkg-controller-jobframework-base_webhook.go]: [`pkg/controller/jobframework/base_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/base_webhook.go)
[^pkg-controller-jobframework-integrationmanager.go]: [`pkg/controller/jobframework/integrationmanager.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/integrationmanager.go)
[^pr-13114]: [PR #13114](https://github.com/kubernetes-sigs/kueue/pull/13114)
[^pr-15652]: [PR #15652](https://github.com/kubernetes-sigs/kueue/pull/15652)
[^pr-13573]: [PR #13573](https://github.com/kubernetes-sigs/kueue/pull/13573)
[^pr-13375]: [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375)
[^pkg-controller-jobframework-defaults.go]: [`pkg/controller/jobframework/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/defaults.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-15851]: [PR #15851](https://github.com/kubernetes-sigs/kueue/pull/15851)
[^pr-16370]: [PR #16370](https://github.com/kubernetes-sigs/kueue/pull/16370)
[^pr-16436]: [PR #16436](https://github.com/kubernetes-sigs/kueue/pull/16436)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-16460]: [PR #16460](https://github.com/kubernetes-sigs/kueue/pull/16460)
[^pr-16470]: [PR #16470](https://github.com/kubernetes-sigs/kueue/pull/16470)
[^pr-16773]: [PR #16773](https://github.com/kubernetes-sigs/kueue/pull/16773)
[^pr-16779]: [PR #16779](https://github.com/kubernetes-sigs/kueue/pull/16779)
[^pr-16881]: [PR #16881](https://github.com/kubernetes-sigs/kueue/pull/16881)
[^pr-19088]: [PR #19088](https://github.com/kubernetes-sigs/kueue/pull/19088)
[^pr-19270]: [PR #19270](https://github.com/kubernetes-sigs/kueue/pull/19270)
[^pr-19306]: [PR #19306](https://github.com/kubernetes-sigs/kueue/pull/19306)
[^issue-19269]: [issue #19269](https://github.com/kubernetes-sigs/kueue/issues/19269)
[^issue-19305]: [issue #19305](https://github.com/kubernetes-sigs/kueue/issues/19305)
[^pr-20113]: [PR #20113](https://github.com/kubernetes-sigs/kueue/pull/20113)
[^pr-17529]: [PR #17529](https://github.com/kubernetes-sigs/kueue/pull/17529)
[^pr-17530]: [PR #17530](https://github.com/kubernetes-sigs/kueue/pull/17530)
[^pr-15412]: [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412)
[^issue-15400]: [issue #15400](https://github.com/kubernetes-sigs/kueue/issues/15400)
[^pr-17053]: [PR #17053](https://github.com/kubernetes-sigs/kueue/pull/17053)
[^pr-16973]: [PR #16973](https://github.com/kubernetes-sigs/kueue/pull/16973)
[^pr-16221]: [PR #16221](https://github.com/kubernetes-sigs/kueue/pull/16221)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go)
[^pr-13775]: [PR #13775](https://github.com/kubernetes-sigs/kueue/pull/13775)
[^pr-18520]: [PR #18520](https://github.com/kubernetes-sigs/kueue/pull/18520)
[^issue-18419]: [issue #18419](https://github.com/kubernetes-sigs/kueue/issues/18419)
[^pr-18010]: [PR #18010](https://github.com/kubernetes-sigs/kueue/pull/18010)
[^pr-18329]: [PR #18329](https://github.com/kubernetes-sigs/kueue/pull/18329)
[^pr-18218]: [PR #18218](https://github.com/kubernetes-sigs/kueue/pull/18218)
[^pr-18803]: [PR #18803](https://github.com/kubernetes-sigs/kueue/pull/18803)
[^pr-18600]: [PR #18600](https://github.com/kubernetes-sigs/kueue/pull/18600)
