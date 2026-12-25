---
type: Reference
title: Feature gates
description: "Reference of the Kueue feature gates: how the manager loads them, the stage and default of each gate per version, their dependencies, and the history of their graduations and removals."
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/data/featuregates/removed_feature_list.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L1056-L1078
  - id: pr-20212
    resource: https://github.com/kubernetes-sigs/kueue/pull/20212
  - id: pr-20963
    resource: https://github.com/kubernetes-sigs/kueue/pull/20963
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
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/cmd/kueue/app/server.go#L772-L800
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go
  - id: pkg-metrics-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/metrics/metrics.go
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-15001
    resource: https://github.com/kubernetes-sigs/kueue/pull/15001
  - id: pr-17676
    resource: https://github.com/kubernetes-sigs/kueue/pull/17676
  - id: pr-17781
    resource: https://github.com/kubernetes-sigs/kueue/pull/17781
  - id: pr-19384
    resource: https://github.com/kubernetes-sigs/kueue/pull/19384
  - id: pr-19358
    resource: https://github.com/kubernetes-sigs/kueue/pull/19358
  - id: pr-17675
    resource: https://github.com/kubernetes-sigs/kueue/pull/17675
  - id: pr-16080
    resource: https://github.com/kubernetes-sigs/kueue/pull/16080
  - id: pr-17127
    resource: https://github.com/kubernetes-sigs/kueue/pull/17127
  - id: pr-19009
    resource: https://github.com/kubernetes-sigs/kueue/pull/19009
  - id: pr-18863
    resource: https://github.com/kubernetes-sigs/kueue/pull/18863
  - id: pr-15263
    resource: https://github.com/kubernetes-sigs/kueue/pull/15263
  - id: pr-15867
    resource: https://github.com/kubernetes-sigs/kueue/pull/15867
  - id: pr-19868
    resource: https://github.com/kubernetes-sigs/kueue/pull/19868
  - id: pr-20215
    resource: https://github.com/kubernetes-sigs/kueue/pull/20215
  - id: pr-17636
    resource: https://github.com/kubernetes-sigs/kueue/pull/17636
  - id: pr-16339
    resource: https://github.com/kubernetes-sigs/kueue/pull/16339
  - id: pr-19177
    resource: https://github.com/kubernetes-sigs/kueue/pull/19177
  - id: pr-20919
    resource: https://github.com/kubernetes-sigs/kueue/pull/20919
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/config/v1beta2/configuration_types.go#L95-L96
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/clusterqueue_types.go#L636-L665
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/workload_types.go#L918-L933
  - id: pr-21198
    resource: https://github.com/kubernetes-sigs/kueue/pull/21198
  - id: site-data-featuregates-removed_feature_list.yaml-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/site/data/featuregates/removed_feature_list.yaml#L301-L310
  - id: site-data-featuregates-removed_feature_list.yaml-354e-L156
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/site/data/featuregates/removed_feature_list.yaml#L156-L220
  - id: apis-config-v1beta2-configuration_types.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/config/v1beta2/configuration_types.go#L114-L117
  - id: pr-13116
    resource: https://github.com/kubernetes-sigs/kueue/pull/13116
  - id: pr-13514
    resource: https://github.com/kubernetes-sigs/kueue/pull/13514
  - id: pr-13497
    resource: https://github.com/kubernetes-sigs/kueue/pull/13497
  - id: pkg-controller-jobs-raycluster-common.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/raycluster/common.go#L86-L164
  - id: pkg-controller-jobs-job-job_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/job/job_controller.go#L507-L511
  - id: pkg-controller-jobframework-reconciler.go-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobframework/reconciler.go#L2387-L2419
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L255-L268
  - id: pr-16209
    resource: https://github.com/kubernetes-sigs/kueue/pull/16209
  - id: pr-16884
    resource: https://github.com/kubernetes-sigs/kueue/pull/16884
  - id: pr-16921
    resource: https://github.com/kubernetes-sigs/kueue/pull/16921
  - id: pr-19250
    resource: https://github.com/kubernetes-sigs/kueue/pull/19250
generated: { by: kueue-llm-wiki/claude, at: "2026-12-25T09:38:37Z" }
x-code-commit: "48134195f871750f3274c47794605e682c3b5000"
---

# Feature gates

## Canonical lifecycle

For each gate:

1. **Alpha.** Off by default. Breaking API changes permitted. Code shipped but opt-in.
2. **Beta.** On by default, opt-out remains. API considered stable; changes are deprecation-worthy.
3. **GA.** Locked on; the gate is deprecated and then removed.

The graduation of gates is tracked via dedicated issues per gate per release — e.g. "KEP 2936 (LocalQueueDefaulting): stage not updated for GA promotion" ([issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633)) caught a missed graduation update.

## How Kueue registers, loads and checks gates

All Kueue gates live in `pkg/features/kube_features.go`. The file has three parts:

