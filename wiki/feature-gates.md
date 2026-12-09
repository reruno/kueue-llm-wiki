---
type: Reference
title: Feature gates
description: "Kueue follows the Kubernetes feature-gate convention: new features land alpha → beta → GA, with a named gate (`--feature-gates=Foo=true|false`) controlling the on/off switch. Each graduation updates the default (alpha defaults off, beta defaults on, GA locked on)."
tags: [start-here]
sources:
  - id: pr-19990
    resource: https://github.com/kubernetes-sigs/kueue/pull/19990
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: site-data-featuregates-versioned_feature_list.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/data/featuregates/versioned_feature_list.yaml
  - id: site-data-featuregates-removed_feature_list.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/data/featuregates/removed_feature_list.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-15889
    resource: https://github.com/kubernetes-sigs/kueue/pull/15889
  - id: pr-15562
    resource: https://github.com/kubernetes-sigs/kueue/pull/15562
  - id: pr-15623
    resource: https://github.com/kubernetes-sigs/kueue/pull/15623
  - id: pr-16235
    resource: https://github.com/kubernetes-sigs/kueue/pull/16235
  - id: pr-15000
    resource: https://github.com/kubernetes-sigs/kueue/pull/15000
  - id: pr-15503
    resource: https://github.com/kubernetes-sigs/kueue/pull/15503
  - id: pr-15734
    resource: https://github.com/kubernetes-sigs/kueue/pull/15734
  - id: pr-16059
    resource: https://github.com/kubernetes-sigs/kueue/pull/16059
  - id: pr-13063
    resource: https://github.com/kubernetes-sigs/kueue/pull/13063
  - id: pr-13706
    resource: https://github.com/kubernetes-sigs/kueue/pull/13706
  - id: pr-13719
    resource: https://github.com/kubernetes-sigs/kueue/pull/13719
  - id: pr-16347
    resource: https://github.com/kubernetes-sigs/kueue/pull/16347
  - id: pr-16362
    resource: https://github.com/kubernetes-sigs/kueue/pull/16362
  - id: pr-16436
    resource: https://github.com/kubernetes-sigs/kueue/pull/16436
  - id: pr-17167
    resource: https://github.com/kubernetes-sigs/kueue/pull/17167
  - id: pr-17285
    resource: https://github.com/kubernetes-sigs/kueue/pull/17285
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: pr-16340
    resource: https://github.com/kubernetes-sigs/kueue/pull/16340
  - id: pr-17295
    resource: https://github.com/kubernetes-sigs/kueue/pull/17295
  - id: pr-17296
    resource: https://github.com/kubernetes-sigs/kueue/pull/17296
  - id: pr-17370
    resource: https://github.com/kubernetes-sigs/kueue/pull/17370
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-16460
    resource: https://github.com/kubernetes-sigs/kueue/pull/16460
  - id: pr-16493
    resource: https://github.com/kubernetes-sigs/kueue/pull/16493
  - id: pr-15280
    resource: https://github.com/kubernetes-sigs/kueue/pull/15280
  - id: pr-13316
    resource: https://github.com/kubernetes-sigs/kueue/pull/13316
  - id: pr-16470
    resource: https://github.com/kubernetes-sigs/kueue/pull/16470
  - id: pr-16343
    resource: https://github.com/kubernetes-sigs/kueue/pull/16343
  - id: pr-17591
    resource: https://github.com/kubernetes-sigs/kueue/pull/17591
  - id: pr-17603
    resource: https://github.com/kubernetes-sigs/kueue/pull/17603
  - id: pr-17604
    resource: https://github.com/kubernetes-sigs/kueue/pull/17604
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: pr-17371
    resource: https://github.com/kubernetes-sigs/kueue/pull/17371
  - id: pr-16684
    resource: https://github.com/kubernetes-sigs/kueue/pull/16684
  - id: pr-14577
    resource: https://github.com/kubernetes-sigs/kueue/pull/14577
  - id: pkg-features
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/features
  - id: pr-17937
    resource: https://github.com/kubernetes-sigs/kueue/pull/17937
  - id: pr-17989
    resource: https://github.com/kubernetes-sigs/kueue/pull/17989
  - id: pr-18038
    resource: https://github.com/kubernetes-sigs/kueue/pull/18038
  - id: pr-18176
    resource: https://github.com/kubernetes-sigs/kueue/pull/18176
  - id: pr-18180
    resource: https://github.com/kubernetes-sigs/kueue/pull/18180
  - id: pr-18193
    resource: https://github.com/kubernetes-sigs/kueue/pull/18193
  - id: pr-18195
    resource: https://github.com/kubernetes-sigs/kueue/pull/18195
  - id: pr-18281
    resource: https://github.com/kubernetes-sigs/kueue/pull/18281
  - id: pr-18282
    resource: https://github.com/kubernetes-sigs/kueue/pull/18282
  - id: pr-18290
    resource: https://github.com/kubernetes-sigs/kueue/pull/18290
  - id: pr-18310
    resource: https://github.com/kubernetes-sigs/kueue/pull/18310
  - id: pr-18367
    resource: https://github.com/kubernetes-sigs/kueue/pull/18367
  - id: pr-18591
    resource: https://github.com/kubernetes-sigs/kueue/pull/18591
  - id: pr-18615
    resource: https://github.com/kubernetes-sigs/kueue/pull/18615
  - id: pr-18706
    resource: https://github.com/kubernetes-sigs/kueue/pull/18706
  - id: pr-18758
    resource: https://github.com/kubernetes-sigs/kueue/pull/18758
  - id: pr-17903
    resource: https://github.com/kubernetes-sigs/kueue/pull/17903
  - id: pr-18021
    resource: https://github.com/kubernetes-sigs/kueue/pull/18021
  - id: pr-18064
    resource: https://github.com/kubernetes-sigs/kueue/pull/18064
  - id: pr-18382
    resource: https://github.com/kubernetes-sigs/kueue/pull/18382
  - id: pr-18516
    resource: https://github.com/kubernetes-sigs/kueue/pull/18516
  - id: pr-18632
    resource: https://github.com/kubernetes-sigs/kueue/pull/18632
  - id: pr-18851
    resource: https://github.com/kubernetes-sigs/kueue/pull/18851
  - id: pr-18179
    resource: https://github.com/kubernetes-sigs/kueue/pull/18179
  - id: pr-19965
    resource: https://github.com/kubernetes-sigs/kueue/pull/19965
  - id: apis-kueue-v1beta2-multikueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/multikueue_types.go
  - id: issue-12927
    resource: https://github.com/kubernetes-sigs/kueue/issues/12927
  - id: pr-19806
    resource: https://github.com/kubernetes-sigs/kueue/pull/19806
generated: { by: kueue-llm-wiki/agent, at: "2026-12-01T00:00:00Z" }
---

# Feature gates

## Canonical lifecycle

For each gate:

1. **Alpha.** Off by default. Breaking API changes permitted. Code shipped but opt-in.
2. **Beta.** On by default, opt-out remains. API considered stable; changes are deprecation-worthy.
3. **GA.** Locked on; the gate is deprecated and then removed.

The graduation of gates is tracked via dedicated issues per gate per release — e.g. "KEP 2936 (LocalQueueDefaulting): stage not updated for GA promotion" ([issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633)) caught a missed graduation update.

## Gates that have shipped

Representative subset (not exhaustive):

