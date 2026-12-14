---
type: Integration
title: "Integration: Kubeflow training jobs"
description: "Kueue integrates with the Kubeflow Training Operator's job types — PyTorchJob, TFJob, MPIJob, PaddleJob, XGBoostJob, JAXJob (MXJob support was removed in v0.11, #4077). Each has its own controller and its own replica-type decomposition; Kueue's per-integration adapter maps replica types to PodSets."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16972
    resource: https://github.com/kubernetes-sigs/kueue/pull/16972
  - id: pr-16973
    resource: https://github.com/kubernetes-sigs/kueue/pull/16973
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-16982
    resource: https://github.com/kubernetes-sigs/kueue/pull/16982
  - id: pr-17843
    resource: https://github.com/kubernetes-sigs/kueue/pull/17843
  - id: pr-17869
    resource: https://github.com/kubernetes-sigs/kueue/pull/17869
  - id: issue-16974
    resource: https://github.com/kubernetes-sigs/kueue/issues/16974
  - id: pr-17689
    resource: https://github.com/kubernetes-sigs/kueue/pull/17689
  - id: pr-17640
    resource: https://github.com/kubernetes-sigs/kueue/pull/17640
  - id: pr-17730
    resource: https://github.com/kubernetes-sigs/kueue/pull/17730
  - id: pr-17731
    resource: https://github.com/kubernetes-sigs/kueue/pull/17731
  - id: pr-17666
    resource: https://github.com/kubernetes-sigs/kueue/pull/17666
  - id: pr-17672
    resource: https://github.com/kubernetes-sigs/kueue/pull/17672
  - id: pr-13714
    resource: https://github.com/kubernetes-sigs/kueue/pull/13714
  - id: issue-12564
    resource: https://github.com/kubernetes-sigs/kueue/issues/12564
  - id: pkg-controller-jobs-kubeflow-kubeflowjob-kubeflowjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go
  - id: pkg-controller-jobs-mpijob-mpijob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go
  - id: pkg-controller-jobs-kubeflow-jobs-pytorchjob-pytorchjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/kubeflow/jobs/pytorchjob/pytorchjob_controller.go
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:04:05Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration: Kubeflow training jobs

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-kubeflow-kubeflowjob-kubeflowjob_controller.go][^pkg-controller-jobs-mpijob-mpijob_controller.go]

All links are at commit `272f3f31`.

