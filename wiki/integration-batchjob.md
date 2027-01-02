---
type: Integration
title: "Integration: batch/v1 Job"
description: "The integration for Kubernetes' built-in `batch/v1.Job`. A Job has one PodSet, with a count from `parallelism` and `completions`. Kueue suspends the Job at creation and unsuspends on admission."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-17059
    resource: https://github.com/kubernetes-sigs/kueue/pull/17059
  - id: pr-17569
    resource: https://github.com/kubernetes-sigs/kueue/pull/17569
  - id: pr-17574
    resource: https://github.com/kubernetes-sigs/kueue/pull/17574
  - id: issue-17047
    resource: https://github.com/kubernetes-sigs/kueue/issues/17047
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18010
    resource: https://github.com/kubernetes-sigs/kueue/pull/18010
  - id: pr-18218
    resource: https://github.com/kubernetes-sigs/kueue/pull/18218
  - id: issue-18217
    resource: https://github.com/kubernetes-sigs/kueue/issues/18217
  - id: pr-18503
    resource: https://github.com/kubernetes-sigs/kueue/pull/18503
  - id: pr-16111
    resource: https://github.com/kubernetes-sigs/kueue/pull/16111
  - id: pr-15444
    resource: https://github.com/kubernetes-sigs/kueue/pull/15444
  - id: pr-20298
    resource: https://github.com/kubernetes-sigs/kueue/pull/20298
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: pr-20451
    resource: https://github.com/kubernetes-sigs/kueue/pull/20451
  - id: issue-20446
    resource: https://github.com/kubernetes-sigs/kueue/issues/20446
  - id: pkg-controller-jobs-job-job_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/features/kube_features.go
  - id: issue-6161
    resource: https://github.com/kubernetes-sigs/kueue/issues/6161
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/validation.go
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: pkg-controller-jobs-job-job_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_webhook.go
  - id: pkg-controller-admissionchecks-multikueue-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/admissionchecks/multikueue/workload.go
generated: { by: kueue-llm-wiki/claude, at: "2027-01-02T09:36:53Z" }
x-code-commit: "6fb14d21a590e0f8c0c0eaa94795cedf06e2947d"
---

# Integration: batch/v1 Job

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-job-job_controller.go][^pkg-features-kube_features.go]

