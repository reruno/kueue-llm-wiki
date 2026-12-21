---
type: Integration
title: "Integration: SparkApplication"
description: Kueue integrates with the Kubeflow Spark Operator v2 to gate SparkApplication jobs through queue-based admission, managing driver and executor pods as separate PodSets.
tags: [integrations]
sources:
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_podset.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_podset.go
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go
  - id: pr-16364
    resource: https://github.com/kubernetes-sigs/kueue/pull/16364
  - id: issue-16363
    resource: https://github.com/kubernetes-sigs/kueue/issues/16363
  - id: pr-16976
    resource: https://github.com/kubernetes-sigs/kueue/pull/16976
  - id: pr-16967
    resource: https://github.com/kubernetes-sigs/kueue/pull/16967
  - id: pr-16968
    resource: https://github.com/kubernetes-sigs/kueue/pull/16968
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17382
    resource: https://github.com/kubernetes-sigs/kueue/pull/17382
  - id: pr-17787
    resource: https://github.com/kubernetes-sigs/kueue/pull/17787
  - id: pr-18773
    resource: https://github.com/kubernetes-sigs/kueue/pull/18773
  - id: issue-18716
    resource: https://github.com/kubernetes-sigs/kueue/issues/18716
  - id: pr-18547
    resource: https://github.com/kubernetes-sigs/kueue/pull/18547
  - id: pr-18449
    resource: https://github.com/kubernetes-sigs/kueue/pull/18449
  - id: issue-18418
    resource: https://github.com/kubernetes-sigs/kueue/issues/18418
  - id: pr-18772
    resource: https://github.com/kubernetes-sigs/kueue/pull/18772
  - id: issue-18715
    resource: https://github.com/kubernetes-sigs/kueue/issues/18715
  - id: pr-18064
    resource: https://github.com/kubernetes-sigs/kueue/pull/18064
  - id: pr-18701
    resource: https://github.com/kubernetes-sigs/kueue/pull/18701
  - id: issue-18606
    resource: https://github.com/kubernetes-sigs/kueue/issues/18606
  - id: pr-18569
    resource: https://github.com/kubernetes-sigs/kueue/pull/18569
  - id: issue-18566
    resource: https://github.com/kubernetes-sigs/kueue/issues/18566
  - id: pr-18038
    resource: https://github.com/kubernetes-sigs/kueue/pull/18038
  - id: pr-19562
    resource: https://github.com/kubernetes-sigs/kueue/pull/19562
  - id: issue-19549
    resource: https://github.com/kubernetes-sigs/kueue/issues/19549
  - id: pkg-controller-jobs-sparkapplication
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/sparkapplication
  - id: pr-15649
    resource: https://github.com/kubernetes-sigs/kueue/pull/15649
  - id: pr-15833
    resource: https://github.com/kubernetes-sigs/kueue/pull/15833
  - id: pr-20148
    resource: https://github.com/kubernetes-sigs/kueue/pull/20148
  - id: pr-20460
    resource: https://github.com/kubernetes-sigs/kueue/pull/20460
  - id: pr-20214
    resource: https://github.com/kubernetes-sigs/kueue/pull/20214
  - id: issue-18107
    resource: https://github.com/kubernetes-sigs/kueue/issues/18107
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-19250
    resource: https://github.com/kubernetes-sigs/kueue/pull/19250
  - id: issue-20989
    resource: https://github.com/kubernetes-sigs/kueue/issues/20989
  - id: pr-19838
    resource: https://github.com/kubernetes-sigs/kueue/pull/19838
  - id: pr-20346
    resource: https://github.com/kubernetes-sigs/kueue/pull/20346
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_podset.go-init-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/sparkapplication/sparkapplication_podset.go#L279-L319
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-equiv-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L150-L172
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go#L202-L211
  - id: pkg-features-kube_features.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1582-L1585
  - id: pkg-controller-jobframework-validation.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L119-L121
  - id: pr-21047
    resource: https://github.com/kubernetes-sigs/kueue/pull/21047
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration: SparkApplication

