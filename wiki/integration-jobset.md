---
type: Integration
title: "Integration: JobSet"
description: "JobSet is a SIG-Apps API for running a set of related Jobs as one unit — leader + workers, multi-replica training, etc. It's the recommended primitive for complex training workloads because it's a Kueue-native match (explicit PodSet-per-replicated-job, built-in suspend semantics)."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16370
    resource: https://github.com/kubernetes-sigs/kueue/pull/16370
  - id: pr-16436
    resource: https://github.com/kubernetes-sigs/kueue/pull/16436
  - id: pr-17147
    resource: https://github.com/kubernetes-sigs/kueue/pull/17147
  - id: pr-17215
    resource: https://github.com/kubernetes-sigs/kueue/pull/17215
  - id: pr-17220
    resource: https://github.com/kubernetes-sigs/kueue/pull/17220
  - id: issue-14811
    resource: https://github.com/kubernetes-sigs/kueue/issues/14811
  - id: pr-17132
    resource: https://github.com/kubernetes-sigs/kueue/pull/17132
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-13114
    resource: https://github.com/kubernetes-sigs/kueue/pull/13114
  - id: pkg-controller-jobs-jobset-jobset_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/go.mod
  - id: pr-19138
    resource: https://github.com/kubernetes-sigs/kueue/pull/19138
  - id: pkg-controller-jobs-jobset-jobset_controller.go-0d9e899
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/jobset/jobset_controller.go#L158-L166
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:21:57Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration: JobSet

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-jobset-jobset_controller.go]

