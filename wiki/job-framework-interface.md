---
type: Concept
title: Job Framework Interface
description: "The `GenericJob` interface, its optional interfaces, the generic `JobReconciler` and the registration API that give every Kueue job integration the same Workload lifecycle."
tags: [integrations]
sources:
  - id: keps-369-job-interface-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/369-job-interface/README.md
  - id: pkg-controller-jobframework-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-controller-jobframework-multikueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/multikueue.go
  - id: pr-17420
    resource: https://github.com/kubernetes-sigs/kueue/pull/17420
  - id: pr-20298
    resource: https://github.com/kubernetes-sigs/kueue/pull/20298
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/369-job-interface/kep.yaml
  - id: pkg-controller-jobs-rayjob-rayjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go
  - id: pkg-controller-jobframework-base_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/base_webhook.go
  - id: pkg-controller-jobframework-integrationmanager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/integrationmanager.go
  - id: pr-13114
    resource: https://github.com/kubernetes-sigs/kueue/pull/13114
  - id: pr-15652
    resource: https://github.com/kubernetes-sigs/kueue/pull/15652
  - id: pr-13573
    resource: https://github.com/kubernetes-sigs/kueue/pull/13573
  - id: pr-15851
    resource: https://github.com/kubernetes-sigs/kueue/pull/15851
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
  - id: pr-14590
    resource: https://github.com/kubernetes-sigs/kueue/pull/14590
  - id: issue-16457
    resource: https://github.com/kubernetes-sigs/kueue/issues/16457
  - id: pr-18555
    resource: https://github.com/kubernetes-sigs/kueue/pull/18555
  - id: pkg-controller-jobs-jobs.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobs.go
  - id: pkg-controller-jobframework-setup.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/setup.go
  - id: pkg-controller-jobs-jobset-jobset_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/jobs/jobset/jobset_controller.go
  - id: pkg-controller-jobs-trainjob-trainjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/jobs/trainjob/trainjob_controller.go
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/cmd/kueue/app/server.go
  - id: pr-19138
    resource: https://github.com/kubernetes-sigs/kueue/pull/19138
  - id: pr-19034
    resource: https://github.com/kubernetes-sigs/kueue/pull/19034
  - id: pr-17747
    resource: https://github.com/kubernetes-sigs/kueue/pull/17747
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: pkg-controller-admissionchecks-multikueue-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pkg-controller-jobframework-reconciler.go-start-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L819-L834
  - id: pkg-podset-podset.go-permanent-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/podset/podset.go#L290-L305
  - id: pkg-controller-jobs-pod-pod_controller.go-start-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/pod/pod_controller.go#L347-L356
  - id: pr-21186
    resource: https://github.com/kubernetes-sigs/kueue/pull/21186
  - id: pr-21186-r4923874176
    resource: https://github.com/kubernetes-sigs/kueue/pull/21186#discussion_r4923874176
  - id: pkg-controller-jobframework-errors.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/errors.go#L27-L42
  - id: pr-21089
    resource: https://github.com/kubernetes-sigs/kueue/pull/21089
  - id: CHANGELOG-CHANGELOG-0.20.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md
  - id: issue-17907
    resource: https://github.com/kubernetes-sigs/kueue/issues/17907
  - id: pr-20914
    resource: https://github.com/kubernetes-sigs/kueue/pull/20914
  - id: pr-17552
    resource: https://github.com/kubernetes-sigs/kueue/pull/17552
  - id: pkg-controller-jobframework-reconciler.go-start-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L819-L836
  - id: pkg-controller-jobframework-reconciler.go-prebuilt-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1354-L1372
  - id: pkg-controller-jobframework-events.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/events.go#L38-L39
  - id: pr-20212
    resource: https://github.com/kubernetes-sigs/kueue/pull/20212
  - id: pkg-features-kube_features.go-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1153
  - id: pkg-controller-jobframework-reconciler.go-childjob-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobframework/reconciler.go#L1056-L1090
  - id: pkg-controller-jobframework-reconciler.go-finalize-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobframework/reconciler.go#L909-L946
  - id: pkg-controller-jobs-rayjob-rayjob_controller.go-skip-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobs/rayjob/rayjob_controller.go#L97
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "2d1f9f681f8c8a7885b485c7655e7d7224f7beca"
---

# Job Framework Interface

> **Stage: Stable** — KEP 369.[^keps-369-job-interface-kep.yaml]

## Purpose

Each job type needs the same lifecycle: Kueue creates a Workload, keeps the job suspended until admission, starts it, stops it on eviction, and releases the Workload when the job ends. The `jobframework` package (`pkg/controller/jobframework/`) gives this lifecycle once. An integration implements the `GenericJob` interface and gets the reconciler, the finalizer handling and the webhook defaults.[^keps-369-job-interface-README.md]

The code references below are at commit `272f3f31`. File names without a directory are in `pkg/controller/jobframework/`.

## The GenericJob interface

