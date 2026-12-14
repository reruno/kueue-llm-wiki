---
type: Integration
title: "Integration: TrainJob"
description: "Kueue integrates with the Kubeflow Trainer v2 `TrainJob` CRD, delegating PodSet discovery to the child JobSet and supporting MultiKueue cross-cluster dispatch with full status synchronization."
tags: [integrations]
sources:
  - id: pkg-controller-jobs-trainjob-trainjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go
  - id: pkg-controller-jobs-trainjob-trainjob_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/trainjob/trainjob_multikueue_adapter.go
  - id: pkg-controller-jobs-trainjob-trainjob_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_webhook.go
  - id: pr-17563
    resource: https://github.com/kubernetes-sigs/kueue/pull/17563
  - id: pr-17571
    resource: https://github.com/kubernetes-sigs/kueue/pull/17571
  - id: pr-17572
    resource: https://github.com/kubernetes-sigs/kueue/pull/17572
  - id: pr-17862
    resource: https://github.com/kubernetes-sigs/kueue/pull/17862
  - id: pr-17871
    resource: https://github.com/kubernetes-sigs/kueue/pull/17871
  - id: pr-17872
    resource: https://github.com/kubernetes-sigs/kueue/pull/17872
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18730
    resource: https://github.com/kubernetes-sigs/kueue/pull/18730
  - id: pr-15652
    resource: https://github.com/kubernetes-sigs/kueue/pull/15652
  - id: pr-15567
    resource: https://github.com/kubernetes-sigs/kueue/pull/15567
  - id: pr-15568
    resource: https://github.com/kubernetes-sigs/kueue/pull/15568
  - id: pr-20586
    resource: https://github.com/kubernetes-sigs/kueue/pull/20586
  - id: pr-20588
    resource: https://github.com/kubernetes-sigs/kueue/pull/20588
  - id: issue-20383
    resource: https://github.com/kubernetes-sigs/kueue/issues/20383
  - id: site-content-en-docs-overview-_index.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/content/en/docs/overview/_index.md
  - id: pr-10829
    resource: https://github.com/kubernetes-sigs/kueue/pull/10829
  - id: pr-20838
    resource: https://github.com/kubernetes-sigs/kueue/pull/20838
  - id: pr-20515
    resource: https://github.com/kubernetes-sigs/kueue/pull/20515
  - id: pkg-controller-jobs-trainjob-runtimepatch-runtimepatch.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/runtimepatch/runtimepatch.go
  - id: pkg-controller-jobframework-tas-tas.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/tas/tas.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:05:28Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration: TrainJob

> **Stage: Beta** in the docs integrations table. Kueue has no feature gate for this integration. The Trainer API version is `trainer.kubeflow.org/v1alpha1`[^site-content-en-docs-overview-_index.md]. **Correction (2026-12-09)**: this note said that the Kueue integration is Alpha.

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-trainjob-trainjob_controller.go]

All links are at commit `0d9e8990`.

| Item | Code |
| :--- | :--- || Package | `pkg/controller/jobs/trainjob` (framework `trainer.kubeflow.org/trainjob`) |
| Feature gate | None for the integration. The Trainer API is `trainer.kubeflow.org/v1alpha1`. |
| Interfaces | `GenericJob`, `JobWithCustomStop`, `JobWithReclaimablePods`, `JobWithManagedBy`, `JobWithCustomEquivalenceOptions` ([`trainjob_controller.go:124`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L124)) |
| PodSets | Kueue builds the child JobSet in memory from the referenced runtime with the Trainer runtime library ([`getChildJobSet`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L187)). It then calls the JobSet integration `PodSets` ([`podSets`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L273)), and defaults the result with a dry-run Workload create ([`PodSets`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L282)). |
| Suspend | `spec.suspend: true` ([`trainjob_controller.go:165`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L165)). |
| Resume | [`RunWithPodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L303) writes one `ReplicatedJobPatch` for each PodSetInfo, matched by name, into the Kueue-owned `RuntimePatch`. Then it sets `suspend: false`. |
| Stop | [`Stop`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L404): suspend, wait until no child Job is active, then clear the Kueue `RuntimePatch` ([`RestorePodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L434)). |
| Finished | The `Complete` or `Failed` TrainJob condition ([`trainjob_controller.go:443`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L443)). |
| PodsReady | The sum of `ready + succeeded` in `status.jobsStatus` equals the sum of `replicas` of the child JobSet ([`trainjob_controller.go:453`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L453)). |
| Reclaimable Pods | [`ReclaimablePods`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L470) |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_multikueue_adapter.go#L44). `spec.managedBy` is defaulted when the `MultiKueue` gate is on ([`trainjob_controller.go:497`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go#L497)). |
| Elastic | Not supported. The integration does not use WorkloadSlices. |
| Dependency | `github.com/kubeflow/trainer/v2` v2.4.0 in `go.mod`. |