All links are at commit `6fb14d21`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/job` (framework `batch/job`). It is the only framework in the default `integrations.frameworks` list. |
| Feature gate | None for the integration. |
| Interfaces | `GenericJob`, `JobWithReclaimablePods`, `JobWithCustomStop`, `JobWithManagedBy` ([`job_controller.go:151`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L151)), and `JobWithPartialPreemption` ([`PodsToReclaim`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L558)) |
| PodSets | One PodSet `main` ([`PodSets`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L366)). `count` is [`podsCount`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L485): `min(parallelism, completions)`. `minCount` comes from the `kueue.x-k8s.io/job-min-parallelism` annotation (partial admission), or is `count` for an elastic partial scale-up ([`job_controller.go:506`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L506)). With TAS, the Pod index label is `batch.kubernetes.io/job-completion-index`. |
| Suspend | `spec.suspend: true`. `IsSuspended` is false while the `kueue.x-k8s.io/stopping: "true"` annotation is set ([`job_controller.go:164`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L164)). |
| Resume | [`RunWithPodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L390) sets `suspend: false` and merges the PodSetInfo into the template. With partial admission it sets `parallelism` to the admitted count, and also `completions` if `kueue.x-k8s.io/job-completions-equal-parallelism` is `"true"`. |
| Stop | [`Stop`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L176): suspend and set `kueue.x-k8s.io/stopping`, then clear `status.startTime` so that the scheduling directives can change, then restore the PodSetInfo and remove the annotation. |
| Finished | The `Complete` or `Failed` condition is `True` ([`job_controller.go:440`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L440)). |
| PodsReady | `ready + succeeded + uncounted succeeded >= podsCount`. For an admitted elastic Job, the target is at most the granted count and the partial preemption target ([`job_controller.go:450`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L450)). |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_multikueue_adapter.go#L51). `spec.managedBy` is defaulted when the `MultiKueue` gate is on ([`job_controller.go:471`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L471)) and the ClusterQueue of the Job has a MultiKueue AdmissionCheck ([`ApplyDefaultForManagedBy`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/defaults.go#L156)). |
| Elastic | WorkloadSlices with `ElasticJobsViaWorkloadSlices` ([`Beta, on since 0.18`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/features/kube_features.go#L1266)) and the `kueue.x-k8s.io/elastic-job: "true"` annotation. Partial preemption (`PartialPreemption`, Alpha, off) reads `kueue.x-k8s.io/podset-partial-preemption-min-retained-count` from the Pod template ([`job_controller.go:516`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go#L516)). |

## Mechanics

- **Trigger**: a Job carries `kueue.x-k8s.io/queue-name: <lq>`.
- **Suspend**: `.spec.suspend: true` is set before any Pods are created. The `batch/v1` controller respects the field natively — no Pod objects exist while suspended.
- **PodSet**: one PodSet, with `count = min(parallelism, completions)` (`podsCount()`).
- **Admit**: Kueue flips `.spec.suspend: false`. `kube-controller-manager`'s Job controller creates the Pods.
- **Finish**: Job's `Complete` or `Failed` condition triggers Workload's `Finished`.

## Elastic parallelism

With the `ElasticJobsViaWorkloadSlices` feature gate (see [elastic-jobs](elastic-jobs.md)), `parallelism` can be changed on an admitted Job that has the `kueue.x-k8s.io/elastic-job: "true"` annotation. The integration observes the change and adjusts the Workload via WorkloadSlices. [Issue #6161](https://github.com/kubernetes-sigs/kueue/issues/6161) reported a flaky integration test for the scale-down and scale-up of an elastic Job. The issue is closed.[^issue-6161]

## MultiKueue

The batch/v1 Job adapter is the canonical MultiKueue adapter: the manager creates a mirror Job on the worker; status is mirrored back. See [multikueue](multikueue.md).

**Re-dispatch keeps `status.failed` from decreasing.** A re-dispatched worker Job starts at `status.failed=0`. On Kubernetes 1.35+ the API server rejects a status update that lowers `failed` on a `managedBy` Job. The rejected sync left the manager Job without the new worker's active and ready Pods, so the Workload hit the `PodsReady` timeout and was evicted again, in a loop ([issue #17047](https://github.com/kubernetes-sigs/kueue/issues/17047)). Since [PR #17059](https://github.com/kubernetes-sigs/kueue/pull/17059), `determineStatusUpdate` builds the status with `mergeJobStatus`. It copies the worker status but keeps `Failed = max(local, remote)`. `succeeded` is still copied verbatim. Shipped in **v0.20.3** and **v0.19.10**[^pr-17059][^pkg-controller-jobs-job-job_multikueue_adapter.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. Details: [multikueue: batch/Job: the manager's `status.failed` never decreases](multikueue.md#batchjob-the-managers-statusfailed-never-decreases).

**The manager `status.startTime` is kept.** While the manager Job is unsuspended, the adapter keeps its `startTime` and does not copy the new worker value. Otherwise the API server rejects the sync after a quick worker-side preempt and re-admit. If the manager value is nil, the worker value is used. The adapter clamps `completionTime` up to `startTime`. Details: [multikueue: the manager's `status.startTime` is kept](multikueue.md#batchjob-the-managers-statusstarttime-is-kept-pr-20451-fixes-issue-20446)[^pr-20451].

**The copied `active` count is reset when the remote is gone.** No job controller updates the manager Job. If the remote Job is removed before its final status is copied back, `status.active` stays above zero, and an evicted Workload keeps its quota. Since PR #20298 the adapter implements `ResetLocalStatus`. It sets `active` to 0, and `ready` to 0 when it is set. It does not change a finished Job or a Job with a deletion timestamp. The reconciler skips the reset for elastic Workloads. While the Workload holds quota, the reset waits until every worker cluster can be read. When the Workload has no quota reservation, the reset does not wait.[^pkg-controller-admissionchecks-multikueue-workload.go] Details: [multikueue: batch/Job: the copied `active` count is reset](multikueue.md#batchjob-the-copied-active-count-is-reset-pr-20298-fixes-issue-20267)[^pr-20298][^pkg-controller-jobs-job-job_multikueue_adapter.go-68f4].

## MultiKueue does not copy `spec.ttlSecondsAfterFinished`

When a `batch/v1` Job is dispatched through [multikueue](multikueue.md) and the gate below is on, the remote worker Job is created **without** `spec.ttlSecondsAfterFinished`.[^pkg-controller-jobs-job-job_multikueue_adapter.go-0d9e] With the gate off, the worker Job keeps the TTL of the manager Job. Without the TTL, the worker's TTL controller cannot delete the completed remote Job before its terminal status has been synced back to the manager. The manager Job keeps its own TTL and remains authoritative for cleanup. Behind `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` — Alpha/off on all branches (introduced Beta/on by pr-14734 but downgraded by #15126 before v0.20.0); enable it explicitly. See [multikueue: Worker Job TTL](multikueue.md#worker-job-ttl) ([PR #14734](https://github.com/kubernetes-sigs/kueue/pull/14734), [PR #14827](https://github.com/kubernetes-sigs/kueue/pull/14827), [PR #14828](https://github.com/kubernetes-sigs/kueue/pull/14828)).

## Reclaimable pods when `parallelism > completions`

The Workload PodSet reserves `min(parallelism, completions)` pods (`podsCount()`). `ReclaimablePods` used to measure the reclaimable count against `parallelism`, so with `parallelism: 10`, `completions: 5` and one succeeded Pod it reported 6, clamped to the PodSet count of 5, and the 4 still-running Pods no longer held quota (ClusterQueue could over-admit). It now measures against `podsCount()` for both Indexed and NonIndexed Jobs[^pr-16111] (backports [PR #16132](https://github.com/kubernetes-sigs/kueue/pull/16132), [PR #16138](https://github.com/kubernetes-sigs/kueue/pull/16138)).

## Zero-parallelism elastic Jobs

A Job created at `parallelism: 0` used to be admitted on whichever flavor came first, and its `nodeLabels` were stamped into the pod template; see [elastic-jobs: Zero-count PodSets and flavor selection](elastic-jobs.md#zero-count-podsets-and-flavor-selection)[^pr-15444].

## Concurrent reconciles: `AlreadyExists` on Workload create is success (pr-18010)

Two quick reconciles of one Job can race: the second reads an informer cache that has not yet seen the Workload the first created, `ensureOneWorkload` finds nothing, `handleJobWithNoWorkload` calls `Create`, and the API server answers `AlreadyExists`. Since #12931 that error was returned as-is, so controller-runtime logged a `Reconciler error` each time. The generic reconciler now returns with no error and no requeue, for plain Jobs and for Jobs with workload slices; the Workload create event requeues the owning Job through the Workload watch[^pr-18010]. The LeaderWorkerSet reconciler got the same treatment, see [integration-leaderworkerset](integration-leaderworkerset.md).

## `max-exec-time-seconds` label is bounded by int32 (pr-18218)

`kueue.x-k8s.io/max-exec-time-seconds` is validated at creation for each integration whose webhook calls `ValidateJobOnCreate` (shared `validateCreateForMaxExecTime`). The StatefulSet and LeaderWorkerSet webhooks do not call it. The reader `MaximumExecutionTimeSecondsForObject` parses the label as 32 bits and `Workload.spec.maximumExecutionTimeSeconds` is an `int32`, but the webhook used `strconv.Atoi` only, so a value above 2147483647 was admitted and then silently dropped, giving a Workload with no limit. Creation now fails with `should be less than or equal to 2147483647`[^pr-18218][^issue-18217]. On update, the webhook rejects a change of the label unless the old and the new Job are suspended. A changed value on a suspended Job gets the same checks as at creation.[^pkg-controller-jobframework-validation.go] The shared update check skips an unchanged value. But the `batch/v1` Job webhook also runs `ValidateJobOnCreate` on each update. Thus, it rejects each update of a Job that keeps an older invalid value.[^pkg-controller-jobs-job-job_webhook.go] See [workload-max-execution-time](workload-max-execution-time.md).

## Gotcha: TAS rollback does not stop Jobs admitted without TAS (pr-18503)

The Job-to-Workload equivalence check added in #14585 compares the topology request. Jobs whose Workloads were admitted while `TopologyAwareScheduling` was disabled used to be stopped and requeued after the gate was re-enabled (reported on release-0.19 TAS rollouts). The topology-request validation is now skipped for Workloads admitted without TAS[^pr-18503].

## Related pages

- [workload](workload.md) — one PodSet per Job.
- [elastic-jobs](elastic-jobs.md) — dynamic parallelism.
- [integrations](integrations.md) — integration mechanics in general.

[^pr-17059]: [PR #17059](https://github.com/kubernetes-sigs/kueue/pull/17059)
[^pkg-controller-jobs-job-job_multikueue_adapter.go]: [`pkg/controller/jobs/job/job_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/job/job_multikueue_adapter.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-16111]: [PR #16111](https://github.com/kubernetes-sigs/kueue/pull/16111)
[^pr-15444]: [PR #15444](https://github.com/kubernetes-sigs/kueue/pull/15444)
[^pr-18010]: [PR #18010](https://github.com/kubernetes-sigs/kueue/pull/18010)
[^pr-18218]: [PR #18218](https://github.com/kubernetes-sigs/kueue/pull/18218)
[^issue-18217]: [issue #18217](https://github.com/kubernetes-sigs/kueue/issues/18217)
[^pr-18503]: [PR #18503](https://github.com/kubernetes-sigs/kueue/pull/18503)
[^pr-20451]: [PR #20451](https://github.com/kubernetes-sigs/kueue/pull/20451)
[^pr-20298]: [PR #20298](https://github.com/kubernetes-sigs/kueue/pull/20298)
[^pkg-controller-jobs-job-job_multikueue_adapter.go-68f4]: [`pkg/controller/jobs/job/job_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/job/job_multikueue_adapter.go#L236-L262)
[^pkg-controller-jobs-job-job_controller.go]: [`pkg/controller/jobs/job/job_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_controller.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/features/kube_features.go)
[^issue-6161]: [issue #6161](https://github.com/kubernetes-sigs/kueue/issues/6161)
[^pkg-controller-jobframework-validation.go]: [`validateUpdateForMaxExecTime`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/validation.go#L362-L374)
[^pkg-controller-jobs-job-job_multikueue_adapter.go-0d9e]: [`MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_multikueue_adapter.go#L96-L102)
[^pkg-controller-jobs-job-job_webhook.go]: [`pkg/controller/jobs/job/job_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/job/job_webhook.go#L307-L313)
[^pkg-controller-admissionchecks-multikueue-workload.go]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/admissionchecks/multikueue/workload.go#L789-L852)