Every integration that uses the generic reconciler implements `GenericJob` ([`interface.go:39`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go#L39)).[^pkg-controller-jobframework-interface.go]

| Method | What it does | Main caller |
|---|---|---|
| `Object() client.Object` | Returns the job object. The reconciler reads and patches this object. | everywhere |
| `IsSuspended() bool` | Tells if the job is suspended (`spec.suspend`, scheduling gates, or the integration equivalent). | `ReconcileGenericJob`, `stopJob` |
| `Suspend()` | Sets the job to suspended in memory. The caller patches the object. | `stopJob` (`reconciler.go:2258`), `reconcileChildJob` |
| `RunWithPodSetsInfo(ctx, c, []podset.PodSetInfo) error` | Writes the admission result (count, node selector, tolerations, labels, annotations, scheduling gates) into the Pod templates and unsuspends the job. | `startJob` (`reconciler.go:2169`) |
| `RestorePodSetsInfo(ctx, []podset.PodSetInfo) bool` | Removes the injected scheduling data and restores the original counts. It returns `true` if it changed something. On a PodSet count mismatch, it logs and returns `false`. | `stopJob` (`reconciler.go:2260`) |
| `Finished(ctx) (message string, success, finished bool)` | Tells if the job completed or failed, with a message. | `reconcileFinishedJob` (`reconciler.go:729`) |
| `PodSets(ctx, c) ([]kueue.PodSet, error)` | Builds the Workload PodSets from the job spec. | `JobPodSets` (`utils.go:58`) |
| `IsActive() bool` | Tells if the job still has running Pods. | `reconcileEvicted`, `handleJobWithNoWorkload` |
| `PodsReady(ctx, c, ...PodsReadyOption) bool` | Tells if all Pods are ready. For an elastic job, count only the Pods of the admitted Workload slice (see below). | `generatePodsReadyCondition` (`reconciler.go:2814`) |
| `GVK() schema.GroupVersionKind` | Returns the GroupVersionKind of the job type. | indexes, events, names |

`Suspend` and `RunWithPodSetsInfo` change only the object in memory. The reconciler sends the change with `clientutil.Patch`, a JSON merge patch (see [Mutate third-party CRDs with a merge patch](#mutate-third-party-crds-with-a-merge-patch-not-update)).

> **Signature change (action-required, [PR #11310](https://github.com/kubernetes-sigs/kueue/pull/11310)).** Removing global state from the TrainJob reconciler required passing the controller-runtime `client.Client` explicitly into several `GenericJob` methods rather than capturing it in package-level state. As of this change, `RunWithPodSetsInfo`, `PodSets`, `PodsReady`, and `ReclaimablePods` (the last on `JobWithReclaimablePods`) all take the client as an argument. This is a job-framework interface change that affects **every** integration, not just TrainJob — in-house/out-of-tree integrations must update their method signatures when upgrading.

> **Signature change (action-required, [PR #16754](https://github.com/kubernetes-sigs/kueue/pull/16754), shipped in v0.21.0 and, through PR #17816, in v0.20.4).** `GenericJob.PodsReady` is now `PodsReady(ctx context.Context, c client.Client, options ...PodsReadyOption) bool`. The reconciler calls it as `job.PodsReady(ctx, c, WithWorkload(wl))`. Implementations read the slice with `PodsReadyWorkload(options...)`, which returns the last Workload set and `nil` if none was. Per the doc comment, an elastic job must count only the Pods admitted by the latest admitted Workload slice. It must ignore the Pods of a pending scale-up, such as scheduling-gated Pods. While a replacement slice is pending, Kueue records `PodsReady` on the admitted slice and evaluates the PodsReady timeout there. Out-of-tree integrations must add the variadic parameter[^pkg-controller-jobframework-interface.go][^pkg-controller-jobframework-reconciler.go][^pr-16754][^CHANGELOG-CHANGELOG-0.20.md]. See [wait-for-pods-ready](wait-for-pods-ready.md) and [elastic-jobs](elastic-jobs.md).

## Optional interfaces

The reconciler and the webhooks test the job with a Go type assertion. If the job implements an optional interface, they call it. The table lists every optional interface in `interface.go` at this commit, with its caller and the in-tree implementers.[^pkg-controller-jobframework-interface.go][^pkg-controller-jobframework-reconciler.go]

| Interface (line) | Methods | What Kueue does with it | In-tree implementers |
|---|---|---|---|
| `JobWithPodLabelSelector` (`interface.go:106`) | `PodLabelSelector() string` | `kueuectl list pods` uses it to find the Pods of a job. The reconciler does not call it. | most job types |
| `JobWithReclaimablePods` (`interface.go:113`) | `ReclaimablePods(ctx, c)` | `reconcileReclaimablePods` writes `status.reclaimablePods` so that Kueue releases the quota of finished Pods. Gate `ReclaimablePods`. | Job, JobSet, Pod, TrainJob |
| `JobWithPartialPreemption` (`interface.go:125`) | `PodsToReclaim(ctx, c, wl, targets)` | `reconcilePartialPreemption` evicts the Pods that this method returns, through the Eviction API. Without it, Kueue evicts no Pods. Gate `PartialPreemption` (Alpha, off, v0.21).[^pr-14590] | Job, RayCluster, RayJob, RayService, SparkApplication |
| `JobWithCustomStop` (`interface.go:134`) | `Stop(ctx, c, info, reason, msg) (bool, error)` | `stopJob` calls it instead of `Suspend` + `RestorePodSetsInfo`. It must be idempotent and make no API call if the job is already stopped. | Job, TrainJob |
| `JobWithFinalize` (`interface.go:143`) | `Finalize(ctx, c)` | `finalizeJob` calls it when the job or its Workload finishes, when the job is deleted, and when the deactivation retention deletes the job. | Pod |
| `JobWithSkip` (`interface.go:149`) | `Skip(ctx) bool` | `ReconcileGenericJob` returns at once if it returns `true`. | Pod, RayJob[^pkg-controller-jobs-rayjob-rayjob_controller.go-skip-2d1f] |
| `JobWithOnHold` (`interface.go:155`) | `IsOnHold() bool` | `reconcileOnHold` releases the quota with reason `OnHold` (see below). | RayJob |
| `JobWithPriorityClass` (`interface.go:162`) | `PriorityClass() string` | `getCustomPriorityClassFuncFromJob` uses it as the priority class source. | Kubeflow v1 jobs, MPIJob |
| `JobWithCustomValidation` (`interface.go:169`) | `ValidateOnCreate`, `ValidateOnUpdate` | `BaseWebhook` adds the errors to its own validation. | Kubeflow v1 jobs |
| `ComposableJob` (`interface.go:192`) | `Load`, `Run`, `ConstructComposableWorkload`, `ListChildWorkloads`, `FindMatchingWorkloads`, `Stop`, `ForEach`, `EnsureWorkloadOwnedByAllMembers`, `EquivalentToWorkload` | One Workload for many API objects. The reconciler calls these methods instead of the single-object path in `loadJob`, `findMatchingWorkloads`, `constructWorkload`, `startJob` and `stopJob`. | Pod (pod groups) |
| `JobWithCustomWorkloadConditions` (`interface.go:230`) | `CustomWorkloadConditions(wl)` | `reconcileCustomWorkloadConditions` patches the returned conditions into the Workload status and ends the reconcile. | Pod |
| `JobWithCustomEquivalenceOptions` (`interface.go:237`) | `CustomEquivalenceOptions(ctx, c, wl)` | `EquivalentToWorkload` adds the options to the PodSet comparison. | RayCluster, RayJob, RayService, SparkApplication, TrainJob |
| `JobWithCustomWorkloadActivation` (`interface.go:244`) | `IsWorkloadActive() bool` | `syncCustomWorkloadActivation` writes the value to `spec.active`. | none at this commit |
| `JobWithManagedBy` (`interface.go:251`) | `CanDefaultManagedBy`, `ManagedBy`, `SetManagedBy` | `ApplyDefaultForManagedBy` sets `kueue.x-k8s.io/multikueue` for MultiKueue. | AppWrapper, Job, JobSet, Kubeflow v1 jobs, MPIJob, Ray types, SparkApplication, TrainJob |
| `JobWithCustomAnnotations` (`interface.go:272`) | `GetCustomAnnotations(ctx, c)` | `syncCustomAnnotations` merges the annotations into the job on the Workload-slice path. | RayJob, RayService, SparkApplication |
| `ElasticWorkloadNameProvider` (`interface.go:280`) | `GetWorkloadNameExtraPart()` | `newWorkloadName` adds the value to the name of a Workload slice. | RayCluster, RayJob, RayService, SparkApplication |
| `TopLevelJob` (`interface.go:289`) | `IsTopLevel() bool` | `findTopLevelAncestor` skips the owner walk if it returns `true`. | Pod |
| `JobWithCustomQueueNameChange` (`interface.go:296`) | `CustomQueueNameChange(ctx, c, wl)` | `handleQueueNameChange` calls it instead of the generic `QueueNameChange` (see below). | Pod |
| `JobWithCustomQueueNameChangePreparation` (`interface.go:305`) | `PrepareQueueNameChange(wl) bool` | `updateWorkloadPriorityAndQueueName` puts the queue change into the same update as the priority (see [pr-18329](#queue-name-and-priority-are-written-in-one-workload-update-pr-18329)). | Pod |

The Kubeflow v1 jobs implement the interfaces through the shared wrapper in `pkg/controller/jobs/kubeflow/kubeflowjob`. "Ray types" means RayCluster, RayJob and RayService.

### `JobWithCustomQueueNameChange` (serving workloads)

```go
type JobWithCustomQueueNameChange interface {
    CustomQueueNameChange(ctx context.Context, c client.Client, wl *kueue.Workload) error
}
```

Added in [PR #11191](https://github.com/kubernetes-sigs/kueue/pull/11191) (documented in [PR #11215](https://github.com/kubernetes-sigs/kueue/pull/11215)). The base reconciler normally syncs/reverts the Workload's `queue-name` to match the job. For **serving workloads** — long-running, non-completing integrations, specifically **LeaderWorkerSet** and **StatefulSet** (both managed through the Pod controller) — that generic handling raced with manual queue-name edits and could **revert** a deliberate label change at the Workload-object level. A job type that implements `JobWithCustomQueueNameChange` opts out of the generic path; the integration's own `CustomQueueNameChange` decides what to do. At this commit, the Pod integration is the only implementer. The generic `QueueNameChange` (`reconciler.go:1008`) logs the change with the keys `previousLocalQueue` and `localQueue`. [PR #11148](https://github.com/kubernetes-sigs/kueue/pull/11148) first added structured keys for this log.[^pkg-controller-jobframework-reconciler.go]

### `JobWithOnHold`

`IsOnHold() bool`. In `ReconcileGenericJob` the on-hold check runs right after the Workload-deletion branch and **before** the finished check. If the job is on hold and its Workload holds quota, the reconciler sets `QuotaReserved=False` with reason **`OnHold`** (`kueue.WorkloadOnHold`) and returns. The quota is released and the Workload is not requeued. `RayJob` implements it as `status.jobDeploymentStatus == ValidationFailed`. StatefulSet uses the same reason for scale-to-zero from its own reconciler[^pkg-controller-jobframework-interface.go][^pkg-controller-jobframework-reconciler.go][^pkg-controller-jobs-rayjob-rayjob_controller.go]. A *pending* Workload that turns `OnHold` is removed from the scheduling queue (`DeleteWorkload`), so it does not leave a stale queue entry. This fix (#12929) shipped in v0.19.0 and v0.18.3, with a release-0.17 backport ([PR #12948](https://github.com/kubernetes-sigs/kueue/pull/12948))[^pr-12948][^CHANGELOG-CHANGELOG-0.19.md].

### MultiKueue adapter interfaces

A MultiKueue adapter (`IntegrationCallbacks.MultiKueueAdapter`) implements `MultiKueueAdapter` (`multikueue.go:31`): `SyncJob` (returns `deferred bool, err`), `DeleteRemoteObject`, `IsJobManagedByKueue` and `GVK`. Optional interfaces, all in `pkg/controller/jobframework/multikueue.go`:

| Interface | Purpose |
|---|---|
| `MultiKueueTerminalJobStatusSyncer` (`multikueue.go:62`) | `SyncTerminalJobStatus`: copy the terminal job status back when a worker still points at a replaced elastic Workload slice. It must not create or change remote objects. Only the Ray adapter implements it ([PR #18555](https://github.com/kubernetes-sigs/kueue/pull/18555), v0.21)[^pr-18555] |
| `MultiKueueWatcher` | `GetEmptyList`, `WorkloadKeysFor`: watch remote objects and map them to manager Workloads |
| `MultiKueueLocalJobWatcher` | `NewEmptyLocalJob`: watch the manager job so spec edits sync promptly (see [multikueue: Manager-side gate `MultiKueueRemoteSpecSync`](multikueue.md#manager-side-gate-multikueueremotespecsync)) |
| `MultiKueueLocalStatusResetter` | `ResetLocalStatus`: clear the status copied from a remote object off a local object that stays in place while its Workload is requeued. It may run on every reconcile, so it must not write when there is nothing to reset, and a missing object is not an error. While the Workload holds quota, the reconciler calls it only when every worker cluster is reachable. The single-Pod adapter ([PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420)) and the batch/Job adapter ([PR #20298](https://github.com/kubernetes-sigs/kueue/pull/20298), clears `status.active` and `status.ready`) implement it. The reconciler does not call it for elastic Workloads[^pr-20298][^pkg-controller-jobs-job-job_multikueue_adapter.go][^pkg-controller-admissionchecks-multikueue-workload.go] (see [multikueue: Manager-side status reset after a requeue (`MultiKueueLocalStatusResetter`)](multikueue.md#manager-side-status-reset-after-a-requeue-multikueuelocalstatusresetter)) |
| `MultiKueueMultiWorkloadAdapter` | `GetExpectedWorkloadCount`, `GetWorkloadIndex`: the job creates one Workload per component and they share one remote object. The reconciler then keeps that remote object until the last component Workload leaves the cluster ([PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612); see [multikueue: Remote cleanup for jobs with several Workloads (LeaderWorkerSet)](multikueue.md#remote-cleanup-for-jobs-with-several-workloads-leaderworkerset)). Only LeaderWorkerSet implements it |

[^pkg-controller-jobframework-multikueue.go]

## The base reconciler: `ReconcileGenericJob` step by step

`JobReconciler` (`reconciler.go:100`) holds the client, the event recorder, the queue manager, the scheduler cache and the configuration options. `NewGenericReconcilerFactory` (`reconciler.go:2879`) wraps it in a controller-runtime reconciler for one job type. Each reconcile calls `ReconcileGenericJob` (`reconciler.go:409`) with a fresh `GenericJob` from `NewJob`.[^pkg-controller-jobframework-reconciler.go]

Since [pr-18520](#reconcilegenericjob-is-split-into-step-helpers-pr-18520), the function is an ordered list of helpers. A helper that can end the reconcile returns `(done, result, err)`. The steps, in order:

1. **Error filter** (`reconciler.go:414`). A deferred function drops unretryable errors (`ignoreUnretryableError`) and adds the GVK to the returned error. An integration makes such an error with `jobframework.UnretryableError(format, args...)`. Since PR #21089, the function takes a format string and arguments, like `fmt.Sprintf`. `IsUnretryableError` finds the error with `errors.As`, also when another error wraps it[^pkg-controller-jobframework-errors.go-354e][^pr-21089].
2. **Load the job** (`reconciler.go:420`, `loadJob` at `:534`). A `ComposableJob` loads all its members. Otherwise, the reconciler gets the object. If the object is gone or has a deletion timestamp, `ShouldFinalize` is `true`.
3. **Skip** (`reconciler.go:425`). If the job implements `JobWithSkip` and `Skip` returns `true`, the reconcile stops.
4. **Finalize** (`reconciler.go:431`, `finalize` at `:550`). For a deleted or missing job, the reconciler calls `finalizeJob` (`JobWithFinalize`) and `finalizeWorkloads`. `finalizeWorkloads` (`:912`) calls `workload.FinalizeOrphanedWorkload` for each Workload of the job. If the job still exists with a deletion timestamp, it does this only for the Workloads that also have a deletion timestamp. This prevents a deadlock with foreground cascading deletion.[^pkg-controller-jobframework-reconciler.go-finalize-2d1f] With gate `FinishOrphanedWorkloads`, that function first marks the Workload `Finished` with reason `OwnerNotFound`. Then it removes the `kueue.x-k8s.io/resource-in-use` finalizer. A pod group with a live Kueue-managed owner only clears its admission. This step runs before the namespace and queue-name checks, so cleanup works for every job.
5. **Namespace selector** (`reconciler.go:438`, `reconcileNamespaceSelector` at `:559`). The reconciler reads the Namespace. If the Namespace is not in the cache, it returns the `NotFound` error and controller-runtime requeues ([pr-16982](#a-namespace-missing-from-the-cache-requeues-the-job)). If `managedJobsNamespaceSelector` does not match, the reconcile stops.
6. **Find the top-level ancestor** (`reconciler.go:442`, `findTopLevelAncestor` at `:581`). A `TopLevelJob` that returns `true` skips this walk. Otherwise, `FindAncestorJobManagedByKueue` (`reconciler.go:1174`) walks the owner references to the highest Kueue-managed ancestor. If the chain is too deep, it records a `JobNestingTooDeep` Warning event.
7. **Queue-name filter** (`reconciler.go:447`, `shouldIgnoreJobWithoutQueueName` at `:602`). If `manageJobsWithoutQueueName` is off, a job without `kueue.x-k8s.io/queue-name` is ignored, unless an ancestor has one. If the option is on, a job without a queue name is ignored only when its namespace does not match the selector.
8. **Child job** (`reconciler.go:453`, `reconcileChildJob` at `:635`). A job with a Kueue-managed ancestor never gets its own Workload. The reconciler may suspend it and then stops ([Child jobs](#child-jobs-skipchildjobsuspension)).
9. **Get or fix the Workload** (`reconciler.go:460`, `ensureOneWorkload` at `:1303`). The reconciler uses one of three paths:
   - A prebuilt Workload (`kueue.x-k8s.io/prebuilt-workload-name`): `ensurePrebuiltWorkload` adopts it ([A finished prebuilt Workload is not adopted](#a-finished-prebuilt-workload-is-not-adopted)).
   - An elastic job: `ensureWorkloadSlices` (`:1401`). A change of only `PodSet.count` makes a new slice. Any other change falls back to the next path.
   - All other jobs: `ensureMatchingWorkload` (`:1465`). `FindMatchingWorkloads` (`:1905`) lists the Workloads that the job controls and compares their PodSets (`EquivalentToWorkload`, `:2050`). A suspended job without a match reuses the first non-matching Workload without quota (`updateWorkloadToMatchJob`). A running job without a match is stopped (`stopJobWithoutMatchingWorkload`). The other non-matching Workloads are deleted. For the match, `syncMatchingWorkload` (`:1584`) syncs the AdmissionGatedBy and partial-preemption annotations, the priority with the queue name, and the WaitForPodsReady settings.
10. **Custom conditions** (`reconciler.go:466`). A `JobWithCustomWorkloadConditions` patches its Workload conditions. If they changed, the reconcile stops.
11. **Custom activation** (`reconciler.go:470`). A `JobWithCustomWorkloadActivation` writes its value to `spec.active`.
12. **Finished Workload** (`reconciler.go:474`, `reconcileFinishedWorkload` at `:682`). If the Workload is finished, the reconciler calls `finalizeJob`, records `FinishedWorkload`, removes the Workload finalizer and stops.
13. **Deleted Workload** (`reconciler.go:480`, `:695`). If the Workload has a deletion timestamp, the reconciler stops the job with reason `WorkloadDeleted`, removes the finalizer and stops.
14. **On hold** (`reconciler.go:484`, `reconcileOnHold` at `:706`). See [`JobWithOnHold`](#jobwithonhold).
15. **Finished job** (`reconciler.go:488`, `reconcileFinishedJob` at `:728`). If `Finished` returns `true`, the reconciler sets the Workload condition `Finished` with reason `Succeeded` or `Failed`, calls `finalizeJob` and stops. The Workload update starts a new reconcile, and step 12 removes the finalizer.
16. **No Workload** (`reconciler.go:492`, `handleJobWithNoWorkload` at `:2642`). If no Workload exists, the reconciler stops a job that names a missing prebuilt Workload. It waits while the job still has active Pods (except for elastic jobs). Then it builds the Workload (`constructWorkload` → `ConstructWorkload` at `:2313`), sets the priority and creates it. `ConstructWorkload` adds the `resource-in-use` finalizer, the `kueue.x-k8s.io/job-uid` label and the controller owner reference. An `AlreadyExists` error is not a failure ([pr-18010](#alreadyexists-on-workload-create-is-not-an-error-pr-18010)).
17. **Reclaimable Pods** (`reconciler.go:501`, `:754`). A `JobWithReclaimablePods` updates `status.reclaimablePods`. The step skips an evicted Workload that still holds quota ([pr-17147](https://github.com/kubernetes-sigs/kueue/pull/17147)).
18. **PodsReady** (`reconciler.go:505`, `:780`). If WaitForPodsReady is on (globally or for the Workload), the reconciler updates the `PodsReady` condition from `job.PodsReady`.
19. **Evicted** (`reconciler.go:509`, `reconcileEvicted` at `:794`). If `Evicted=True`, the reconciler stops the job with reason `WorkloadEvicted`. When the job has no active Pods, `clearAdmissionAfterEviction` (`:973`) clears the quota reservation. Then `handleWorkloadAfterDeactivatedPolicy` (`:1084`) deletes the job if `objectRetentionPolicies.workloads.afterDeactivatedByKueue` expired for a Workload that Kueue deactivated.
20. **Suspended job** (`reconciler.go:513`, `reconcileSuspendedJob` at `:813`). If the Workload is admitted, `startJob` (`:2135`) builds the `PodSetInfo` list from `status.admission` (`getPodSetsInfoFromStatus`, `:2554`) and calls `RunWithPodSetsInfo` or `ComposableJob.Run`. A permanent start error finishes the Workload with reason `FailedToStart`. For a job that is not a `ComposableJob`, an `Invalid` error from the API server also finishes the Workload ([issue-17907](#a-start-that-the-api-server-rejects-as-invalid-finishes-the-workload-issue-17907)).[^pkg-controller-jobframework-reconciler.go-start-0d9e] If the Workload is not admitted, the reconciler records AdmissionCheck changes and syncs a queue-name change (`handleQueueNameChange`, `:1001`).
21. **Running but not admitted** (`reconciler.go:517`, `:870`). A running job whose Workload is not admitted is stopped with reason `NotAdmitted`. Elastic jobs are excepted, because scheduling gates hold their new Pods.
22. **Partial preemption** (`reconciler.go:522`, `partial_preemption.go:52`). With gate `PartialPreemption`, the reconciler evicts the Pods above the retained count of each PodSet.
23. **Nothing to do** (`reconciler.go:528`). The Workload is admitted and the job runs. For elastic jobs, the `ElasticJobUngater` controller removes the scheduling gates.

`stopJob` (`reconciler.go:2226`) is the common stop path. It calls `JobWithCustomStop.Stop` or `ComposableJob.Stop` if the job implements them. Otherwise, it calls `Suspend` and `RestorePodSetsInfo` in one patch and records a `Stopped` event.[^pkg-controller-jobframework-reconciler.go]

The job reconciler does not copy Workload conditions to the job. It also does not deactivate a Workload when the job fails: the Workload controller does that, for example for `waitForPodsReady.requeuingStrategy.backoffLimitCount`. The job reconciler writes `spec.active` only for a `JobWithCustomWorkloadActivation`.

```mermaid
flowchart TD
    A[loadJob] --> B{JobWithSkip.Skip?}
    B -- yes --> Z[return]
    B -- no --> C{ShouldFinalize?}
    C -- yes --> C1[finalizeJob + finalizeWorkloads] --> Z
    C -- no --> D{namespace in cache and selected?}
    D -- not found --> R[return NotFound: requeue]
    D -- not selected --> Z
    D -- yes --> E[findTopLevelAncestor]
    E --> F{ignore: no queue name?}
    F -- yes --> Z
    F -- no --> G{top level?}
    G -- no --> G1[reconcileChildJob] --> Z
    G -- yes --> H[ensureOneWorkload]
    H --> I{Workload finished, deleted, or job on hold?}
    I -- yes --> I1[finalize or stop job, release quota or finalizer] --> Z
    I -- no --> J{job.Finished?}
    J -- yes --> J1[set Workload Finished, finalizeJob] --> Z
    J -- no --> K{Workload exists?}
    K -- no --> K1[handleJobWithNoWorkload: create Workload] --> Z
    K -- yes --> L[reclaimable Pods, PodsReady]
    L --> M{Evicted?}
    M -- yes --> M1[stopJob, clear admission when inactive] --> Z
    M -- no --> N{job suspended?}
    N -- yes --> N1{admitted?}
    N1 -- yes --> N2[startJob: RunWithPodSetsInfo] --> Z
    N1 -- no --> N3[sync queue name] --> Z
    N -- no --> O{admitted?}
    O -- no --> O1[stopJob NotAdmitted, except elastic] --> Z
    O -- yes --> P[reconcilePartialPreemption] --> Z
```

### A Namespace missing from the cache requeues the job

After the finalize branch, `ReconcileGenericJob` reads the job's Namespace to apply `managedJobsNamespaceSelector`. On `NotFound` it used to log "Namespace not found; skipping selector check" and return `ctrl.Result{}, nil`. Nothing requeued the job, so a job seen by the job informer before the Namespace informer had seen its namespace stayed suspended with **no Workload** until another event or the next informer resync. This affects every jobframework integration, not only PaddleJob. The PaddleJob integration test hit it when a job was created right after its namespace ([issue #16974](https://github.com/kubernetes-sigs/kueue/issues/16974)). The early return dates from #7493, the Beta graduation of `ManagedJobsNamespaceSelectorAlwaysRespected`. #13021 made the check unconditional when it graduated the gate to GA. Since [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982) the `NotFound` error is returned, so controller-runtime requeues with backoff. `ignoreUnretryableError` does not swallow it. The API server does not create objects in a namespace that does not exist, so a missing Namespace means the cache is behind. A namespace that is really being deleted deletes its jobs first, and their reconcile takes the finalize path, which runs before this read[^pr-16982][^pkg-controller-jobframework-reconciler.go]. Releases: v0.21.0, v0.20.4 ([PR #17843](https://github.com/kubernetes-sigs/kueue/pull/17843)) and v0.19.11 ([PR #17869](https://github.com/kubernetes-sigs/kueue/pull/17869))[^pr-17843][^pr-17869][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Webhook scaffolding

`BaseWebhook[T]` (`base_webhook.go:38`) is a generic webhook that `BaseWebhookFactory` (`base_webhook.go:49`) registers for one job type. At this commit, AppWrapper and the five Kubeflow v1 jobs use it. The other integrations have their own webhook, but they call the same helpers in the same order.[^pkg-controller-jobframework-base_webhook.go]

`Default` (`base_webhook.go:74`) runs four helpers:

1. `ApplyDefaultLocalQueue` (`defaults.go:60`). If the namespace has a LocalQueue named `default`, the job has no queue name, and no Kueue-managed owner, it sets `kueue.x-k8s.io/queue-name: default`. It reads the Namespace only at that point, and skips namespaces that `managedJobsNamespaceSelector` excludes.
2. `ApplyDefaultWorkloadPriorityClass` (`defaults.go:112`). With gate `WorkloadPriorityClassDefaulting`, if a WorkloadPriorityClass named `default` exists, it sets `kueue.x-k8s.io/priority-class: default`. The same owner and namespace checks apply.
3. `ApplyDefaultForSuspend` (`defaults.go:38`). It calls `WorkloadShouldBeSuspended` (`utils.go:128`). That function returns `true` for a job with a queue name and no Kueue-managed ancestor, or for a job without a queue name when `manageJobsWithoutQueueName` is on and the namespace matches. Then `ApplyDefaultForSuspend` suspends the job only if the namespace matches the selector.
4. `ApplyDefaultForManagedBy` (`defaults.go:156`). For a `JobWithManagedBy`, if the ClusterQueue of the LocalQueue has a MultiKueue AdmissionCheck, it sets `managedBy` to `kueue.x-k8s.io/multikueue`. It reads the ClusterQueue from the scheduler cache.

`ValidateCreate` (`base_webhook.go:96`) runs `ValidateJobOnCreate` (`validation.go:101`):

- `ValidateQueueName`: the queue name is a DNS-1123 subdomain. The webhook does not check that the LocalQueue exists.
- `validateCreateForPrebuiltWorkload`: the prebuilt Workload name is valid, and the job type supports prebuilt Workloads (`supportedPrebuiltWlJobGVKs`, `validation.go:81`).
- `validateCreateForMaxExecTime`: `kueue.x-k8s.io/max-exec-time-seconds` is a positive int32.
- `ValidateElasticJobAnnotation`: the elastic-job annotation is allowed only for Job, RayCluster, RayJob, RayService and SparkApplication (`validation.go:74`).
- `ValidateWaitForPodsReadyAnnotation`: the per-Workload WaitForPodsReady annotation.
- With gate `AdmissionGatedBy`, the `admission-gated-by` annotation.

`ValidateUpdate` (`base_webhook.go:112`) runs `ValidateJobOnUpdate` (`validation.go:124`):

- `validateUpdateForQueueName`: the queue name is immutable while the job runs. On a suspended job, a changed non-empty value must be valid. The label cannot be removed in a namespace with a default LocalQueue.
- The prebuilt Workload name is immutable while the job runs.
- The max-exec-time and WorkloadPriorityClass label rules.
- The elastic-job annotation and the partial-preemption opt-in are immutable.
- The WaitForPodsReady and AdmissionGatedBy annotation rules.

A job type that implements `JobWithCustomValidation` adds its own errors after these. The mutating webhook of a `BaseWebhook` job runs on `create` only. See [webhooks](webhooks.md) for the webhook names, paths and verbs.[^pkg-controller-jobframework-validation.go][^pkg-controller-jobframework-defaults.go]

## Integration registration

Each integration package has a `RegisterIntegration(m *IntegrationManager) error` function that calls `m.RegisterIntegration(FrameworkName, IntegrationCallbacks{...})`. `RegisterIntegrations` in `pkg/controller/jobs/jobs.go` calls them in an explicit list. The packages do not register themselves in `init()`.[^pkg-controller-jobs-jobs.go] The batch Job does:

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

The fields of `IntegrationCallbacks` (`integrationmanager.go:57`):[^pkg-controller-jobframework-integrationmanager.go]

| Field | Required | Meaning |
|---|---|---|
| `NewJob` | for `GenericJob` integrations | Returns an empty `GenericJob`. |
| `GVK` | when `NewJob` is not set | The GVK of the job type. Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet use it. |
| `NewReconciler` | yes | The reconciler factory. Most integrations use `NewGenericReconcilerFactory`. Deployment uses `NewNoopReconcilerFactory`. |
| `NewAdditionalReconcilers` | no | More reconcilers for the same type. |
| `SetupWebhook` | yes | Registers the mutating and validating webhooks. |
| `JobType` | yes | An object of the webhook type, for example `&batchv1.Job{}`. |
| `SetupIndexes` | no | Registers field indexes. |
| `AddToScheme` | no | Adds the API types to the manager scheme. |
| `CanSupportIntegration` | no | Extra startup check. SparkApplication and DisaggregatedSet use it to require their feature gates. |
| `MultiKueueAdapter` | no | The MultiKueue adapter (see above). |
| `DependencyList` | no | Deprecated. Use `ImplicitlyEnabledFrameworkNames`. |
| `ImplicitlyEnabledFrameworkNames` | no | Integrations that Kueue enables together with this one. Deployment, StatefulSet, LeaderWorkerSet and DisaggregatedSet name `pod` ([PR #6736](https://github.com/kubernetes-sigs/kueue/pull/6736)). |

At startup, `IntegrationManager.SetupControllers` (`setup.go:52`) does this for each registered integration:[^pkg-controller-jobframework-setup.go]

1. It adds the implicitly enabled integrations to `integrations.frameworks` and checks the dependencies.
2. For an enabled integration, it calls `CanSupportIntegration`. A failure stops the manager.
3. If the API server does not serve the CRD, it registers the webhook now. It starts the controller later, when `WaitForAPI` sees the CRD (`setup.go:97`).
4. If the CRD exists, it creates the reconcilers and the webhook, and marks the integration as enabled.
5. For a disabled integration, it registers a no-op webhook (`setup.go:109`). The installed webhook configuration names every job type with `failurePolicy: Fail`, and the no-op handler accepts these requests.

## How PodSets map to quota

`PodSets()` returns a list of `kueue.PodSet` objects, each with:

- `name`: a logical role (e.g. `driver`, `executor`, `leader`, `worker`).
- `count`: how many pods, and an optional `minCount` for partial admission.
- `template`: a `PodTemplateSpec`. Kueue reads the resource requests from here.

`JobPodSets` (`utils.go:58`) calls `PodSets()` and removes fields that do not affect scheduling (`SanitizePodSets`). Kueue sums the resource requests of all Pods in each PodSet and charges them to the quota. At admission, `getPodSetsInfoFromStatus` (`reconciler.go:2554`) builds one `podset.PodSetInfo` for each PodSet. The info has the count, the node selector and tolerations of the assigned ResourceFlavors, the `podSetUpdates` of the AdmissionChecks, and the Kueue labels and annotations (for example `kueue.x-k8s.io/workload`). `RunWithPodSetsInfo` merges it into the Pod templates.[^pkg-controller-jobframework-reconciler.go]

## Writing a new integration (checklist)

1. Implement `GenericJob` for your CRD type.
2. Implement the optional interfaces that you need, for example `JobWithReclaimablePods` for dynamic reclaim and `JobWithManagedBy` for MultiKueue.
3. Write `SetupWebhook`. Use `BaseWebhookFactory`, or call the `ApplyDefault*` and `ValidateJobOn*` helpers from your own webhook.
4. Add a `RegisterIntegration` function. For an in-tree integration, add it to `RegisterIntegrations` in `pkg/controller/jobs/jobs.go`. Add the webhook names to `config/components/webhook/kustomization.yaml`.
5. Add integration tests under `test/integration/singlecluster/controller/jobs/<kind>/`.

## Mutate third-party CRDs with a merge patch, not `Update`

An integration that vendors a third-party CRD's Go types must not call `client.Update` on the job object. `Update` sends a **full replace** of the object as the *vendored* struct sees it, so any field the cluster's newer CRD has and the vendored struct lacks is silently dropped. The observed failure was TrainJobs stuck unadmitted because Kueue overwrote the older TrainJob scheme with the vendored one on admission ([PR #14836](https://github.com/kubernetes-sigs/kueue/pull/14836), [issue #14722](https://github.com/kubernetes-sigs/kueue/issues/14722)).

Use `clientutil.Patch` (JSON merge patch via `client.MergeFrom`) in `RunWithPodSetsInfo` and `Stop`, matching what `RestorePodSetsInfo` already did. A merge patch carries only the fields that actually changed, so unmodelled fields are never touched. The same hazard applies to MultiKueue's remote-job creation ([issue #14837](https://github.com/kubernetes-sigs/kueue/issues/14837)).

## Ownership markers, not names

When a reconciler resolves a Workload from a **client-supplied** label or annotation (pod-group name, prebuilt-workload name, slice name), the name alone is not an identity. Require a second condition Kueue stamps itself — the `kueue.x-k8s.io/is-group-workload` marker plus an owner-reference *shape* check, in the pod-group case — and apply it on **every** path that reaches the lookup, including the finalize path that runs before the queue-name and namespace-selector checks. See [pod-group: PodGroup Workload adoption is guarded by `is-group-workload`](pod-group.md#podgroup-workload-adoption-is-guarded-by-is-group-workload) ([PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)).

## `RestorePodSetsInfo` takes a context

`RestorePodSetsInfo` now receives `context.Context` (mirroring `RunWithPodSetsInfo`). **ACTION REQUIRED for in-house integrations:** pass the context when calling or implementing it. Integrations that guard on the pod set count (JobSet, MPIJob, the Kubeflow v1 jobs through the shared `kubeflowjob` wrapper, SparkApplication, RayJob, RayCluster, RayService) skip the restore when the job's pod set count does not match the admitted Workload (for example after a worker group is added to a running RayCluster). They log that at V(1) with expected and actual counts. TrainJob has no count guard.[^pkg-controller-jobs-jobset-jobset_controller.go][^pkg-controller-jobs-trainjob-trainjob_controller.go] [PR #13114](https://github.com/kubernetes-sigs/kueue/pull/13114) added the log at V(2). [PR #19138](https://github.com/kubernetes-sigs/kueue/pull/19138) changed it to V(1)[^pr-13114][^pr-19138] (the guard itself is [PR #13025](https://github.com/kubernetes-sigs/kueue/pull/13025), backported in [PR #13111](https://github.com/kubernetes-sigs/kueue/pull/13111)). Per the interface contract, `RestorePodSetsInfo` returns whether it changed anything so callers such as `clientutil.Patch` can skip no-op patches; TrainJob's `Stop` relies on this to stay idempotent[^pr-15652] (see [integration-trainjob](integration-trainjob.md)).

## `FindMatchingWorkloads` only considers Workloads the job controls

`FindMatchingWorkloads` lists Workloads through the owner-reference field index, which matches **all** ownerReferences of the job's GVK, including non-controller ones. The reconciler used to treat every listed Workload as its own, causing a nil-pointer dereference in `EquivalentToWorkload` (a permanent reconcile error loop for that job), deletion of Workloads controlled by other objects (`toDelete` path) and spec overwrite of foreign Workloads for suspended jobs (`toUpdate` path). It now skips (V(5) log at this commit) any listed Workload not controlled by this job before the equivalence check. The UID is deliberately **not** compared there, so stale-UID cleanup through `FinishOrphanedWorkloads` still works; `EquivalentToWorkload` also got a nil guard on the controller owner reference. Pod-group Workloads are controller-less by design and use their own equivalence check, so they are unaffected[^pr-13573] (backports [PR #15526](https://github.com/kubernetes-sigs/kueue/pull/15526), [PR #15527](https://github.com/kubernetes-sigs/kueue/pull/15527)).

## Defaulting must respect `managedJobsNamespaceSelector`

**The LocalQueue path (#13375, v0.20.0).** Before this fix, the Job and `BaseWebhook` `Default()` methods applied the default `queue-name` without checking `managedJobsNamespaceSelector`, so a Job in an *excluded* namespace got `kueue.x-k8s.io/queue-name: default` and was then suspended. Only the Pod webhook checked the selector first. The check now lives in `IntegrationManager.ApplyDefaultLocalQueue` itself, so every integration that calls it is covered: Job, Deployment, JobSet, LWS, MPIJob, Ray*, SparkApplication, StatefulSet, TrainJob and the Kubeflow jobs. It runs only after the cheap eligibility checks: a default LocalQueue exists, the object has no queue name, and its owner is not managed by Kueue. Only then is the Namespace read through the unexported helper `namespaceMatchesSelector`, and a read error is returned from the webhook. Jobs in excluded namespaces are left unchanged. The CHANGELOG lists this only for v0.20.0; no backport entry appears[^pr-13375][^pkg-controller-jobframework-defaults.go][^CHANGELOG-CHANGELOG-0.20.md].

`ApplyDefaultLocalQueue` and `ApplyDefaultWorkloadPriorityClass` both check the namespace selector before mutating and return a Namespace read error from the webhook rather than swallowing it; every Job webhook passes the configured selector through, and the Pod webhook passes `nil` because it already enforced the selector. See [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)[^pr-15851].

## Child jobs: `SkipChildJobSuspension`

A *non-top-level* job is one whose ancestor is a Kueue-managed job, for example a JobSet's child `batch/v1 Job` or a RayJob's RayCluster. For such a job, `ReconcileGenericJob` calls `reconcileChildJob` after the queue-name check and returns (step 8 above). Unless `SkipChildJobSuspension` is on, `reconcileChildJob` first **suspends the child** if the child is not finished, not suspended, and the latest unfinished ancestor Workload is missing or not admitted (`shouldSuspendChildJob` → `getLatestNotFinishedWorkloadForObject(ancestor)`). With workload slicing, it suspends only when that ancestor Workload is evicted. This dates from early integrations. Every supported parent controller (JobSet, Kubeflow Trainer v2, KubeRay ≥ 1.7) now suspends or deletes its own children, so the code mostly generated extra API traffic[^pr-16370][^pkg-controller-jobframework-reconciler.go].

History: this check was **racy with elastic Workload slices under MultiKueue** (Ray autoscaling). Suppose a worker scales W0 → W1 → W2. Slice W1 is already finished, while W2 does not yet have an owner reference to the worker-side RayJob. In that window the ancestor lookup returned nil, and the generic reconciler suspended the running child RayCluster, even though W2 was already admitted.

Since [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212), when the ancestor has no unfinished Workload, `shouldSuspendChildJob` calls `admittedSliceOfPrebuiltWorkload(ancestor)`. For a workload-slice ancestor, that function finds the latest admitted, unfinished slice in the slice chain of the ancestor's prebuilt Workload. The ancestor does not have to own the slice. The reconciler suspends the child only if no such slice exists.[^pr-20212][^pkg-controller-jobframework-reconciler.go-childjob-2d1f]

- Gate **`SkipChildJobSuspension`**: when enabled, `shouldSuspendChildJob` returns `false` and the child's lifecycle is left to the ancestor's controller. When disabled, the old behaviour applies. #16370 introduced it as Beta and on; #16436 downgraded it to **Alpha, off by default** (versioned 0.20) "to have more time to evaluate". Issue-16457 asked to graduate the gate to Beta. It was closed on 2026-12-02, and the gate stays Alpha: the author wrote that the gate will not graduate because of #19572. On main, the gate is Alpha, off ([`kube_features.go:1550`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1550-L1551))[^pr-16436][^issue-16457][^pkg-features-kube_features.go-2d1f].
- Backports: release-0.19 ([PR #16460](https://github.com/kubernetes-sigs/kueue/pull/16460), **v0.19.8**) and release-0.18 ([PR #16461](https://github.com/kubernetes-sigs/kueue/pull/16461)), both Alpha/off, with the gate version adjusted to the branch[^pr-16460][^CHANGELOG-CHANGELOG-0.19.md].
- **Dependency**: on main, `MultiKueueRayInTreeAutoscaling` depends on `MultiKueue` and `ElasticJobsViaWorkloadSlices` only[^pkg-features-kube_features.go-2d1f]. History: [PR #16470](https://github.com/kubernetes-sigs/kueue/pull/16470) (v0.20.1 via pr-16814) added `SkipChildJobSuspension` as a third dependency, and startup validation failed without it[^pr-16470]. [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212) (milestone v0.22) removed this dependency, and added the admitted-slice check above[^pr-20212].
- RayService caveat raised in review: KubeRay < 1.7 relied on Kueue to suspend a RayService's child. With KubeRay ≥ 1.7, suspending a RayService deletes its children[^pr-16370]. See [integration-rayjob: RayService suspend uses the top-level `spec.suspend` (KubeRay ≥ 1.7)](integration-rayjob.md#rayservice-suspend-uses-the-top-level-specsuspend-kuberay--17).

## Internal labels and annotations are never inherited

Some Kueue labels and annotations are read by controllers that **trust** them. A configuration could ask for these keys to be copied from the Job or Pod onto its Workload, either through `integrations.labelKeysToCopy` or as `CustomMetricLabels` sources. That let a job author forge them. #14227 makes `WithLabelKeysToCopy` / `WithAnnotationsToCopy` drop these keys whatever the configuration says. Every path that copies metadata onto a Workload reads its keys from these two options, including the pod group and the LWS adapter[^pr-16773][^pkg-controller-jobframework-reconciler.go]:

- labels (`nonInheritableLabels`): `kueue.x-k8s.io/multikueue-origin`, `kueue.x-k8s.io/concurrent-admission-parent`, `kueue.x-k8s.io/job-uid`;
- annotations (`nonInheritableAnnotations`): `component-workload-index`, `job-owner-gvk`, `job-owner-name`, `workload-allowed-resource-flavors`, `workload-slice-name`, `workload-slice-replacement-for`, `is-group-workload` (all `kueue.x-k8s.io/`).

What the keys protect: `multikueue-origin` marks a Workload as MultiKueue-placed for the worker watch, the GC and `ValidateRemoteObjectOwnership`. The list had `priority-boost` until PR #19177 made the boost the `spec.priorityBoost` field. Kueue no longer reads that annotation, so the list does not need it. `job-owner-*` are read by MultiKueue ahead of the owner reference. MultiKueue's remote copy is built by `cloneForCreate`, not from these options, so it is unaffected. `job-uid` is filtered too, but integrations write the real owner UID right after building the Workload. Shipped in **v0.20.1 (pr-16773) and v0.19.8 (pr-16774)**.

The configuration is still **accepted**, because refusing it would break existing setups. Instead, since #16779 the manager logs any `labelKeysToCopy` entries that `NonInheritableLabelsIn` reports, once at startup (v0.20.1 pr-16874, v0.19.8 pr-16878). Since [PR #19034](https://github.com/kubernetes-sigs/kueue/pull/19034), this log is at V(1), so the default verbosity does not show it.[^cmd-kueue-app-server.go][^pr-19034] #16881 removed the log mention from the API field comment and added a "keep in sync" note on the two lists. Workload-scoped custom metric sources are not checked, because a metric naming an internal key reports the Workload's own value[^pr-16779][^pr-16881][^CHANGELOG-CHANGELOG-0.20.md]. Copying annotations generally is now supported by `integrations.annotationKeysToCopy` (see below).

### `integrations.annotationKeysToCopy` (Beta, gate `AnnotationKeysToCopy`, v0.21; pr-19088, fixes issue-16471)

A list of annotation keys that Kueue copies from the job into the Workload **at creation**, for every integration; it mirrors `labelKeysToCopy`. Validation rejects keys that are not qualified names and keys in the `kueue.x-k8s.io` domain or its subdomains. The set builder lives in `jobframework.KeysToCopy`: with `CustomMetricLabels` on it adds the Workload-sourced metric sources, then removes reserved keys and logs them once at startup. `NewWorkload` and the pod-group path no longer check `CustomMetricLabels` themselves; they copy the set they receive. With the gate off the field is ignored. A `labelKeysToCopy` case for LeaderWorkerSet was added as its prerequisite[^pr-19088].

### Jobs outside `managedJobsNamespaceSelector` are neither suspended nor handed to MultiKueue

Since `ManagedJobsNamespaceSelectorAlwaysRespected` went GA (v0.19) the job reconciler skips every job in a non-matching namespace, with or without a queue-name label. Two webhook defaults still ignored the selector[^pr-19270][^pr-19306][^issue-19269][^issue-19305] (backported to 0.19/0.20):

- `ApplyDefaultForSuspend` suspended any job that had a queue name, so such a job (for example in `kube-system` with the default selector) stayed suspended forever. It now leaves jobs in unmanaged namespaces alone. `WorkloadShouldBeSuspended` itself is unchanged: StatefulSet, Deployment and LeaderWorkerSet use it in their own reconcilers, and a queued StatefulSet outside the selected namespaces is still managed.
- `ApplyDefaultForManagedBy` set `spec.managedBy: kueue.x-k8s.io/multikueue` when the LocalQueue's ClusterQueue had a MultiKueue AdmissionCheck, so nothing dispatched the job and its own controller ignored it. It now takes the context, client and selector, reads the Namespace only when it would otherwise set `managedBy`, and returns that read's error. It resolves the ClusterQueue through the scheduler cache (`Cache.ClusterQueueForLocalQueue`, which keeps held LocalQueues) rather than the queue manager, so a job created while its LocalQueue is `Hold`/`HoldAndDrain` still gets `managedBy`[^pr-20113] (see [multikueue](multikueue.md), section on held LocalQueues).


## A finished prebuilt Workload is not adopted

A job that names a prebuilt Workload (`kueue.x-k8s.io/prebuilt-workload-name`) is matched in the prebuilt branch of `ensureOneWorkload`. That branch already ignored a Workload controlled by another object. It did not check whether the Workload was finished. If a deleted predecessor had left a finished Workload with that name, a new job adopted it and was finalized at once: the Workload finalizer was removed and the job kept running **unmanaged and without a quota reservation** ([issue #16736](https://github.com/kubernetes-sigs/kueue/issues/16736)).

[PR #16994](https://github.com/kubernetes-sigs/kueue/pull/16994) adds a second guard right after the controller check[^pkg-controller-jobframework-reconciler.go]:

- `workload.IsFinished(wl) && !workloadOwnedBy(wl, job)` → log `"Skipping finished prebuilt Workload"` at V(3) and return no Workload. PR #16994 logged `"WARNING: The prebuilt workload is already finished"` at V(2). [PR #17747](https://github.com/kubernetes-sigs/kueue/pull/17747) changed the message and the level.[^pr-17747] The reconciler also records a Warning event `PrebuiltWorkloadFinished` on the job. It does not record the event when an admitted Workload slice replaced the finished slice.[^pkg-controller-jobframework-reconciler.go-prebuilt-0d9e] The job is then stopped with the usual missing-workload message and `ErrPrebuiltWorkloadNotFound`, the same path as a missing prebuilt Workload. If an admitted slice replaced the finished slice, the reconciler does not stop the job. It waits until the job points at the replacement.[^pkg-controller-jobframework-reconciler.go-prebuilt-0d9e] The leftover Workload is not modified.
- A finished Workload that the job **does** own is still returned, so normal completion is unchanged: the job is finalized and the Workload finalizer is removed.
- The check is in the shared branch, so it covers every integration that supports prebuilt Workloads, including composable jobs, before `EnsureWorkloadOwnedByAllMembers` / `EnsurePrebuiltWorkloadOwnership` adds owner references.

Releases: v0.21.0, v0.20.3 (pr-17529) and v0.19.10 (pr-17530)[^pr-17529][^pr-17530][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. [PR #17552](https://github.com/kubernetes-sigs/kueue/pull/17552) (issue #17542) added the Warning events for a refused prebuilt Workload. Before it, the refusal had only the V(3) log. A prebuilt Workload that another object controls gets the event `PrebuiltWorkloadHasAnotherController`. Both events use the action `PrebuiltWorkloadRefused`.[^pr-17552][^pkg-controller-jobframework-events.go]

## `kueue.x-k8s.io/workload` is always set on the PodTemplate

When a job starts, `getPodSetsInfoFromStatus` builds each PodSet's `PodSetInfo` from the admission, and `RunWithPodSetsInfo` merges it into the Pod template. Since [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412) (fixes issue-15400; shipped in v0.21.0, not in the release-0.20 notes) the info **always** carries the annotation `kueue.x-k8s.io/workload: <workload name>`. Before, it was added only if `TopologyAwareScheduling` or `SchedulerLibraryIntegration` was enabled, or `WaitForPodsReadyUnscheduledTimeout` was enabled together with pod-scheduled tracking. The function lost its `annotateWorkload` parameter[^pkg-controller-jobframework-reconciler.go][^pr-15412].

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

## A start that the API server rejects as invalid finishes the Workload (issue-17907)

`reconcileSuspendedJob` finishes the Workload with reason `FailedToStart` in two cases:

- `podset.IsPermanent` is true. That is for `ErrInvalidPodsetInfo`, `ErrInvalidPodSetUpdate`, and each error that `podset.PermanentStartError` wraps.
- The job is not a `ComposableJob`, and `apierrors.IsInvalid` is true for the `startJob` error.

Each other `startJob` error goes back to the controller requeue. A `ComposableJob` (for example a pod group) keeps the retry for an `Invalid` error, because some members can already run. Finishing the Workload would release their quota[^pkg-controller-jobframework-reconciler.go-start-0d9e][^pkg-podset-podset.go-permanent-354e][^pr-20914].

A single Pod also implements `ComposableJob`, but it starts with one patch. `Pod.Run` wraps an `Invalid` error from that patch in `podset.PermanentStartError`. Thus a single-Pod Workload finishes with `FailedToStart`, and the Pod stays gated. The `Finished` message is the API error, without a prefix. A pod group still retries an `Invalid` error. Other errors of the single-Pod patch are not changed and go back to the requeue[^pkg-controller-jobs-pod-pod_controller.go-start-354e][^pr-21186].

An integration that must mark one start error as permanent can use `podset.PermanentStartError(err)`. Do not use `podset.BadPodSetsUpdateError` for this. That error is for AdmissionCheck `PodSetUpdate` conflicts, and it adds a misleading prefix to the message[^pr-21186-r4923874176].

History: before [PR #20914](https://github.com/kubernetes-sigs/kueue/pull/20914), only `podset.IsPermanent` finished the Workload[^pkg-controller-jobframework-reconciler.go-start-a3b8]. Issue #17907 gave an example. The API server accepts a suspended Job whose `spec.template.metadata.annotations` use the full 262,144 bytes. `getPodSetsInfoFromStatus` then adds `kueue.x-k8s.io/workload: <name>`, and the API server rejects the unsuspend patch with "Too long". The Workload stayed admitted and held quota until `waitForPodsReady` evicted it. Then it was admitted again and failed in the same way[^issue-17907]. The release-0.20 backport of PR #20914, [PR #21185](https://github.com/kubernetes-sigs/kueue/pull/21185), shipped in v0.20.11[^CHANGELOG-CHANGELOG-0.20.md-354e].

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

[^keps-369-job-interface-kep.yaml]: [`keps/369-job-interface/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/369-job-interface/kep.yaml)
[^keps-369-job-interface-README.md]: [`keps/369-job-interface/README.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/369-job-interface/README.md)
[^pkg-controller-jobframework-interface.go]: [`pkg/controller/jobframework/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pr-16754]: [PR #16754](https://github.com/kubernetes-sigs/kueue/pull/16754)
[^pkg-controller-jobs-rayjob-rayjob_controller.go]: [`pkg/controller/jobs/rayjob/rayjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go)
[^pr-12948]: [PR #12948](https://github.com/kubernetes-sigs/kueue/pull/12948)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-controller-jobframework-multikueue.go]: [`pkg/controller/jobframework/multikueue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/multikueue.go)
[^pr-16982]: [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982)
[^pr-17843]: [PR #17843](https://github.com/kubernetes-sigs/kueue/pull/17843)
[^pr-17869]: [PR #17869](https://github.com/kubernetes-sigs/kueue/pull/17869)
[^pkg-controller-jobframework-base_webhook.go]: [`pkg/controller/jobframework/base_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/base_webhook.go)
[^pkg-controller-jobframework-integrationmanager.go]: [`pkg/controller/jobframework/integrationmanager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/integrationmanager.go)
[^pr-13114]: [PR #13114](https://github.com/kubernetes-sigs/kueue/pull/13114)
[^pr-15652]: [PR #15652](https://github.com/kubernetes-sigs/kueue/pull/15652)
[^pr-13573]: [PR #13573](https://github.com/kubernetes-sigs/kueue/pull/13573)
[^pr-13375]: [PR #13375](https://github.com/kubernetes-sigs/kueue/pull/13375)
[^pkg-controller-jobframework-defaults.go]: [`pkg/controller/jobframework/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/defaults.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.20.md)
[^pr-15851]: [PR #15851](https://github.com/kubernetes-sigs/kueue/pull/15851)
[^pr-16370]: [PR #16370](https://github.com/kubernetes-sigs/kueue/pull/16370)
[^pr-16436]: [PR #16436](https://github.com/kubernetes-sigs/kueue/pull/16436)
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
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go)
[^pr-13775]: [PR #13775](https://github.com/kubernetes-sigs/kueue/pull/13775)
[^pr-18520]: [PR #18520](https://github.com/kubernetes-sigs/kueue/pull/18520)
[^issue-18419]: [issue #18419](https://github.com/kubernetes-sigs/kueue/issues/18419)
[^pr-18010]: [PR #18010](https://github.com/kubernetes-sigs/kueue/pull/18010)
[^pr-18329]: [PR #18329](https://github.com/kubernetes-sigs/kueue/pull/18329)
[^pr-18218]: [PR #18218](https://github.com/kubernetes-sigs/kueue/pull/18218)
[^pr-18803]: [PR #18803](https://github.com/kubernetes-sigs/kueue/pull/18803)
[^pr-18600]: [PR #18600](https://github.com/kubernetes-sigs/kueue/pull/18600)
[^issue-16457]: [issue #16457](https://github.com/kubernetes-sigs/kueue/issues/16457)
[^pr-14590]: [PR #14590](https://github.com/kubernetes-sigs/kueue/pull/14590)
[^pr-18555]: [PR #18555](https://github.com/kubernetes-sigs/kueue/pull/18555)
[^pkg-controller-jobs-jobs.go]: [`pkg/controller/jobs/jobs.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobs.go)
[^pkg-controller-jobframework-setup.go]: [`pkg/controller/jobframework/setup.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/setup.go)
[^pkg-controller-jobs-jobset-jobset_controller.go]: [`pkg/controller/jobs/jobset/jobset_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/jobs/jobset/jobset_controller.go#L158-L165)
[^pkg-controller-jobs-trainjob-trainjob_controller.go]: [`pkg/controller/jobs/trainjob/trainjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/jobs/trainjob/trainjob_controller.go#L434-L441)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/cmd/kueue/app/server.go#L802-L804)
[^pr-19138]: [PR #19138](https://github.com/kubernetes-sigs/kueue/pull/19138)
[^pr-19034]: [PR #19034](https://github.com/kubernetes-sigs/kueue/pull/19034)
[^pr-17747]: [PR #17747](https://github.com/kubernetes-sigs/kueue/pull/17747)
[^pr-20298]: [PR #20298](https://github.com/kubernetes-sigs/kueue/pull/20298)
[^pkg-controller-jobs-job-job_multikueue_adapter.go]: [`pkg/controller/jobs/job/job_multikueue_adapter.go#L236-L262`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/jobs/job/job_multikueue_adapter.go#L236-L262)
[^pkg-controller-admissionchecks-multikueue-workload.go]: [`pkg/controller/admissionchecks/multikueue/workload.go#L163-L179`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/admissionchecks/multikueue/workload.go#L163-L179)
[^pkg-controller-jobframework-reconciler.go-start-a3b8]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L819-L834)
[^pkg-podset-podset.go-permanent-354e]: [`pkg/podset/podset.go#L290-L305`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/podset/podset.go#L290-L305)
[^pkg-controller-jobs-pod-pod_controller.go-start-354e]: [`pkg/controller/jobs/pod/pod_controller.go#L347-L356`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/pod/pod_controller.go#L347-L356)
[^pr-21186]: [PR #21186](https://github.com/kubernetes-sigs/kueue/pull/21186)
[^pr-21186-r4923874176]: [PR #21186 review comment](https://github.com/kubernetes-sigs/kueue/pull/21186#discussion_r4923874176)
[^pkg-controller-jobframework-errors.go-354e]: [`pkg/controller/jobframework/errors.go#L27-L42`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/errors.go#L27-L42)
[^pr-21089]: [PR #21089](https://github.com/kubernetes-sigs/kueue/pull/21089)
[^CHANGELOG-CHANGELOG-0.20.md-354e]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.11)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md)
[^issue-17907]: [Issue #17907](https://github.com/kubernetes-sigs/kueue/issues/17907)
[^pr-20914]: [PR #20914](https://github.com/kubernetes-sigs/kueue/pull/20914)
[^pr-17552]: [PR #17552](https://github.com/kubernetes-sigs/kueue/pull/17552)
[^pkg-controller-jobframework-reconciler.go-start-0d9e]: [`pkg/controller/jobframework/reconciler.go#L819-L836`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L819-L836)
[^pkg-controller-jobframework-reconciler.go-prebuilt-0d9e]: [`pkg/controller/jobframework/reconciler.go#L1354-L1372`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1354-L1372)
[^pkg-controller-jobframework-events.go]: [`pkg/controller/jobframework/events.go#L38-L39`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/events.go#L38-L39)
[^pr-20212]: [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212)
[^pkg-features-kube_features.go-2d1f]: [`pkg/features/kube_features.go#L1153`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1153)
[^pkg-controller-jobframework-reconciler.go-childjob-2d1f]: [`pkg/controller/jobframework/reconciler.go#L1056-L1090`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobframework/reconciler.go#L1056-L1090)
[^pkg-controller-jobframework-reconciler.go-finalize-2d1f]: [`pkg/controller/jobframework/reconciler.go#L909-L946`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobframework/reconciler.go#L909-L946)
[^pkg-controller-jobs-rayjob-rayjob_controller.go-skip-2d1f]: [`pkg/controller/jobs/rayjob/rayjob_controller.go#L97`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobs/rayjob/rayjob_controller.go#L97)