- **`QueueVisibility`** — the original [visibility-api](visibility-api.md) gate; later deprecated ([issue #2256](https://github.com/kubernetes-sigs/kueue/issues/2256) — Deprecate the QueueVisibility feature gate and corresponding API).
- **`LocalQueueDefaulting`** (KEP-2936) — allows a namespace to designate a default LocalQueue for jobs without the `queue-name` label. Graduated to GA in v0.17 ([issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633) — confirms v0.17 GA). See [local-queue-defaulting](local-queue-defaulting.md).
- **`FairSharing`** — see [fair-sharing](fair-sharing.md) and KEP-1714 ([PR #1773](https://github.com/kubernetes-sigs/kueue/pull/1773)).
- **`AdmissionFairSharing`** (KEP-4136) — **Beta**. Admission-time ordering by historical usage; orthogonal to `FairSharing` (which is preemption-based). See [admission-fair-sharing](admission-fair-sharing.md).
- **`TopologyAwareScheduling`** — see [topology-aware-scheduling](topology-aware-scheduling.md), Alpha-to-Beta tracked in [issue #3450](https://github.com/kubernetes-sigs/kueue/issues/3450).
- **`MultiKueue`** — see [multikueue](multikueue.md); the MultiKueue admission check and its controller sit behind the gate.
- **`MultiKueueOrchestratedPreemption`** (KEP-8303) — **Beta, on by default since v0.20** (Alpha v0.17-v0.19, [PR #16235](https://github.com/kubernetes-sigs/kueue/pull/16235)). Serializes preemption across MultiKueue worker clusters via preemption gates. See [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md).
- **`ElasticJobsViaWorkloadSlices`** (KEP-77) — graduating to **Beta**; [PR #11300](https://github.com/kubernetes-sigs/kueue/pull/11300) adds the webhook validations that guard the workload-slice elastic-job path (invalid configurations are now rejected at admission time), and [PR #11327](https://github.com/kubernetes-sigs/kueue/pull/11327) hardens the slice-normalization invariant exercised under beta stress testing. See [elastic-jobs](elastic-jobs.md).
- **`ConcurrentAdmission`** (KEP-8691) — **Alpha**. Lets one Workload pursue multiple ResourceFlavors concurrently via Variant Workloads. See [concurrent-admission](concurrent-admission.md).
- **AdmissionCheck retries** (KEP-3258) — no feature gate; disabled through the Configuration API (`AdmissionCheckRetry` is an API type, not a gate). See [admission-check](admission-check.md).
- **`AdmissionGatedBy`** (KEP-6915) — **Beta, on by default since v0.19** (Alpha 0.17–0.18). Honors the `kueue.x-k8s.io/admission-gated-by` annotation so external controllers can delay admission. See [admission-gated-by-annotation](admission-gated-by-annotation.md).
- **`PriorityBoost`** (KEP-7990) — **Alpha**. Honors the `kueue.x-k8s.io/priority-boost` annotation; computes effective priority for scheduling and preemption candidate selection. See [preemption-cost](preemption-cost.md).
- **`FailureRecoveryPolicy`** (KEP-6757) — **Alpha**. Force-deletes zombie pods stuck `Terminating` after node failure when the pod opted in via `safe-to-forcefully-delete`. See [failure-recovery](failure-recovery.md).
- **Maximum execution time** (KEP-3125) — no feature gate; Beta since v0.9, GA in v0.19. Enforces `spec.maximumExecutionTimeSeconds` per Workload. See [workload-max-execution-time](workload-max-execution-time.md).
- **`ManagedJobsNamespaceSelectorAlwaysRespected`** (KEP-3589; GA in v0.19, **gate removed in v0.21**, pr-17989) — strengthens `managedJobsNamespaceSelector` so jobs in non-matching namespaces are never managed even if labeled. See [manage-jobs-selectively](manage-jobs-selectively.md).
- **`KueueDRAIntegration` (was `DynamicResourceAllocation`) / KEP-2941** — **Beta, on by default since v0.18** (#10996). DRA support for [resource-flavor](resource-flavor.md) / partitionable devices ([PR #3071](https://github.com/kubernetes-sigs/kueue/pull/3071) — DRA design; [PR #8734](https://github.com/kubernetes-sigs/kueue/pull/8734) — extended resources design for DRA integration; [PR #10283](https://github.com/kubernetes-sigs/kueue/pull/10283) — partitionable devices). The gate was **renamed** in v0.18 to avoid a name collision with the *upstream Kubernetes* `DynamicResourceAllocation` gate, which broke the scheduler-library integration ([PR #11255](https://github.com/kubernetes-sigs/kueue/pull/11255), fixes [issue #11248](https://github.com/kubernetes-sigs/kueue/issues/11248)). See [dra](dra.md).
- **`KueueDRAIntegrationExtendedResource` (was `DRAExtendedResources`)** (KEP-2941) — **Alpha (v0.18), off by default.** Companion gate that enables the extended-resource path for DRA; validation at startup (`validateDRAFeatureGateDependencies`) **rejects** enabling it unless `KueueDRAIntegration` is also enabled. See [dra](dra.md).
- **DRA gate rename (v0.18)** — the old gate names `DynamicResourceAllocation` and `DRAExtendedResources` are **deprecated and `LockToDefault: true`** in v0.18 (slated for removal in v0.19). `cmd/kueue/main.go` calls `MigrateDeprecatedDRAFeatureGates` *before* config validation: it logs a deprecation warning and maps old→new. If an operator sets both an old and its new gate to conflicting values, the **new (canonical)** gate wins (decided via an `ExplicitlySet` check). ([PR #11255](https://github.com/kubernetes-sigs/kueue/pull/11255))
- **`SparkApplicationIntegration`** — **Alpha**. Enables the Kueue integration for Kubeflow Spark Operator v2 SparkApplication. See [integration-spark](integration-spark.md).
- **`FairSharingPrioritizeNonBorrowing`** — see [fair-sharing](fair-sharing.md) ([issue #10126](https://github.com/kubernetes-sigs/kueue/issues/10126)).
- **`BorrowWithinCohort` policies** — `LowerPriorityBorrowersOnly` proposed to protect nominal quota ([issue #10171](https://github.com/kubernetes-sigs/kueue/issues/10171)); its PR #10211 is not merged, so only `Never`/`LowerPriority` exist.
- **`FinishOrphanedWorkloads`** — **Beta, default-on** once the structural fix landed. When enabled, the workload controller marks Workloads whose owning Job/JobSet/etc. cannot be found as `Finished=True` with `OwnerNotFound`. Was promoted to Beta as part of the [PR #10274](https://github.com/kubernetes-sigs/kueue/pull/10274) fix for stuck Deployment-evicted workloads, but a race between the JobReconciler's structured informer and the workload-controller's `PartialObjectMetadata` informer caused brand-new Workloads to be finished within milliseconds of creation. [PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010) temporarily downgraded the gate to Alpha (off by default) in v0.18.0 / v0.16.8 / v0.17.3 to stop the bleeding, and [PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014) independently strengthened `Manager.RequeueWorkload` to refuse to requeue Workloads that are already `Finished`. The structural fix is [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296): `ReconcileGenericJob` (`pkg/controller/jobframework/reconciler.go`) now *finishes* an orphaned Workload only under the proper conditions (rather than right after owner creation), and the gate's spec was flipped back from `{0.18, Default:false, Alpha}` to `{0.18, Default:true, Beta}`. Tracked in [issue #10901](https://github.com/kubernetes-sigs/kueue/issues/10901). See [scheduler-internals: Admitted workloads must leave preemptionExpectations](scheduler-internals.md#admitted-workloads-must-leave-preemptionexpectations) for the requeue-guard context and [workload-garbage-collection](workload-garbage-collection.md).
- **`QuotaCheckStrategy`** — **Alpha (new in v0.18)**. Gates the `resources.quotaCheckStrategy` configuration field on the [cluster-queue](cluster-queue.md); setting it to `IgnoreUndeclared` admits Workloads requesting resources the CQ does not list (those resources don't count against quota). PR #9808.
- **`RejectUpdatesToCQWithInvalidOnFlavors`** — **Alpha (new in v0.18, action-required)**. When enabled, ClusterQueue updates that reference invalid flavors in `AdmissionCheckStrategy.OnFlavors` are rejected at the validation webhook. Operators must fix any pre-existing invalid references before flipping the gate on.
- **`SchedulingEquivalenceHashing`** — **Beta, default on, since v0.18** ([PR #11097](https://github.com/kubernetes-sigs/kueue/pull/11097), fixes [issue #10005](https://github.com/kubernetes-sigs/kueue/issues/10005)). When a Workload can't be admitted and is requeued to the inadmissible set, Workloads with the same scheduling hash are bulk-moved together instead of re-evaluated one at a time — an admission-throughput optimization. v0.18 **narrows** the trigger to two requeue reasons only — `RequeueReasonNoFit` and `RequeueReasonPreemptionNoCandidates` — so namespace-mismatched or preemption-gated Workloads are no longer incorrectly bulk-moved (the prior bug). See [scheduler-internals](scheduler-internals.md). Trade-off: a single Workload that consumes ~100% of a CQ's quota regresses on time-to-admission (it waits for the requeue batch / a capacity event). [PR #11399](https://github.com/kubernetes-sigs/kueue/pull/11399) folds each PodSet's **effective** `TotalRequests.Requests` (key `"requests"`) into `computeSchedulingHash`, not just the PodSet spec shape — necessary because [dra](dra.md) preprocessing rewrites a device-class resource into its DeviceClass-mapped logical resource in `TotalRequests` *without* mutating the pod spec, so two semantically different DRA Workloads would otherwise hash identically and wrongly share an equivalence-cache result.
- **`TASHandleOverlappingFlavors`** — **GA/locked in v0.21 (pr-18193); Beta, on by default v0.18-v0.20** ([PR #11210](https://github.com/kubernetes-sigs/kueue/pull/11210); review discussed Alpha, but the merged commit 7b57e1111 registers `{0.18, Beta, on}`). Fixes node over-subscription when two TAS [resource-flavor](resource-flavor.md)s reference the same Topology and share the same hostname-leaf nodes. The whole aggregation path is guarded by this gate; with it off the old per-flavor usage tracking remains. See [topology-aware-scheduling](topology-aware-scheduling.md).
- **`TASReplaceNodeOnNodeTaints`** — gates TAS NodeHotSwap on node taints: when a node assigned to an admitted Workload gains a `NoExecute`/`NoSchedule` taint the Workload's pods are relocated. [PR #11185](https://github.com/kubernetes-sigs/kueue/pull/11185) fixed it to evaluate taints against the Workload's **effective** tolerations (PodSet template + assigned ResourceFlavor + AdmissionCheck `PodSetUpdates`), not just the raw PodSet template. See [topology-aware-scheduling](topology-aware-scheduling.md).
- **`MultiKueueManagerQuotaAutomation`** — **Alpha (new in v0.18), off by default** ([PR #11141](https://github.com/kubernetes-sigs/kueue/pull/11141), KEP-9988 "Alpha1" scope). When enabled (and opted in per-config via `MultiKueueConfig.spec.quotaManagement: Automated`; the field defaults to `Manual`. **Correction (2026-10-21):** this page earlier named the field `spec.quotaAutomation.mode`, which does not exist[^apis-kueue-v1beta2-multikueue_types.go]), a manager [cluster-queue](cluster-queue.md)'s nominal quota is kept equal to the sum of the corresponding worker-cluster quotas. See [multikueue](multikueue.md).
- **`MultiKueueIncrementalDispatcherConfig`** — **Beta, on by default** ([PR #11208](https://github.com/kubernetes-sigs/kueue/pull/11208), KEP-9270, registered at v0.19). Enables the `multiKueue.incrementalDispatcherConfig.stepSize` config field controlling how many worker clusters the Incremental Dispatcher nominates per round (default 3, minimum 1). See [multikueue](multikueue.md).
- **`KubeRayAccountForRedisCleanup`** — never shipped: proposed as a Beta bailout in [PR #11260](https://github.com/kubernetes-sigs/kueue/pull/11260) and dropped before merge. When KubeRay GCS fault tolerance is enabled, the Redis-cleanup Job requests (200m CPU / 256Mi memory) are always folded into the Ray head PodSet. See [integration-rayjob](integration-rayjob.md).
- **`WorkloadIdentifierAnnotations`** — **default-enabled** ([PR #11409](https://github.com/kubernetes-sigs/kueue/pull/11409), cherry-picked to release-0.17 as the CP of #10311). Lets Kueue's PodGroup identifiers — `kueue.x-k8s.io/pod-group-name` and `kueue.x-k8s.io/prebuilt-workload-name` — be supplied as either labels (the existing API) **or** annotations. Motivation: setting them as *labels* meant they were subject to the 63-character label-value limit, so a [integration-leaderworkerset](integration-leaderworkerset.md) whose name exceeded 39 characters failed pod creation with `metadata.labels: Invalid value`. With the gate on, LWS uses the annotation counterparts, raising the supported name length to 52 characters; manual PodGroup definition via labels remains valid. See [integration-plain-pod](integration-plain-pod.md).

### v0.18 graduations

The following gates graduated to **Stable** in v0.18.0 (per [issue #10861](https://github.com/kubernetes-sigs/kueue/issues/10861) release notes):

- `MultiKueueRedoAdmissionOnEvictionInWorker` (#10695) — see [multikueue](multikueue.md).
- `MultiKueueWaitForWorkloadAdmitted` (#10656) — see [multikueue](multikueue.md).
- `SkipFinalizersForPodsSuspendedByParent` (#10645) — Pod-integration internal: don't add Kueue finalizers on pods that the parent has already suspended. **Removed in v0.20** (pr-13316): it had been GA/locked since 0.18, and the StatefulSet/LWS legacy finalizer cleanup was removed with it (see [integration-statefulset](integration-statefulset.md)); the gate no longer exists in `kube_features.go` at kueue@8922c563e.

> Configuration-only knobs (not feature gates) used by the new pages:
> - `objectRetentionPolicies.workloads.afterFinished` / `afterDeactivatedByKueue` — controls [workload-garbage-collection](workload-garbage-collection.md) (KEP-1618).
> - `integrations.frameworks` (with `"statefulset"`, `"trainjob"`) — enables [integration-statefulset](integration-statefulset.md) / [integration-trainjob](integration-trainjob.md); both are framework toggles, not gates.

## User-specified gate parameters are validated

Feature-gate names and values supplied by the operator (via the Kueue Configuration `featureGates` map or `--feature-gates`) are now **verified** rather than silently accepted. The fix originated on main as #10931 and was cherry-picked to the release branches as [PR #11288](https://github.com/kubernetes-sigs/kueue/pull/11288) (release-0.17) and [PR #11291](https://github.com/kubernetes-sigs/kueue/pull/11291) (release-0.16) — release note: "FeatureGates: Fixed a bug that user-specified feature gate parameters are not verified." After the fix, an unknown gate name or an invalid value is rejected at startup instead of being ignored.

## When a gate graduates

Graduation is primarily a documentation + defaults change; the code typically stays the same. Missed graduation issues ([issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633)) are usually about forgetting to flip the stage annotation in the code so release tooling knows the new status.

Reviewer expectations seen in this batch[^pr-13063][^pr-16493][^pr-13719]:

- **At Beta, update tests to the new default instead of pinning the gate off.** Pinning makes the later GA step non-mechanical, and a GA gate (`LockToDefault: true`) can no longer be disabled in tests at all.
- **Keep the earlier spec when adding a new one** (`{0.18 Alpha off}, {0.20 Beta on}`) so the versioned list stays accurate; regenerate `site/data/featuregates/*.yaml` with `make generate-featuregates`.
- **At GA, remove the gate checks** from the code path (pr-16493 dropped the `Enabled(MetricForWorkloadCreationLatency)` guards) and bump the KEP stage.
- Gates that add API writes graduate separately from gates that only change reporting, so either can be rolled back alone.

## Gates added or changed in v0.19 / v0.20

All entries below are **merged and shipped**. Where a gate has a different stage on `main` (v0.20) than on the release branches, both are given — this asymmetry is deliberate and is described under "Registering a gate on a release branch" below.

### Scheduling / preemption

- **`PrioritizePreemptorWorkloads`** — **Alpha, off by default** ([PR #13797](https://github.com/kubernetes-sigs/kueue/pull/13797), fixes #13662; cherry-picks [PR #14682](https://github.com/kubernetes-sigs/kueue/pull/14682)/0.19, [PR #14683](https://github.com/kubernetes-sigs/kueue/pull/14683)/0.18). Sorts a ClusterQueue's tracked *preemptor* Workload to the head of the scheduling iterator so the quota freed by staggered evictions is re-locked into the snapshot before competitors can steal it. Cures preemption thrashing when a preemptor needs several victims that finish evicting at different times. See [scheduler-internals: Preemptor prioritization](scheduler-internals.md#preemptor-prioritization) and [preemption](preemption.md).
- **`RecomputeAssignmentUponPreemptionTargetsOverlap`** — **Beta** ([PR #14246](https://github.com/kubernetes-sigs/kueue/pull/14246)/0.19, [PR #14248](https://github.com/kubernetes-sigs/kueue/pull/14248); original #13863, fixes #13320). Recomputes an assignment produced during nomination when its preemption targets overlap targets already claimed earlier in the *same* cycle, instead of skipping the entry. Fixes starvation of a large "hero" Workload on a busy cluster. Previously such an entry was simply marked `skipped` (Phase 5, step 4 of [scheduler-internals](scheduler-internals.md)).
- **`TASRecomputeAssignmentWithinSchedulingCycle`** — the TAS counterpart. **Action required**: it could previously be enabled while `TopologyAwareScheduling` was off, which is meaningless; [PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256) (original #14237) makes it *depend* on `TopologyAwareScheduling`. If you disable TAS you must also set `TASRecomputeAssignmentWithinSchedulingCycle=false` before upgrading, or the manager refuses the configuration.
- **`FairSharingReevaluatePreemptionCandidates`** — **Alpha, off by default in v0.20 and the 0.19/0.18 backports; Beta/on at 0.21 on main** (pr-17285; [PR #14128](https://github.com/kubernetes-sigs/kueue/pull/14128), fixes [issue #14122](https://github.com/kubernetes-sigs/kueue/issues/14122); cherry-picks [PR #14767](https://github.com/kubernetes-sigs/kueue/pull/14767), [PR #14768](https://github.com/kubernetes-sigs/kueue/pull/14768)). Re-runs the first fair-sharing strategy over the retry candidates when the first pass did not fit *and* it preempted Workloads from the preemptor's own ClusterQueue (which lowers the preemptor's DRS and can make previously-unfair candidates fair). The release note warns that enabling it increases exposure to the known fair-sharing preemption loop [issue #14543](https://github.com/kubernetes-sigs/kueue/issues/14543). **Update (2026-10-21)**: that loop is fixed by pr-16343 behind `FairSharingVerifyFinalTargets` (Beta/on; shipped in v0.20.1 and v0.19.8). See [fair-sharing](fair-sharing.md) and [fair-sharing: Re-evaluating candidates after preempting from the preemptor's own CQ](fair-sharing.md#re-evaluating-candidates-after-preempting-from-the-preemptors-own-cq).
- **`SchedulingEquivalenceHashingIgnorePodSetName`** — **Beta, on by default on main (registered at 0.20)**; **Alpha, off by default on release-0.19** ([PR #14784](https://github.com/kubernetes-sigs/kueue/pull/14784); branch variants [PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804), [PR #14805](https://github.com/kubernetes-sigs/kueue/pull/14805)). Excludes each PodSet's `Name` from the scheduling-equivalence hash, because flavor assignment never reads it. Requires `SchedulingEquivalenceHashing`. Motivation: the Pod-group integration derives the PodSet name from the client-settable `kueue.x-k8s.io/role-hash` annotation, so a client that stamps a unique role hash per Workload got one equivalence class per Workload and the bulk-move-to-inadmissible optimization never matched. PodSet *ordering* and resource shape remain significant.

### TAS

- **`TASCacheTopologyTree`** — **Beta, on by default on main**; **Alpha, off by default on release-0.19** ([PR #13819](https://github.com/kubernetes-sigs/kueue/pull/13819), part of #12580; cherry-picks [PR #14639](https://github.com/kubernetes-sigs/kueue/pull/14639), [PR #14644](https://github.com/kubernetes-sigs/kueue/pull/14644)). Caches an immutable topology tree per TAS flavor and reuses it across scheduler snapshots while scheduling-relevant Node data (labels, taints, allocatable) is unchanged. Measured on 2,500 nodes × 15 TAS flavors: **−71.7% CPU, −61.0% allocated bytes, −64.5% allocations** when the tree is reused; **+5.6% CPU** in the pathological case where it is invalidated every cycle. See [topology-aware-scheduling: Cached topology trees](topology-aware-scheduling.md#cached-topology-trees-tascachetopologytree).

### Integrations

- **`ValidateRayAndSparkJobUpdates`** — **GA/locked on in v0.21 (pr-18038); earlier Beta, on by default** ([PR #13293](https://github.com/kubernetes-sigs/kueue/pull/13293); cherry-picks [PR #14666](https://github.com/kubernetes-sigs/kueue/pull/14666), [PR #14676](https://github.com/kubernetes-sigs/kueue/pull/14676)). Rejects removal of the `kueue.x-k8s.io/queue-name` label from RayJob / RayCluster / RayService / SparkApplication. See [integration-rayjob](integration-rayjob.md).
- **`MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster`** — **Alpha, off by default (registered at 0.20)**. **Correction (2026-10-21)**: this bullet said Beta/on on main; it was introduced that way by [PR #14734](https://github.com/kubernetes-sigs/kueue/pull/14734) (branch variants [PR #14827](https://github.com/kubernetes-sigs/kueue/pull/14827), [PR #14828](https://github.com/kubernetes-sigs/kueue/pull/14828) off) but #15126 changed it to Alpha/off before v0.20.0 ("Enable it explicitly to omit `ttlSecondsAfterFinished` from worker Jobs"), which is what `kube_features.go` at the snapshot and the table below show[^CHANGELOG-CHANGELOG-0.20.md]. Omits `spec.ttlSecondsAfterFinished` when MultiKueue creates the remote worker Job. See [multikueue: Worker Job TTL](multikueue.md#worker-job-ttl). GA graduation is tracked in [issue #14826](https://github.com/kubernetes-sigs/kueue/issues/14826).
- **`ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`** — **Alpha, off by default** ([PR #14909](https://github.com/kubernetes-sigs/kueue/pull/14909), part of #12100). Opt-in per job via the `kueue.x-k8s.io/elastic-job-scale-up-strategy` annotation (`atomic` — the default — or `partial`). When enabled *and* the annotation is `partial` *and* `minReplicas` is set, the RayCluster worker PodSet gets `MinCount` = effective minimum worker count instead of a fixed count. No behaviour change with the gate off. See [elastic-jobs](elastic-jobs.md).

### Configuration validation

- **`ReservedResourceNameValidation`** — **Beta, on by default on main (registered at 0.20)** ([PR #14778](https://github.com/kubernetes-sigs/kueue/pull/14778)); **Alpha, off by default on release-0.18 and release-0.19** ([PR #14773](https://github.com/kubernetes-sigs/kueue/pull/14773), [PR #14774](https://github.com/kubernetes-sigs/kueue/pull/14774), fixes [issue #14763](https://github.com/kubernetes-sigs/kueue/issues/14763)). Gates the refusal of `pods` as a [dra](dra.md) `deviceClassMappings[].name` or in any of the three [resource-transformer](resource-transformer.md) positions (`input`, `multiplyBy`, `outputs`). The gate exists purely as an **upgrade escape hatch**: Kueue configuration validation failure calls `os.Exit`, so a cluster whose config named `pods` (accepted by every release up to v0.18.6 / v0.19.2) would crash-loop the manager immediately on upgrade with no way to fix it at rollout time. Registering the name on `main` as well is required because `Set`/`SetFromMap` return `unrecognized feature gate` for an unregistered name and `main.go` exits on that — so an operator who set the gate on 0.18/0.19 would otherwise crash-loop one release later. See [dra: The reserved `pods` resource name](dra.md#the-reserved-pods-resource-name).
- **`RejectUpdatesToCQWithInvalidOnFlavors`** — graduated **Alpha → Beta, on by default** ([PR #14776](https://github.com/kubernetes-sigs/kueue/pull/14776)).

### Removed

- **`LendingLimit`** — the gate is **removed** ([PR #13067](https://github.com/kubernetes-sigs/kueue/pull/13067)); `lendingLimit` is now unconditional. See [borrowing-and-lending](borrowing-and-lending.md).
- **`MultiKueueBatchJobWithManagedBy`**, **`HierarchicalCohorts`**, **`ObjectRetentionPolicies`** — checked off as removed in the gate-cleanup umbrella below, i.e. the corresponding behaviour is unconditional; the removal PRs themselves are not in the ingested corpus. See [multikueue](multikueue.md), [cohort](cohort.md), [workload-garbage-collection](workload-garbage-collection.md).

### The gate-cleanup umbrella ([issue #12927](https://github.com/kubernetes-sigs/kueue/issues/12927))

@mimowo audits `pkg/features/kube_features.go` periodically and batches the mechanical graduations/removals into one issue. Status of that list as of 2026-09-01[^issue-12927] (items marked done there are shipped, the rest are not — do not rely on them):

| Gate | Target | Done? |
|---|---|---|
| `ManagedJobsNamespaceSelectorAlwaysRespected` | Stable, then removed | yes (removed by pr-17989, 2026-10-29) |
| `LendingLimit`, `MultiKueueBatchJobWithManagedBy`, `HierarchicalCohorts`, `ObjectRetentionPolicies` | removed | yes |
| `MultiKueueKubeConfigPathValidation` | Beta | yes (#13706) |
| `RejectUpdatesToCQWithInvalidOnFlavors` | Beta | yes ([PR #14776](https://github.com/kubernetes-sigs/kueue/pull/14776)) |
| `QuotaCheckStrategy` | Beta | yes |
| `WorkloadPriorityClassDefaulting` | Beta (default-on at v0.20) | yes |
| `TASProfileMixed`, `AssignQueueLabelsForPods` | Stable | yes, in v0.21 (pr-18193, pr-18180) |
| `PriorityBoost` | Beta | no — deliberately deferred |

Two things worth carrying forward from the discussion: bundling is only appropriate for gates whose graduation is mechanical (removal always is; Beta/Stable promotion has per-feature criteria — `PartialAdmission` is the standing counter-example), and an opt-in-by-Configuration feature is treated as safe enough to promote without broad alpha feedback because the config field is the second switch. `PriorityBoost`'s promotion is held pending the direction of configurable preemption rules, since that mechanism may subsume boost scoping ([preemption-cost](preemption-cost.md)).

### Workload-aware scheduling (WAS) — alpha, opt-in

- **`SchedulerLibraryIntegration`** — **Alpha, off by default**. Delegates work to the upstream `scheduler-library` instead of re-implementing it in Kueue.
  - [PR #14203](https://github.com/kubernetes-sigs/kueue/pull/14203) / [PR #14613](https://github.com/kubernetes-sigs/kueue/pull/14613): TAS no longer applies node-readiness and `spec.unschedulable` filtering when building the TAS node cache; the scheduler library does it.
  - [PR #14551](https://github.com/kubernetes-sigs/kueue/pull/14551) / [PR #14796](https://github.com/kubernetes-sigs/kueue/pull/14796): Pods created by Kueue-managed jobs get the `kueue.x-k8s.io/workload` annotation (previously only `TopologyAwareScheduling` added it), so a Workload can be matched back to its Pods in the library's cluster cache. Resolution order is workload → prebuilt-workload → group → slice annotation.

## Gates added or changed in v0.20: core scheduling, admission and configuration

Stages below are read from `pkg/features/kube_features.go` and the generated list (see the full table at the end of this page).

- **`ConfigurablePreemptions`** — **Alpha, off, new in 0.20** (pr-15889). Enables cluster-scoped `PreemptionConfig` rules referenced from a ClusterQueue annotation. No gate dependency. See [configurable-preemptions](configurable-preemptions.md).
- **`DynamicQuotaOrchestration`** — **Alpha, off, new in 0.20**. Registers the DynamicQuotaOrchestrator controller and makes `status.effectiveQuotas` effective. See [dynamic-quota-orchestration](dynamic-quota-orchestration.md).
- **`MultiKueueOrchestratedPreemption`** — graduated to **Beta/on in 0.20** ([multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md)).
- **`MultiKueueReuseClientConnectionConfigForWorkers`** — **Beta, on, new in 0.20**, depends on `MultiKueue`. Applies `clientConnection` QPS/Burst to worker-cluster clients ([multikueue](multikueue.md)).
- **`MultiKueueRayInTreeAutoscaling`** — **Alpha, off, new in 0.20**, depends on `MultiKueue`, `ElasticJobsViaWorkloadSlices` and, since v0.20.1, `SkipChildJobSuspension` (pr-16470; KEP-13243). Enabling it without `SkipChildJobSuspension` is a startup configuration error. See [multikueue](multikueue.md).
- **`MultiKueueRemoteSpecSync`** — **Beta, on, new in 0.20**. Forwards manager-side spec edits (RayService `serveConfigV2`) to the worker copy.
- **`WorkloadLevelWaitForPodsReady`** — **Alpha, off, 0.20**. Per-Workload `kueue.x-k8s.io/wait-for-pods-ready` override (pr-15503). See [wait-for-pods-ready](wait-for-pods-ready.md).
- **`WaitForPodsReadyUnscheduledTimeout`** — **Alpha, off, 0.20** (KEP-13502): separate timeout for unscheduled Pods.
- **`WaitForPodsReadyMaxNotReady`** — **Alpha, off, 0.20** (KEP-15423, pr-16059): `pod-group-max-not-ready-count` for Pod groups.
- **`PodIntegrationCountSucceededPodsAsReady`** — **Beta, on, 0.20** (pr-15734, cherry-picked to 0.19/0.18): a Succeeded Pod counts as ready.
- **`DisableWaitForPodsReady`** — **Alpha, off, since 0.19**; deprecated migration switch (deprecation formally announced in 0.21 by pr-19965; removal moved to **0.23**) for the fact that `waitForPodsReady` is now defaulted on. Enabling `WorkloadLevelWaitForPodsReady` or `WaitForPodsReadyUnscheduledTimeout` together with it is a startup error.
- **`UnadmittedWorkloadsObservability`** — **Beta, on in 0.20** (Alpha 0.19); pr-15562/pr-15623 corrected the declared stage (the release branches had it as Beta but off). **`UnadmittedWorkloadsExplicitStatus`** — Alpha, off, 0.19; depends on the former. See [unadmitted-workloads-observability](unadmitted-workloads-observability.md).
- **`AdmissionFairSharingAnchorAtQuotaReservation`** — **Beta, on, 0.20**, depends on `AdmissionFairSharing` (pr-15000): AFS charges and samples at quota reservation instead of admission ([admission-fair-sharing](admission-fair-sharing.md)).
- **`FlavorFungibilityPreserveScanProgress`** — Beta, on, 0.20, depends on `FlavorFungibility`.
- **`FairSharingRefill`** — Alpha, off, 0.20 (KEP-14596 fair-sharing refill; the queue-side prep is the per-Workload inflight map, pr-15844).
- **`RecomputeAssignmentUponPreemptionTargetsOverlap`** and **`PrioritizePreemptorWorkloads`**: see the scheduling section above; stages in the table below.
- **Moved to the removed list with an end version of 0.20** (per `removed_feature_list.yaml`; treat as removed from the 0.20 registry, the file records `from`/`to` version ranges): `PropagateBatchJobLabelsToWorkload`, `MultiKueueWaitForWorkloadAdmitted`, `MultiKueueRedoAdmissionOnEvictionInWorker` (GA before removal), `SchedulerLongRequeueInterval`, `SchedulerTimestampPreemptionBuffer` (Alpha, dropped). Earlier removals include `LendingLimit`, `HierarchicalCohorts`, `ObjectRetentionPolicies`, `MultiKueueBatchJobWithManagedBy`, `QueueVisibility`.

### Stage corrections to older bullets on this page

The generated list (main, v0.20) disagrees with several stages stated earlier on this page, which were true when written: `AdmissionGatedBy` is **Beta/on since 0.19**; `KueueDRAIntegration` is **Beta/on since 0.18** and `KueueDRAIntegrationExtendedResource`/`PartitionableDevices` **Beta/on since 0.19**; `QuotaCheckStrategy` is **Beta/on since 0.19**; `TASHandleOverlappingFlavors` is **Beta/on since 0.18**; `WorkloadPriorityClassDefaulting` is Beta/on in 0.20; `MultiKueueKubeConfigPathValidation` is Beta/on in 0.20; `ManagedJobsNamespaceSelectorAlwaysRespected` is **GA (locked)** since 0.19; `TLSOptions` GA in 0.20. `MaxExecTime` and `KubeRayAccountForRedisCleanup` never existed as registered gates (see the corrected bullets above).

### Gate changes shipped in v0.20.0, v0.20.1 and on main (2026-10 batch)

Stages verified against `kube_features.go` at kueue@8922c563e (main, v0.21 dev) and the release changelogs.

#### Graduations

| Gate | Change | Effect / action |
|---|---|---|
| `UnadmittedWorkloadsObservability` | Alpha → **Beta/on in 0.20** (pr-13063) | tiered `QuotaReserved` reasons + `kueue_unadmitted_workloads`. `UnadmittedWorkloadsExplicitStatus` deliberately stays Alpha because it adds API writes ([unadmitted-workloads-observability](unadmitted-workloads-observability.md)) |
| `MultiKueueKubeConfigPathValidation` | Alpha 0.19 → **Beta/on 0.20** (pr-13706, fixes #13704) | `locationType: Path` kubeconfigs must live under `/etc/multikueue/kubeconfigs/`; disabling restores "any file path", which the docs flag as a way to expose sensitive files ([multikueue](multikueue.md), [security-authn-authz](security-authn-authz.md)) |
| `WorkloadPriorityClassDefaulting` | Alpha 0.18 → **Beta/on 0.20** (pr-13719, fixes #13689) | Workloads without a priority class get the WorkloadPriorityClass named `default`. Defaulting stays in the **Job webhook** (like `LocalQueueDefaulting`); moving it to the Workload level was moved to the GA criteria rather than dropped (review by @tenzen-y). 0.18/0.19 still need explicit enablement ([workload-priority](workload-priority.md)) |
| `MetricForWorkloadCreationLatency` | Beta 0.18 → **GA/locked 0.21** (pr-16493, main only) | metric always recorded ([metrics](metrics.md)) |

#### New gates

| Gate | Stage | What it does |
|---|---|---|
| `MultiKueueReuseClientConnectionConfigForWorkers` | Beta/on 0.20 (pr-15280, fixes #14973); depends on `MultiKueue` | applies `clientConnection` QPS/Burst to worker-cluster REST clients instead of client-go's 5/10 fallback. Was drafted as `MultiKueueClientConnection` Alpha; review (@kshalot) made it Beta/on for 0.20 and off in 0.18/0.19 cherry-picks — the release-note history shows both stage names, so trust the code ([multikueue](multikueue.md)) |
| `HighMaxParallelismWithinReconcile` | Beta/on 0.20 (#16336); also shipped in v0.19.7 (#16387) and v0.18.11 (#16388) | max concurrent API updates per reconcile 8 → 32 ([performance-and-scale](performance-and-scale.md)) |
| `SkipChildJobSuspension` | **Alpha/off 0.20** (#16370, then pr-16436 downgraded it "to have more time to evaluate") | when on, Kueue no longer suspends managed child jobs based on the ancestor Workload's state and leaves that to the ancestor's controller — avoids suspending a running child during MultiKueue workload-slice replacement when the owner lookup briefly finds no unfinished ancestor Workload. Backported to 0.19/0.18 (pr-16460, pr-16461) with the spec rewritten to `0.19` Alpha; shipped in v0.19.8. `MultiKueueRayInTreeAutoscaling` now **depends on it** (v0.20.1, #16814): enabling the Ray gate without it is a startup error ([job-framework-interface](job-framework-interface.md)) |
| `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` | Alpha/off 0.20 (#16400) | a replacement slice may get a different ResourceFlavor for a PodSet that had zero Pods in the replaced slice (otherwise the Workload stayed Pending forever) ([elastic-jobs](elastic-jobs.md)) |
| `KueueDRAIntegrationPrioritizedList` | Alpha/off 0.20 (#14130); **Beta/on in v0.21 (pr-19158; requires `KueueDRAIntegration`, else the manager fails to start)** | charges a DRA `firstAvailable` request once when every alternative asks for the same count on one logical resource; other shapes are refused; MultiKueue unsupported ([dra](dra.md)) |
| `RayServiceValidateUpgradeStrategy` | Beta/on 0.20 (#16094), **ACTION REQUIRED** | Kueue-managed RayServices using zero-downtime upgrades must enable `ElasticJobsViaWorkloadSlices` and set `kueue.x-k8s.io/elastic-job: "true"`, or set `spec.upgradeStrategy.type: None` ([integration-rayjob](integration-rayjob.md)) |
| `SchedulerLibraryDeepIntegration` | Alpha/off, **0.21, main only** (pr-16347); depends on `SchedulerLibraryIntegration` | uses scheduler-library `ScheduleWorkload()` to plan Pod placement, i.e. TAS topology assignments and preemption targets |
| `KubeRayEvictOnInconsistentTopologyRequest` | Alpha/off (0.21 spec on main; shipped in v0.20.1 / v0.19.8 with #15677) | strict `ComparePodSets` on Ray TopologyRequest index/subgroup fields; off = relaxed comparison so Workloads created before rank-based ordering are not evicted |
| `KubeRayServiceUsingTopLevelSuspend` | **main: 0.21 Beta/on; release-0.20 (v0.20.1, #16882): Alpha/off** | use the top-level RayService `spec.suspend`; requires KubeRay ≥ 1.7 — disable on older KubeRay |
| `FairSharingVerifyFinalTargets` | Beta/on, 0.21 spec on main (the fix itself shipped in v0.20.1, #16912) | re-verifies fair-sharing preemption targets after `fillBackWorkloads` against the final simulated state, preventing loops from temporary share deflation (issue #14543) ([fair-sharing](fair-sharing.md)) |
| `PodIntegrationVerifyRoleRequests` | Beta/on, 0.21, main (pr-13382) | before ungating a pod-group Pod, check it fits the PodSet its name maps to; an oversized Pod stays gated with a Warning event (off = a forged role hash can run an oversized Pod under a cheaper role's reservation) ([integration-plain-pod](integration-plain-pod.md)) |

#### Dependency changes

- **`SchedulerLibraryIntegration` → `TopologyAwareScheduling`** (pr-16362, v0.20.0; split from pr-16347 so it could be cherry-picked). The PR text says enabling the first "automatically enables" TAS; that is true only of the test helper `SetFeatureGatesDuringTest`, which enables dependencies recursively. At runtime the dependency map is registered with `AddDependencies` and a violation is a configuration error, like the other dependencies[^pkg-features-kube_features.go]. The resulting TAS modes (pr-16347): TAS off → non-TAS scheduling; TAS on, `SchedulerLibraryIntegration` off → `tas-internal`; on, Deep off → `tas-schedlib-feasibility`; Deep on → `tas-schedlib-deep`. During review @kannon92 raised graduating `TopologyAwareScheduling` itself to GA; not done as of the snapshot.

### Gate changes in the 2026-10-21 batch (kueue@3bbb8cce4)

| Gate | Change | Effect / notes |
|---|---|---|
| `TASValidateWorkloadSliceSize` | 0.20 Beta/on → **0.21 GA, locked** (pr-17167, main) | webhook validation of `podSetSliceSize` and `podSetSliceRequiredTopology` is always on; code comment says the gate is removed in 0.22 ([topology-aware-scheduling](topology-aware-scheduling.md)) |
| `FairSharingReevaluatePreemptionCandidates` | 0.20 Alpha/off → **0.21 Beta/on** (pr-17285, main; fixes #14122 after #14543 was resolved) | fair-sharing preemption re-evaluates candidates by default on main ([fair-sharing](fair-sharing.md)) |
| `MetricsAccessControl` | **new, 0.21 Alpha/off** (pr-16035, main) | allows `metrics.accessControlMode: None` on a loopback bind address; setting the field with the gate off is a validation error ([metrics](metrics.md)) |
| `ClassicalPreemptionCandidateOrderCache` | **new, 0.21 Beta/on** on main (pr-16340); **Alpha/off** in the release-0.20 / release-0.19 backports (pr-17296, pr-17295, merged after v0.20.2 / v0.19.9) | reuses each ClusterQueue's candidate ordering across preemptors in one cycle and generates candidates lazily instead of re-sorting per preemptor ([preemption](preemption.md)) |
| `PodIntegrationVerifyRoleRequests` | release branches: shipped in **v0.20.2 / v0.19.9 as Alpha/off** (backports #17123 / #17124); main stays 0.21 Beta/on | on those releases the role-hash quota-bypass check runs only if you enable the gate ([integration-plain-pod](integration-plain-pod.md)) |

**Correction (2026-10-28):** this page earlier said the `LogLevelForSchedulerMainLoop` backports were still open. They merged on 2026-10-21 (pr-17370 to release-0.20, pr-17371 to release-0.19) and shipped in v0.20.3 / v0.19.10 (see below). On main the V(2)→V(3) change is unconditional (pr-17227), and main has no such gate.

### Gate changes in the 2026-10-28 batch (kueue@966f00d21)

`git diff 3bbb8cce4 966f00d21 -- pkg/features/` adds one gate and changes one gate comment. No gate graduated or was removed on main in this window.

| Gate | Change | Effect / notes |
|---|---|---|
| `RayClusterHeadPodReady` | **new, 0.21 Beta/on** on main (pr-17591, merged 2026-10-22). Backports are **Alpha/off**, with the introduction version rewritten to the branch: `0.20` on release-0.20 (pr-17603) and `0.19` on release-0.19 (pr-17604). Both merged 2026-10-22 after the v0.20.3 / v0.19.10 cut and are **not** in those releases | when on, `RayCluster.PodsReady()` (`pkg/controller/jobs/raycluster/raycluster_controller.go`) uses the `HeadPodReady` condition for every RayCluster, elastic or not, instead of `status.state == ready`. A missing, `False` or `Unknown` condition is unready even if the state says `ready`. Fixes an elastic RayCluster whose usable head was evicted by `PodsReadyTimeout` while scale-up workers waited for quota. **ACTION REQUIRED (main):** needs KubeRay **v1.3.0+**; with an older KubeRay set `RayClusterHeadPodReady=false` ([integration-rayjob](integration-rayjob.md), [wait-for-pods-ready](wait-for-pods-ready.md)) |
| `FairSharingPreemptWithinNominal` | stage unchanged (0.17 Beta/on); **semantics changed** by pr-13307 (merged 2026-10-27, main) | the "within nominal quota" claim that bypasses the DRS check is now evaluated at the preemptor's **almostLCA with each target**, over every flavor-resource the incoming Workload requests. Before, it was the preemptor ClusterQueue's own quota. Descendants of a Cohort get priority access to that Cohort's nominal quota. A ClusterQueue within its own nominal quota **no longer** preempts across a borrowing parent Cohort. The same check is used in final-target verification (`FairSharingVerifyFinalTargets`) ([fair-sharing](fair-sharing.md)) |

**Shipped on release branches in v0.20.3 / v0.19.10** (prepared 2026-10-22; source: CHANGELOG-0.20.md, CHANGELOG-0.19.md):

- `ClassicalPreemptionCandidateOrderCache`: **Alpha/off** (#17296 / #17295). On main it is 0.21 Beta/on.
- `LogLevelForSchedulerMainLoop`: **new Alpha/off, release branches only** (#17370 / #17371). When on, it moves the eight scheduler progress messages from V(2) to V(3), the behaviour main has unconditionally. If you enable it and alert on these lines, run at `-v=3`.
- `FinalizeTerminatingPodGroups` is the gate behind the pod-group terminating-Pod fix in both releases (#17501 / #17454). The v0.19.10 changelog calls it Beta/on, which contradicts this page's earlier note that release-0.19 carries it as Alpha/off. Check `kube_features.go` on release-0.19 before relying on either. The local release-branch refs at kueue@966f00d21 are too old to settle it.
- `MultiKueueRayInTreeAutoscaling` (0.20 Alpha/off) gained RayService in-tree autoscaling support in v0.20.3 (#17466, #17513).

Not a gate: **`PreemptionConfigPriorityClassSelector`** (pr-16684, pr-17019) is a `kueue.x-k8s.io/v1alpha1` API type, a priority-class filter in a PreemptionConfig. It is covered by the existing `ConfigurablePreemptions` gate (0.20 Alpha/off) and has no gate of its own (raw/kueue/pkg/scheduler/preemption/config/filters/priority_filters.go). `CustomMetricLabels` is unchanged at 0.17 Alpha/off. On main it now also covers Workload labels on `kueue_admitted_workloads_total` and `kueue_admission_wait_time_seconds` (pr-14577; see [metrics](metrics.md)). `SchedulerLibraryDeepIntegration` is unchanged at 0.21 Alpha/off, main only.

### Gate changes in the 2026-11 batch (v0.21 development, main)

Merged PRs only. Versions are the registration version on main unless noted. Defaults of "GA" gates are locked on (`LockToDefault: true`).

**Graduated to GA (locked on, v0.21; no behaviour change for default installs, only for users who had set the gate to `false`):**

| Gate | From | Notes |
|---|---|---|
| `ValidateRayAndSparkJobUpdates` | Beta/on since 0.18 | pr-18038 (merged 2026-10-30). Code comment had planned "GA in 0.21". |
| `RemoveFinalizersWithStrictPatch` | Beta/on since 0.17 | pr-18176 (2026-11-04). Removal scheduled for v0.23. |
| `AssignQueueLabelsForPods` | Beta/on since 0.17 | pr-18180 (2026-11-02). Removal scheduled for v0.23. |
| `TASProfileMixed` | Beta/on since 0.15 | pr-18193 (2026-11-03). |
| `TASHandleOverlappingFlavors` | Beta/on since 0.18 | pr-18193. A locked GA gate cannot depend on a Beta gate, and `TopologyAwareScheduling` is still Beta, so both TAS gates were **removed from `defaultFeatureGateDependencies`**; their code paths stay inactive when TAS is off. |

Not graduated: `PrioritySortingWithinCohort` (Beta/on since 0.6). The GA PR (pr-18179) is still open and on hold behind #16824 (a user still depends on the gate), so treat it as Beta[^pr-18179].

**Removed:** `ManagedJobsNamespaceSelectorAlwaysRespected` (pr-17989, 2026-10-29). It was GA/locked since v0.19 (pr-13021 removed all `features.Enabled` checks), so two releases later nothing read it. Any `--feature-gates` still naming it will now fail as an unknown gate. `MultiKueueManagerQuotaAutomation` and its CQ condition and the `multikueue_cluster_status` metric were removed in pr-18382 (2026-11-06); the replacement is DQO with a MultiKueue capacity provider (`DynamicQuotaOrchestration` + `DQOMultiKueueCapacityProvider`, a `MultiKueueCapacityProviderConfig`, a CapacityProvider and a DynamicQuotaOrchestrator). `MultiKueueConfig.spec.quotaManagement` is deprecated and ignored (action required).

**Graduated to Beta (on by default, v0.21):**

- `CustomMetricLabels` (Alpha 0.17 to Beta, pr-18706, 2026-11-19). Existing `metrics.customLabels` configuration now takes effect without setting the gate. Beta decision recorded in the KEP (pr-18467): Workload labels require `trackedValues` (max 12 values plus the `kueue.x-k8s.io/_UNTRACKED_VALUE_` bucket, max 2 Workload labels); pending-workload series are deleted at zero, admitted-active series keep zero values. See [metrics](metrics.md).
- `MultiKueueClusterProfile` (Alpha 0.15 to Beta, pr-18367, 2026-11-14, fixes #17133). Gate-off still reports `MultiKueueClusterProfileFeatureDisabled` on a `MultiKueueCluster` using `clusterProfile`. The ClusterProfile CRD may now be installed after the manager starts: pr-18404 (main) makes Kueue watch ClusterProfiles late; it shipped as an Alpha-gate fix in v0.20.6 / v0.19.13 (pr-18450 / pr-18451). See [multikueue](multikueue.md).

**New gates (registered 0.21 on main):**

| Gate | Stage | Purpose / notes |
|---|---|---|
| `DisableStatefulSetWorkloadNameFallback` | Beta/on, GA targeted v0.22 | pr-17937 (2026-11-04). `findWorkload()` skips the legacy lookup `GetWorkloadName("", sts.Name)` (names without owner UID). Upgrading clusters that still hold legacy StatefulSet Workloads can set it to `false` until they migrate. |
| `LeaderWorkerSetRejectGroupIdentityHash` | Beta/on | pr-18591 (2026-11-13), gate for pr-18250 (2026-11-10). The webhook rejects `spec.groupIdentity: Hash` on a managed LWS (create, or an update that brings it under management, e.g. via default LocalQueue or `manageJobsWithoutQueueName`); leader Pods ran without admission while workers stayed gated. Gate off: no rejection, no warning, default LocalQueue applied on update as before. Use `Ordinal`, or delete and recreate an already-managed LWS. ACTION REQUIRED in the release note. |
| `AllowMutatingContainersWhenEffectiveRequestsDontChange` | Beta/on | pr-17903 (2026-11-18). LWS Pod templates may add/remove/change containers and init containers while effective requests stay equal and no host port is added. MultiKueue now also copies container changes (e.g. new image) to the worker. Complements `LWSImmutableGroupSize`. |
| `WorkloadPriorityClassWatchesWorkloads` | Beta/on | pr-18758 (2026-11-13) for the Workload watch added by pr-16459: a Workload whose `priority` differs from its class gets the class value back. Gate off: watch not registered; a directly changed priority stays until the class reconciles again. The gate decides watch registration, like `KueueDRAIntegrationExtendedResource` does for the DeviceClass watch. Backports pr-18766 / pr-18768 carry the release note. |
| `TASAncestorCapacityTieBreak` | Beta/on | pr-18516 (2026-11-09). Equal-capacity topology domains below the root level are tie-broken by smaller/partially used ancestor free capacity instead of alphabetically, so larger intact blocks stay unfragmented. Shipped in v0.20.6 / v0.19.13 as Beta/on. See [topology-aware-scheduling](topology-aware-scheduling.md). |
| `WorkloadValidateUniquePodSetUpdates` | Beta/on | pr-18021 (2026-11-24). Workload webhook rejects an admission check that writes more than one `podSetUpdates` entry for the same PodSet (TAS could place Pods on nodes whose taints the Pods did not tolerate). ACTION REQUIRED for external AdmissionCheck controllers: write one merged entry or disable the gate. |
| `AnnotationKeysToCopy` | Beta/on | pr-19088 (2026-11-23; KEP-16471). Guards `integrations.annotationKeysToCopy`; with the gate off Kueue ignores the field and builds the same copy sets as before. See [job-framework-interface](job-framework-interface.md). |
| `MultiKueueJobSuspendedWorkaroundDisabled` | **Alpha/off** | pr-18615 (2026-11-12). Kubernetes 1.36.0/1.36.1 reject spec updates to a suspended Job without a `JobSuspended=True` condition (kubernetes/kubernetes#139281, fixed in 1.36.2), so the MultiKueue batch/Job adapter patches `JobSuspended=True` on the local Job while the remote Job runs (#11649). Enabling the gate skips that patch; use only on managers running Kubernetes 1.36.2+. The workaround stays default while Kueue supports 1.36. |
| `KueueDRAExcludeDeviceClasses` | **Alpha/off** | pr-18632 (2026-11-16). `resources.excludeDeviceClassNames` in the Configuration: no quota charge for DRA requests on listed DeviceClasses (including extended resources they back) and no rejection for `allocationMode: All` or a missing mapping. See [dra](dra.md). |
| `PartialPreemption` | **Alpha/off** | pr-18851 (2026-11-19). Partial preemption under Fair Sharing: shrink eligible workloads to their configured minimum count before whole-evicting them (KEP-975). |
| `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` | Alpha/off (existing gate) | pr-18064 (2026-11-18) extends partial scale-up to elastic SparkApplication with dynamic allocation (needs annotation `kueue.x-k8s.io/elastic-job-scale-up-strategy: "partial"`; admits at least `minExecutors`, also on first admission). |

**Release-branch-only gates (shipped in patch releases):**

| Gate | Branch / stage | Notes |
|---|---|---|
| `DeclareWorkloadFailureOnUnretriablePodGroups` | main: **Beta/on** (pr-18195, 2026-11-02); release-0.20 / 0.19: **Alpha/off** (pr-18282 / pr-18281) | An unretriable pod group where not all Pods succeed produces a Workload with reason `Failed` (behaviour from pr-16156). Created as a gate so the fix could be cherry-picked. Shipped v0.20.5 / v0.19.12. Gate off keeps the previous "succeeded" outcome. |
| `DisableMetricsAccessControl` | release-0.20 (pr-18310) / release-0.19 (pr-18290): **Alpha/off**, backport-only | Lets a trusted sidecar scrape HTTPS metrics without authN/authZ on an explicit loopback IP and port 1-65535 (wildcards, hostnames, non-loopback IPs, port 0 fail validation; `metrics.bindAddress: "0"` still disables metrics). It adapts main's pr-16035 without Configuration API changes. Removal planned v0.22. **Before upgrading to v0.21**, remove it and use `MetricsAccessControl` with `metrics.accessControlMode: None`; v0.21 does not recognise the old gate. Shipped v0.20.5 / v0.19.12. The alpha-enabled manifest sets it to `false` explicitly (#18399 / #18398) so `AllAlpha=true` does not break metrics bind-address validation (v0.20.6 / v0.19.13). |
| `TASResidualPodAccounting` | release-0.20 (#18194) / release-0.19 (#18196): **Alpha/off** | Accounts bound Pods after a Workload releases quota to avoid extra preemptions while Pods are cleaned up. Requires `TopologyAwareScheduling`. Shipped v0.20.5 / v0.19.12. |
| `RayClusterHeadPodReady` | release branches Alpha/off | Shipped v0.20.4 / v0.19.11 (see the 2026-10-28 section). |

**Developer rule: gate PRs.** Changes that alter default behaviour are routinely given a gate after review ("as requested in this review": pr-18591, pr-18758). The PR template asks for a `Gate / Default / PreRelease / Version / Off-path test` block, and the off-path test (gate false) is expected. After editing `kube_features.go`, run `make generate-featuregates` to regenerate `site/data/featuregates/versioned_feature_list.yaml` and `test/compatibility_lifecycle/reference/versioned_feature_list.yaml`. A gate-off test must set the gate explicitly when the default flips (pr-18367, pr-18706 removed explicit `CustomMetricLabels` setup from tests).

### Full stage table at kueue@966f00d21 (main, v0.21 development)

**Rows reflect the stages at kueue@966f00d21 plus the graduations/removals listed in the 2026-11 section above; the new gates of that section (for example `DisableStatefulSetWorkloadNameFallback`, `WorkloadPriorityClassWatchesWorkloads`) are not repeated as rows.** Read from `defaultVersionedFeatureGates` in `pkg/features/kube_features.go` at the snapshot (re-verified 2026-10-28 against kueue@966f00d21: the only change since kueue@3bbb8cce4 is the new `RayClusterHeadPodReady`; earlier tables were at kueue@3bbb8cce4 and kueue@8922c563e). Entries with a `0.21` spec exist only on main; v0.20.x carries the gate (if at all) with a branch-specific spec (see below).

| Gate | Stage history (Kueue version, stage, default) |
|---|---|
| `AdmissionFairSharing` | 0.12 Alpha off → 0.15 Beta on |
| `AdmissionFairSharingAnchorAtQuotaReservation` | 0.20 Beta on |
| `AdmissionGatedBy` | 0.17 Alpha off → 0.19 Beta on |
| `AssignQueueLabelsForPods` | 0.17 Beta on → **0.21 GA on (locked; removal planned v0.23)** (pr-18180) |
| `ClassicalPreemptionCandidateOrderCache` | 0.21 Beta on |
| `CleanupProvisioningRequestsOnEviction` | 0.19 Beta on |
| `ConcurrentAdmission` | 0.18 Alpha off |
| `ConfigurablePreemptions` | 0.20 Alpha off |
| `CustomMetricLabels` | 0.17 Alpha off → **0.21 Beta on** (pr-18706) |
| `DeferRayServiceFinalizationForRedisCleanup` | 0.19 Beta on → 0.20 Deprecated off |
| `DeploymentJobUIDLabel` | 0.20 Beta on |
| `DisableWaitForPodsReady` | 0.19 Alpha off |
| `DynamicQuotaOrchestration` | 0.20 Alpha off |
| `ElasticJobsViaWorkloadSlices` | 0.13 Alpha off → 0.18 Beta on |
| `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` | 0.20 Alpha off |
| `ElasticJobsViaWorkloadSlicesForProvisioningRequests` | 0.20 Alpha off |
| `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` | 0.20 Alpha off |
| `ElasticJobsViaWorkloadSlicesWithTAS` | 0.17 Alpha off |
| `EnforceProvisioningPodTemplateContents` | 0.20 Beta on |
| `FailureRecoveryPolicy` | 0.15 Alpha off |
| `FairSharingPreemptWithinNominal` | 0.17 Beta on |
| `FairSharingPrioritizeNonBorrowing` | 0.17 Beta on |
| `FairSharingReevaluatePreemptionCandidates` | 0.20 Alpha off → 0.21 Beta on |
| `FairSharingRefill` | 0.20 Alpha off |
| `FairSharingVerifyFinalTargets` | 0.21 Beta on |
| `FastQuotaReleaseInPodIntegration` | 0.17 Alpha off |
| `FinalizeTerminatingPodGroups` | 0.20 Beta on (Beta/on since v0.20.0; Alpha/off only on release-0.19) |
| `FinishOrphanedWorkloads` | 0.18 Beta on |
| `FlavorFungibility` | 0.5 Beta on |
| `FlavorFungibilityPreserveScanProgress` | 0.20 Beta on |
| `HighMaxParallelismWithinReconcile` | 0.20 Beta on |
| `KubeRayEvictOnInconsistentTopologyRequest` | 0.21 Alpha off |
| `KubeRayServiceUsingTopLevelSuspend` | 0.21 Beta on |
| `KueueDRADeviceFeasibility` | 0.20 Alpha off |
| `KueueDRAIntegration` | 0.18 Beta on |
| `KueueDRAIntegrationConsumableCapacity` | 0.19 Alpha off |
| `KueueDRAIntegrationDeviceTaints` | 0.20 Alpha off |
| `KueueDRAIntegrationExtendedResource` | 0.18 Alpha off → 0.19 Beta on |
| `KueueDRAIntegrationPartitionableDevices` | 0.18 Alpha off → 0.19 Beta on |
| `KueueDRAIntegrationPrioritizedList` | 0.20 Alpha off; 0.21 Beta on |
| `KueueDRARejectWorkloadsWhenDRADisabled` | 0.18 Beta on |
| `LocalQueueMetrics` | 0.10 Alpha off → 0.17 Beta on |
| `LWSImmutableGroupSize` | 0.20 Beta on |
| `ManagedJobsNamespaceSelectorAlwaysRespected` | **removed** from main in v0.21 (pr-17989); was 0.13 Alpha off → 0.15 Beta on → 0.19 GA on (locked) |
| `MetricForWorkloadCreationLatency` | 0.18 Beta on → 0.21 GA on (locked) |
| `MetricsAccessControl` | 0.21 Alpha off |
| `MetricsForCohorts` | 0.18 Beta on |
| `MultiKueue` | 0.6 Alpha off → 0.9 Beta on |
| `MultiKueueAdaptersForCustomJobs` | 0.14 Alpha off → 0.15 Beta on |
| `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` | 0.20 Alpha off |
| `MultiKueueClusterProfile` | 0.15 Alpha off → **0.21 Beta on** (pr-18367) |
| `MultiKueueIncrementalDispatcherConfig` | 0.19 Beta on |
| `MultiKueueIncrementalDispatcherRespectConfigOrder` | 0.19 Beta on |
| `MultiKueueKubeConfigPathValidation` | 0.19 Alpha off → 0.20 Beta on |
| `MultiKueueManagerQuotaAutomation` | **removed** in v0.21 (pr-18382) |
| `MultiKueueOrchestratedPreemption` | 0.17 Alpha off → 0.20 Beta on |
| `MultiKueueRayInTreeAutoscaling` | 0.20 Alpha off |
| `MultiKueueRemoteSpecSync` | 0.20 Beta on |
| `MultiKueueReuseClientConnectionConfigForWorkers` | 0.20 Beta on |
| `PartialAdmission` | 0.4 Alpha off → 0.5 Beta on |
| `PodGroupSchedulingShapeOrdering` | 0.20 Beta on (backports Alpha off in v0.19.7 / v0.18.11: pr-16358, pr-16365) |
| `PodIntegrationCountSucceededPodsAsReady` | 0.20 Beta on |
| `PodIntegrationValidateGroupOwner` | 0.18 Beta on |
| `PodIntegrationVerifyRoleRequests` | 0.21 Beta on |
| `PrioritizePreemptorWorkloads` | 0.20 Alpha off |
| `PriorityBoost` | 0.17 Alpha off |
| `PrioritySortingWithinCohort` | 0.6 Beta on |
| `QuotaCheckStrategy` | 0.18 Alpha off → 0.19 Beta on |
| `RayClusterHeadPodReady` | 0.21 Beta on (release-0.20/0.19 backports: Alpha off) |
| `RayServiceValidateUpgradeStrategy` | 0.20 Beta on |
| `ReclaimablePods` | 0.15 Beta on |
| `RecomputeAssignmentUponPreemptionTargetsOverlap` | 0.20 Beta on |
| `RejectUpdatesToCQWithInvalidOnFlavors` | 0.18 Alpha off → 0.20 Beta on |
| `RemoveFinalizersWithStrictPatch` | 0.17 Beta on → **0.21 GA on (locked; removal planned v0.23)** (pr-18176) |
| `ReservedResourceNameValidation` | 0.20 Beta on |
| `SchedulerLibraryDeepIntegration` | 0.21 Alpha off |
| `SchedulerLibraryIntegration` | 0.19 Alpha off |
| `SchedulingEquivalenceHashing` | 0.17 Beta off → 0.18 Beta on |
| `SchedulingEquivalenceHashingIgnorePodSetName` | 0.20 Beta on |
| `ShortWorkloadNames` | 0.17 Alpha off |
| `SkipAncestorCheckForDeletedWorkloads` | 0.20 Beta on |
| `SkipChildJobSuspension` | 0.20 Alpha off |
| `SkipReassignmentForPodOwnedWorkloads` | 0.19 Beta on |
| `SparkApplicationIntegration` | 0.17 Alpha off |
| `TASAssignmentsEncodingByHostnamePrefix` | 0.19 Beta on |
| `TASBalancedPlacement` | 0.15 Alpha off |
| `TASCacheNodeMatchResults` | 0.19 Beta on |
| `TASCacheTopologyTree` | 0.20 Beta on |
| `TASCachingRemainingResources` | 0.19 Beta on |
| `TASFailedNodeReplacement` | 0.12 Alpha off → 0.14 Beta on |
| `TASFailedNodeReplacementFailFast` | 0.13 Alpha off → 0.14 Beta on |
| `TASGroupedPodSetSlicing` | 0.20 Beta on |
| `TASHandleOverlappingFlavors` | 0.18 Beta on → **0.21 GA on (locked)** (pr-18193) |
| `TASLeaderPodSetFeasibility` | 0.20 Beta on |
| `TASMultiLayerTopology` | 0.17 Alpha off → 0.19 Beta on |
| `TASNodeFeasibilityForAllLevels` | 0.20 Beta on |
| `TASPartialSlices` | 0.20 Beta on |
| `TASProfileMixed` | 0.10 Alpha off → 0.15 Beta on → **0.21 GA on (locked)** (pr-18193) |
| `TASRecomputeAssignmentWithinSchedulingCycle` | 0.19 Beta on |
| `TASRejectFalseUnconstrainedTopology` | 0.20 Alpha off |
| `TASReplaceMultipleFailedNodes` | 0.20 Alpha off |
| `TASReplaceNodeDueToNotReadyOverFixedTime` | 0.17 Beta on → 0.19 Deprecated off → **removed in 0.21** (pr-19806) |
| `TASReplaceNodeOnNodeTaints` | 0.17 Beta on |
| `TASReplaceNodeOnPodTermination` | 0.13 Alpha off → 0.14 Beta on |
| `TASRespectNodeAffinityPreferred` | 0.18 Alpha off |
| `TASTopologySpreading` | 0.20 Alpha off |
| `TASValidateWorkloadSliceSize` | 0.20 Beta on → 0.21 GA on (locked) |
| `TLSOptions` | 0.16 Beta on → 0.20 GA on (locked) |
| `TopologyAwareScheduling` | 0.9 Alpha off → 0.14 Beta on |
| `UnadmittedWorkloadsExplicitStatus` | 0.19 Alpha off |
| `UnadmittedWorkloadsObservability` | 0.19 Alpha off → 0.20 Beta on |
| `ValidateRayAndSparkJobUpdates` | 0.18 Beta on → **0.21 GA on (locked)** (pr-18038) |
| `VectorizedResourceRequests` | 0.19 Beta on |
| `VisibilityOnDemand` | 0.6 Alpha off → 0.9 Beta on |
| `WaitForPodsReadyMaxNotReady` | 0.20 Alpha off |
| `WaitForPodsReadyUnscheduledTimeout` | 0.20 Alpha off |
| `WorkloadIdentifierAnnotations` | 0.18 Beta on |
| `WorkloadLevelWaitForPodsReady` | 0.20 Alpha off |
| `WorkloadPriorityClassDefaulting` | 0.18 Alpha off → 0.20 Beta on |
| `WorkloadRequestUseMergePatch` | 0.14 Alpha off |
| `WorkloadValidateResourcesAreNonNegative` | 0.20 Beta on |
| `WorkloadValidationForPodSetMetadata` | 0.20 Beta on |


## Registering a gate on a release branch

Kueue never sets an emulation version, so the effective version used by `featureSpecAtEmulationAndMinCompatVersion` is Kubernetes' `DefaultKubeBinaryVersion` (1.36 at the time of writing), **not** the Kueue version. `featureSpecAtEmulationAndMinCompatVersion` selects the highest spec at or below that version, so a spec written as `{0.20, Default: true, Beta}` is still selected on a release-0.19 build and the gate lands **enabled by default there too**. A cherry-pick that wants the gate off on the branch must therefore rewrite the spec as `{0.19, Default: false, Alpha}` rather than reuse the main spec. ([PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804))

Examples: `RayClusterHeadPodReady` is `{0.21, Beta, on}` on main and `{0.20, Alpha, off}` / `{0.19, Alpha, off}` in pr-17603 / pr-17604; `ClassicalPreemptionCandidateOrderCache` is `{0.21, Beta, on}` on main and Alpha/off in its 0.20/0.19 backports (pr-17295, pr-17296); `PodIntegrationVerifyRoleRequests` shipped Alpha/off in v0.20.2 / v0.19.9. Earlier: `SkipChildJobSuspension` is `{0.20, Alpha, off}` on main but its 0.19/0.18 backports (pr-16460, pr-16461) rewrite the introduction version to `0.19`; `KubeRayServiceUsingTopLevelSuspend` is `{0.21, Beta, on}` on main but shipped in v0.20.1 as Alpha/off[^pr-16460][^CHANGELOG-CHANGELOG-0.20.md]. Always read the gate stage from the branch you run, not from main.

Gate *dependencies* are also tracked differently per branch: `main` uses the `defaultFeatureGateDependencies` map in `pkg/features`, while release branches use `validateFeatureGateDependency` in `pkg/config/validation.go`. Both surface as a startup configuration error. ([PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804), [PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256))

**Alpha-enabled manifest (`manifests-alpha-enabled.yaml`, pr-18184, merged 2026-11-04; v0.20.5 / v0.19.12 changelog).** `config/alpha-enabled/kustomization.yaml` referenced only `../default`, so the alpha CRDs (`DynamicQuotaOrchestrator`, `CapacityProvider`, `PreemptionConfig`, in `config/components/crd/alpha`) were missing; it now includes `../components/crd/alpha`. Its `--feature-gates=AllAlpha=true` also crashed the manager on Kubernetes 1.37+, where `GenericWorkload` is Beta/off while its dependents (`WorkloadWithJob`, `CompositePodGroup`, `TopologyAwareWorkloadScheduling`, `PodGroupPreemptionPolicy`) are Alpha: `AllAlpha` enables only Alpha gates, so the dependency check failed at startup. The patch now sets compatible gates explicitly. Lesson: when a gate's stage differs from its dependents', `AllAlpha=true` is not a safe way to test all alpha features.

## `TASReplaceNodeDueToNotReadyOverFixedTime` removed (v0.21, pr-19806)

The gate (0.17 Beta on, 0.19 Deprecated off) no longer exists on main. Setting it in `featureGates` is now an error, so remove it before upgrading. See [topology-aware-scheduling](topology-aware-scheduling.md) for the resulting node-failure behaviour[^pr-19806].

**Docs stage corrections (pr-19990, 2026-11-30).** Site pages still called three Beta, default-on gates Alpha: `WorkloadPriorityClassDefaulting` (Beta/on since v0.20), `MultiKueueAdaptersForCustomJobs` (Beta/on since v0.15) and `TASMultiLayerTopology` (Beta/on since v0.19). The stage tables on this page are right; older docs wording is not[^pr-19990].


## Related pages

- [release-process](release-process.md) — when gates graduate.
- [fair-sharing](fair-sharing.md), [topology-aware-scheduling](topology-aware-scheduling.md), [multikueue](multikueue.md), [elastic-jobs](elastic-jobs.md) — feature-area pages that reference their gates.

[^apis-kueue-v1beta2-multikueue_types.go]: [`apis/kueue/v1beta2/multikueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/multikueue_types.go)
[^pr-13063]: [PR #13063](https://github.com/kubernetes-sigs/kueue/pull/13063)
[^pr-16493]: [PR #16493](https://github.com/kubernetes-sigs/kueue/pull/16493)
[^pr-13719]: [PR #13719](https://github.com/kubernetes-sigs/kueue/pull/13719)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^issue-12927]: [issue #12927](https://github.com/kubernetes-sigs/kueue/issues/12927)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-18179]: [PR #18179](https://github.com/kubernetes-sigs/kueue/pull/18179)
[^pr-16460]: [PR #16460](https://github.com/kubernetes-sigs/kueue/pull/16460)
[^pr-19806]: [PR #19806](https://github.com/kubernetes-sigs/kueue/pull/19806)
[^pr-19990]: [PR #19990](https://github.com/kubernetes-sigs/kueue/pull/19990)