All links are at commit `272f3f31`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/jobset` (framework `jobset.x-k8s.io/jobset`) |
| Feature gate | None for the integration. |
| Interfaces | `GenericJob`, `JobWithReclaimablePods`, `JobWithManagedBy` ([`jobset_controller.go:78`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L78)) |
| PodSets | One PodSet for each `replicatedJobs[]` entry, named after the entry ([`PodSets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L115)). `count = replicas × min(parallelism, completions)` ([`PodsCountPerReplica`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L232)). With TAS, the Pod index label is the Job completion index and the subgroup is `jobset.sigs.k8s.io/job-index` with `replicas` subgroups. |
| Suspend | `spec.suspend: true` ([`jobset_controller.go:103`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L103)). The JobSet controller suspends the child Jobs. |
| Resume | [`RunWithPodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L138) sets `suspend: false`, merges each PodSetInfo into its replicated Job template, and defaults the Pod index offset of a PodSet group. |
| Restore | [`RestorePodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L158) does nothing if the PodSet count differs from the Workload. |
| Finished | The `Completed` or `Failed` JobSet condition ([`jobset_controller.go:176`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L176)). |
| PodsReady | The sum of `ready + succeeded` over the replicated Job statuses equals the sum of `replicas` ([`jobset_controller.go:186`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L186)). It counts child Jobs, not Pods. |
| Reclaimable Pods | `succeeded × PodsCountPerReplica` for each replicated Job ([`jobset_controller.go:198`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go#L198)). |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_multikueue_adapter.go#L42). `spec.managedBy` is defaulted when the `MultiKueue` gate is on. |
| Elastic | Not supported. The integration does not use WorkloadSlices. |
| Dependency | `sigs.k8s.io/jobset` v0.13.1 in `go.mod`. |

## Shape

A JobSet has `replicatedJobs[]`, each with a `template` (Job spec) and a `replicas` count. Total Pods = sum over `replicatedJobs` of (replicas × min(parallelism, completions)).

The integration produces one Workload PodSet per `replicatedJobs[]` entry, with `count = replicas × min(parallelism, completions)`[^pkg-controller-jobs-jobset-jobset_controller.go]. **Correction (2026-12-09)**: this page said `replicas × parallelism`. The code also uses `completions` when it is smaller. This gives Kueue per-template quota accounting — the leader and workers can have different resource requirements and different [resource-flavor](resource-flavor.md) assignments.

## Edge cases

- **`replicas: 0`** was not handled initially; creating a JobSet with a zero-replica template used to fail ([issue #2227](https://github.com/kubernetes-sigs/kueue/issues/2227), [issue #2532](https://github.com/kubernetes-sigs/kueue/issues/2532) — flaky integration for zero-replica replicatedJob).
- **Section naming in docs.** "JobSet is not mentioned in section on batch users" ([issue #1522](https://github.com/kubernetes-sigs/kueue/issues/1522)) is a doc-gap marker, not a functional one.
- **Suspend semantics.** Suspending a JobSet-typed Workload ([issue #2096](https://github.com/kubernetes-sigs/kueue/issues/2096)) flows down to child Jobs.

## MultiKueue with JobSet

JobSet is well-supported under [multikueue](multikueue.md) ([issue #2320](https://github.com/kubernetes-sigs/kueue/issues/2320) — a deletion-lag issue between manager and worker). When a JobSet is created on the manager with MultiKueue enabled but no matching ClusterQueue exists, early versions failed at creation ([issue #2416](https://github.com/kubernetes-sigs/kueue/issues/2416)).

## TAS

JobSets are a natural consumer of [topology-aware-scheduling](topology-aware-scheduling.md): ML training JobSets benefit from placing all replicas in one rack. "TAS: Add sanity e2e test for JobSet" ([issue #3388](https://github.com/kubernetes-sigs/kueue/issues/3388)) and related flaky-test noise reflect the breadth of integration testing.

## Restore guard on pod set count mismatch

`RestorePodSetsInfo` returns false and skips the restore when the JobSet's pod set count differs from its admitted Workload. It logs the mismatch at V(1) with the `expectedCount` and `gotCount` keys[^pkg-controller-jobs-jobset-jobset_controller.go-0d9e899][^pr-19138]. History: [PR #13114](https://github.com/kubernetes-sigs/kueue/pull/13114) added this log at V(2), and [PR #19138](https://github.com/kubernetes-sigs/kueue/pull/19138) changed it to V(1)[^pr-13114] (see [job-framework-interface: `RestorePodSetsInfo` takes a context](job-framework-interface.md#restorepodsetsinfo-takes-a-context)). Known limitation: stale `reclaimablePods` after a JobSet restart can under-count usage and over-admit ([issue #14609](https://github.com/kubernetes-sigs/kueue/issues/14609)).

## Eviction after a JobSet restart

Reported incident ([issue #14811](https://github.com/kubernetes-sigs/kueue/issues/14811)): a JobSet with `failurePolicy.restartStrategy: Recreate` restarted and recreated all child Jobs, including ones that had already succeeded. Its Pods did not become ready within the `waitForPodsReady` window, so the Workload was evicted (`PodsReadyTimeout`, `WaitForRecovery`). Kueue deleted the Pods and suspended the JobSet, but the Workload kept `Admitted=True`, `QuotaReserved=True` and `Evicted=True` together, with `status.admission` still set. It was never requeued, and its ClusterQueue counted the quota for hours with no Pods running[^issue-14811].

Cause: the JobSet integration reports succeeded child Jobs as reclaimable Pods. After the restart recreated them, the reclaimable count went down. Step 4 of `ReconcileGenericJob` tried to write the lower `reclaimablePods`, which the Workload webhook rejects while quota is reserved, and the reconcile returned before reaching the eviction handling[^pr-17147][^pkg-controller-jobframework-reconciler.go].

Fix ([PR #17147](https://github.com/kubernetes-sigs/kueue/pull/17147)): the reclaimable-Pods update is skipped while the Workload is `Evicted=True` **and** still holds quota (`evictedAndHoldingQuota`). Eviction then completes, quota is released and the Workload is requeued. The skip is in the generic reconciler, so it applies to every `JobWithReclaimablePods` integration. Shipped in **v0.20.2** ([PR #17215](https://github.com/kubernetes-sigs/kueue/pull/17215)) and **v0.19.9** ([PR #17220](https://github.com/kubernetes-sigs/kueue/pull/17220))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Child Jobs and `SkipChildJobSuspension`

A JobSet's child `batch/v1` Jobs are *non-top-level* jobs for the generic reconciler. By default Kueue still suspends a running child Job when no unfinished JobSet Workload can be found. With the Alpha gate `SkipChildJobSuspension` (off by default) Kueue leaves that to the JobSet controller, which already suspends its children when the JobSet is suspended. Review noted that the old code was originally added as a workaround for JobSet–Kueue integration issues[^pr-16370]. See [job-framework-interface: Child jobs: `SkipChildJobSuspension`](job-framework-interface.md#child-jobs-skipchildjobsuspension).

## JobSet v0.13.0 (main)

`main` builds against `sigs.k8s.io/jobset` **v0.13.0** ([PR #17132](https://github.com/kubernetes-sigs/kueue/pull/17132), merged 2026-10-13). The PR also moved `prometheus/client_golang`, which JobSet 0.13 requires, and adapted to its breaking change. The release note is NONE, so no Kueue behaviour change is intended[^pr-17132]. At commit `272f3f31`, `go.mod` has **v0.13.1**[^go.mod].

## Related pages

- [integrations](integrations.md) — integration mechanics.
- [workload](workload.md) — multi-PodSet decomposition.
- [topology-aware-scheduling](topology-aware-scheduling.md) — gang-placement in topology domains.
- [multikueue](multikueue.md) — multi-cluster dispatch.
- [job-framework-interface](job-framework-interface.md)

[^pr-13114]: [PR #13114](https://github.com/kubernetes-sigs/kueue/pull/13114)
[^issue-14811]: [issue #14811](https://github.com/kubernetes-sigs/kueue/issues/14811)
[^pr-17147]: [PR #17147](https://github.com/kubernetes-sigs/kueue/pull/17147)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-16370]: [PR #16370](https://github.com/kubernetes-sigs/kueue/pull/16370)
[^pr-17132]: [PR #17132](https://github.com/kubernetes-sigs/kueue/pull/17132)
[^pkg-controller-jobs-jobset-jobset_controller.go]: [`pkg/controller/jobs/jobset/jobset_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/jobset/jobset_controller.go)
[^pr-19138]: [PR #19138](https://github.com/kubernetes-sigs/kueue/pull/19138)
[^pkg-controller-jobs-jobset-jobset_controller.go-0d9e899]: [`jobset_controller.go#L158-L166`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/jobset/jobset_controller.go#L158-L166)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/go.mod)