- One `featuregate.Feature` constant for each gate, with an `owner`, a KEP or issue link, and a comment that tells what the gate does.
- `defaultVersionedFeatureGates`: one `VersionedSpecs` list for each gate. Each entry has a Kueue version, a default and a stage (`Alpha`, `Beta`, `GA`, `Deprecated`). A GA entry also sets `LockToDefault: true`.[^pkg-features-kube_features.go]
- `defaultFeatureGateDependencies`: the gates that each gate requires (see [Gate dependencies](#gate-dependencies-at-the-fixed-commit)).

`init()` registers both maps in the process-wide registry with `AddVersioned` and `AddDependencies`.[^pkg-features-kube_features.go] Code reads a gate with `features.Enabled(features.Foo)`. `features.KueueFeatureGates()` returns only the Kueue gates, because the registry also holds gates of the Kubernetes libraries that Kueue links.

The manager sets the gates at startup (`cmd/kueue/app/server.go`). Step 1 runs before `loadAndValidateConfig`. Steps 2 to 6 run in `loadAndValidateConfig`.[^cmd-kueue-app-server.go]

1. `parseFlagsAndInitLogger` reads `--config` and `--feature-gates`.
2. `apply` calls `config.Load`, which decodes the Configuration file (or uses the defaults).
3. `features.LoadAndValidateFeatureGates` (`pkg/features/kube_features.go`) applies either the `--feature-gates` string or the `featureGates` map of the Configuration. If you set both, the manager stops with the error "feature gates for CLI and configuration cannot both be specified".[^pkg-features-kube_features.go] The two sources are not merged. History: before PR #20963, this function was `config.LoadAndValidateFeatureGates` in `pkg/config/validation.go`.[^pr-20963]
4. `scheme.Default(&cfg)` runs a second time, so that defaults that depend on a gate (for example `metrics.accessControlMode` and `inadmissibleWorkloadRequeuer.batchPeriod`) see the configured gates. See [configuration-api](configuration-api.md).
5. `config.Validate` checks the Configuration. Some checks read gates (see [configuration-api: Validation](configuration-api.md#validation)).
6. `features.LogFeatureGates` logs all Kueue gates at `V(1)`.

An unknown gate name, a value for a locked GA gate that differs from its default, or a broken dependency makes step 3 fail, and the manager exits. This is why a removed gate in your configuration blocks an upgrade.

The `kueue_feature_enabled` gauge reports each Kueue gate as `1` or `0`, with the labels `name` and `stage` (`ALPHA`, `BETA`, `DEPRECATED`, or empty for GA). The metrics package records it once, after the gates are loaded, because gates do not change while the process runs (pr-15001).[^pkg-metrics-metrics.go][^pr-15001]

In tests, use `features.SetFeatureGateDuringTest` or `SetFeatureGatesDuringTest`. When a test enables a gate, the helper also enables the gates that it requires. When a test disables a gate, the helper also disables the gates that require it. The runtime does not do this: at runtime a broken dependency is a configuration error.[^pkg-features-kube_features.go]

## Gates that have shipped

Representative subset (not exhaustive):

- **`QueueVisibility`** — the original [visibility-api](visibility-api.md) gate; later deprecated ([issue #2256](https://github.com/kubernetes-sigs/kueue/issues/2256) — Deprecate the QueueVisibility feature gate and corresponding API).
- **`LocalQueueDefaulting`** (KEP-2936) — allows a namespace to designate a default LocalQueue for jobs without the `queue-name` label. Graduated to GA in v0.17 ([issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633) — confirms v0.17 GA). The gate is now in the removed list, so the behaviour is unconditional. See [local-queue-defaulting](local-queue-defaulting.md).
- **Fair Sharing** (KEP-1714) — no feature gate. The `fairSharing` field of the Configuration API enables it.[^apis-config-v1beta2-configuration_types.go] Its behaviour changes are behind the `FairSharing*` gates below. See [fair-sharing](fair-sharing.md) ([PR #1773](https://github.com/kubernetes-sigs/kueue/pull/1773)).
- **`AdmissionFairSharing`** (KEP-4136) — **Beta**. Admission-time ordering by historical usage; orthogonal to Fair Sharing (which is preemption-based). See [admission-fair-sharing](admission-fair-sharing.md).
- **`TopologyAwareScheduling`** — see [topology-aware-scheduling](topology-aware-scheduling.md), Alpha-to-Beta tracked in [issue #3450](https://github.com/kubernetes-sigs/kueue/issues/3450).
- **`MultiKueue`** — see [multikueue](multikueue.md); the MultiKueue admission check and its controller sit behind the gate.
- **`MultiKueueOrchestratedPreemption`** (KEP-8303) — **Beta, on by default since v0.20** (Alpha v0.17-v0.19, [PR #16235](https://github.com/kubernetes-sigs/kueue/pull/16235)). Serializes preemption across MultiKueue worker clusters via preemption gates. See [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md).
- **`ElasticJobsViaWorkloadSlices`** (KEP-77) — **Beta, on by default since v0.18** (Alpha 0.13-0.17); [PR #11300](https://github.com/kubernetes-sigs/kueue/pull/11300) adds the webhook validations that guard the workload-slice elastic-job path (invalid configurations are now rejected at admission time), and [PR #11327](https://github.com/kubernetes-sigs/kueue/pull/11327) hardens the slice-normalization invariant exercised under beta stress testing. See [elastic-jobs](elastic-jobs.md).
- **`ConcurrentAdmission`** (KEP-8691) — **Alpha**. Lets one Workload pursue multiple ResourceFlavors concurrently via Variant Workloads. See [concurrent-admission](concurrent-admission.md).
- **AdmissionCheck retries** (KEP-3258) — no feature gate and no Configuration switch. Kueue delays a retry only when an AdmissionCheck controller sets `requeueAfterSeconds` in the AdmissionCheck state. Kueue increments `retryCount` at each `Retry`.[^apis-kueue-v1beta2-workload_types.go] `AdmissionCheckRetry` is not an API type. See [admission-check](admission-check.md).
- **`AdmissionGatedBy`** (KEP-6915) — **Beta, on by default since v0.19** (Alpha 0.17–0.18). Honors the `kueue.x-k8s.io/admission-gated-by` annotation so external controllers can delay admission. See [admission-gated-by-annotation](admission-gated-by-annotation.md).
- **`PriorityBoost`** (KEP-7990) — **Alpha**. Reads `spec.priorityBoost` of the Workload. Before v0.21 it read the `kueue.x-k8s.io/priority-boost` annotation, which Kueue no longer reads (pr-19177)[^pr-19177]. Computes effective priority for scheduling and preemption candidate selection. See [preemption-cost](preemption-cost.md).
- **`FailureRecoveryPolicy`** (KEP-6757) — **Alpha**. Force-deletes zombie pods stuck `Terminating` after node failure when the pod opted in via `safe-to-forcefully-delete`. See [failure-recovery](failure-recovery.md).
- **Maximum execution time** (KEP-3125) — no feature gate; Beta since v0.9, GA in v0.19. Enforces `spec.maximumExecutionTimeSeconds` per Workload. See [workload-max-execution-time](workload-max-execution-time.md).
- **`ManagedJobsNamespaceSelectorAlwaysRespected`** (KEP-3589; GA in v0.19, **gate removed in v0.21**, pr-17989) — strengthens `managedJobsNamespaceSelector` so jobs in non-matching namespaces are never managed even if labeled. See [manage-jobs-selectively](manage-jobs-selectively.md).
- **`KueueDRAIntegration` (was `DynamicResourceAllocation`) / KEP-2941** — **Beta, on by default since v0.18** (#10996). DRA support for [resource-flavor](resource-flavor.md) / partitionable devices ([PR #3071](https://github.com/kubernetes-sigs/kueue/pull/3071) — DRA design; [PR #8734](https://github.com/kubernetes-sigs/kueue/pull/8734) — extended resources design for DRA integration; [PR #10283](https://github.com/kubernetes-sigs/kueue/pull/10283) — partitionable devices). The gate was **renamed** in v0.18 to avoid a name collision with the *upstream Kubernetes* `DynamicResourceAllocation` gate, which broke the scheduler-library integration ([PR #11255](https://github.com/kubernetes-sigs/kueue/pull/11255), fixes [issue #11248](https://github.com/kubernetes-sigs/kueue/issues/11248)). See [dra](dra.md).
- **`KueueDRAIntegrationExtendedResource` (was `DRAExtendedResources`)** (KEP-2941) — Alpha off in v0.18, **Beta on since v0.19**. Companion gate that enables the extended-resource path for DRA. It requires `KueueDRAIntegration`. Today `defaultFeatureGateDependencies` enforces this; the old `validateDRAFeatureGateDependencies` function no longer exists[^pkg-features-kube_features.go]. See [dra](dra.md).
- **DRA gate rename (v0.18)** — the old gate names `DynamicResourceAllocation` and `DRAExtendedResources` were **deprecated and `LockToDefault: true`** in v0.18. They are removed: the removed list gives 0.18 as their last version, and `MigrateDeprecatedDRAFeatureGates` no longer exists in the code[^site-data-featuregates-removed_feature_list.yaml]. The text that follows is the v0.18 behaviour. `cmd/kueue/main.go` calls `MigrateDeprecatedDRAFeatureGates` *before* config validation: it logs a deprecation warning and maps old→new. If an operator sets both an old and its new gate to conflicting values, the **new (canonical)** gate wins (decided via an `ExplicitlySet` check). ([PR #11255](https://github.com/kubernetes-sigs/kueue/pull/11255))
- **`SparkApplicationIntegration`** — **Alpha**. Enables the Kueue integration for Kubeflow Spark Operator v2 SparkApplication. See [integration-spark](integration-spark.md).
- **`FairSharingPrioritizeNonBorrowing`** — see [fair-sharing](fair-sharing.md) ([issue #10126](https://github.com/kubernetes-sigs/kueue/issues/10126)).
- **`borrowWithinCohort` policies** — no feature gate. It is the ClusterQueue field `spec.preemption.borrowWithinCohort.policy`, for Classical Preemption only. The code has only the policies `Never` and `LowerPriority`.[^apis-kueue-v1beta2-clusterqueue_types.go] [Issue #10171](https://github.com/kubernetes-sigs/kueue/issues/10171) asks for a `LowerPriorityBorrowersOnly` policy to protect nominal quota, and PR #10211 proposed it. See [preemption](preemption.md).
- **`FinishOrphanedWorkloads`** — **Beta, default-on** once the structural fix landed. When enabled, the workload controller marks Workloads whose owning Job/JobSet/etc. cannot be found as `Finished=True` with `OwnerNotFound`. Was promoted to Beta as part of the [PR #10274](https://github.com/kubernetes-sigs/kueue/pull/10274) fix for stuck Deployment-evicted workloads, but a race between the JobReconciler's structured informer and the workload-controller's `PartialObjectMetadata` informer caused brand-new Workloads to be finished within milliseconds of creation. [PR #11010](https://github.com/kubernetes-sigs/kueue/pull/11010) temporarily downgraded the gate to Alpha (off by default) in v0.18.0 / v0.16.8 / v0.17.3 to stop the bleeding, and [PR #11014](https://github.com/kubernetes-sigs/kueue/pull/11014) independently strengthened `Manager.RequeueWorkload` to refuse to requeue Workloads that are already `Finished`. The structural fix is [PR #11296](https://github.com/kubernetes-sigs/kueue/pull/11296): `ReconcileGenericJob` (`pkg/controller/jobframework/reconciler.go`) now *finishes* an orphaned Workload only under the proper conditions (rather than right after owner creation), and the gate's spec was flipped back from `{0.18, Default:false, Alpha}` to `{0.18, Default:true, Beta}`. Tracked in [issue #10901](https://github.com/kubernetes-sigs/kueue/issues/10901). See [scheduler-internals](scheduler-internals.md) for the requeue-guard context and [workload-garbage-collection](workload-garbage-collection.md).
- **`QuotaCheckStrategy`** — Alpha off in v0.18, **Beta on since v0.19**. Gates the `resources.quotaCheckStrategy` field of the Kueue Configuration (not a ClusterQueue field; see [configuration-api](configuration-api.md)). `IgnoreUndeclared` admits Workloads that request resources the [cluster-queue](cluster-queue.md) does not list, and those resources do not count against quota. `IgnoreUndeclared` together with `excludeResourcePrefixes` is a validation error[^pkg-config-validation.go]. PR #9808.
- **`RejectUpdatesToCQWithInvalidOnFlavors`** — Alpha off in v0.18 (action-required), **Beta on since v0.20**. When enabled, ClusterQueue updates that reference invalid flavors in `AdmissionCheckStrategy.OnFlavors` are rejected at the validation webhook. Operators must fix any pre-existing invalid references before flipping the gate on.
- **`SchedulingEquivalenceHashing`** — **Beta, default on, since v0.18** ([PR #11097](https://github.com/kubernetes-sigs/kueue/pull/11097), fixes [issue #10005](https://github.com/kubernetes-sigs/kueue/issues/10005)). When a Workload can't be admitted and is requeued to the inadmissible set, Workloads with the same scheduling hash are bulk-moved together instead of re-evaluated one at a time — an admission-throughput optimization. v0.18 **narrows** the trigger to two requeue reasons only — `RequeueReasonNoFit` and `RequeueReasonPreemptionNoCandidates` — so namespace-mismatched or preemption-gated Workloads are no longer incorrectly bulk-moved (the prior bug). See [scheduler-internals](scheduler-internals.md). Trade-off: a single Workload that consumes ~100% of a CQ's quota regresses on time-to-admission (it waits for the requeue batch / a capacity event). [PR #11399](https://github.com/kubernetes-sigs/kueue/pull/11399) folds each PodSet's **effective** `TotalRequests.Requests` (key `"requests"`) into `computeSchedulingHash`, not just the PodSet spec shape — necessary because [dra](dra.md) preprocessing rewrites a device-class resource into its DeviceClass-mapped logical resource in `TotalRequests` *without* mutating the pod spec, so two semantically different DRA Workloads would otherwise hash identically and wrongly share an equivalence-cache result.
- **`TASHandleOverlappingFlavors`** — **GA/locked in v0.21 (pr-18193); Beta, on by default v0.18-v0.20** ([PR #11210](https://github.com/kubernetes-sigs/kueue/pull/11210); review discussed Alpha, but the merged commit 7b57e1111 registers `{0.18, Beta, on}`). Fixes node over-subscription when two TAS [resource-flavor](resource-flavor.md)s reference the same Topology and share the same hostname-leaf nodes. The whole aggregation path is guarded by this gate; with it off the old per-flavor usage tracking remains. See [topology-aware-scheduling](topology-aware-scheduling.md).
- **`TASReplaceNodeOnNodeTaints`** — gates TAS NodeHotSwap on node taints: when a node assigned to an admitted Workload gains a `NoExecute`/`NoSchedule` taint the Workload's pods are relocated. [PR #11185](https://github.com/kubernetes-sigs/kueue/pull/11185) fixed it to evaluate taints against the Workload's **effective** tolerations (PodSet template + assigned ResourceFlavor + AdmissionCheck `PodSetUpdates`), not just the raw PodSet template. See [topology-aware-scheduling](topology-aware-scheduling.md).
- **`MultiKueueManagerQuotaAutomation`** — **removed in v0.21** (pr-18382; see the 2026-11 section). History: Alpha, off by default from v0.18 ([PR #11141](https://github.com/kubernetes-sigs/kueue/pull/11141), KEP-9988 "Alpha1" scope). When enabled (and opted in per-config via `MultiKueueConfig.spec.quotaManagement: Automated`; the field defaults to `Manual`. **Correction (2026-10-21):** this page earlier named the field `spec.quotaAutomation.mode`, which does not exist[^apis-kueue-v1beta2-multikueue_types.go]), a manager [cluster-queue](cluster-queue.md)'s nominal quota is kept equal to the sum of the corresponding worker-cluster quotas. See [multikueue](multikueue.md).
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
- **`RecomputeAssignmentUponPreemptionTargetsOverlap`** — **Beta** ([PR #14246](https://github.com/kubernetes-sigs/kueue/pull/14246)/0.19, [PR #14248](https://github.com/kubernetes-sigs/kueue/pull/14248); original #13863, fixes #13320). Recomputes an assignment produced during nomination when its preemption targets overlap targets already claimed earlier in the *same* cycle, instead of skipping the entry. Fixes starvation of a large "hero" Workload on a busy cluster. Previously such an entry was marked `skipped` (Phase 5, item 8 "Overlap or no longer fits" of [scheduler-internals](scheduler-internals.md#phase-5-process-each-entry)). Now the gate recomputes the assignment in Phase 5, item 2.
- **`TASRecomputeAssignmentWithinSchedulingCycle`** — the TAS counterpart. **Action required**: it could previously be enabled while `TopologyAwareScheduling` was off, which is meaningless; [PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256) (original #14237) makes it *depend* on `TopologyAwareScheduling`. If you disable TAS you must also set `TASRecomputeAssignmentWithinSchedulingCycle=false` before upgrading, or the manager refuses the configuration.
- **`FairSharingReevaluatePreemptionCandidates`** — **Alpha, off by default in v0.20 and the 0.19/0.18 backports; Beta/on at 0.21 on main** (pr-17285; [PR #14128](https://github.com/kubernetes-sigs/kueue/pull/14128), fixes [issue #14122](https://github.com/kubernetes-sigs/kueue/issues/14122); cherry-picks [PR #14767](https://github.com/kubernetes-sigs/kueue/pull/14767), [PR #14768](https://github.com/kubernetes-sigs/kueue/pull/14768)). Re-runs the first fair-sharing strategy over the retry candidates when the first pass did not fit *and* it preempted Workloads from the preemptor's own ClusterQueue (which lowers the preemptor's DRS and can make previously-unfair candidates fair). The release note warns that enabling it increases exposure to the known fair-sharing preemption loop [issue #14543](https://github.com/kubernetes-sigs/kueue/issues/14543). **Update (2026-10-21)**: that loop is fixed by pr-16343 behind `FairSharingVerifyFinalTargets` (Beta/on; shipped in v0.20.1 and v0.19.8). See [fair-sharing](fair-sharing.md) and [fair-sharing: Re-evaluating candidates after preempting from the preemptor's own CQ](fair-sharing.md#re-evaluating-candidates-after-preempting-from-the-preemptors-own-cq).
- **`SchedulingEquivalenceHashingIgnorePodSetName`** — **Beta, on by default on main (registered at 0.20)**; **Alpha, off by default on release-0.19** ([PR #14784](https://github.com/kubernetes-sigs/kueue/pull/14784); branch variants [PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804), [PR #14805](https://github.com/kubernetes-sigs/kueue/pull/14805)). Excludes each PodSet's `Name` from the scheduling-equivalence hash, because flavor assignment never reads it. Requires `SchedulingEquivalenceHashing`. Motivation: the Pod-group integration derives the PodSet name from the client-settable `kueue.x-k8s.io/role-hash` annotation, so a client that stamps a unique role hash per Workload got one equivalence class per Workload and the bulk-move-to-inadmissible optimization never matched. PodSet *ordering* and resource shape remain significant.

### TAS

- **`TASCacheTopologyTree`** — **Beta, on by default on main**; **Alpha, off by default on release-0.19** ([PR #13819](https://github.com/kubernetes-sigs/kueue/pull/13819), part of #12580; cherry-picks [PR #14639](https://github.com/kubernetes-sigs/kueue/pull/14639), [PR #14644](https://github.com/kubernetes-sigs/kueue/pull/14644)). Caches an immutable topology tree per TAS flavor and reuses it across scheduler snapshots while scheduling-relevant Node data (labels, taints, allocatable) is unchanged. Measured on 2,500 nodes × 15 TAS flavors: **−71.7% CPU, −61.0% allocated bytes, −64.5% allocations** when the tree is reused; **+5.6% CPU** in the pathological case where it is invalidated every cycle. See [topology-aware-scheduling: Cached topology trees](topology-aware-scheduling.md#cached-topology-trees-tascachetopologytree).

### Integrations

- **`ValidateRayAndSparkJobUpdates`** — **GA/locked on in v0.21 (pr-18038); earlier Beta, on by default** ([PR #13293](https://github.com/kubernetes-sigs/kueue/pull/13293); cherry-picks [PR #14666](https://github.com/kubernetes-sigs/kueue/pull/14666), [PR #14676](https://github.com/kubernetes-sigs/kueue/pull/14676)). Rejects removal of the `kueue.x-k8s.io/queue-name` label from RayJob / RayCluster / RayService / SparkApplication. See [integration-rayjob](integration-rayjob.md).
- **`MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster`** — **Alpha, off by default (registered at 0.20)**. **Correction (2026-10-21)**: this bullet said Beta/on on main; it was introduced that way by [PR #14734](https://github.com/kubernetes-sigs/kueue/pull/14734) (branch variants [PR #14827](https://github.com/kubernetes-sigs/kueue/pull/14827), [PR #14828](https://github.com/kubernetes-sigs/kueue/pull/14828) off) but #15126 changed it to Alpha/off before v0.20.0 ("Enable it explicitly to omit `ttlSecondsAfterFinished` from worker Jobs"), which is what `kube_features.go` at the snapshot and the table below show[^CHANGELOG-CHANGELOG-0.20.md]. Omits `spec.ttlSecondsAfterFinished` when MultiKueue creates the remote worker Job. See [multikueue: Worker Job TTL](multikueue.md#worker-job-ttl). GA graduation is tracked in [issue #14826](https://github.com/kubernetes-sigs/kueue/issues/14826).
- **`ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`** — **Alpha, off by default** ([PR #14909](https://github.com/kubernetes-sigs/kueue/pull/14909), part of #12100). Opt-in per job via the `kueue.x-k8s.io/elastic-job-scale-up-strategy` annotation (`atomic` — the default — or `partial`). When the gate is on and the job has the annotation `partial`, the job integration sets the PodSet `minCount`. The RayCluster worker PodSet gets its effective worker count: `replicas`, clamped to `[minReplicas, maxReplicas]`.[^pkg-controller-jobs-raycluster-common.go] A `batch/v1` Job gets its Pod count (pr-16921).[^pkg-controller-jobs-job-job_controller.go][^pr-16921] A new slice copies the `minCount` of the latest active slice, capped at its new count. Thus the first admission is all or nothing, and Kueue can admit a scale-up with fewer Pods.[^pkg-controller-jobframework-reconciler.go-4813] **Correction (2026-12-25):** this bullet said earlier that the RayCluster `minCount` needs `minReplicas`. The code does not read `minReplicas` for this condition (pr-16209, pr-16884).[^pr-16209][^pr-16884] No behaviour change with the gate off. See [elastic-jobs](elastic-jobs.md).

### Configuration validation

- **`ReservedResourceNameValidation`** — **Beta, on by default on main (registered at 0.20)** ([PR #14778](https://github.com/kubernetes-sigs/kueue/pull/14778)); **Alpha, off by default on release-0.18 and release-0.19** ([PR #14773](https://github.com/kubernetes-sigs/kueue/pull/14773), [PR #14774](https://github.com/kubernetes-sigs/kueue/pull/14774), fixes [issue #14763](https://github.com/kubernetes-sigs/kueue/issues/14763)). Gates the refusal of `pods` as a [dra](dra.md) `deviceClassMappings[].name` or in any of the three [resource-transformer](resource-transformer.md) positions (`input`, `multiplyBy`, `outputs`). The gate exists purely as an **upgrade escape hatch**: Kueue configuration validation failure calls `os.Exit`, so a cluster whose config named `pods` (accepted by every release up to v0.18.6 / v0.19.2) would crash-loop the manager immediately on upgrade with no way to fix it at rollout time. Registering the name on `main` as well is required because `Set`/`SetFromMap` return `unrecognized feature gate` for an unregistered name and `main.go` exits on that — so an operator who set the gate on 0.18/0.19 would otherwise crash-loop one release later. See [dra: The reserved `pods` resource name](dra.md#the-reserved-pods-resource-name).
- **`RejectUpdatesToCQWithInvalidOnFlavors`** — graduated **Alpha → Beta, on by default** ([PR #14776](https://github.com/kubernetes-sigs/kueue/pull/14776)).

### Removed

- **`LendingLimit`** — the gate is **removed** ([PR #13067](https://github.com/kubernetes-sigs/kueue/pull/13067)); `lendingLimit` is now unconditional. See [borrowing-and-lending](borrowing-and-lending.md).
- **`MultiKueueBatchJobWithManagedBy`**, **`HierarchicalCohorts`**, **`ObjectRetentionPolicies`** — checked off as removed in the gate-cleanup umbrella below, i.e. the corresponding behaviour is unconditional. See [multikueue](multikueue.md), [cohort](cohort.md), [workload-garbage-collection](workload-garbage-collection.md).
  - [PR #13116](https://github.com/kubernetes-sigs/kueue/pull/13116) (milestone v0.19) removed `MultiKueueBatchJobWithManagedBy`. `removed_feature_list.yaml` records it as GA from 0.17 to 0.18[^pr-13116][^site-data-featuregates-removed_feature_list.yaml-354e-L156].
  - [PR #13514](https://github.com/kubernetes-sigs/kueue/pull/13514) (milestone v0.20) removed `ObjectRetentionPolicies`. The `objectRetentionPolicies` configuration field stays. A nil value disables all automatic deletions[^pr-13514][^apis-config-v1beta2-configuration_types.go-354e][^site-data-featuregates-removed_feature_list.yaml-354e-L156].
- **`MultiKueueAllowInsecureKubeconfigs`** — [PR #13497](https://github.com/kubernetes-sigs/kueue/pull/13497) (milestone v0.20, fixes #12284) removed the gate. It was deprecated in 0.17. In 0.19 it was locked to `false` by #12366, and the insecure code path was already removed. The list records it as Deprecated from 0.17 to 0.19. Setting it now makes the manager fail at startup, like any removed gate[^pr-13497][^site-data-featuregates-removed_feature_list.yaml-354e-L156].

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
- **`MultiKueueRayInTreeAutoscaling`** — **Alpha, off, new in 0.20** (KEP-13243). On main, it depends on `MultiKueue` and `ElasticJobsViaWorkloadSlices`.[^pkg-features-kube_features.go] History: in v0.20.1 to v0.21, it also depends on `SkipChildJobSuspension` (#16814, pr-16470), and the manager does not start without it.[^CHANGELOG-CHANGELOG-0.21.md] PR #20212 removed this dependency on main. When the ancestor job owns no unfinished Workload, `shouldSuspendChildJob` now looks for an admitted slice of the prebuilt Workload chain. It does not suspend the child job while such a slice exists.[^pr-20212][^pkg-controller-jobframework-reconciler.go] See [multikueue](multikueue.md).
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
- **`SchedulerLongRequeueInterval` on the release-0.20 branch (pr-20919).** The gate was removed in 0.20, but its replacement `ConfigurableInadmissibleWorkloadRequeuer` exists only from 0.21. PR #20919 adds the gate again on the release-0.20 branch only. It extends the inadmissible Workload requeue interval to a fixed 10s. The gate is not on main. Users of the gate must move to `ConfigurableInadmissibleWorkloadRequeuer` in 0.21[^pr-20919].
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
| `SkipChildJobSuspension` | **Alpha/off 0.20** (#16370, then pr-16436 downgraded it "to have more time to evaluate") | when on, Kueue no longer suspends managed child jobs based on the ancestor Workload's state and leaves that to the ancestor's controller — avoids suspending a running child during MultiKueue workload-slice replacement when the owner lookup briefly finds no unfinished ancestor Workload. Backported to 0.19/0.18 (pr-16460, pr-16461) with the spec rewritten to `0.19` Alpha; shipped in v0.19.8. History: in v0.20.1 to v0.21, `MultiKueueRayInTreeAutoscaling` **depends on it** (#16814, pr-16470), and enabling the Ray gate without it is a startup error. PR #20212 removed this dependency on main ([job-framework-interface](job-framework-interface.md)) |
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

Not graduated: `PrioritySortingWithinCohort` is Beta/on since 0.6 at the fixed commit.[^pkg-features-kube_features.go] PR #18179 proposed GA. Its review linked the GA to #16824, because a user still depends on the gate. The PR was closed without a merge.[^pr-18179]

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
| `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` | Alpha/off (existing gate) | pr-18064 (2026-11-18) extends partial scale-up to elastic SparkApplication with dynamic allocation (needs annotation `kueue.x-k8s.io/elastic-job-scale-up-strategy: "partial"`). History: pr-18064 admitted at least `minExecutors`, also on the first admission. On main, pr-19250 sets the executor `minCount` to the executor count, so the first slice is all or nothing.[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go][^pr-19250] |

**Release-branch-only gates (shipped in patch releases):**

| Gate | Branch / stage | Notes |
|---|---|---|
| `DeclareWorkloadFailureOnUnretriablePodGroups` | main: **Beta/on** (pr-18195, 2026-11-02); release-0.20 / 0.19: **Alpha/off** (pr-18282 / pr-18281) | An unretriable pod group where not all Pods succeed produces a Workload with reason `Failed` (behaviour from pr-16156). Created as a gate so the fix could be cherry-picked. Shipped v0.20.5 / v0.19.12. Gate off keeps the previous "succeeded" outcome. |
| `DisableMetricsAccessControl` | release-0.20 (pr-18310) / release-0.19 (pr-18290): **Alpha/off**, backport-only | Lets a trusted sidecar scrape HTTPS metrics without authN/authZ on an explicit loopback IP and port 1-65535 (wildcards, hostnames, non-loopback IPs, port 0 fail validation; `metrics.bindAddress: "0"` still disables metrics). It adapts main's pr-16035 without Configuration API changes. Removal planned v0.22. **Before upgrading to v0.21**, remove it and use `MetricsAccessControl` with `metrics.accessControlMode: None`; v0.21 does not recognise the old gate. Shipped v0.20.5 / v0.19.12. The alpha-enabled manifest sets it to `false` explicitly (#18399 / #18398) so `AllAlpha=true` does not break metrics bind-address validation (v0.20.6 / v0.19.13). |
| `TASResidualPodAccounting` | release-0.20 (#18194) / release-0.19 (#18196): **Alpha/off**; main: **0.21 Beta/on** (pr-16339) | Accounts bound Pods after a Workload releases quota to avoid extra preemptions while Pods are cleaned up. Requires `TopologyAwareScheduling`. Shipped v0.20.5 / v0.19.12. |
| `RayClusterHeadPodReady` | release branches Alpha/off | Shipped v0.20.4 / v0.19.11 (see the 2026-10-28 section). |

**Developer rule: gate PRs.** Changes that alter default behaviour are routinely given a gate after review ("as requested in this review": pr-18591, pr-18758). The PR template asks for a `Gate / Default / PreRelease / Version / Off-path test` block, and the off-path test (gate false) is expected. After editing `kube_features.go`, run `make generate-featuregates` to regenerate `site/data/featuregates/versioned_feature_list.yaml` and `test/compatibility_lifecycle/reference/versioned_feature_list.yaml`. A gate-off test must set the gate explicitly when the default flips (pr-18367, pr-18706 removed explicit `CustomMetricLabels` setup from tests).

### Gate changes in v0.21.0 and on main (2026-12 batch, kueue@272f3f31)

v0.21.0 is released (`CHANGELOG/CHANGELOG-0.21.md`), and `main` now registers specs for 0.22.[^CHANGELOG-CHANGELOG-0.21.md] The sections above describe v0.21 as "main"; read them as v0.21.0. This batch adds the gates and stage changes that the earlier sections do not have. All PRs are merged.

**New gates:**

| Gate | Stage | What it does |
|---|---|---|
| `AllowAddingPodTemplateTolerations` | 0.21 Beta on | Allows adding tolerations to the PodSets of a Workload that holds a quota reservation, and to the Pod templates of a managed LeaderWorkerSet. Kueue copies them to the Workloads and, in MultiKueue, to the worker cluster. Removing or changing a toleration is still rejected (pr-17676).[^pr-17676] |
| `CapacityBufferACC` | 0.21 Alpha off | Enables the CapacityBuffer AdmissionCheck controller (`kueue.x-k8s.io/capacity-buffer`, KEP-5133). It uses autoscaler CapacityBuffers and the alpha `CapacityBufferConfig` API (pr-17781).[^pr-17781] |
| `ConfigurableInadmissibleWorkloadRequeuer` | 0.21 Beta on | Enables `inadmissibleWorkloadRequeuer.batchPeriod` in the Configuration (KEP-16450, default `1s`, at most `10m`) (pr-19384).[^pr-19384] See [configuration-api](configuration-api.md). |
| `ConfigurablePreemptionLimits` | 0.21 Alpha off | Enables `PreemptionLimit` for [configurable-preemptions](configurable-preemptions.md) (KEP-16925). Requires `ConfigurablePreemptions` (pr-19358).[^pr-19358] |
| `DisaggregatedSetIntegration` | 0.21 Alpha off | Enables the LWS DisaggregatedSet integration (KEP-11952). Kueue admits and preempts each slice as one Workload (pr-17675).[^pr-17675] |
| `DQOLocalCapacityProvider` | 0.21 Alpha off | Enables the built-in `kueue.x-k8s.io/local-capacity` CapacityProvider, which publishes Node capacity for each ResourceFlavor. Requires `DynamicQuotaOrchestration` (pr-16080).[^pr-16080] See [dynamic-quota-orchestration](dynamic-quota-orchestration.md). |
| `ElasticJobsViaWorkloadSlicesForSparkApplication` | 0.21 Alpha off | Enables elastic SparkApplications with dynamic allocation. Requires `ElasticJobsViaWorkloadSlices` and `SparkApplicationIntegration` (pr-17127).[^pr-17127] See [integration-spark](integration-spark.md). |
| `FairSharingPreemptWithinClusterQueueFallback` | 0.21 Beta on | If the final check of `FairSharingVerifyFinalTargets` rejects the targets, Kueue searches again only in the Workloads of the own ClusterQueue that `withinClusterQueue` allows. Requires `FairSharingVerifyFinalTargets` (pr-19009).[^pr-19009] ACTION REQUIRED: if you disable `FairSharingVerifyFinalTargets`, disable this gate too. |
| `PodGroupValidateTotalCountAnnotation` | 0.21 Beta on | Rejects a `kueue.x-k8s.io/pod-group-total-count` value above the `int32` maximum, which wrapped around in the PodSet count (pr-18863).[^pr-18863] |
| `TASNodeReplacementDeferFailFastWhenUsefulInflightEvictions` | 0.21 Beta on | Defers the fail-fast eviction of a TAS replacement while in-flight evictions can free a placement. It has no dependencies on purpose (pr-15263).[^pr-15263] |
| `TASRejectInvalidPodIndexLabel` | 0.21 Beta on | Rejects a Pod whose `kueue.x-k8s.io/pod-group-pod-index-label` annotation names a label that does not hold the Pod index (pr-15867).[^pr-15867] |
| `ValidateEffectiveRequestsOnPodTemplateUpdate` | **0.22** Beta on, main only | StatefulSet, LeaderWorkerSet and DisaggregatedSet webhooks reject a Pod template update that changes the quota that Kueue computes (pr-19868).[^pr-19868] |
| `JobsWatchWorkloadPriorityClasses` | **0.22** Beta on, main only | Each job controller watches WorkloadPriorityClasses and reconciles the jobs whose `kueue.x-k8s.io/priority-class` label names a new class (pr-20215).[^pr-20215] |

**Stage changes not listed above:**

- `KueueDRAIntegrationConsumableCapacity`: 0.19 Alpha off → **0.21 Beta on** (pr-17636). It requires `KueueDRAIntegration`. ACTION REQUIRED: if you disable `KueueDRAIntegration`, disable this gate too, or the manager does not start.[^pr-17636]
- `DisableWaitForPodsReady`: 0.19 Alpha off → **0.21 Deprecated off** (pr-19965). Kueue plans to remove it in 0.23.[^pkg-features-kube_features.go]
- `TASResidualPodAccounting`: on main it is **0.21 Beta on** (pr-16339) and requires `TopologyAwareScheduling`. Only the 0.20 and 0.19 backports are Alpha off.[^pr-16339]
- `PriorityBoost` (0.17 Alpha off): Kueue no longer reads the `kueue.x-k8s.io/priority-boost` annotation. The boost is now the `spec.priorityBoost` field of the Workload (pr-19177).[^pr-19177]

### Full stage table at kueue@8b7997538 (main, after v0.21.0)

This table is from `defaultVersionedFeatureGates` in `pkg/features/kube_features.go` at the fixed commit. It has all 146 registered gates. "GA on (locked)" means `LockToDefault: true`. The "Spec" column links to the `VersionedSpecs` entry.[^pkg-features-kube_features.go] A spec with version `0.22` exists only on main. A release branch can carry a gate with a different spec (see the next section).

| Gate | Stage history (Kueue version, stage, default) | Spec |
|---|---|---|
| `AdmissionFairSharing` | 0.12 Alpha off → 0.15 Beta on | [L1255](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1255) |
| `AdmissionFairSharingAnchorAtQuotaReservation` | 0.20 Beta on | [L1259](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1259) |
| `AdmissionGatedBy` | 0.17 Alpha off → 0.19 Beta on | [L1405](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1405) |
| `AllowAddingPodTemplateTolerations` | 0.21 Beta on | [L1669](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1669) |
| `AllowMutatingContainersWhenEffectiveRequestsDontChange` | 0.21 Beta on | [L1693](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1693) |
| `AnnotationKeysToCopy` | 0.21 Beta on | [L1700](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1700) |
| `AssignQueueLabelsForPods` | 0.17 Beta on → 0.21 GA on (locked) | [L1370](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1370) |
| `CapacityBufferACC` | 0.21 Alpha off | [L1708](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1708) |
| `ClassicalPreemptionCandidateOrderCache` | 0.21 Beta on | [L1528](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1528) |
| `CleanupProvisioningRequestsOnEviction` | 0.19 Beta on | [L1455](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1455) |
| `ConcurrentAdmission` | 0.18 Alpha off | [L1431](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1431) |
| `ConfigurableInadmissibleWorkloadRequeuer` | 0.21 Beta on | [L1724](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1724) |
| `ConfigurablePreemptionLimits` | 0.21 Alpha off | [L1712](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1712) |
| `ConfigurablePreemptions` | 0.20 Alpha off | [L1614](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1614) |
| `CustomMetricLabels` | 0.17 Alpha off → 0.21 Beta on | [L1391](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1391) |
| `DeclareWorkloadFailureOnUnretriablePodGroups` | 0.21 Beta on | [L1653](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1653) |
| `DeploymentJobUIDLabel` | 0.20 Beta on | [L1610](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1610) |
| `DisableStatefulSetWorkloadNameFallback` | 0.21 Beta on | [L1661](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1661) |
| `DisableWaitForPodsReady` | 0.19 Alpha off → 0.21 Deprecated off | [L1213](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1213) |
| `DisaggregatedSetIntegration` | 0.21 Alpha off | [L1696](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1696) |
| `DQOLocalCapacityProvider` | 0.21 Alpha off | [L1599](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1599) |
| `DQOMultiKueueCapacityProvider` | 0.21 Alpha off | [L1665](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1665) |
| `DynamicQuotaOrchestration` | 0.20 Alpha off | [L1595](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1595) |
| `ElasticJobsViaWorkloadSlices` | 0.13 Alpha off → 0.18 Beta on | [L1266](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1266) |
| `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` | 0.20 Alpha off | [L1276](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1276) |
| `ElasticJobsViaWorkloadSlicesForProvisioningRequests` | 0.20 Alpha off | [L1270](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1270) |
| `ElasticJobsViaWorkloadSlicesForSparkApplication` | 0.21 Alpha off | [L1279](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1279) |
| `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` | 0.20 Alpha off | [L1203](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1203) |
| `ElasticJobsViaWorkloadSlicesWithTAS` | 0.17 Alpha off | [L1273](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1273) |
| `EnforceProvisioningPodTemplateContents` | 0.20 Beta on | [L1532](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1532) |
| `FailureRecoveryPolicy` | 0.15 Alpha off | [L1356](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1356) |
| `FairSharingPreemptWithinClusterQueueFallback` | 0.21 Beta on | [L1720](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1720) |
| `FairSharingPreemptWithinNominal` | 0.17 Beta on | [L1223](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1223) |
| `FairSharingPrioritizeNonBorrowing` | 0.17 Beta on | [L1226](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1226) |
| `FairSharingReevaluatePreemptionCandidates` | 0.20 Alpha off → 0.21 Beta on | [L1590](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1590) |
| `FairSharingRefill` | 0.20 Alpha off | [L1229](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1229) |
| `FairSharingVerifyFinalTargets` | 0.21 Beta on | [L1645](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1645) |
| `FastQuotaReleaseInPodIntegration` | 0.17 Alpha off | [L1412](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1412) |
| `FinalizeTerminatingPodGroups` | 0.20 Beta on | [L1415](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1415) |
| `FinishOrphanedWorkloads` | 0.18 Beta on | [L1422](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1422) |
| `FlavorFungibility` | 0.5 Beta on | [L1206](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1206) |
| `FlavorFungibilityPreserveScanProgress` | 0.20 Beta on | [L1561](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1561) |
| `HighMaxParallelismWithinReconcile` | 0.20 Beta on | [L1633](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1633) |
| `JobsWatchWorkloadPriorityClasses` | 0.22 Beta on | [L1736](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1736) |
| `KubeRayEvictOnInconsistentTopologyRequest` | 0.21 Alpha off | [L1641](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1641) |
| `KubeRayServiceUsingTopLevelSuspend` | 0.21 Beta on | [L1492](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1492) |
| `KueueDRADeviceFeasibility` | 0.20 Alpha off | [L1516](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1516) |
| `KueueDRAExcludeDeviceClasses` | 0.21 Alpha off | [L1689](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1689) |
| `KueueDRAIntegration` | 0.18 Beta on | [L1308](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1308) |
| `KueueDRAIntegrationConsumableCapacity` | 0.19 Alpha off → 0.21 Beta on | [L1328](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1328) |
| `KueueDRAIntegrationDeviceTaints` | 0.20 Alpha off | [L1520](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1520) |
| `KueueDRAIntegrationExtendedResource` | 0.18 Alpha off → 0.19 Beta on | [L1311](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1311) |
| `KueueDRAIntegrationPartitionableDevices` | 0.18 Alpha off → 0.19 Beta on | [L1323](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1323) |
| `KueueDRAIntegrationPrioritizedList` | 0.20 Alpha off → 0.21 Beta on | [L1333](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1333) |
| `KueueDRARejectWorkloadsWhenDRADisabled` | 0.18 Beta on | [L1319](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1319) |
| `LeaderWorkerSetRejectGroupIdentityHash` | 0.21 Beta on | [L1681](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1681) |
| `LocalQueueMetrics` | 0.10 Alpha off → 0.17 Beta on | [L1246](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1246) |
| `LWSImmutableGroupSize` | 0.20 Beta on | [L1557](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1557) |
| `MetricForWorkloadCreationLatency` | 0.18 Beta on → 0.21 GA on (locked) | [L1438](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1438) |
| `MetricsAccessControl` | 0.21 Alpha off | [L1388](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1388) |
| `MetricsForCohorts` | 0.18 Beta on | [L1452](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1452) |
| `MultiKueue` | 0.6 Alpha off → 0.9 Beta on | [L1232](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1232) |
| `MultiKueueAdaptersForCustomJobs` | 0.14 Alpha off → 0.15 Beta on | [L1338](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1338) |
| `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` | 0.20 Alpha off | [L1236](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1236) |
| `MultiKueueClusterProfile` | 0.15 Alpha off → 0.21 Beta on | [L1352](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1352) |
| `MultiKueueIncrementalDispatcherConfig` | 0.19 Beta on | [L1425](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1425) |
| `MultiKueueIncrementalDispatcherRespectConfigOrder` | 0.19 Beta on | [L1428](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1428) |
| `MultiKueueJobSuspendedWorkaroundDisabled` | 0.21 Alpha off | [L1677](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1677) |
| `MultiKueueKubeConfigPathValidation` | 0.19 Alpha off → 0.20 Beta on | [L1345](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1345) |
| `MultiKueueOrchestratedPreemption` | 0.17 Alpha off → 0.20 Beta on | [L1398](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1398) |
| `MultiKueueRayInTreeAutoscaling` | 0.20 Alpha off | [L1239](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1239) |
| `MultiKueueRemoteSpecSync` | 0.20 Beta on | [L1573](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1573) |
| `MultiKueueReuseClientConnectionConfigForWorkers` | 0.20 Beta on | [L1603](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1603) |
| `PartialAdmission` | 0.4 Alpha off → 0.5 Beta on | [L1199](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1199) |
| `PartialPreemption` | 0.21 Alpha off | [L1704](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1704) |
| `PodGroupSchedulingShapeOrdering` | 0.20 Beta on | [L1385](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1385) |
| `PodGroupValidateTotalCountAnnotation` | 0.21 Beta on | [L1728](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1728) |
| `PodIntegrationCountSucceededPodsAsReady` | 0.20 Beta on | [L1618](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1618) |
| `PodIntegrationValidateGroupOwner` | 0.18 Beta on | [L1581](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1581) |
| `PodIntegrationVerifyRoleRequests` | 0.21 Beta on | [L1649](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1649) |
| `PrioritizePreemptorWorkloads` | 0.20 Alpha off | [L1553](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1553) |
| `PriorityBoost` | 0.17 Alpha off | [L1402](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1402) |
| `PrioritySortingWithinCohort` | 0.6 Beta on | [L1220](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1220) |
| `QuotaCheckStrategy` | 0.18 Alpha off → 0.19 Beta on | [L1434](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1434) |
| `RayClusterHeadPodReady` | 0.21 Beta on | [L1484](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1484) |
| `RayJobRetainQuotaUntilClusterShutdown` | 0.22 Alpha off | [L1740](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1740) |
| `RayServiceValidateUpgradeStrategy` | 0.20 Beta on | [L1488](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1488) |
| `ReclaimablePods` | 0.15 Beta on | [L1349](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1349) |
| `RecomputeAssignmentUponPreemptionTargetsOverlap` | 0.20 Beta on | [L1577](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1577) |
| `RejectUpdatesToCQWithInvalidOnFlavors` | 0.18 Alpha off → 0.20 Beta on | [L1418](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1418) |
| `RemoveFinalizersWithStrictPatch` | 0.17 Beta on → 0.21 GA on (locked) | [L1363](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1363) |
| `ReservedResourceNameValidation` | 0.20 Beta on | [L1315](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1315) |
| `SchedulerLibraryDeepIntegration` | 0.21 Alpha off | [L1637](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1637) |
| `SchedulerLibraryIntegration` | 0.19 Alpha off | [L1512](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1512) |
| `SchedulingEquivalenceHashing` | 0.17 Beta off → 0.18 Beta on | [L1378](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1378) |
| `SchedulingEquivalenceHashingIgnorePodSetName` | 0.20 Beta on | [L1382](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1382) |
| `ShortWorkloadNames` | 0.17 Alpha off | [L1409](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1409) |
| `SkipAncestorCheckForDeletedWorkloads` | 0.20 Beta on | [L1565](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1565) |
| `SkipChildJobSuspension` | 0.20 Alpha off | [L1569](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1569) |
| `SkipReassignmentForPodOwnedWorkloads` | 0.19 Beta on | [L1299](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1299) |
| `SparkApplicationIntegration` | 0.17 Alpha off | [L1395](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1395) |
| `TASAncestorCapacityTieBreak` | 0.21 Beta on | [L1673](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1673) |
| `TASAssignmentsEncodingByHostnamePrefix` | 0.19 Beta on | [L1305](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1305) |
| `TASBalancedPlacement` | 0.15 Alpha off | [L1302](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1302) |
| `TASCacheNodeMatchResults` | 0.19 Beta on | [L1496](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1496) |
| `TASCacheTopologyTree` | 0.20 Beta on | [L1504](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1504) |
| `TASCachingRemainingResources` | 0.19 Beta on | [L1500](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1500) |
| `TASFailedNodeReplacement` | 0.12 Alpha off → 0.14 Beta on | [L1262](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1262) |
| `TASFailedNodeReplacementFailFast` | 0.13 Alpha off → 0.14 Beta on | [L1282](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1282) |
| `TASGroupedPodSetSlicing` | 0.20 Beta on | [L1508](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1508) |
| `TASHandleOverlappingFlavors` | 0.18 Beta on → 0.21 GA on (locked) | [L1458](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1458) |
| `TASKeepNodeWithSucceededPods` | 0.22 Beta on | [L1293](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1293) |
| `TASLeaderPodSetFeasibility` | 0.20 Beta on | [L1468](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1468) |
| `TASMultiLayerTopology` | 0.17 Alpha off → 0.19 Beta on | [L1374](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1374) |
| `TASNodeFeasibilityForAllLevels` | 0.20 Beta on | [L1465](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1465) |
| `TASNodeReplacementDeferFailFastWhenUsefulInflightEvictions` | 0.21 Beta on | [L1286](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1286) |
| `TASPartialSlices` | 0.20 Beta on | [L1625](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1625) |
| `TASProfileMixed` | 0.10 Alpha off → 0.15 Beta on → 0.21 GA on (locked) | [L1250](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1250) |
| `TASRecomputeAssignmentWithinSchedulingCycle` | 0.19 Beta on | [L1476](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1476) |
| `TASRejectFalseUnconstrainedTopology` | 0.20 Alpha off | [L1545](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1545) |
| `TASRejectInvalidPodIndexLabel` | 0.21 Beta on | [L1657](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1657) |
| `TASReplaceMultipleFailedNodes` | 0.20 Alpha off | [L1296](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1296) |
| `TASReplaceNodeOnNodeTaints` | 0.17 Beta on | [L1367](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1367) |
| `TASReplaceNodeOnPodTermination` | 0.13 Alpha off → 0.14 Beta on | [L1289](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1289) |
| `TASResidualPodAccounting` | 0.21 Beta on | [L1462](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1462) |
| `TASRespectNodeAffinityPreferred` | 0.18 Alpha off | [L1442](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1442) |
| `TASTopologySpreading` | 0.20 Alpha off | [L1606](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1606) |
| `TASValidateWorkloadSliceSize` | 0.20 Beta on → 0.21 GA on (locked) | [L1540](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1540) |
| `TLSOptions` | 0.16 Beta on → 0.20 GA on (locked) | [L1359](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1359) |
| `TopologyAwareScheduling` | 0.9 Alpha off → 0.14 Beta on | [L1242](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1242) |
| `UnadmittedWorkloadsExplicitStatus` | 0.19 Alpha off | [L1480](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1480) |
| `UnadmittedWorkloadsObservability` | 0.19 Alpha off → 0.20 Beta on | [L1471](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1471) |
| `ValidateEffectiveRequestsOnPodTemplateUpdate` | 0.22 Beta on | [L1732](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1732) |
| `ValidateRayAndSparkJobUpdates` | 0.18 Beta on → 0.21 GA on (locked) | [L1585](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1585) |
| `VectorizedResourceRequests` | 0.19 Beta on | [L1524](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1524) |
| `VisibilityOnDemand` | 0.6 Alpha off → 0.9 Beta on | [L1209](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1209) |
| `WaitForPodsReadyMaxNotReady` | 0.20 Alpha off | [L1629](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1629) |
| `WaitForPodsReadyUnscheduledTimeout` | 0.20 Alpha off | [L1217](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1217) |
| `WorkloadIdentifierAnnotations` | 0.18 Beta on | [L1445](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1445) |
| `WorkloadLevelWaitForPodsReady` | 0.20 Alpha off | [L1621](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1621) |
| `WorkloadPriorityClassDefaulting` | 0.18 Alpha off → 0.20 Beta on | [L1448](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1448) |
| `WorkloadPriorityClassWatchesWorkloads` | 0.21 Beta on | [L1685](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1685) |
| `WorkloadRequestUseMergePatch` | 0.14 Alpha off | [L1342](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1342) |
| `WorkloadValidateResourcesAreNonNegative` | 0.20 Beta on | [L1536](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1536) |
| `WorkloadValidateUniquePodSetUpdates` | 0.21 Beta on | [L1716](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1716) |
| `WorkloadValidationForPodSetMetadata` | 0.20 Beta on | [L1549](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go#L1549) |

#### Removed gates

`site/data/featuregates/removed_feature_list.yaml` keeps the history of removed gates. Its `to` field is usually the last Kueue version that has the gate. Setting a removed gate makes the manager fail at startup.[^site-data-featuregates-removed_feature_list.yaml]

The `to` field is not always the last version. Five gates have `to: "0.20"`, but the `v0.20.0` tag does not register them: `PropagateBatchJobLabelsToWorkload`, `MultiKueueWaitForWorkloadAdmitted`, `MultiKueueRedoAdmissionOnEvictionInWorker`, `SchedulerLongRequeueInterval` and `SchedulerTimestampPreemptionBuffer`. The `v0.19.0` tag registers them, so 0.19 is their last version. Run `git -C raw/kueue grep SchedulerLongRequeueInterval v0.20.0 -- pkg/features` to see it. The table below gives the real last version.

| Gate | Last stage before removal | Last version with the gate |
|---|---|---|
| `AdmissionCheckValidationRules`, `KeepQuotaForProvReqRetry` | Deprecated | 0.12 |
| `MultiplePreemptions`, `WorkloadResourceRequestsSummary` | GA | 0.13 |
| `QueueVisibility` | Deprecated | 0.14 |
| `ManagedJobsNamespaceSelector`, `ProvisioningACC` | GA | 0.15 |
| `ExposeFlavorsInLocalQueue` | Deprecated | 0.15 |
| `ConfigurableResourceTransformations` | GA | 0.16 |
| `FlavorFungibilityImplicitPreferenceDefault`, `TASProfileLeastFreeCapacity` | Deprecated | 0.16 |
| `LocalQueueDefaulting` | GA | not given (the entry has only `version: "0.17"`) |
| `LendingLimit`, `MultiKueueBatchJobWithManagedBy`, `SanitizePodSets` | GA | 0.18 |
| `DynamicResourceAllocation`, `DRAExtendedResources` | Deprecated (renamed to `KueueDRAIntegration*`) | 0.18 |
| `HierarchicalCohorts`, `ObjectRetentionPolicies`, `SkipFinalizersForPodsSuspendedByParent` | GA | 0.19 |
| `MultiKueueAllowInsecureKubeconfigs` | Deprecated | 0.19 |
| `MultiKueueRedoAdmissionOnEvictionInWorker`, `MultiKueueWaitForWorkloadAdmitted`, `PropagateBatchJobLabelsToWorkload` | GA | 0.19 (removed in 0.20; the list gives `to: "0.20"`) |
| `SchedulerLongRequeueInterval`, `SchedulerTimestampPreemptionBuffer` | Alpha | 0.19 (removed in 0.20; the list gives `to: "0.20"`) |
| `ManagedJobsNamespaceSelectorAlwaysRespected` | GA | 0.20 (removed in 0.21 by pr-17989) |
| `MultiKueueManagerQuotaAutomation` | Alpha | 0.20 (removed in 0.21 by pr-18382) |
| `TASReplaceNodeDueToNotReadyOverFixedTime` | Deprecated | 0.20 |
| `DeferRayServiceFinalizationForRedisCleanup` | Deprecated (off) | 0.21 (removed on main by PR #21198; the list gives `to: "0.21"`).[^pr-21198][^site-data-featuregates-removed_feature_list.yaml-354e] |

### Gate dependencies at the fixed commit

This table is at kueue@8b7997538. `defaultFeatureGateDependencies` lists 39 gates that require other gates. If a required gate is off while the dependent gate is on, the manager does not start.[^pkg-features-kube_features.go] The map leaves out GA TAS gates (`TASProfileMixed`, `TASHandleOverlappingFlavors`), because a locked GA gate cannot depend on the Beta `TopologyAwareScheduling`. Their code stays inactive when TAS is off.

| Gate | Requires |
|---|---|
| `AdmissionFairSharingAnchorAtQuotaReservation` | `AdmissionFairSharing` |
| `ConfigurablePreemptionLimits` | `ConfigurablePreemptions` |
| `DQOLocalCapacityProvider` | `DynamicQuotaOrchestration` |
| `DQOMultiKueueCapacityProvider` | `DynamicQuotaOrchestration`, `MultiKueue` |
| `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` | `ElasticJobsViaWorkloadSlices` |
| `ElasticJobsViaWorkloadSlicesForProvisioningRequests` | `ElasticJobsViaWorkloadSlices` |
| `ElasticJobsViaWorkloadSlicesForSparkApplication` | `ElasticJobsViaWorkloadSlices`, `SparkApplicationIntegration` |
| `ElasticJobsViaWorkloadSlicesWithTAS` | `ElasticJobsViaWorkloadSlices`, `TopologyAwareScheduling` |
| `FairSharingPreemptWithinClusterQueueFallback` | `FairSharingVerifyFinalTargets` |
| `FlavorFungibilityPreserveScanProgress` | `FlavorFungibility` |
| `KueueDRADeviceFeasibility` | `KueueDRAIntegration`, `TopologyAwareScheduling`, `TASNodeFeasibilityForAllLevels` |
| `KueueDRAExcludeDeviceClasses` | `KueueDRAIntegration` |
| `KueueDRAIntegrationConsumableCapacity` | `KueueDRAIntegration` |
| `KueueDRAIntegrationDeviceTaints` | `KueueDRADeviceFeasibility` |
| `KueueDRAIntegrationExtendedResource` | `KueueDRAIntegration` |
| `KueueDRAIntegrationPartitionableDevices` | `KueueDRAIntegration` |
| `KueueDRAIntegrationPrioritizedList` | `KueueDRAIntegration` |
| `MultiKueueRayInTreeAutoscaling` | `MultiKueue`, `ElasticJobsViaWorkloadSlices` (v0.20.1 to v0.21 also `SkipChildJobSuspension`; PR #20212 removed it on main) |
| `MultiKueueReuseClientConnectionConfigForWorkers` | `MultiKueue` |
| `SchedulerLibraryDeepIntegration` | `SchedulerLibraryIntegration` |
| `SchedulerLibraryIntegration` | `TopologyAwareScheduling` |
| `SchedulingEquivalenceHashingIgnorePodSetName` | `SchedulingEquivalenceHashing` |
| `TASBalancedPlacement` | `TopologyAwareScheduling` |
| `TASFailedNodeReplacement` | `TopologyAwareScheduling` |
| `TASFailedNodeReplacementFailFast` | `TopologyAwareScheduling`, `TASFailedNodeReplacement` |
| `TASGroupedPodSetSlicing` | `TopologyAwareScheduling` |
| `TASLeaderPodSetFeasibility` | `TopologyAwareScheduling` |
| `TASMultiLayerTopology` | `TopologyAwareScheduling` |
| `TASNodeFeasibilityForAllLevels` | `TopologyAwareScheduling` |
| `TASPartialSlices` | `TopologyAwareScheduling` |
| `TASRecomputeAssignmentWithinSchedulingCycle` | `TopologyAwareScheduling` |
| `TASRejectFalseUnconstrainedTopology` | `TopologyAwareScheduling` |
| `TASReplaceMultipleFailedNodes` | `TopologyAwareScheduling`, `TASFailedNodeReplacement` |
| `TASReplaceNodeOnNodeTaints` | `TopologyAwareScheduling` |
| `TASReplaceNodeOnPodTermination` | `TopologyAwareScheduling`, `TASFailedNodeReplacement` |
| `TASResidualPodAccounting` | `TopologyAwareScheduling` |
| `TASRespectNodeAffinityPreferred` | `TopologyAwareScheduling` |
| `TASTopologySpreading` | `TopologyAwareScheduling` |
| `UnadmittedWorkloadsExplicitStatus` | `UnadmittedWorkloadsObservability` |


## Registering a gate on a release branch

Kueue never sets an emulation version, so the effective version used by `featureSpecAtEmulationAndMinCompatVersion` is Kubernetes' `DefaultKubeBinaryVersion` (1.37 in the vendored `k8s.io/component-base` at kueue@272f3f31; it was 1.36 when this section was first written), **not** the Kueue version. `featureSpecAtEmulationAndMinCompatVersion` selects the highest spec at or below that version, so a spec written as `{0.20, Default: true, Beta}` is still selected on a release-0.19 build and the gate lands **enabled by default there too**. A cherry-pick that wants the gate off on the branch must therefore rewrite the spec as `{0.19, Default: false, Alpha}` rather than reuse the main spec. ([PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804))

Examples: `RayClusterHeadPodReady` is `{0.21, Beta, on}` on main and `{0.20, Alpha, off}` / `{0.19, Alpha, off}` in pr-17603 / pr-17604; `ClassicalPreemptionCandidateOrderCache` is `{0.21, Beta, on}` on main and Alpha/off in its 0.20/0.19 backports (pr-17295, pr-17296); `PodIntegrationVerifyRoleRequests` shipped Alpha/off in v0.20.2 / v0.19.9. Earlier: `SkipChildJobSuspension` is `{0.20, Alpha, off}` on main but its 0.19/0.18 backports (pr-16460, pr-16461) rewrite the introduction version to `0.19`; `KubeRayServiceUsingTopLevelSuspend` is `{0.21, Beta, on}` on main but shipped in v0.20.1 as Alpha/off[^pr-16460][^CHANGELOG-CHANGELOG-0.20.md]. Always read the gate stage from the branch you run, not from main.

Gate *dependencies* are also tracked differently per branch: `main` uses the `defaultFeatureGateDependencies` map in `pkg/features`, while release branches use `validateFeatureGateDependency` in `pkg/config/validation.go`. Both surface as a startup configuration error. ([PR #14804](https://github.com/kubernetes-sigs/kueue/pull/14804), [PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256))

**Alpha-enabled manifest (`manifests-alpha-enabled.yaml`, pr-18184, merged 2026-11-04; v0.20.5 / v0.19.12 changelog).** `config/alpha-enabled/kustomization.yaml` referenced only `../default`, so the alpha CRDs (`DynamicQuotaOrchestrator`, `CapacityProvider`, `PreemptionConfig`, in `config/components/crd/alpha`) were missing; it now includes `../components/crd/alpha`. Its `--feature-gates=AllAlpha=true` also crashed the manager on Kubernetes 1.37+, where `GenericWorkload` is Beta/off while its dependents (`WorkloadWithJob`, `CompositePodGroup`, `TopologyAwareWorkloadScheduling`, `PodGroupPreemptionPolicy`) are Alpha: `AllAlpha` enables only Alpha gates, so the dependency check failed at startup. The patch now sets compatible gates explicitly. Lesson: when a gate's stage differs from its dependents', `AllAlpha=true` is not a safe way to test all alpha features.

## `TASReplaceNodeDueToNotReadyOverFixedTime` removed (v0.21, pr-19806)

The gate (0.17 Beta on, 0.19 Deprecated off) no longer exists on main. Setting it in `featureGates` is now an error, so remove it before upgrading. See [topology-aware-scheduling](topology-aware-scheduling.md) for the resulting node-failure behaviour[^pr-19806].

**Docs stage corrections (pr-19990, 2026-11-30).** Site pages still called three Beta, default-on gates Alpha: `WorkloadPriorityClassDefaulting` (Beta/on since v0.20), `MultiKueueAdaptersForCustomJobs` (Beta/on since v0.15) and `TASMultiLayerTopology` (Beta/on since v0.19). The stage tables on this page are right; older docs wording is not[^pr-19990].


## Related pages

- [release-process](release-process.md) — when gates graduate.
- [configuration-api](configuration-api.md) — the `featureGates` field and the Configuration fields that gates control.
- [labels-and-annotations](labels-and-annotations.md) — labels and annotations that some gates control.
- [fair-sharing](fair-sharing.md), [topology-aware-scheduling](topology-aware-scheduling.md), [multikueue](multikueue.md), [elastic-jobs](elastic-jobs.md) — feature-area pages that reference their gates.

[^apis-kueue-v1beta2-multikueue_types.go]: [`apis/kueue/v1beta2/multikueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/multikueue_types.go)
[^pr-13063]: [PR #13063](https://github.com/kubernetes-sigs/kueue/pull/13063)
[^pr-16493]: [PR #16493](https://github.com/kubernetes-sigs/kueue/pull/16493)
[^pr-13719]: [PR #13719](https://github.com/kubernetes-sigs/kueue/pull/13719)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^issue-12927]: [issue #12927](https://github.com/kubernetes-sigs/kueue/issues/12927)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/features/kube_features.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go` L1056-L1078](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L1056-L1078)
[^pr-20212]: [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212)
[^pr-20963]: [PR #20963](https://github.com/kubernetes-sigs/kueue/pull/20963)
[^pr-18179]: [PR #18179](https://github.com/kubernetes-sigs/kueue/pull/18179)
[^pr-16460]: [PR #16460](https://github.com/kubernetes-sigs/kueue/pull/16460)
[^pr-19806]: [PR #19806](https://github.com/kubernetes-sigs/kueue/pull/19806)
[^pr-19990]: [PR #19990](https://github.com/kubernetes-sigs/kueue/pull/19990)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go` L772-L800](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/cmd/kueue/app/server.go#L772-L800)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go)
[^pkg-metrics-metrics.go]: [`pkg/metrics/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/metrics/metrics.go)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^pr-15001]: [PR #15001](https://github.com/kubernetes-sigs/kueue/pull/15001)
[^pr-17676]: [PR #17676](https://github.com/kubernetes-sigs/kueue/pull/17676)
[^pr-17781]: [PR #17781](https://github.com/kubernetes-sigs/kueue/pull/17781)
[^pr-19384]: [PR #19384](https://github.com/kubernetes-sigs/kueue/pull/19384)
[^pr-19358]: [PR #19358](https://github.com/kubernetes-sigs/kueue/pull/19358)
[^pr-17675]: [PR #17675](https://github.com/kubernetes-sigs/kueue/pull/17675)
[^pr-16080]: [PR #16080](https://github.com/kubernetes-sigs/kueue/pull/16080)
[^pr-17127]: [PR #17127](https://github.com/kubernetes-sigs/kueue/pull/17127)
[^pr-19009]: [PR #19009](https://github.com/kubernetes-sigs/kueue/pull/19009)
[^pr-18863]: [PR #18863](https://github.com/kubernetes-sigs/kueue/pull/18863)
[^pr-15263]: [PR #15263](https://github.com/kubernetes-sigs/kueue/pull/15263)
[^pr-15867]: [PR #15867](https://github.com/kubernetes-sigs/kueue/pull/15867)
[^pr-19868]: [PR #19868](https://github.com/kubernetes-sigs/kueue/pull/19868)
[^pr-20215]: [PR #20215](https://github.com/kubernetes-sigs/kueue/pull/20215)
[^pr-17636]: [PR #17636](https://github.com/kubernetes-sigs/kueue/pull/17636)
[^pr-16339]: [PR #16339](https://github.com/kubernetes-sigs/kueue/pull/16339)
[^pr-19177]: [PR #19177](https://github.com/kubernetes-sigs/kueue/pull/19177)
[^pr-21198]: [PR #21198](https://github.com/kubernetes-sigs/kueue/pull/21198)
[^site-data-featuregates-removed_feature_list.yaml-354e]: [`site/data/featuregates/removed_feature_list.yaml#L301-L310`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/site/data/featuregates/removed_feature_list.yaml#L301-L310)
[^site-data-featuregates-removed_feature_list.yaml-354e-L156]: [`site/data/featuregates/removed_feature_list.yaml#L156-L220`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/site/data/featuregates/removed_feature_list.yaml#L156-L220)
[^apis-config-v1beta2-configuration_types.go-354e]: [`apis/config/v1beta2/configuration_types.go#L114-L117`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/config/v1beta2/configuration_types.go#L114-L117)
[^pr-13116]: [PR #13116](https://github.com/kubernetes-sigs/kueue/pull/13116)
[^pr-13514]: [PR #13514](https://github.com/kubernetes-sigs/kueue/pull/13514)
[^pr-13497]: [PR #13497](https://github.com/kubernetes-sigs/kueue/pull/13497)
[^site-data-featuregates-removed_feature_list.yaml]: [`site/data/featuregates/removed_feature_list.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/site/data/featuregates/removed_feature_list.yaml)
[^pr-20919]: [PR #20919](https://github.com/kubernetes-sigs/kueue/pull/20919)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go` L95-L96](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/config/v1beta2/configuration_types.go#L95-L96)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go` L636-L665](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/clusterqueue_types.go#L636-L665)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go` L918-L933](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/workload_types.go#L918-L933)
[^pkg-controller-jobs-raycluster-common.go]: [`pkg/controller/jobs/raycluster/common.go` L86-L164](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/raycluster/common.go#L86-L164) (`effectiveWorkerCount`, `BuildPodSets`)
[^pkg-controller-jobs-job-job_controller.go]: [`pkg/controller/jobs/job/job_controller.go` L507-L511](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/job/job_controller.go#L507-L511)
[^pkg-controller-jobframework-reconciler.go-4813]: [`pkg/controller/jobframework/reconciler.go` L2387-L2419](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobframework/reconciler.go#L2387-L2419) (`prepareWorkloadSliceForScaleUp`)
[^pkg-controller-jobs-sparkapplication-sparkapplication_controller.go]: [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go` L255-L268](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L255-L268)
[^pr-16209]: [PR #16209](https://github.com/kubernetes-sigs/kueue/pull/16209)
[^pr-16884]: [PR #16884](https://github.com/kubernetes-sigs/kueue/pull/16884)
[^pr-16921]: [PR #16921](https://github.com/kubernetes-sigs/kueue/pull/16921)
[^pr-19250]: [PR #19250](https://github.com/kubernetes-sigs/kueue/pull/19250)