> **Stage: Alpha** — Feature gate `SparkApplicationIntegration`, disabled by default.

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go][^pkg-controller-jobs-sparkapplication-sparkapplication_podset.go]

All links are at commit `272f3f31`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/sparkapplication` (framework `sparkoperator.k8s.io/sparkapplication`) |
| Feature gate | `SparkApplicationIntegration` (Alpha, off, 0.17). Without it, setup fails with an error ([`CanSupportIntegration`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L787)). Elastic applications also need `ElasticJobsViaWorkloadSlicesForSparkApplication` (Alpha, off, 0.21). |
| Interfaces | `GenericJob`, `ElasticWorkloadNameProvider`, `JobWithCustomAnnotations`, `JobWithPartialPreemption`, `JobWithCustomEquivalenceOptions`, `JobWithManagedBy` ([`sparkapplication_controller.go:139`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L139)) |
| PodSets | PodSet `driver` (count 1) and PodSet `executor` ([`PodSets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L218)). The executor count is [`numExecutors`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L573): `spec.executor.instances`, else `spark.executor.instances` from `spec.sparkConf`, else 0 ([`sparkapplication_podset.go:59`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_podset.go#L59)). For an elastic application with dynamic allocation, the count follows the executor Pods. |
| Suspend | `spec.suspend: true` ([`sparkapplication_controller.go:186`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L186)). |
| Resume | [`RunWithPodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L282) sets `suspend: false` and merges the PodSetInfos into the driver and executor templates. |
| Restore | [`RestorePodSetsInfo`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L359) |
| Finished | `COMPLETED` (success) or `FAILED` ([`sparkapplication_controller.go:450`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L450)). |
| PodsReady | [`PodsReady`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L460): the driver runs and enough executor Pods of the current submission are running and ready. |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_multikueue_adapter.go#L42). The webhook rejects an elastic SparkApplication that MultiKueue manages, because MultiKueue does not sync the executor count. |
| Elastic | WorkloadSlices with `ElasticJobsViaWorkloadSlices`, `ElasticJobsViaWorkloadSlicesForSparkApplication` (Alpha, off) and the `kueue.x-k8s.io/elastic-job: "true"` annotation. Shipped in v0.21.0. Partial preemption (`PartialPreemption`, Alpha) is for the executor PodSet only. |
| Dependency | `github.com/kubeflow/spark-operator/v2` (a v2.6.0 pre-release) in `go.mod`. |

## What is SparkApplication?

`SparkApplication` is a CRD from the [Kubeflow Spark Operator v2](https://github.com/kubeflow/spark-operator), API group `sparkoperator.k8s.io/v1beta2`. It describes an Apache Spark job with a separate driver pod and one or more executor pods.[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go]

## PodSets

| PodSet name | Count | Description |
|---|---|---|
| `driver` | 1 | The Spark driver pod |
| `executor` | `spec.executor.instances`, else `spark.executor.instances` in `spec.sparkConf`, else 0 | Executor pods |

Kueue reads resource requests (CPU, memory, GPU, etc.) from `spec.driver` and `spec.executor` fields, mapping them into the `kueue.PodSet` format.[^pkg-controller-jobs-sparkapplication-sparkapplication_podset.go] **Correction (2026-12-09)**: the table said that the executor count reads only `spec.executor.instances`. Since pr-18773 it also reads `spec.sparkConf`.

The order is fixed: the driver is PodSet 0 and the executor is PodSet 1. The constants are `driverPodSetIndex`, `executorPodSetIndex` and `podSetsCount = 2`. `RunWithPodSetsInfo` returns `BadPodSetsInfoLenError` when it gets a number of PodSetInfos other than 2. With a wrong count, `RestorePodSetsInfo` logs at V(1) and returns `false`[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e]. [PR #17382](https://github.com/kubernetes-sigs/kueue/pull/17382) (release-0.20: pr-17787) only replaced the hard-coded indexes with these constants. Behaviour did not change[^pr-17382][^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go].

## Suspend / resume

Kueue suspends a SparkApplication by setting `spec.suspend = true`. Dynamic allocation is rejected by the webhook **unless the job is an elastic job**: "a kueue managed job can use dynamicAllocation only as an elastic job: enable the ElasticJobsViaWorkloadSlices and ElasticJobsViaWorkloadSlicesForSparkApplication feature gates and set the "kueue.x-k8s.io/elastic-job": "true" annotation". The check reads only the typed field `spec.dynamicAllocation.enabled`[^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go-0d9e]. With dynamic allocation enabled, `PodsReady` expects `dynamicAllocation.minExecutors` running executors instead of `instances`; this is the v0.20.0 fix #14505[^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go][^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go][^CHANGELOG-CHANGELOG-0.20.md]. **Correction (2026-10-21)**: this page said dynamic allocation is always rejected. Elastic SparkApplication support shipped later, in v0.21.0, see [Elastic SparkApplication (v0.21.0)](#elastic-sparkapplication-v0210).

## MultiKueue support

MultiKueue supports SparkApplication since [PR #20214](https://github.com/kubernetes-sigs/kueue/pull/20214) (fixes [issue #18107](https://github.com/kubernetes-sigs/kueue/issues/18107); milestone v0.22, on `main` at the time of writing). The adapter lives in `sparkapplication_multikueue_adapter.go`[^pr-20214][^issue-18107].

- **Defaulting.** On the manager cluster, Kueue defaults `spec.managedBy` to `kueue.x-k8s.io/multikueue`. The Spark Operator on the manager then does not submit the application. Only the worker that admits the Workload runs it.
- **Dispatch and status.** The adapter creates the SparkApplication in the worker cluster that admits the Workload. It copies the worker status back to the manager.
- **PodsReady on the manager.** The executor Pods exist only in the worker cluster. On the manager, `PodsReady` is true once the application is `RUNNING`.
- **Elastic applications are rejected.** The webhook rejects an elastic SparkApplication that MultiKueue manages, on creation. MultiKueue does not sync the executor count.
- **Worker set-up.** Install the SparkApplication CRD in each worker cluster. Give the MultiKueue service account in each worker permission to manage `sparkapplications` and to read `sparkapplications/status`. A worker without these has an inactive `MultiKueueCluster`. The integration is opt-in. A reviewer decided that it needs no ACTION REQUIRED release note[^pr-20214] ([comment](https://github.com/kubernetes-sigs/kueue/pull/20214#issuecomment-7558304308)).
- **E2E.** The e2e test runs in `test-multikueue-e2e-extended-shard-0`. It checks that no driver Pod runs in the manager namespace.

See [multikueue: Which integrations are supported](multikueue.md#which-integrations-are-supported).[^pkg-controller-jobs-sparkapplication]

## Required labels

```yaml
metadata:
  labels:
    kueue.x-k8s.io/queue-name: my-local-queue
```

## Node affinity injection

On admission, Kueue injects the ResourceFlavor's node selector and tolerations into both the driver and executor pod specs via `RunWithPodSetsInfo`.[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go]

## Removing the `queue-name` label is rejected

`SparkApplication` shares the Ray webhook validation: removing `kueue.x-k8s.io/queue-name` from an unsuspended SparkApplication — or from a suspended one in a namespace with a default LocalQueue — is rejected. The `ValidateRayAndSparkJobUpdates` gate is GA since v0.21 and locked to `true`, and `ShouldValidateRayOrSparkJobOnUpdate` no longer reads it[^pkg-features-kube_features.go-0d9e][^pkg-controller-jobframework-validation.go-0d9e]. Before the fix the job kept running with its Pods uncounted against quota. See [integration-rayjob: Removing the `queue-name` label is rejected](integration-rayjob.md#removing-the-queue-name-label-is-rejected) ([PR #13293](https://github.com/kubernetes-sigs/kueue/pull/13293), [PR #14666](https://github.com/kubernetes-sigs/kueue/pull/14666), [PR #14676](https://github.com/kubernetes-sigs/kueue/pull/14676)).

## Node selector and resource accounting fixes

- **Application-level `spec.nodeSelector`.** `buildDriverPodTemplateSpec` / `buildExecutorPodTemplateSpec` copied only `spec.driver.nodeSelector` and `spec.executor.nodeSelector`. The application-level and per-role selectors are mutually exclusive, so `RunWithPodSetsInfo` flattens `spec.nodeSelector` into the per-role selectors and clears it; the Workload is the only place `RestorePodSetsInfo` can read it back from, so after the first eviction the selector was permanently lost and pods could land on any node. The application-level selector is now recorded in the PodSet templates (per-role selector wins on conflict), and therefore also takes part in ResourceFlavor matching[^pr-15649] (backports [PR #15797](https://github.com/kubernetes-sigs/kueue/pull/15797), [PR #15813](https://github.com/kubernetes-sigs/kueue/pull/15813)).
- **Requests mirror Spark's own computation.** Only `coreRequest` and `memory` were read, so `cores` and `memoryOverhead` were ignored. The PodSet templates now reproduce Spark (`BasicDriverFeatureStep`, `BasicExecutorFeatureStep`, `ResourceProfile.getResourcesForClusterManager`): CPU = `request.cores`, falling back to `cores` (default 1); memory = `memory + memoryOverhead`, with the overhead defaulting per Spark (at least 384Mi); PySpark and off-heap memory are included; typed spec fields, `spec.memoryOverheadFactor` and the matching `spec.sparkConf` properties are honoured with `spark-submit` precedence. Memory strings must use the Java format Spark accepts (`512m`, `2g`). **Action required:** ClusterQueue quotas may need to rise, since each Pod now reserves its `cores` as CPU and at least 384Mi extra memory[^pr-15833] (backports [PR #15923](https://github.com/kubernetes-sigs/kueue/pull/15923), [PR #15924](https://github.com/kubernetes-sigs/kueue/pull/15924)).
- Open: Spark-aware partial preemption ([issue #16233](https://github.com/kubernetes-sigs/kueue/issues/16233)).

## `SUBMISSION_FAILED` is not a finished state

`Finished()` used to treat `SUBMISSION_FAILED` as terminal. Kueue therefore marked the Workload Finished and released its quota. The Spark operator does **not** treat that state as terminal: with `restartPolicy.type: Always`, or `OnFailure` with `onSubmissionFailureRetries` left, it resubmits the application after the retry interval. The resubmitted driver and executors then ran outside quota, preemption and `waitForPodsReady`. Repro: point `spec.driver.serviceAccount` at a ServiceAccount that does not exist, wait for `SUBMISSION_FAILED`, then create the ServiceAccount[^issue-16363].

[PR #16364](https://github.com/kubernetes-sigs/kueue/pull/16364) (fixes [issue #16363](https://github.com/kubernetes-sigs/kueue/issues/16363)): the Workload finishes only on `COMPLETED` (success) or `FAILED`. The operator moves the application to `FAILED` itself once it stops retrying. Shipped in **v0.20.0**. The release-0.19 backport [PR #16976](https://github.com/kubernetes-sigs/kueue/pull/16976) shipped in **v0.19.9**[^pr-16364][^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Unset `executor.instances` stays unset when stopping

With `spec.executor.instances` unset, the executor PodSet count is 0. On stop, `RestorePodSetsInfo` wrote `instances: 0` back together with `suspend: true`. The SparkApplication CRD requires `instances >= 1`, so the API server rejected the **whole** patch. The job could not be suspended after eviction or deactivation, and the reconciler retried forever. A restored count of 0 is now written as an unset field (#15610; shipped in **v0.20.2** via [PR #16968](https://github.com/kubernetes-sigs/kueue/pull/16968) and **v0.19.9** via [PR #16967](https://github.com/kubernetes-sigs/kueue/pull/16967), per raw/kueue/CHANGELOG/CHANGELOG-0.20.md and CHANGELOG-0.19.md)[^pr-16967][^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go].

## Elastic SparkApplication (v0.21.0)

Elastic SparkApplication support (#17127, KEP-77) shipped in **v0.21.0**. It needs the `ElasticJobsViaWorkloadSlices` gate, the Alpha gate `ElasticJobsViaWorkloadSlicesForSparkApplication` (off by default), and the annotation `kueue.x-k8s.io/elastic-job: "true"`. The webhook checks the Spark gate on create only. The webhook rejects an elastic SparkApplication that MultiKueue manages[^CHANGELOG-CHANGELOG-0.21.md][^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go]. **Correction (2026-12-09)**: this section said that the support is on main only. Pieces that shipped after the base support:

- **sparkConf is honoured (pr-18773).** `spark.executor.instances` and `spark.dynamicAllocation.{enabled,minExecutors,initialExecutors,maxExecutors}` are resolved with the Spark Operator's precedence: a typed field wins when the operator passes it, otherwise `spec.sparkConf` applies. Values ignore case and surrounding whitespace; keys are case-sensitive. The resolver `dynamicAllocation()` (in `sparkapplication_podset.go`) feeds `numInitialExecutors`, `numExecutors` (initial count, ramp-up, min/max clamp), the partial scale-up `minCount` and the PodsReady expected count. This closed a quota leak: an executor count set only in `spark.executor.instances` was sized as 0 executors. Elastic SparkApplications may enable dynamic allocation in `sparkConf`. `RestorePodSetsInfo` restores the executor count only when `spec.executor.instances` is set (Kueue never changes that field at start), and reports a restored count as a change[^pr-18773][^issue-18716].
- **PodsReady counts ready executor Pods (pr-18547).** It no longer reads `status.executorState`: the Spark Operator stops tracking executors once the ID passes `--max-tracked-executor-per-app` (default 1000; Spark never reuses IDs), so a healthy long-running or dynamic-allocation application was evicted with `PodsReadyTimeout`; also COMPLETED entries were never removed and counted as ready. `PodsReady` now counts executor Pods of the **current submission** that are running, ready and not being deleted; the expected count is unchanged. The reconciler watches executor Pods of every SparkApplication (phase, readiness, deletion)[^pr-18547].
- **The executor Pod watch follows `ElasticJobsViaWorkloadSlices`, not the Spark-specific gate (pr-18449).** `isAnElasticJob` checks only `ElasticJobsViaWorkloadSlices`, so with the Spark-specific gate off but the generic one on, existing elastic applications still count executors from Pods; PR #18449 made the watch registration in `NewReconciler` use the same gate[^pr-18449][^issue-18418]. On main, `NewReconciler` registers the executor Pod watch without a gate check, because `PodsReady` counts executor Pods for every SparkApplication[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e].
- **PodsReady with dynamic allocation (pr-18772).** Until the executors of the current submission have started, PodsReady expects `max(instances, minExecutors, initialExecutors)`, capped at `maxExecutors` and at the executors Kueue grants (the driver can lower its target before creating them all). Once started, it expects `minExecutors` (Spark default 0). Kueue records "started" in the annotation `kueue.x-k8s.io/spark-executors-started-submission` on the SparkApplication (cf. `kueue.x-k8s.io/spark-max-executor-id`, highest executor ID per submission), once as many executors are ready as the smaller of the starting executors and `numExecutors`, excluding terminating ones. Upgrade: an already-running application with no record gets it at the first reconcile where all its non-terminating executors are ready, even if scaled below its starting count. A non-elastic application keeps expecting `minExecutors` (default: `instances`)[^pr-18772][^issue-18715].
- **Partial scale-up (pr-18064).** Needs `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` and annotation `kueue.x-k8s.io/elastic-job-scale-up-strategy: "partial"`. A slice may be admitted with fewer executors than requested; granted executors are ungated, the rest stay gated. In PR #18064, the executor `minCount` was `spec.dynamicAllocation.minExecutors` (0 when unset), and the first admission could also be partial. [PR #19250](https://github.com/kubernetes-sigs/kueue/pull/19250) changed this (see below). On main, `PodSets` sets the executor `minCount` to the executor count from `numExecutors`, and only with dynamic allocation and partial scale-up on. `numExecutors` clamps the count to `minExecutors` last[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e]. Known limitation (not Spark-specific): if a partially admitted slice is evicted while its scale-up probe is pending, the probe can take the freed quota while the job stays suspended[^pr-18064].
- **Re-admission under a new slice (pr-18701).** First admission writes `kueue.x-k8s.io/workload` and the workload-slice name into `spec.{driver,executor}.annotations`. After preemption, a later admission under another Workload made `PodSetInfo.Merge` report a permanent conflict and the job reconciler finished the Workload as `FailedToStart` (`invalid admission check PodSetUpdate: conflict for annotations ...`), leaving the application suspended for good. `RunWithPodSetsInfo` now merges through `podset.Merge` like the other integrations, replacing stale Kueue-managed annotations for elastic admissions; user annotation, label and node selector conflicts are still reported[^pr-18701][^issue-18606].
- **Topology (pr-18569).** With `ElasticJobsViaWorkloadSlicesWithTAS`, required/preferred topology on the driver or executor is rejected at creation (only unconstrained is supported) using the shared `jobframework.ValidateElasticJobTopologyRequest`; create-only, read from the merged driver/executor Pod metadata[^pr-18569][^issue-18566].

- **First slice is all-or-nothing (pr-19250, fixes issue-19226; needs pr-19249).** `PodSets` used `minExecutors` as the executor `minCount` on every slice, so with the `partial` strategy the first slice could be admitted partially: Kueue created a scale-up probe and selected it as the active slice, the SparkApplication was never unsuspended, and the admitted slice held quota. The executor `minCount` is now the **initial executor count** (as batch/Job `podsCount()` and Ray `effectiveWorkerCount` do), and later scale-up slices copy that floor. With dynamic allocation the driver may shrink idle executors below the floor while a probe is pending; that path works because the pending slice's `minCount` now follows scale-down (see [elastic-jobs](elastic-jobs.md)). The application stays suspended and holds no quota until all initial executors fit[^pr-19250].
- **Partial preemption (Alpha, `PartialPreemption`, pr-19078, KEP-975; merged in the v0.21 milestone; the v0.21.0 changelog lists partial preemption only in general, #14590).** The executor PodSet floor (`MinRetainedCount`) comes from the executor template annotation `kueue.x-k8s.io/podset-partial-preemption-min-retained-count`. `PodsToReclaim` evicts only executors, youngest first by `creationTimestamp`, skipping gated, terminating and terminated Pods; replacements stay gated and the app regrows through a scale-up slice. `PodsReady` caps the expected executor count at `retainedCount`. The webhook rejects it on a non-elastic app and validates the annotation. Kueue does not set Spark decommission confs. Known race noted in the PR: Spark can lower the Workload spec count before the ungater lowers the admitted count, leaving `podSetAssignments[executor].count`/`resourceUsage` stale while quota accounting stays correct. RayCluster, RayJob and RayService got the same per-worker-group annotation (never on the head group or multi-host groups, which the webhooks reject) in pr-19224; eviction order is not-yet-scheduled, lowest `pod-deletion-cost`, newest (`jobframework.PodsAboveTargets`). Two follow-up fixes (Alpha): with Fair Sharing, whole-eviction targets are searched with their own copy of the candidates (pr-19254); a shrunk Workload may grow back through partial scale-up because the scheduler no longer prechecks the copied minimum (pr-19259).

## `ValidateRayAndSparkJobUpdates` is GA (pr-18038)

The gate graduated to GA and is locked to `true` (Beta, default-on since v0.18). Only users who had explicitly disabled it are affected[^pr-18038].

## RBAC: `sparkapplications/finalizers` (pr-19562, fixes issue-19549)

The manager role granted CRUD on `sparkapplications` but not `sparkapplications/finalizers`. Kueue creates the Workload with an owner reference that has `blockOwnerDeletion: true`; with the `OwnerReferencesPermissionEnforcement` admission plugin (default on OpenShift, off in vanilla kube-apiserver) the API server then requires `update` on `<owner>/finalizers`, so Workload creation failed with Forbidden and the SparkApplication stayed suspended with no Workload. The kubebuilder marker in `sparkapplication_controller.go`, `config/components/rbac/role.yaml` and the Helm role now grant `get`, `update` on `sparkapplications/finalizers`[^pr-19562] (main). General rule: every owner kind Kueue sets a blocking owner reference to needs its `/finalizers` permission.

## `RestorePodSetsInfo` compares tolerations by value (pr-20148, fixes issue-20080; v0.21 pick pr-20156)

`RestorePodSetsInfo` compared driver and executor tolerations with `slices.Equal`, which uses `==`. `Toleration.TolerationSeconds` is a pointer, so equal tolerations that came from different objects compared as different and the function reported a change for an already-restored SparkApplication. It now uses `equality.Semantic.DeepEqual` (the same comparison `podset.RestorePodSpec` uses since pr-19949); nil and empty slices still compare equal. No in-tree caller acts on the returned bool today (SparkApplication has no custom stop and the generic stop path ignores it), so there is no user-visible change. Constraint for new code: never compare PodSpec fields that contain pointers with `==`-based helpers when deciding whether a restore changed anything[^pr-20148].

## PodsReady counts running and ready executor Pods (pr-18547)

`PodsReady` used to rely on the operator's `status.executorState`. Applications whose executors the Spark Operator no longer tracks there were evicted although running, and completed executors were counted as ready. Kueue now counts executor Pods that are running and ready. Pick: pr-20460 (release-0.20)[^pr-20460].

## Known limitation: adding the queue-name label skips the partial-preemption floor check (issue-20989)

`ValidateCreate` checks the executor annotation `kueue.x-k8s.io/podset-partial-preemption-min-retained-count` only for a SparkApplication that Kueue manages. On update, `ValidateUpdate` checks it only when the annotation changes, or when the executor maximum drops while the application stays suspended. Thus, with `manageJobsWithoutQueueName` off, a suspended application can get the annotation first and the `kueue.x-k8s.io/queue-name` label later, and the webhook never checks the value. `podSetPreemptionMinRetainedCount` then drops a malformed or negative value without an error. batch/Job and the Ray webhooks do not have this gap[^issue-20989]. PR #21047 proposes to run the check in `ValidateUpdate` also when the update makes an unmanaged application managed. The check stays behind the `PartialPreemption` gate[^pr-21047].

## Template init containers count for quota (pr-19838; v0.21 pick pr-20346)

For Spark 3.0.0 and later, `spark-submit` loads the inline pod template of the driver and the executor. Then the Spark Operator webhook adds the role-level `initContainers`. Before PR #19838, Kueue counted only the role-level init containers, so the quota reservation was too small when the template had init containers[^pr-19838][^pr-20346].

Now `addInitContainers` builds the init containers of each PodSet in the Spark order: `template.spec.initContainers`, then the role-level `initContainers`. `appendInitContainers` skips a container with the same name and image as one that is already in the list. For a `sparkVersion` below `3.0.0`, Kueue counts only the role-level init containers[^pkg-controller-jobs-sparkapplication-sparkapplication_podset.go-init-a3b8].

An admitted Workload that Kueue built before this change stores only the role-level init containers. `CustomEquivalenceOptions` then returns `WithIgnoreInitContainers`, so the job reconciler does not see the PodSets as changed and does not evict the running application. It does this only when the Workload has a quota reservation, the application is not stopped, the Workload has two PodSets, and the stored init containers equal the role-level list[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-equiv-a3b8].

The release note is ACTION REQUIRED: new or re-admitted applications can request more quota and stay pending. If a template init container was the same as a role-level one at admission, a running application can keep its old reservation after the template request changes, until it restarts[^pr-20346].

## Old section names

### Elastic SparkApplication (main, not in a release as of v0.20)

This section is now [Elastic SparkApplication (v0.21.0)](#elastic-sparkapplication-v0210).

## Related pages

- [integrations](integrations.md)
- [job-framework-interface](job-framework-interface.md)
- [workload](workload.md)
- [admission](admission.md)
- [local-queue](local-queue.md)
- [feature-gates](feature-gates.md)

[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go]: [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go)
[^pkg-controller-jobs-sparkapplication-sparkapplication_podset.go]: [`pkg/controller/jobs/sparkapplication/sparkapplication_podset.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_podset.go)
[^pr-17382]: [PR #17382](https://github.com/kubernetes-sigs/kueue/pull/17382)
[^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go]: [`pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pkg-controller-jobs-sparkapplication]: [`pkg/controller/jobs/sparkapplication`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/sparkapplication)
[^pr-15649]: [PR #15649](https://github.com/kubernetes-sigs/kueue/pull/15649)
[^pr-15833]: [PR #15833](https://github.com/kubernetes-sigs/kueue/pull/15833)
[^issue-16363]: [issue #16363](https://github.com/kubernetes-sigs/kueue/issues/16363)
[^pr-16364]: [PR #16364](https://github.com/kubernetes-sigs/kueue/pull/16364)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-16967]: [PR #16967](https://github.com/kubernetes-sigs/kueue/pull/16967)
[^pr-18569]: [PR #18569](https://github.com/kubernetes-sigs/kueue/pull/18569)
[^pr-18773]: [PR #18773](https://github.com/kubernetes-sigs/kueue/pull/18773)
[^issue-18716]: [issue #18716](https://github.com/kubernetes-sigs/kueue/issues/18716)
[^pr-18547]: [PR #18547](https://github.com/kubernetes-sigs/kueue/pull/18547)
[^pr-18449]: [PR #18449](https://github.com/kubernetes-sigs/kueue/pull/18449)
[^issue-18418]: [issue #18418](https://github.com/kubernetes-sigs/kueue/issues/18418)
[^pr-18772]: [PR #18772](https://github.com/kubernetes-sigs/kueue/pull/18772)
[^issue-18715]: [issue #18715](https://github.com/kubernetes-sigs/kueue/issues/18715)
[^pr-18064]: [PR #18064](https://github.com/kubernetes-sigs/kueue/pull/18064)
[^pr-18701]: [PR #18701](https://github.com/kubernetes-sigs/kueue/pull/18701)
[^issue-18606]: [issue #18606](https://github.com/kubernetes-sigs/kueue/issues/18606)
[^issue-18566]: [issue #18566](https://github.com/kubernetes-sigs/kueue/issues/18566)
[^pr-18038]: [PR #18038](https://github.com/kubernetes-sigs/kueue/pull/18038)
[^pr-19562]: [PR #19562](https://github.com/kubernetes-sigs/kueue/pull/19562)
[^pr-20148]: [PR #20148](https://github.com/kubernetes-sigs/kueue/pull/20148)
[^pr-20460]: [PR #20460](https://github.com/kubernetes-sigs/kueue/pull/20460)
[^pr-20214]: [PR #20214](https://github.com/kubernetes-sigs/kueue/pull/20214)
[^issue-18107]: [Issue #18107](https://github.com/kubernetes-sigs/kueue/issues/18107)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^pr-19250]: [PR #19250](https://github.com/kubernetes-sigs/kueue/pull/19250)
[^issue-20989]: [Issue #20989](https://github.com/kubernetes-sigs/kueue/issues/20989)
[^pr-21047]: [PR #21047](https://github.com/kubernetes-sigs/kueue/pull/21047)
[^pr-19838]: [PR #19838](https://github.com/kubernetes-sigs/kueue/pull/19838)
[^pr-20346]: [PR #20346](https://github.com/kubernetes-sigs/kueue/pull/20346)
[^pkg-controller-jobs-sparkapplication-sparkapplication_podset.go-init-a3b8]: [`pkg/controller/jobs/sparkapplication/sparkapplication_podset.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/sparkapplication/sparkapplication_podset.go#L279-L319)
[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-equiv-a3b8]: [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L150-L172)
[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go-0d9e]: [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go): `NewReconciler` (L106-L113), `PodSets` executor `minCount` (L264-L268), `RestorePodSetsInfo` count check (L359-L367), `numExecutors` (L599-L607)
[^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go-0d9e]: [`pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go#L202-L211`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go#L202-L211)
[^pkg-features-kube_features.go-0d9e]: [`pkg/features/kube_features.go#L1582-L1585`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1582-L1585)
[^pkg-controller-jobframework-validation.go-0d9e]: [`pkg/controller/jobframework/validation.go#L119-L121`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/validation.go#L119-L121)
