# Integration: SparkApplication

**Summary**: Kueue integrates with the Kubeflow Spark Operator v2 to gate SparkApplication jobs through queue-based admission, managing driver and executor pods as separate PodSets.

**Sources**: `raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go`, `raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_podset.go`, `raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go`, pr-16364.md, issue-16363.md, pr-16976.md, pr-16967.md, pr-16968.md, raw/kueue/CHANGELOG/CHANGELOG-0.20.md, raw/kueue/CHANGELOG/CHANGELOG-0.19.md, pr-17382.md, pr-17787.md, pr-18773.md, issue-18716.md, pr-18547.md, pr-18449.md, issue-18418.md, pr-18772.md, issue-18715.md, pr-18064.md, pr-18701.md, issue-18606.md, pr-18569.md, issue-18566.md, pr-18038.md; pr-19562.md, issue-19549.md

**Last updated**: 2026-12-07

---

> **Stage: Alpha** — Feature gate `SparkApplicationIntegration`, disabled by default.

## What is SparkApplication?

`SparkApplication` is a CRD from the [Kubeflow Spark Operator v2](https://github.com/kubeflow/spark-operator), API group `sparkoperator.k8s.io/v1beta2`. It describes an Apache Spark job with a separate driver pod and one or more executor pods. (source: pkg/controller/jobs/sparkapplication/sparkapplication_controller.go)

## PodSets

| PodSet name | Count | Description |
|---|---|---|
| `driver` | 1 | The Spark driver pod |
| `executor` | `spec.executor.instances` (unset counts as 0) | Executor pods |

Kueue reads resource requests (CPU, memory, GPU, etc.) from `spec.driver` and `spec.executor` fields, mapping them into the `kueue.PodSet` format. (source: pkg/controller/jobs/sparkapplication/sparkapplication_podset.go)

The order is fixed: the driver is PodSet 0 and the executor is PodSet 1. The constants are `driverPodSetIndex`, `executorPodSetIndex` and `podSetsCount = 2`. `RunWithPodSetsInfo` returns `BadPodSetsInfoLenError` when it gets a number of PodSetInfos other than 2. With a wrong count, `RestorePodSetsInfo` logs at V(2) and returns `false`. [[pr-17382]] (release-0.20: pr-17787) only replaced the hard-coded indexes with these constants. Behaviour did not change (source: pr-17382.md, raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go).

## Suspend / resume

Kueue suspends a SparkApplication by setting `spec.suspend = true`. Dynamic allocation is rejected by the webhook **unless the job is an elastic job**: "a kueue managed job can use dynamicAllocation only when the ElasticJobsViaWorkloadSlices feature gate is on and the job is an elastic job". With dynamic allocation enabled, `PodsReady` expects `dynamicAllocation.minExecutors` running executors instead of `instances`; this is the v0.20.0 fix #14505 (source: raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go, raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go, raw/kueue/CHANGELOG/CHANGELOG-0.20.md). **Correction (2026-10-21)**: this page said dynamic allocation is always rejected. Elastic SparkApplication support beyond this is still open (issue-16806, issue-12944).

## MultiKueue support

**Not supported** — no `multiKueueAdapter` exists for SparkApplication. (source: pkg/controller/jobs/sparkapplication/)

## Required labels

```yaml
metadata:
  labels:
    kueue.x-k8s.io/queue-name: my-local-queue
```

## Node affinity injection

On admission, Kueue injects the ResourceFlavor's node selector and tolerations into both the driver and executor pod specs via `RunWithPodSetsInfo`. (source: pkg/controller/jobs/sparkapplication/sparkapplication_controller.go)

## Removing the `queue-name` label is rejected

`SparkApplication` shares the Ray webhook validation: removing `kueue.x-k8s.io/queue-name` from an unsuspended SparkApplication — or from a suspended one in a namespace with a default LocalQueue — is rejected, behind the Beta, default-on `ValidateRayAndSparkJobUpdates` gate. Before the fix the job kept running with its Pods uncounted against quota. See [[integration-rayjob#Removing the `queue-name` label is rejected]] ([[pr-13293]], [[pr-14666]], [[pr-14676]]).

## Node selector and resource accounting fixes

- **Application-level `spec.nodeSelector`.** `buildDriverPodTemplateSpec` / `buildExecutorPodTemplateSpec` copied only `spec.driver.nodeSelector` and `spec.executor.nodeSelector`. The application-level and per-role selectors are mutually exclusive, so `RunWithPodSetsInfo` flattens `spec.nodeSelector` into the per-role selectors and clears it; the Workload is the only place `RestorePodSetsInfo` can read it back from, so after the first eviction the selector was permanently lost and pods could land on any node. The application-level selector is now recorded in the PodSet templates (per-role selector wins on conflict), and therefore also takes part in ResourceFlavor matching (source: pr-15649.md; backports pr-15797.md, pr-15813.md).
- **Requests mirror Spark's own computation.** Only `coreRequest` and `memory` were read, so `cores` and `memoryOverhead` were ignored. The PodSet templates now reproduce Spark (`BasicDriverFeatureStep`, `BasicExecutorFeatureStep`, `ResourceProfile.getResourcesForClusterManager`): CPU = `request.cores`, falling back to `cores` (default 1); memory = `memory + memoryOverhead`, with the overhead defaulting per Spark (at least 384Mi); PySpark and off-heap memory are included; typed spec fields, `spec.memoryOverheadFactor` and the matching `spec.sparkConf` properties are honoured with `spark-submit` precedence. Memory strings must use the Java format Spark accepts (`512m`, `2g`). **Action required:** ClusterQueue quotas may need to rise, since each Pod now reserves its `cores` as CPU and at least 384Mi extra memory (source: pr-15833.md; backports pr-15923.md, pr-15924.md).
- Open: Spark-aware partial preemption ([[issue-16233]]).

## `SUBMISSION_FAILED` is not a finished state

`Finished()` used to treat `SUBMISSION_FAILED` as terminal. Kueue therefore marked the Workload Finished and released its quota. The Spark operator does **not** treat that state as terminal: with `restartPolicy.type: Always`, or `OnFailure` with `onSubmissionFailureRetries` left, it resubmits the application after the retry interval. The resubmitted driver and executors then ran outside quota, preemption and `waitForPodsReady`. Repro: point `spec.driver.serviceAccount` at a ServiceAccount that does not exist, wait for `SUBMISSION_FAILED`, then create the ServiceAccount (source: issue-16363.md).

[[pr-16364]] (fixes [[issue-16363]]): the Workload finishes only on `COMPLETED` (success) or `FAILED`. The operator moves the application to `FAILED` itself once it stops retrying. Shipped in **v0.20.0**. The release-0.19 backport [[pr-16976]] shipped in **v0.19.9** (source: pr-16364.md, raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go, raw/kueue/CHANGELOG/CHANGELOG-0.20.md, CHANGELOG-0.19.md).

## Unset `executor.instances` stays unset when stopping

With `spec.executor.instances` unset, the executor PodSet count is 0. On stop, `RestorePodSetsInfo` wrote `instances: 0` back together with `suspend: true`. The SparkApplication CRD requires `instances >= 1`, so the API server rejected the **whole** patch. The job could not be suspended after eviction or deactivation, and the reconciler retried forever. A restored count of 0 is now written as an unset field (#15610; shipped in **v0.20.2** via [[pr-16968]] and **v0.19.9** via [[pr-16967]], per raw/kueue/CHANGELOG/CHANGELOG-0.20.md and CHANGELOG-0.19.md) (source: pr-16967.md, raw/kueue/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go).

## Elastic SparkApplication (main, not in a release as of v0.20)

Elastic SparkApplication support (#17127, KEP-77) is on main only (source: pr-18569.md). Pieces that shipped after the base support:

- **sparkConf is honoured (pr-18773).** `spark.executor.instances` and `spark.dynamicAllocation.{enabled,minExecutors,initialExecutors,maxExecutors}` are resolved with the Spark Operator's precedence: a typed field wins when the operator passes it, otherwise `spec.sparkConf` applies. Values ignore case and surrounding whitespace; keys are case-sensitive. The resolver `dynamicAllocation()` (in `sparkapplication_podset.go`) feeds `numInitialExecutors`, `numExecutors` (initial count, ramp-up, min/max clamp), the partial scale-up `minCount` and the PodsReady expected count. This closed a quota leak: an executor count set only in `spark.executor.instances` was sized as 0 executors. Elastic SparkApplications may enable dynamic allocation in `sparkConf`. `RestorePodSetsInfo` restores the executor count only when `spec.executor.instances` is set (Kueue never changes that field at start), and reports a restored count as a change (source: pr-18773.md, issue-18716.md).
- **PodsReady counts ready executor Pods (pr-18547).** It no longer reads `status.executorState`: the Spark Operator stops tracking executors once the ID passes `--max-tracked-executor-per-app` (default 1000; Spark never reuses IDs), so a healthy long-running or dynamic-allocation application was evicted with `PodsReadyTimeout`; also COMPLETED entries were never removed and counted as ready. `PodsReady` now counts executor Pods of the **current submission** that are running, ready and not being deleted; the expected count is unchanged. The reconciler watches executor Pods of every SparkApplication (phase, readiness, deletion) (source: pr-18547.md).
- **The executor Pod watch follows `ElasticJobsViaWorkloadSlices`, not the Spark-specific gate (pr-18449).** `isAnElasticJob` checks only `ElasticJobsViaWorkloadSlices`, so with the Spark-specific gate off but the generic one on, existing elastic applications still count executors from Pods; the watch registration in `NewReconciler` now uses the same gate (source: pr-18449.md, issue-18418.md).
- **PodsReady with dynamic allocation (pr-18772).** Until the executors of the current submission have started, PodsReady expects `max(instances, minExecutors, initialExecutors)`, capped at `maxExecutors` and at the executors Kueue grants (the driver can lower its target before creating them all). Once started, it expects `minExecutors` (Spark default 0). Kueue records "started" in the annotation `kueue.x-k8s.io/spark-executors-started-submission` on the SparkApplication (cf. `kueue.x-k8s.io/spark-max-executor-id`, highest executor ID per submission), once as many executors are ready as the smaller of the starting executors and `numExecutors`, excluding terminating ones. Upgrade: an already-running application with no record gets it at the first reconcile where all its non-terminating executors are ready, even if scaled below its starting count. A non-elastic application keeps expecting `minExecutors` (default: `instances`) (source: pr-18772.md, issue-18715.md).
- **Partial scale-up (pr-18064).** Needs `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` and annotation `kueue.x-k8s.io/elastic-job-scale-up-strategy: "partial"`. A slice may be admitted with fewer executors than requested; granted executors are ungated, the rest stay gated. The executor `minCount` is `spec.dynamicAllocation.minExecutors` (0 when unset), not the current executor count as for RayJob; `numExecutors` clamps to it last, so the Workload never scales below `minCount`, also when executors exit at completion. Consequence: the first admission can be partial too, down to `minExecutors` or just the driver when unset; a partially admitted first Workload gets a scale-up probe for the full count. Known limitation (not Spark-specific): if a partially admitted slice is evicted while its scale-up probe is pending, the probe can take the freed quota while the job stays suspended (source: pr-18064.md).
- **Re-admission under a new slice (pr-18701).** First admission writes `kueue.x-k8s.io/workload` and the workload-slice name into `spec.{driver,executor}.annotations`. After preemption, a later admission under another Workload made `PodSetInfo.Merge` report a permanent conflict and the job reconciler finished the Workload as `FailedToStart` (`invalid admission check PodSetUpdate: conflict for annotations ...`), leaving the application suspended for good. `RunWithPodSetsInfo` now merges through `podset.Merge` like the other integrations, replacing stale Kueue-managed annotations for elastic admissions; user annotation, label and node selector conflicts are still reported (source: pr-18701.md, issue-18606.md).
- **Topology (pr-18569).** With `ElasticJobsViaWorkloadSlicesWithTAS`, required/preferred topology on the driver or executor is rejected at creation (only unconstrained is supported) using the shared `jobframework.ValidateElasticJobTopologyRequest`; create-only, read from the merged driver/executor Pod metadata (source: pr-18569.md, issue-18566.md).

- **First slice is all-or-nothing (pr-19250, fixes issue-19226; needs pr-19249).** `PodSets` used `minExecutors` as the executor `minCount` on every slice, so with the `partial` strategy the first slice could be admitted partially: Kueue created a scale-up probe and selected it as the active slice, the SparkApplication was never unsuspended, and the admitted slice held quota. The executor `minCount` is now the **initial executor count** (as batch/Job `podsCount()` and Ray `effectiveWorkerCount` do), and later scale-up slices copy that floor. With dynamic allocation the driver may shrink idle executors below the floor while a probe is pending; that path works because the pending slice's `minCount` now follows scale-down (see [[elastic-jobs]]).
- **Partial preemption (Alpha, `PartialPreemption`, pr-19078, KEP-975; not released as of this snapshot).** The executor PodSet floor (`MinRetainedCount`) comes from the executor template annotation `kueue.x-k8s.io/podset-partial-preemption-min-retained-count`. `PodsToReclaim` evicts only executors, youngest first by `creationTimestamp`, skipping gated, terminating and terminated Pods; replacements stay gated and the app regrows through a scale-up slice. `PodsReady` caps the expected executor count at `retainedCount`. The webhook rejects it on a non-elastic app and validates the annotation. Kueue does not set Spark decommission confs. Known race noted in the PR: Spark can lower the Workload spec count before the ungater lowers the admitted count, leaving `podSetAssignments[executor].count`/`resourceUsage` stale while quota accounting stays correct. RayCluster, RayJob and RayService got the same per-worker-group annotation (never on the head group or multi-host groups, which the webhooks reject) in pr-19224; eviction order is not-yet-scheduled, lowest `pod-deletion-cost`, newest (`jobframework.PodsAboveTargets`). Two follow-up fixes (Alpha): with Fair Sharing, whole-eviction targets are searched with their own copy of the candidates (pr-19254); a shrunk Workload may grow back through partial scale-up because the scheduler no longer prechecks the copied minimum (pr-19259).

## `ValidateRayAndSparkJobUpdates` is GA (pr-18038)

The gate graduated to GA and is locked to `true` (Beta, default-on since v0.18). Only users who had explicitly disabled it are affected (source: pr-18038.md).

## RBAC: `sparkapplications/finalizers` (pr-19562, fixes issue-19549)

The manager role granted CRUD on `sparkapplications` but not `sparkapplications/finalizers`. Kueue creates the Workload with an owner reference that has `blockOwnerDeletion: true`; with the `OwnerReferencesPermissionEnforcement` admission plugin (default on OpenShift, off in vanilla kube-apiserver) the API server then requires `update` on `<owner>/finalizers`, so Workload creation failed with Forbidden and the SparkApplication stayed suspended with no Workload. The kubebuilder marker in `sparkapplication_controller.go`, `config/components/rbac/role.yaml` and the Helm role now grant `get`, `update` on `sparkapplications/finalizers` (source: pr-19562.md; main). General rule: every owner kind Kueue sets a blocking owner reference to needs its `/finalizers` permission.

## `RestorePodSetsInfo` compares tolerations by value (pr-20148, fixes issue-20080; v0.21 pick pr-20156)

`RestorePodSetsInfo` compared driver and executor tolerations with `slices.Equal`, which uses `==`. `Toleration.TolerationSeconds` is a pointer, so equal tolerations that came from different objects compared as different and the function reported a change for an already-restored SparkApplication. It now uses `equality.Semantic.DeepEqual` (the same comparison `podset.RestorePodSpec` uses since pr-19949); nil and empty slices still compare equal. No in-tree caller acts on the returned bool today (SparkApplication has no custom stop and the generic stop path ignores it), so there is no user-visible change. Constraint for new code: never compare PodSpec fields that contain pointers with `==`-based helpers when deciding whether a restore changed anything (source: pr-20148.md).

## PodsReady counts running and ready executor Pods (pr-18547)

`PodsReady` used to rely on the operator's `status.executorState`. Applications whose executors the Spark Operator no longer tracks there were evicted although running, and completed executors were counted as ready. Kueue now counts executor Pods that are running and ready. Pick: pr-20460 (release-0.20) (source: pr-20460.md).

## Related pages

- [[integrations]]
- [[job-framework-interface]]
- [[workload]]
- [[admission]]
- [[local-queue]]
- [[feature-gates]]