| Item | Code |
| :--- | :--- |
| Packages | `pkg/controller/jobs/kubeflow/kubeflowjob` (shared code), `pkg/controller/jobs/kubeflow/jobs/{pytorchjob,tfjob,xgboostjob,paddlejob,jaxjob}` (one package for each kind), and `pkg/controller/jobs/mpijob` (MPIJob, a separate implementation) |
| Framework names | `kubeflow.org/pytorchjob`, `kubeflow.org/tfjob`, `kubeflow.org/xgboostjob`, `kubeflow.org/paddlejob`, `kubeflow.org/jaxjob`, `kubeflow.org/mpijob` |
| Feature gate | None for these integrations. |
| Interfaces | `GenericJob`, `JobWithPriorityClass`, `JobWithCustomValidation`, `JobWithManagedBy` ([`kubeflowjob_controller.go:42`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L42)). MPIJob has no `JobWithCustomValidation` ([`mpijob_controller.go:76`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go#L76)). |
| PodSets | One PodSet for each replica type that has a non-nil spec, in a fixed order ([`PodSets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L114), [`OrderedReplicaTypes`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L186)). `count` is `replicas`, default 1 ([`kubeflowjob_controller.go:236`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L236)). Order: PyTorchJob `Master, Worker`; TFJob `Chief, Master, PS, Worker, Eval`; XGBoostJob and PaddleJob `Master, Worker`; JAXJob `Worker`; MPIJob `Launcher, Worker` ([`mpijob_controller.go:236`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go#L236)). |
| Suspend | `spec.runPolicy.suspend: true` ([`kubeflowjob_controller.go:51`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L51), [`mpijob_controller.go:88`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go#L88)). |
| Resume | [`RunWithPodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L59) sets `suspend: false` and merges the PodSetInfos by position in the replica order. It defaults the Pod index offset of a PodSet group. MPIJob does that only without `runLauncherAsWorker` ([`mpijob_controller.go:135`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go#L135)). |
| Restore | [`RestorePodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L81) does nothing if the PodSet count differs from the Workload. |
| Finished | The `Succeeded` or `Failed` job condition ([`kubeflowjob_controller.go:100`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L100), [`mpijob_controller.go:181`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go#L181)). |
| PodsReady | The `Running` job condition is `True` ([`kubeflowjob_controller.go:145`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L145), [`mpijob_controller.go:209`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go#L209)). |
| Priority | `spec.runPolicy.schedulingPolicy.priorityClass`, else the first replica template with a `priorityClassName` ([`PriorityClass`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L173)). |
| MultiKueue | Each kind has an adapter. The Kubeflow v1 kinds share [`kubeflowjob.NewMKAdapter`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_multikueue_adapter.go#L55). MPIJob has [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_multikueue_adapter.go#L42). |
| TAS | The Pod index label is `training.kubeflow.org/replica-index`. With TAS on, `ValidateOnCreate` checks the TAS annotations of each replica ([`kubeflowjob_controller.go:197`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L197)). |
| Elastic | Not supported. These integrations do not use WorkloadSlices. |
| Dependencies | `github.com/kubeflow/training-operator` v1.9.4 and `github.com/kubeflow/mpi-operator` v0.8.2 in `go.mod`. |

## The common pattern

Kubeflow training jobs share a shape: a map from replica type to replica spec defines per-role replica counts and templates (e.g. `Master`, `Worker`, `PS`, `Chief`, `Launcher`). Kueue produces one PodSet per replica type.

Each kind has its own name for this map field. The fields are `pytorchReplicaSpecs`, `tfReplicaSpecs`, `xgbReplicaSpecs`, `paddleReplicaSpecs`, `jaxReplicaSpecs` and, for MPIJob, `mpiReplicaSpecs`.[^pkg-controller-jobs-kubeflow-jobs-pytorchjob-pytorchjob_controller.go][^pkg-controller-jobs-mpijob-mpijob_controller.go]

All support `.spec.runPolicy.suspend` (mirroring `batch/v1.Job`), which Kueue toggles exactly the same way as the batch Job integration.

## Per-type notes

### MPIJob

Oldest Kubeflow integration ([issue #65](https://github.com/kubernetes-sigs/kueue/issues/65) — Support kubeflow's MPIJob, [issue #577](https://github.com/kubernetes-sigs/kueue/issues/577)). Has Launcher + Workers. The `managedBy` feature allows delegating lifecycle to Kueue under MultiKueue ([issue #3257](https://github.com/kubernetes-sigs/kueue/issues/3257)). Common friction: Pod `nodeSelector` not matching the MPIJob-level selector ([issue #3400](https://github.com/kubernetes-sigs/kueue/issues/3400)). Error messages when the CRD isn't installed were weak ([issue #665](https://github.com/kubernetes-sigs/kueue/issues/665)).

### PyTorchJob

Has Master + Workers. Gang scheduling is frequently requested ([issue #2796](https://github.com/kubernetes-sigs/kueue/issues/2796)). Early integration didn't propagate ResourceFlavor nodeLabels onto the Pods ([issue #1407](https://github.com/kubernetes-sigs/kueue/issues/1407)). Docs caught up in sample-pytorchjob refreshes ([issue #1910](https://github.com/kubernetes-sigs/kueue/issues/1910)). Cleanup-on-completion edges: "Consider pytorchJob cleanPodPolicy in kueue" ([issue #1574](https://github.com/kubernetes-sigs/kueue/issues/1574)).

### TFJob

Legacy TensorFlow operator job. Known preemption edge: "Broken preemption on TFJob with non default `runPolicy.ttlSecondsAfterFinished`" ([issue #2923](https://github.com/kubernetes-sigs/kueue/issues/2923)). Considered together with PyTorchJob in early adoption discussions ([issue #652](https://github.com/kubernetes-sigs/kueue/issues/652) — Can we use tfjob or pytorchjob in kueue?).

### XGBoostJob, PaddleJob, JAXJob

Lighter traffic; adapters follow the same pattern. Representative MultiKueue flake: "[Flaky] Should run a kubeflow XGBoostJob" ([issue #2838](https://github.com/kubernetes-sigs/kueue/issues/2838)). PaddleJob test flakes ([issue #2901](https://github.com/kubernetes-sigs/kueue/issues/2901)). JAXJob is the most recent addition.

The PaddleJob "Workload creation timeout" flake ([issue #16974](https://github.com/kubernetes-sigs/kueue/issues/16974)) was not specific to PaddleJob. `ReconcileGenericJob` dropped the reconcile when the job's Namespace was not yet in the informer cache, so the job stayed suspended without a Workload. Since [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982) the reconcile is requeued instead. This applies to every integration. See [job-framework-interface: A Namespace missing from the cache requeues the job](job-framework-interface.md#a-namespace-missing-from-the-cache-requeues-the-job)[^pr-16982].

## Gang scheduling caveats

Training jobs benefit from `WaitForPodsReady` (see [gang-scheduling](gang-scheduling.md)), but specific replica-type ordering (e.g. Launcher starts before Workers in MPIJob) can interact with PodsReady counting. Platform teams enable it per CQ.

## ProvisioningRequest

"MPIJobs can't run with ProvisioningRequest with DWS" ([issue #2260](https://github.com/kubernetes-sigs/kueue/issues/2260)) is an example of an [admission-check](admission-check.md) that couldn't fully reserve the gang's capacity for the replica-typed PodSets.

## MultiKueue

Each Kubeflow type needs its own MultiKueue adapter; adoption has been incremental. PyTorchJob and MPIJob E2E coverage on worker clusters grew over time ([issue #5258](https://github.com/kubernetes-sigs/kueue/issues/5258) for PyTorchJob E2E). MultiKueue + priority-class mutation on Kubeflow workloads ([issue #7429](https://github.com/kubernetes-sigs/kueue/issues/7429)).

## TAS

Topology-aware PyTorchJobs ([issue #1476](https://github.com/kubernetes-sigs/kueue/issues/1476) — pytorchjobs scheduling unaware of node resource topology) were an explicit motivator for [topology-aware-scheduling](topology-aware-scheduling.md). MPIJob + TAS flakes are actively tracked ([issue #3696](https://github.com/kubernetes-sigs/kueue/issues/3696)).

Rank-ordered ungating for grouped Kubeflow v1 jobs and MPIJobs (`kueue.x-k8s.io/podset-group-name`) was fixed by [PR #17689](https://github.com/kubernetes-sigs/kueue/pull/17689) and [PR #17640](https://github.com/kubernetes-sigs/kueue/pull/17640). See [topology-aware-scheduling](topology-aware-scheduling.md) for the full rules. In short:

- **Kubeflow v1 grouped PodSets** (e.g. PyTorchJob Master + Worker) now get `kueue.x-k8s.io/pod-index-offset: "0"` in `RunWithPodSetsInfo`, applied after `podset.Merge`. The same default applies to **MPIJob without `runLauncherAsWorker`**[^pr-17689]. The fix shipped in v0.21.0, v0.20.4 (#17730) and v0.19.11 (#17731).[^CHANGELOG-CHANGELOG-0.21.md]
- **MPIJob with `runLauncherAsWorker: true`** gets no default. When it is grouped, the MPIJob webhook accepts an unset or `"1"` Worker `pod-index-offset` and rejects any other value. This fixes a regression from #17289, which shipped in v0.20.3 / v0.19.10: grouped MPIJobs whose Worker offset is `"1"` stayed suspended[^pr-17640]. The fix shipped in v0.21.0, v0.20.4 (#17666) and v0.19.11 (#17672).[^CHANGELOG-CHANGELOG-0.21.md]

## MPIJob: nil replica specs

`orderedReplicaTypes()` in `pkg/controller/jobs/mpijob/mpijob_controller.go` checked only key presence in `MPIJobSpec.MPIReplicaSpecs`, so a key with a nil `*ReplicaSpec` value (e.g. `Launcher`) would panic in `PodSets()`. It now skips nil specs. This is defense in depth: the CRD schema is not `nullable`, so API-server pruning already strips null values, and the case was not reachable through a real cluster (only via programmatically built objects)[^pr-13714][^issue-12564].

## Queue-name changes are validated on update

These webhooks did not re-run create-time validation on update, so a suspended job could switch `kueue.x-k8s.io/queue-name` to a valid label value that is not a valid LocalQueue name (for example `Bad_Queue`). The job reconciler then failed on every retry. Since #16221 a changed, non-empty value is validated (shipped in **v0.20.2** via pr-16972 and **v0.19.9** via pr-16973, per raw/kueue/CHANGELOG/CHANGELOG-0.20.md and CHANGELOG-0.19.md). See [job-framework-interface: Queue-name format is validated on update](job-framework-interface.md#queue-name-format-is-validated-on-update)[^pr-16973].

## Related pages

- [integrations](integrations.md) — integration mechanics.
- [workload](workload.md) — per-replica-type PodSets.
- [gang-scheduling](gang-scheduling.md) — WaitForPodsReady.
- [topology-aware-scheduling](topology-aware-scheduling.md) — placement for bandwidth-sensitive training.
- [multikueue](multikueue.md) — cross-cluster dispatch.
- [job-framework-interface](job-framework-interface.md)

[^pr-16982]: [PR #16982](https://github.com/kubernetes-sigs/kueue/pull/16982)
[^pr-17689]: [PR #17689](https://github.com/kubernetes-sigs/kueue/pull/17689)
[^pr-17640]: [PR #17640](https://github.com/kubernetes-sigs/kueue/pull/17640)
[^pr-13714]: [PR #13714](https://github.com/kubernetes-sigs/kueue/pull/13714)
[^issue-12564]: [issue #12564](https://github.com/kubernetes-sigs/kueue/issues/12564)
[^pr-16973]: [PR #16973](https://github.com/kubernetes-sigs/kueue/pull/16973)
[^pkg-controller-jobs-kubeflow-kubeflowjob-kubeflowjob_controller.go]: [`pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go)
[^pkg-controller-jobs-mpijob-mpijob_controller.go]: [`pkg/controller/jobs/mpijob/mpijob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/mpijob/mpijob_controller.go)
[^pkg-controller-jobs-kubeflow-jobs-pytorchjob-pytorchjob_controller.go]: [`pkg/controller/jobs/kubeflow/jobs/pytorchjob/pytorchjob_controller.go#L112`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/kubeflow/jobs/pytorchjob/pytorchjob_controller.go#L112)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md), and the v0.20.4 and v0.19.11 sections of `CHANGELOG-0.20.md` and `CHANGELOG-0.19.md`