## What is TrainJob?

`TrainJob` is the v2 CRD from [Kubeflow Trainer](https://github.com/kubeflow/trainer) (Go module `github.com/kubeflow/trainer/v2`; before, the Kubeflow Training Operator), API group `trainer.kubeflow.org/v1alpha1`. It replaces the individual `PyTorchJob`, `TFJob`, etc. from v1 with a unified API backed by a `TrainingRuntime` (or `ClusterTrainingRuntime`) that defines the actual pod topology.[^pkg-controller-jobs-trainjob-trainjob_controller.go]

## PodSets

TrainJob delegates PodSet discovery to its child **JobSet**. Kueue does not wait for the Trainer controller to create the JobSet. Kueue builds the JobSet in memory from the referenced `TrainingRuntime` or `ClusterTrainingRuntime` with the Trainer runtime library (`getChildJobSet`). Then it calls the JobSet integration `PodSets()`. **Correction (2026-12-09)**: this page said that the TrainJob controller creates the JobSet first. Each replicated job in the JobSet becomes one PodSet (e.g. `chief`, `worker`, `parameter-server`).[^pkg-controller-jobs-trainjob-trainjob_controller.go]

### PodSet defaulting uses a dry-run Workload with a generated name

`TrainJob.PodSets()` must return **defaulted** PodSets, because Workloads read from the API server are defaulted and the reconciler compares the two to match an existing Workload. To get the defaults it builds a throwaway Workload from the PodSets and sends a dry-run `Create` (`DryRun: All`). It then uses the PodSets from the response. The throwaway Workload used to be named after the TrainJob. A dry-run create still fails with `AlreadyExists` when a Workload with that name exists in the namespace, for example a pod-group or prebuilt Workload. Every reconcile of that TrainJob failed, and it never got a Workload or admission. Since [PR #17563](https://github.com/kubernetes-sigs/kueue/pull/17563) the Workload has an empty `name` and `generateName: <trainjob-name>-`[^pr-17563][^pkg-controller-jobs-trainjob-trainjob_controller.go]. Shipped in **v0.20.3** ([PR #17571](https://github.com/kubernetes-sigs/kueue/pull/17571)) and **v0.19.10** ([PR #17572](https://github.com/kubernetes-sigs/kueue/pull/17572))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Suspend / resume

TrainJob has a `spec.suspend` field. On admission, Kueue calls `RunWithPodSetsInfo()` which:
1. Writes node selectors, tolerations, annotations, and scheduling gates back via `spec.runtimePatches` — specifically a Kueue-owned `RuntimePatch` with manager `kueue.x-k8s.io/manager`.
2. Sets `spec.suspend = false`.

[^pkg-controller-jobs-trainjob-trainjob_controller.go]

## Reclaimable pods

The TrainJob integration implements `JobWithReclaimablePods`: completed replicated jobs (e.g. a parameter-server that finishes early) can release their quota back to the queue, while the remaining replicas continue running. The count for each replicated job is `succeeded × PodsCountPerReplica`. This is the generic reclaimable-Pods mechanism. It is not [elastic-jobs](elastic-jobs.md): the TrainJob integration does not use WorkloadSlices[^pkg-controller-jobs-trainjob-trainjob_controller.go]. **Correction (2026-12-09)**: this page said that elastic jobs use the same mechanism.

## MultiKueue support

**Supported** — a `multiKueueAdapter` exists with full status synchronization:
- On dispatch: `spec.managedBy` is cleared on the remote (worker cluster) copy so the worker's TrainJob controller takes ownership.
- Status sync: the manager cluster copies `status` back from the worker replica.
- The `MultiKueue` feature gate controls whether the [multikueue](multikueue.md) webhook sets `spec.managedBy: kueue.x-k8s.io/multikueue` when the job's ClusterQueue has a MultiKueue AdmissionCheck.

[^pkg-controller-jobs-trainjob-trainjob_multikueue_adapter.go]

## JobWithManagedBy

The TrainJob integration implements `JobWithManagedBy`: the `spec.managedBy` field indicates which controller is managing the job at any given time. When set to `kueue.x-k8s.io/multikueue`, the manager cluster takes over dispatch.[^pkg-controller-jobs-trainjob-trainjob_controller.go]

## Mutating webhook scope (v0.18.0)

Earlier versions of the integration's mutating webhook patched the **referenced `TrainingRuntime` / `ClusterTrainingRuntime`** with the `kueue.x-k8s.io/queue-name` label. [PR #10829](https://github.com/kubernetes-sigs/kueue/pull/10829) removed this patch (Fixes #10099)[^pr-10829]. The PR description says that the integration does not access the underlying JobSet any more. The code on main is different: Kueue reads the runtime (`getRuntimeSpec`) and builds the JobSet in memory to get the PodSets[^pkg-controller-jobs-trainjob-trainjob_controller.go].

On main, the mutating webhook does not change the runtime. It changes only the **TrainJob**: it applies the default LocalQueue, the default WorkloadPriorityClass, the default `spec.managedBy` and the default `spec.suspend`. Then it adds an empty Kueue-owned `RuntimePatch` if the TrainJob does not have one[^pkg-controller-jobs-trainjob-trainjob_webhook.go]. **Correction (2026-12-14)**: this section said that the integration never inspects the runtime template, and that the webhook labels the TrainJob.

## Relationship to Kubeflow v1 integrations

`TrainJob` is the successor to the v1 integrations ([integration-kubeflow](integration-kubeflow.md) — PyTorchJob, TFJob, etc.). For new workloads, TrainJob is preferred; the v1 integrations remain supported for backward compatibility.

## Updates use a JSON merge patch, not `Update`

`RunWithPodSetsInfo` and `Stop` in the TrainJob controller called `c.Update()`, which sends a **full replace** of the object as Kueue's vendored typed struct sees it. Against a cluster running a newer Kubeflow Trainer whose TrainJob CRD has fields Kueue does not model, that replace **drops those fields** — and the observed symptom was TrainJobs stuck unadmitted, because Kueue overwrote the older TrainJob scheme with the vendored one on admission.

[PR #14836](https://github.com/kubernetes-sigs/kueue/pull/14836) (cherry-picks [PR #14841](https://github.com/kubernetes-sigs/kueue/pull/14841), [PR #14842](https://github.com/kubernetes-sigs/kueue/pull/14842); related to [issue #14722](https://github.com/kubernetes-sigs/kueue/issues/14722)) switches both call sites to `clientutil.Patch` (JSON merge patch via `client.MergeFrom`), matching the pattern `RestorePodSetsInfo` already used. A merge patch carries only the fields that actually changed, so unmodelled fields are never touched.

This is the general "preserve unmodelled spec fields" hazard for any integration that vendors a third-party CRD's Go types; the MultiKueue counterpart is [issue #14837](https://github.com/kubernetes-sigs/kueue/issues/14837) (open). Validating TrainJob CRD compatibility at setup and documenting a minimum Trainer version is [issue #14819](https://github.com/kubernetes-sigs/kueue/issues/14819) (open).

## `Stop` is idempotent

`TrainJob.Stop` always returned `true` and always sent the restore patch, so every reconcile while a TrainJob stayed evicted or unadmitted re-sent a no-op PATCH and made the framework emit another `Stopped` event. `Stop` now tracks whether it actually suspended the TrainJob, and `RestorePodSetsInfo` reports whether it changed anything (as the `GenericJob` contract documents) so `clientutil.Patch` skips no-op patches[^pr-15652] (backports [PR #15754](https://github.com/kubernetes-sigs/kueue/pull/15754), [PR #15755](https://github.com/kubernetes-sigs/kueue/pull/15755)). `RuntimePatchWrapper` gained `Clone()` for tests (pr-15773.md).

## TAS: grouped TrainJobs

Rank-ordered ungating for TrainJob Pods in a `kueue.x-k8s.io/podset-group-name` group was fixed by [PR #17862](https://github.com/kubernetes-sigs/kueue/pull/17862). When the resolved Pod template is grouped and has no `kueue.x-k8s.io/pod-index-offset`, Kueue adds `"0"` to its `ReplicatedJobPatch` annotations. This happens only when the `TopologyAwareScheduling` feature gate is enabled. Annotations that come from admission take precedence[^pr-17862][^pkg-controller-jobframework-tas-tas.go]. The fix shipped in **v0.20.4** ([PR #17871](https://github.com/kubernetes-sigs/kueue/pull/17871)) and **v0.19.11** ([PR #17872](https://github.com/kubernetes-sigs/kueue/pull/17872))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. See [topology-aware-scheduling](topology-aware-scheduling.md).

## RBAC: delete permission

Kueue lacked `delete` on JAXJob and TrainJob, so jobs deactivated by Kueue were not deleted after `objectRetentionPolicies.workloads.afterDeactivatedByKueue`[^pr-15567][^pr-15568] (backports of [PR #15565](https://github.com/kubernetes-sigs/kueue/pull/15565)).

## Shared Kueue runtime patch helper (pr-18730)

PR #18730 put the Kueue runtime patch manager name and the helper that finds the Kueue runtime patch in one place, `pkg/util/trainjob`. Before, the integration and the test wrappers each had a copy. It was a refactor only, with no behaviour change[^pr-18730]. Later, [PR #20838](https://github.com/kubernetes-sigs/kueue/pull/20838) moved the helper under the integration[^pr-20838]. On main, `KueueManagerName` (`kueue.x-k8s.io/manager`) and `KueueManaged` are in `pkg/controller/jobs/trainjob/runtimepatch`. The controller, the webhook and the MultiKueue adapter use it[^pkg-controller-jobs-trainjob-runtimepatch-runtimepatch.go]. **Correction (2026-12-14)**: this section said that the helper is in `pkg/util/trainjob`.

## Runtime lookup errors keep their cause (pr-20515, cherry-picks pr-20586 / pr-20588)

If the lookup of the TrainingRuntime or ClusterTrainingRuntime fails, the error now wraps the API error (`errGetRuntime`). Before, the error always said "not found". If `TopologyAwareScheduling` is enabled, the TrainJob webhook returns the status of that error. Thus, a real NotFound now gives 404, not 403 Forbidden[^pr-20515][^pr-20586][^pr-20588][^issue-20383][^pkg-controller-jobs-trainjob-trainjob_controller.go]. PR #20586 (release-0.20) and PR #20588 (release-0.21) are the cherry-picks of PR #20515. **Correction (2026-12-14)**: the heading said that PR #20515 picks PR #20586 and PR #20588.

## Related pages

- [integrations](integrations.md)
- [integration-kubeflow](integration-kubeflow.md)
- [integration-jobset](integration-jobset.md)
- [job-framework-interface](job-framework-interface.md)
- [workload](workload.md)
- [multikueue](multikueue.md)
- [elastic-jobs](elastic-jobs.md)
- [admission](admission.md)
- [feature-gates](feature-gates.md)

[^pkg-controller-jobs-trainjob-trainjob_controller.go]: [`pkg/controller/jobs/trainjob/trainjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_controller.go)
[^pr-17563]: [PR #17563](https://github.com/kubernetes-sigs/kueue/pull/17563)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-controller-jobs-trainjob-trainjob_multikueue_adapter.go]: [`pkg/controller/jobs/trainjob/trainjob_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/trainjob/trainjob_multikueue_adapter.go)
[^pr-15652]: [PR #15652](https://github.com/kubernetes-sigs/kueue/pull/15652)
[^pr-17862]: [PR #17862](https://github.com/kubernetes-sigs/kueue/pull/17862)
[^pr-15567]: [PR #15567](https://github.com/kubernetes-sigs/kueue/pull/15567)
[^pr-15568]: [PR #15568](https://github.com/kubernetes-sigs/kueue/pull/15568)
[^pr-18730]: [PR #18730](https://github.com/kubernetes-sigs/kueue/pull/18730)
[^pr-20586]: [PR #20586](https://github.com/kubernetes-sigs/kueue/pull/20586)
[^pr-20588]: [PR #20588](https://github.com/kubernetes-sigs/kueue/pull/20588)
[^issue-20383]: [issue #20383](https://github.com/kubernetes-sigs/kueue/issues/20383)
[^pr-10829]: [PR #10829](https://github.com/kubernetes-sigs/kueue/pull/10829)
[^pr-20838]: [PR #20838](https://github.com/kubernetes-sigs/kueue/pull/20838)
[^pr-20515]: [PR #20515](https://github.com/kubernetes-sigs/kueue/pull/20515)
[^pkg-controller-jobs-trainjob-runtimepatch-runtimepatch.go]: [`pkg/controller/jobs/trainjob/runtimepatch/runtimepatch.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/runtimepatch/runtimepatch.go#L24)
[^pkg-controller-jobframework-tas-tas.go]: [`pkg/controller/jobframework/tas/tas.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/tas/tas.go#L150)
[^pkg-controller-jobs-trainjob-trainjob_webhook.go]: [`pkg/controller/jobs/trainjob/trainjob_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/trainjob_webhook.go#L77)
[^site-content-en-docs-overview-_index.md]: [`site/content/en/docs/overview/_index.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/content/en/docs/overview/_index.md)
