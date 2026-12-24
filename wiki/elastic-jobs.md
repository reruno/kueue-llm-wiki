---
type: Feature
title: Elastic jobs
description: "Elastic jobs let an admitted job change its Pod count without suspension. With **WorkloadSlices** (KEP-77), a scale-down updates the admitted Workload in place, and a scale-up creates a replacement Workload that needs only the extra quota."
tags: [admission-and-scheduling]
sources:
  - id: pr-16921
    resource: https://github.com/kubernetes-sigs/kueue/pull/16921
  - id: pkg-controller-jobs-job-job_controller.go-L497
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_controller.go#L497
  - id: pkg-controller-jobframework-utils.go-L349
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go#L349
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16125
    resource: https://github.com/kubernetes-sigs/kueue/pull/16125
  - id: pr-16601
    resource: https://github.com/kubernetes-sigs/kueue/pull/16601
  - id: pr-16613
    resource: https://github.com/kubernetes-sigs/kueue/pull/16613
  - id: pr-16371
    resource: https://github.com/kubernetes-sigs/kueue/pull/16371
  - id: pr-16400
    resource: https://github.com/kubernetes-sigs/kueue/pull/16400
  - id: pr-16514
    resource: https://github.com/kubernetes-sigs/kueue/pull/16514
  - id: pr-16521
    resource: https://github.com/kubernetes-sigs/kueue/pull/16521
  - id: pr-16743
    resource: https://github.com/kubernetes-sigs/kueue/pull/16743
  - id: pr-16780
    resource: https://github.com/kubernetes-sigs/kueue/pull/16780
  - id: pr-16473
    resource: https://github.com/kubernetes-sigs/kueue/pull/16473
  - id: pr-16740
    resource: https://github.com/kubernetes-sigs/kueue/pull/16740
  - id: pr-16776
    resource: https://github.com/kubernetes-sigs/kueue/pull/16776
  - id: pr-13996
    resource: https://github.com/kubernetes-sigs/kueue/pull/13996
  - id: pr-12964
    resource: https://github.com/kubernetes-sigs/kueue/pull/12964
  - id: pr-12965
    resource: https://github.com/kubernetes-sigs/kueue/pull/12965
  - id: pr-12963
    resource: https://github.com/kubernetes-sigs/kueue/pull/12963
  - id: pr-14283
    resource: https://github.com/kubernetes-sigs/kueue/pull/14283
  - id: pr-15106
    resource: https://github.com/kubernetes-sigs/kueue/pull/15106
  - id: issue-16443
    resource: https://github.com/kubernetes-sigs/kueue/issues/16443
  - id: issue-16623
    resource: https://github.com/kubernetes-sigs/kueue/issues/16623
  - id: pr-17119
    resource: https://github.com/kubernetes-sigs/kueue/pull/17119
  - id: pr-17359
    resource: https://github.com/kubernetes-sigs/kueue/pull/17359
  - id: pr-16771
    resource: https://github.com/kubernetes-sigs/kueue/pull/16771
  - id: pr-16189
    resource: https://github.com/kubernetes-sigs/kueue/pull/16189
  - id: pr-17224
    resource: https://github.com/kubernetes-sigs/kueue/pull/17224
  - id: issue-15323
    resource: https://github.com/kubernetes-sigs/kueue/issues/15323
  - id: pr-17107
    resource: https://github.com/kubernetes-sigs/kueue/pull/17107
  - id: pr-17146
    resource: https://github.com/kubernetes-sigs/kueue/pull/17146
  - id: pr-16662
    resource: https://github.com/kubernetes-sigs/kueue/pull/16662
  - id: pr-17561
    resource: https://github.com/kubernetes-sigs/kueue/pull/17561
  - id: pr-17580
    resource: https://github.com/kubernetes-sigs/kueue/pull/17580
  - id: issue-16657
    resource: https://github.com/kubernetes-sigs/kueue/issues/16657
  - id: pr-17643
    resource: https://github.com/kubernetes-sigs/kueue/pull/17643
  - id: pr-17765
    resource: https://github.com/kubernetes-sigs/kueue/pull/17765
  - id: pr-17772
    resource: https://github.com/kubernetes-sigs/kueue/pull/17772
  - id: pr-16754
    resource: https://github.com/kubernetes-sigs/kueue/pull/16754
  - id: pr-17816
    resource: https://github.com/kubernetes-sigs/kueue/pull/17816
  - id: pr-17874
    resource: https://github.com/kubernetes-sigs/kueue/pull/17874
  - id: pr-17591
    resource: https://github.com/kubernetes-sigs/kueue/pull/17591
  - id: pr-17161
    resource: https://github.com/kubernetes-sigs/kueue/pull/17161
  - id: pr-17682
    resource: https://github.com/kubernetes-sigs/kueue/pull/17682
  - id: pr-17688
    resource: https://github.com/kubernetes-sigs/kueue/pull/17688
  - id: issue-14230
    resource: https://github.com/kubernetes-sigs/kueue/issues/14230
  - id: pr-17690
    resource: https://github.com/kubernetes-sigs/kueue/pull/17690
  - id: pr-17692
    resource: https://github.com/kubernetes-sigs/kueue/pull/17692
  - id: pr-17700
    resource: https://github.com/kubernetes-sigs/kueue/pull/17700
  - id: pr-17460
    resource: https://github.com/kubernetes-sigs/kueue/pull/17460
  - id: pkg-workloadslicing
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
  - id: pkg-controller-jobframework-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go
  - id: pkg-controller-jobs-job-job_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_controller.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18397
    resource: https://github.com/kubernetes-sigs/kueue/pull/18397
  - id: issue-18396
    resource: https://github.com/kubernetes-sigs/kueue/issues/18396
  - id: issue-17948
    resource: https://github.com/kubernetes-sigs/kueue/issues/17948
  - id: pr-18064
    resource: https://github.com/kubernetes-sigs/kueue/pull/18064
  - id: pr-18568
    resource: https://github.com/kubernetes-sigs/kueue/pull/18568
  - id: pr-18569
    resource: https://github.com/kubernetes-sigs/kueue/pull/18569
  - id: pr-18613
    resource: https://github.com/kubernetes-sigs/kueue/pull/18613
  - id: pkg-workloadslicing-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/manager.go
  - id: pr-16209
    resource: https://github.com/kubernetes-sigs/kueue/pull/16209
  - id: pr-16884
    resource: https://github.com/kubernetes-sigs/kueue/pull/16884
  - id: issue-16775
    resource: https://github.com/kubernetes-sigs/kueue/issues/16775
  - id: pr-15776
    resource: https://github.com/kubernetes-sigs/kueue/pull/15776
  - id: pr-15855
    resource: https://github.com/kubernetes-sigs/kueue/pull/15855
  - id: pr-15887
    resource: https://github.com/kubernetes-sigs/kueue/pull/15887
  - id: pr-16216
    resource: https://github.com/kubernetes-sigs/kueue/pull/16216
  - id: pr-16242
    resource: https://github.com/kubernetes-sigs/kueue/pull/16242
  - id: pr-16206
    resource: https://github.com/kubernetes-sigs/kueue/pull/16206
  - id: pr-16289
    resource: https://github.com/kubernetes-sigs/kueue/pull/16289
  - id: pr-15417
    resource: https://github.com/kubernetes-sigs/kueue/pull/15417
  - id: issue-15399
    resource: https://github.com/kubernetes-sigs/kueue/issues/15399
  - id: pr-15661
    resource: https://github.com/kubernetes-sigs/kueue/pull/15661
  - id: pr-15444
    resource: https://github.com/kubernetes-sigs/kueue/pull/15444
  - id: pr-16174
    resource: https://github.com/kubernetes-sigs/kueue/pull/16174
  - id: pr-15531
    resource: https://github.com/kubernetes-sigs/kueue/pull/15531
  - id: pr-15578
    resource: https://github.com/kubernetes-sigs/kueue/pull/15578
  - id: pr-15579
    resource: https://github.com/kubernetes-sigs/kueue/pull/15579
  - id: pr-15871
    resource: https://github.com/kubernetes-sigs/kueue/pull/15871
  - id: pr-16315
    resource: https://github.com/kubernetes-sigs/kueue/pull/16315
  - id: issue-13243
    resource: https://github.com/kubernetes-sigs/kueue/issues/13243
  - id: pkg-cache-scheduler-snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/snapshot.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pr-16466
    resource: https://github.com/kubernetes-sigs/kueue/pull/16466
  - id: pkg-controller-elasticjobs-elastic_job_ungater.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/elasticjobs/elastic_job_ungater.go
  - id: pkg-controller-jobs-raycluster-common.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/common.go
  - id: pr-18099
    resource: https://github.com/kubernetes-sigs/kueue/pull/18099
  - id: pr-19249
    resource: https://github.com/kubernetes-sigs/kueue/pull/19249
  - id: pr-20392
    resource: https://github.com/kubernetes-sigs/kueue/pull/20392
  - id: pkg-workloadslicing-workloadslicing.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go
  - id: pkg-controller-jobs-job-job_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_webhook.go
  - id: pr-19219
    resource: https://github.com/kubernetes-sigs/kueue/pull/19219
  - id: issue-19524
    resource: https://github.com/kubernetes-sigs/kueue/issues/19524
  - id: issue-20997
    resource: https://github.com/kubernetes-sigs/kueue/issues/20997
  - id: pkg-controller-jobframework-reconciler.go-probe
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L852
  - id: pkg-scheduler-scheduler.go-reducer
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1975
  - id: pkg-workloadslicing-workloadslicing.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workloadslicing/workloadslicing.go#L449
  - id: pr-13489
    resource: https://github.com/kubernetes-sigs/kueue/pull/13489
  - id: pr-19237
    resource: https://github.com/kubernetes-sigs/kueue/pull/19237
  - id: pkg-workload-podsetscounts.go-mincount-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workload/podsetscounts.go#L107-L139
  - id: issue-19351
    resource: https://github.com/kubernetes-sigs/kueue/issues/19351
  - id: issue-20372
    resource: https://github.com/kubernetes-sigs/kueue/issues/20372
  - id: pkg-workloadslicing-workloadslicing.go-prev-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workloadslicing/workloadslicing.go#L206-L228
  - id: issue-19944
    resource: https://github.com/kubernetes-sigs/kueue/issues/19944
  - id: issue-21092
    resource: https://github.com/kubernetes-sigs/kueue/issues/21092
  - id: pkg-controller-jobs-raycluster-raycluster_webhook.go-gate-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/raycluster/raycluster_webhook.go#L100-L200
  - id: pkg-controller-jobs-job-job_webhook.go-gate-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/job/job_webhook.go#L71-L76
  - id: pkg-controller-jobs-rayservice-rayservice_webhook.go-gate-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayservice/rayservice_webhook.go#L111-L116
  - id: pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go-gate-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go#L120
  - id: pkg-controller-jobframework-validation.go-gvks-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/validation.go#L74-L80
  - id: pkg-cache-scheduler-workload_slice_tracker.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/workload_slice_tracker.go#L38-L66
  - id: pkg-cache-scheduler-clusterqueue.go-slices-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go#L582-L633
  - id: apis-config-v1beta2-configuration_types.go-wfpr-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/config/v1beta2/configuration_types.go#L75-L81
  - id: pkg-controller-constants-constants.go-wfpr-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/constants/constants.go#L97-L101
  - id: apis-kueue-v1beta2-workload_types.go-wfpr-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/workload_types.go#L97-L103
  - id: pkg-workloadslicing-workloadslicing.go-cancel-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workloadslicing/workloadslicing.go#L409-L447
  - id: CHANGELOG-CHANGELOG-0.20.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md#L377-L422
  - id: CHANGELOG-CHANGELOG-0.19.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md#L256-L296
  - id: pkg-scheduler-scheduler.go-admit-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1307-L1328
  - id: pkg-scheduler-scheduler.go-mustgrow-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1955-L1959
  - id: pkg-scheduler-flavorassigner-tas_flavorassigner.go-prev-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L267-L278
  - id: pr-21462
    resource: https://github.com/kubernetes-sigs/kueue/pull/21462
  - id: pr-21464
    resource: https://github.com/kubernetes-sigs/kueue/pull/21464
  - id: pr-21176
    resource: https://github.com/kubernetes-sigs/kueue/pull/21176
  - id: pkg-controller-jobframework-workload_names.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/workload_names.go#L34-L124
  - id: pkg-scheduler-scheduler.go-admit-2e8a
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L1303-L1339
  - id: pkg-scheduler-scheduler.go-prepare-2e8a
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L1427-L1433
  - id: pkg-workloadslicing-workloadslicing.go-normalize-2e8a
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/workloadslicing/workloadslicing.go#L353-L460
  - id: pkg-controller-jobframework-workload_names.go-2e8a
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/controller/jobframework/workload_names.go#L57-L123
  - id: pkg-controller-elasticjobs-elastic_job_ungater.go-compat-2e8a
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/controller/elasticjobs/elastic_job_ungater.go#L253-L265
  - id: pkg-scheduler-scheduler.go-admit-e79c
    resource: https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/pkg/scheduler/scheduler.go#L1317-L1337
  - id: pkg-workloadslicing-workloadslicing.go-replaced-e79c
    resource: https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/pkg/workloadslicing/workloadslicing.go#L314-L452
generated: { by: kueue-llm-wiki/claude, at: "2026-12-24T09:33:29Z" }
x-code-commit: "e79c27d20973ccf21853e6f220e5789a8e42dab4"
---

# Elastic jobs

## Why this is hard

A vanilla Kueue [admission](admission.md) is binary: a Workload is either Admitted (quota reserved for its full size) or not. If a user wants to scale the underlying job — e.g. a RayCluster auto-scaling up, or a `batch/v1` Job changing its parallelism — there's no good path: evicting and re-admitting a whole training job to change its replica count is too disruptive.

WorkloadSlices (feature gate `ElasticJobsViaWorkloadSlices`) handle resizing without re-admission from scratch. A scale-down updates the admitted slice's counts in place and releases the freed quota. A scale-up creates a replacement slice for the full new size[^pkg-workloadslicing-manager.go]. The scheduler finishes the old slice after the quota reservation patch of the replacement succeeds. If the ClusterQueue has AdmissionChecks, the replacement is not `Admitted` yet at that time.[^pkg-scheduler-scheduler.go-admit-2e8a][^pkg-scheduler-scheduler.go-prepare-2e8a]

**Enablement is keyed off an annotation, not a label.** A managed Job opts into workload slicing via the `kueue.x-k8s.io/elastic-job` annotation (`workloadslicing.EnabledAnnotationKey`), and that annotation is **immutable** on an existing managed Job — the webhook (`validatedUpdateForEnabledWorkloadSlice` in `pkg/controller/jobframework/validation.go`) rejects adding/removing it with `apivalidation.FieldImmutableErrorMsg`. [PR #11342](https://github.com/kubernetes-sigs/kueue/pull/11342) fixed the validation to report the error against the correct field path `metadata.annotations[kueue.x-k8s.io/elastic-job]` (it previously pointed at `metadata.labels[...]`).

## Supported integrations

The job webhooks call `ValidateElasticJobAnnotation`. It rejects the `kueue.x-k8s.io/elastic-job: "true"` annotation for a kind that is not in `supportedElasticJobGVKs`. At the fixed commit, the list has `batch/v1` Job, RayCluster, RayJob, RayService and SparkApplication.[^pkg-controller-jobframework-validation.go] SparkApplication also needs the `ElasticJobsViaWorkloadSlicesForSparkApplication` gate (see [integration-spark](integration-spark.md)).

The webhooks of Job, RayCluster, RayService and SparkApplication add the `kueue.x-k8s.io/elastic-job` scheduling gate to the Pod templates of an elastic job. For SparkApplication, only the executor template gets the gate.[^pkg-controller-jobs-job-job_webhook.go]

History: the first implementation covered only RayCluster ([issue #10170](https://github.com/kubernetes-sigs/kueue/issues/10170)) and `batch/v1` Job parallelism changes ([issue #6161](https://github.com/kubernetes-sigs/kueue/issues/6161)). KEP-77 adoption was tracked under [issue #5528](https://github.com/kubernetes-sigs/kueue/issues/5528).

## Feature gates

| Gate | Stage and default | Depends on | Purpose |
|---|---|---|---|
| `ElasticJobsViaWorkloadSlices` | Alpha, off (v0.13); Beta, on (v0.18) | none | WorkloadSlices for jobs with the elastic annotation. |
| `ElasticJobsViaWorkloadSlicesWithTAS` | Alpha, off (v0.17) | `ElasticJobsViaWorkloadSlices`, `TopologyAwareScheduling` | Elastic jobs with TAS. |
| `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` | Alpha, off (v0.20) | none in the dependency table | The `partial` scale-up strategy. |
| `ElasticJobsViaWorkloadSlicesForProvisioningRequests` | Alpha, off (v0.20) | `ElasticJobsViaWorkloadSlices` | Incremental ProvisioningRequests for slices. |
| `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` | Alpha, off (v0.20) | `ElasticJobsViaWorkloadSlices` | A PodSet that had zero Pods can change its flavor. |
| `ElasticJobsViaWorkloadSlicesForSparkApplication` | Alpha, off (v0.21) | `ElasticJobsViaWorkloadSlices`, `SparkApplicationIntegration` | Elastic SparkApplication. |

The table shows the gates at the fixed commit.[^pkg-features-kube_features.go] `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` has no entry in the dependency table. Its webhook check requires `ElasticJobsViaWorkloadSlices` when the job sets the strategy annotation.[^pkg-controller-jobframework-validation.go]

## Annotations and constants

| Name | Where | Meaning |
|---|---|---|
| `kueue.x-k8s.io/elastic-job: "true"` | Job annotation, copied to each slice | The job opts in. `workloadslicing.Enabled` also needs the gate. The annotation is immutable on a managed job. |
| `kueue.x-k8s.io/elastic-job-scale-up-strategy` | Job annotation | `atomic` (default) or `partial`. Kueue validates it only with the partial scale-up gate. |
| `kueue.x-k8s.io/workload-slice-name` | Workload and Pod annotation | The name of the origin slice of the chain. Pods and ungate expectations use it, so it does not change when a slice is replaced. |
| `kueue.x-k8s.io/workload-slice-replacement-for` | Workload annotation | On a scale-up slice: the `namespace/name` key of the slice that it replaces. |
| `kueue.x-k8s.io/elastic-job` | Pod scheduling gate | Holds the Pods until the active slice is admitted. |
| `WorkloadSliceReplaced` | `Finished` condition reason on the old slice | Kueue finished the slice because a replacement holds a quota reservation. The scheduler sets it after the quota reservation patch of the replacement.[^pkg-scheduler-scheduler.go-admit-e79c] The job reconciler sets it in `normalizeActiveSlices` and `FinishReplacedWorkloadSlices`.[^pkg-workloadslicing-workloadslicing.go-replaced-e79c] With AdmissionChecks, the replacement can still wait for its checks. |
| `OutOfSync` | `Finished` condition reason | `normalizeActiveSlices` finished an extra slice that no other slice replaces. If a slice of the list replaces it, the reason is `WorkloadSliceReplaced` (see below). |

The constants are in `pkg/constants`, `apis/kueue/v1beta2` and `pkg/workloadslicing`.[^pkg-workloadslicing-workloadslicing.go][^pkg-controller-jobframework-reconciler.go]

## Scale-up and scale-down flow

The job reconciler calls `Manager.EnsureWorkloadSlices` for an elastic job. It lists the not-finished Workloads of the job, oldest first (ties broken by UID). It then selects one of these outcomes:[^pkg-workloadslicing-manager.go]

- No slice: the reconciler creates the first Workload. `prepareWorkloadSlice` sets `workload-slice-name` to the Workload's own name.
- An evicted slice still holds quota and no admitted replacement took over: that slice is returned, so the normal eviction path suspends the job first.
- More than one slice: `normalizeActiveSlices` keeps the latest slice with a quota reservation and at most one pending replacement of it. It finishes the others and returns one slice.[^pkg-workloadslicing-workloadslicing.go-normalize-2e8a] A finished slice gets `WorkloadSliceReplaced` if it has an entry in the `replacements` map (a slice that is not evicted has `workload-slice-replacement-for` set to it), else `OutOfSync`[^pkg-workloadslicing-workloadslicing.go-a3b8]. Exception: if the admitted slice has a pending partial-preemption request, `normalizeActiveSlices` deletes its pending replacement and keeps the admitted slice[^pkg-workloadslicing-workloadslicing.go-cancel-a3b8]. Before [PR #13489](https://github.com/kubernetes-sigs/kueue/pull/13489), the reason was always `OutOfSync`. This was a race with the scheduler: the scheduler reserves quota for the new slice, then `replaceOldWorkloadSlice` finishes the old slice. If `normalizeActiveSlices` ran between these two writes, it finished the old slice as `OutOfSync`. The MultiKueue workload reconciler keeps the remote objects only of a slice with `WorkloadSliceReplaced`, so it deleted the running remote Job during the handover[^pr-13489].
- The PodSet names changed: the slices are not compatible, and the reconciler uses the normal (non-slice) path.
- The slice has no quota reservation, or the change is a scale-down: `resizeExistingSlice` writes the new counts into the slice. A scale-down releases the freed quota at once.
- A scale-up of a slice with quota: the reconciler creates a new slice for the full new size. A partial-preemption request that is still pending defers the scale-up.

`ScaledDown` is true only if at least one PodSet shrinks and no PodSet grows. A change that shrinks one PodSet and grows another is a scale-up.[^pkg-workloadslicing-workloadslicing.go]

### Slice names use a 10-character hash (PR #21176)

A slice name is `<kind>-<job name>-<hash>`. `GetWorkloadNameForOwnerWithGVKAndGeneration` adds the Job generation as the `extra` input of the SHA-1 hash. When `extra` is not empty, `GenerateWorkloadNameWithExtra` uses `extraHashLength = 10` hex characters. Ordinary Workloads and Variant Workloads keep `hashLength = 5`. The prefix is truncated so that the full name stays within 63 characters (`ShortWorkloadNames`) or 253 characters.[^pkg-controller-jobframework-workload_names.go-354e] At kueue@2e8a48c0e, `generateWorkloadNameWithHash` truncates the prefix to `maxPrefixLength(hashLen)`. Thus, the truncated prefix of a long name depends on the hash length. The exported `GenerateWorkloadNamePrefix` does not exist; the private `workloadNamePrefix` builds the prefix.[^pkg-controller-jobframework-workload_names.go-2e8a]

Before PR #21176, slices also used 5 characters (20 bits). Two generations of one Job could get the same name. Example from issue #21171: generations 1 and 3 of one Job both hashed to `9cef2`. The reconciler then tried to create the scale-up slice with the name of the existing slice. `workload.Create` ignores `AlreadyExists`, because it expects an informer delay. No watch event came, and the scale-up stopped with no limit.[^pr-21176]

Slices made by v0.21 still have 5-character names. `MatchesWorkloadSliceName` accepts the 10-character name and the legacy 5-character name. The Job and Ray MultiKueue adapters use it in `needElasticJobSync`, so a scale-up that started before an upgrade still synchronizes. A `TODO(#21171)` marks the legacy match for removal after v0.21 is out of support.[^pkg-controller-jobframework-workload_names.go-354e][^pr-21176] PR #21462 backported the 10-character names to release-0.21, and PR #21464 to release-0.20.[^pr-21462][^pr-21464] Thus, "slices made by v0.21" above means slices from the 0.21 and 0.20 patch releases before these backports.

```mermaid
sequenceDiagram
  participant J as Job owner or autoscaler
  participant R as JobReconciler
  participant S as Scheduler
  participant U as ElasticJobUngater
  J->>R: Increase the replica count
  R->>R: EnsureWorkloadSlices returns no slice
  R->>R: ConstructWorkload and prepareWorkloadSlice
  Note over R: New slice: full size, replacement-for = old slice
  S->>S: ReplacedWorkloadSlice treats the old slice as a target
  S->>S: Reserve quota for the new slice
  S->>S: replaceWorkloadSlice finishes the old slice (WorkloadSliceReplaced)
  Note over S: AdmissionChecks can still be pending
  U->>U: Active slice is Admitted
  U->>U: Ungate gated Pods up to the admitted count
```

In the scheduler, `ReplacedWorkloadSlice` finds the replaced slice in the ClusterQueue snapshot. The scheduler releases its usage once in the cycle, so the new slice needs only the extra quota (see *Replacement accounting within one scheduling cycle*). The scheduler finishes the old slice only after the quota reservation patch of the new slice succeeds. The new slice is `Admitted` at that time only if all its AdmissionChecks are `Ready`.[^pkg-scheduler-scheduler.go-admit-2e8a][^pkg-scheduler-scheduler.go-prepare-2e8a]

The `ElasticJobUngater` reconciles a Workload and resolves the active slice of its chain with `FindActiveWorkload`. It ungates Pods only when that slice is elastic, `Admitted`, not finished and not evicted. It copies the annotations and node selectors of the admission checks onto each Pod before it removes the gate.[^pkg-controller-elasticjobs-elastic_job_ungater.go]

## Code map

| Code | Role |
| :--- | :--- |
| [`workloadslicing.Enabled`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L65) | Gate on and elastic annotation `"true"`. |
| [`Manager.EnsureWorkloadSlices`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/manager.go#L51) | Selects, resizes or normalizes the slices of a job. |
| [`Manager.resizeExistingSlice`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/manager.go#L126) | In-place update, or a signal to create a new slice. |
| [`normalizeActiveSlices`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L349) | Keeps the slice invariant when several slices exist. |
| [`FindNotFinishedWorkloads`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L239) | Lists the slices of a job through the owner index. |
| [`FindActiveWorkload`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L114) | Resolves a Workload key to the latest admitted slice of its chain. |
| [`FindLatestActiveWorkload`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L274) | The newest slice with quota that is not evicted. |
| [`prepareWorkloadSlice`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L2393) | Sets the elastic, slice-name and replacement-for annotations on a new slice. |
| [`prepareWorkloadSliceForScaleUp`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L2348) | Partial strategy: copies `minCount` forward and names the scale-up probe. |
| [`ReplacedWorkloadSlice`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L464) | Finds the replaced slice in the snapshot for the scheduler. |
| [`Scheduler.replaceWorkloadSlice`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go#L1680) | Finishes the old slice, records the event and the metric. |
| [`FinishReplacedWorkloadSlices`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go#L304) | The recovery path for prebuilt Workloads on MultiKueue workers. |
| [`elasticJobUngater.Reconcile`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/elasticjobs/elastic_job_ungater.go#L126) | Removes the elastic scheduling gate. |
| [`ValidateElasticJobAnnotation`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go#L155) | Webhook check of the supported kinds and the strategy annotation. |

## Scheduling gates as the vehicle

For elastic jobs, the webhook adds the `kueue.x-k8s.io/elastic-job` scheduling gate to the Pod templates: `batch/v1` Job, RayCluster (head and worker groups), RayService, and the SparkApplication executors.[^pkg-controller-jobs-job-job_webhook.go-gate-a3b8][^pkg-controller-jobs-raycluster-raycluster_webhook.go-gate-a3b8][^pkg-controller-jobs-rayservice-rayservice_webhook.go-gate-a3b8][^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go-gate-a3b8] Plain Pods are not a supported elastic kind: `ValidateElasticJobAnnotation` rejects the annotation on a Pod.[^pkg-controller-jobframework-validation.go-gvks-a3b8] The `elasticJobUngater` removes the gate from each Pod after admission. Gates can be removed per-Pod, so new Pods appearing during a scale-up can be independently gated and admitted. A `batch/v1` Job also uses `.spec.suspend` for its first admission. The gate does not replace it.

Bugs have clustered around gate removal edge cases:

- "Kueue sometimes does not inject scheduling gates for elastic jobs" ([issue #10167](https://github.com/kubernetes-sigs/kueue/issues/10167)).
- "Kueue does not remove the scheduling gate from Ray's redis-cleanup jobs" ([issue #8443](https://github.com/kubernetes-sigs/kueue/issues/8443)).
- "Kueue will say a workload is admitted if its scheduling gates are removed" — externally removing the gate confuses the accounting ([issue #9482](https://github.com/kubernetes-sigs/kueue/issues/9482)).
- Kubernetes 1.30 behavior change broke gate removal temporarily ([issue #2029](https://github.com/kubernetes-sigs/kueue/issues/2029)).

## WorkloadSlice replacement correctness (v0.18)

Scale-up replaces the old admitted slice with a new, larger one. Two ordering/sorting bugs here caused **quota leaks**, both fixed in v0.18:

- **Admit-first, finish-old-after** ([PR #11195](https://github.com/kubernetes-sigs/kueue/pull/11195), fixes #9015). The scheduler previously finished the old slice *before* the new slice's admission was confirmed. Admission is asynchronous, so if it then failed, the old slice was already `Finished` while the new one was not admitted — the job kept running unsuspended with no admitted slice holding quota. `replaceOldWorkloadSlice` now runs **inside `admit`'s success path** (after `PatchAdmissionStatus`). See [scheduler-internals](scheduler-internals.md). (Later the single-use `replaceOldWorkloadSlice` wrapper was inlined; source: pr-16521.md, backports pr-16541, pr-16542. At the fixed commit, `admit` calls `s.replaceWorkloadSlice(ctx, oldWorkloadSlice.WorkloadInfo.ClusterQueue, e.Obj, oldWorkloadSlice.WorkloadInfo.Obj.DeepCopy())` after `patchWorkloadAdmission` succeeds, only when `ElasticJobsViaWorkloadSlices` is on. A cleanup failure is only logged and does not roll back the admission.[^pkg-scheduler-scheduler.go-admit-a3b8] The patch writes the quota reservation; it sets `Admitted` only when all AdmissionChecks are `Ready`.[^pkg-scheduler-scheduler.go-prepare-2e8a]) Residual window: if the *finish* of the old slice fails after the new one reserves quota, both slices keep their quota reservation until the job reconciler's `EnsureWorkloadSlices` finishes the old one on the next reconcile. Since [PR #18397](https://github.com/kubernetes-sigs/kueue/pull/18397), the cache charges only the covering slice of a chain for slices without TAS: the larger one, or the newer one at equal usage. Thus the usage is not counted two times (see *The cache charges one slice per chain during replacement*). The cache charges both slices (the sum) for TAS slices, for slices that each charge more of some resource, and when `ElasticJobsViaWorkloadSlices` is off. This over-counting can cause brief excessive preemptions, but it never over-commits.[^pkg-cache-scheduler-workload_slice_tracker.go-a3b8][^pkg-cache-scheduler-clusterqueue.go-slices-a3b8]

- **Sort comparator antisymmetry** ([PR #11198](https://github.com/kubernetes-sigs/kueue/pull/11198), fixes [issue #11166](https://github.com/kubernetes-sigs/kueue/issues/11166)). The `slices.SortFunc` comparator inside `FindNotFinishedWorkloads` had a one-sided tiebreaker on the `WorkloadSliceReplacementFor` annotation: when two slices had **equal `CreationTimestamp`** and neither replaced the other, `cmp(a,b)==1` *and* `cmp(b,a)==1`, violating the strict-weak-ordering contract `slices.SortFunc` requires. The undefined ordering made `EnsureWorkloadSlices` swap old/new and **finish the wrong slice**, leaking quota. The fix adds the symmetric reverse check and returns `0` for the neutral case. Repro: a `v1→v2→v3` chain where `v2` is finished but `v1` is not, so `FindNotFinishedWorkloads` returns `[v1, v3]` and `v3` points to `v2` (not `v1`). At the fixed commit, `sortAndFilterNotFinishedWorkloads` no longer reads the annotation: it sorts by `CreationTimestamp` and breaks ties by UID.[^pkg-workloadslicing-workloadslicing.go]

- **Duplicate replacement slices under rapid scaling** ([PR #11327](https://github.com/kubernetes-sigs/kueue/pull/11327), surfaced during beta stress testing). Rapidly scaling an elastic Job could leave duplicate replacement slices admitted indefinitely, leaking/reserving quota. The old two-active-slice `case 2` handling in `pkg/workloadslicing/workloadslicing.go` was replaced by a generic `normalizeActiveSlices()`. At kueue@2e8a48c0e, it keeps **at most one** non-evicted slice with a quota reservation: the latest one that no other slice with a quota reservation replaces. It also keeps **at most one** non-evicted replacement without a quota reservation that directly replaces that slice. If no non-evicted slice has a quota reservation, it keeps the newest non-evicted slice. It finishes all other slices, also the **evicted** ones. The function checks `HasQuotaReservation`, not `Admitted`: the AdmissionChecks of the kept slice can still be pending. The code comments say "admitted".[^pkg-workloadslicing-workloadslicing.go-normalize-2e8a] The default reason is `WorkloadFinishedReasonOutOfSync`, message "The workload slice is out of sync with its parent job" — so their quota is released. At the fixed commit, the reason is `WorkloadSliceReplaced` when a slice that is not evicted replaces the finished slice (see *Scale-up and scale-down flow*)[^pkg-workloadslicing-workloadslicing.go-a3b8]. Note: "latest-admitted" (LA) selection deliberately *excludes* evicted workloads to preserve the preemption flow, and the slice DAG is **not necessarily linear** (forked replacements are possible).

## Interaction with TAS

Elastic + [topology-aware-scheduling](topology-aware-scheduling.md) is genuinely complex: a scale-up needs to add replicas to the same topology domain. "Job controller with TAS and ElasticJobsViaWorkloadSlices should scale up an elastic job with TAS unconstrained topology" ([issue #9341](https://github.com/kubernetes-sigs/kueue/issues/9341)) captures the bridge work.

## Interaction with gang scheduling

Elastic is almost the opposite of [gang-scheduling](gang-scheduling.md)'s all-or-nothing: one says "partial is fine, add/remove on the fly," the other says "evict if any Pod isn't ready." Integrations must pick one. `waitForPodsReady` is a cluster-wide setting of the Kueue Configuration, not a ClusterQueue setting.[^apis-config-v1beta2-configuration_types.go-wfpr-a3b8] With the `WorkloadLevelWaitForPodsReady` gate (Alpha, off, v0.20), a job can set its own timeouts with the `kueue.x-k8s.io/wait-for-pods-ready` annotation, and a Workload with `spec.waitForPodsReady`.[^pkg-controller-constants-constants.go-wfpr-a3b8][^apis-kueue-v1beta2-workload_types.go-wfpr-a3b8] Using both elastic scaling and `waitForPodsReady` for the same job is nonsensical for training jobs but reasonable for services-on-Kueue patterns.

## Documentation gap

Elastic Jobs documentation has lagged the implementation ([issue #6349](https://github.com/kubernetes-sigs/kueue/issues/6349) — Document the feature of Elastic Jobs / Workloads).

## `PodSet.minCount` may be zero

The OpenAPI `Minimum` for `PodSet.minCount` was 1 while `PodSet.count` already allowed 0, so the combination `count=0, minCount=0` — needed for partial scale-up of elastic workload slices — was rejected. [PR #14720](https://github.com/kubernetes-sigs/kueue/pull/14720) (fixes [issue #14719](https://github.com/kubernetes-sigs/kueue/issues/14719)) lowers the minimum to **0** in both `v1beta1` and `v1beta2`; the CEL rule `minCount <= count` is unchanged, as is all scheduler and controller behaviour. CRDs and Helm charts were regenerated.

## The ungater counts admitted pods, not PodSet pods

The elastic-job ungater used to ungate `podSet.count` Pods. [PR #14835](https://github.com/kubernetes-sigs/kueue/pull/14835) makes it read the count from **`status.admission.podSetAssignments[].count`** instead, so it never ungates more Pods than the admission actually granted. This matters once partial scale-up exists, where `admission.count` can be lower than `podSet.count`; it also fixes accounting after a scale-down. Workloads with no admission data, or with an unset count, fall back safely. Scale-down coverage was added in [PR #14897](https://github.com/kubernetes-sigs/kueue/pull/14897) / [PR #14899](https://github.com/kubernetes-sigs/kueue/pull/14899) / [PR #14900](https://github.com/kubernetes-sigs/kueue/pull/14900) ([issue #14896](https://github.com/kubernetes-sigs/kueue/issues/14896)).

## Partial scale-up (Alpha)

[PR #14909](https://github.com/kubernetes-sigs/kueue/pull/14909) (part of #12100) adds the Alpha, off-by-default gate **`ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`** plus two annotation constants:

- `kueue.x-k8s.io/elastic-job` — marks a Job as elastic (existing).
- `kueue.x-k8s.io/elastic-job-scale-up-strategy` — `atomic` (default) or `partial`.

When the gate is on, the annotation is `partial`, and the RayCluster worker group sets `minReplicas`, `BuildPodSets` sets the worker PodSet's `MinCount` to the effective minimum worker count. With the gate off there is no behaviour change.

End-to-end coverage for partial scale-up was added on main and release-0.20 with a real KubeRay operator: `test/e2e/.../extended/kuberay_partial_scaleup_test.go` checks that a RayCluster, RayJob and RayService scale-up above free quota is admitted partially and finished opportunistically once quota frees up[^pr-16189][^pr-17224] (fixes [issue #15323](https://github.com/kubernetes-sigs/kueue/issues/15323); tests only). **Correction (2026-12-09)**: this page said that partial scale-up for `batch/v1` Jobs is a later Beta goal. That is out of date. [PR #16921](https://github.com/kubernetes-sigs/kueue/pull/16921) (merged 2026-11-02) added it. When `ElasticPartialScaleUpEnabled` is true, the Job integration sets the PodSet `minCount` to the Pod count of the Job[^pr-16921][^pkg-controller-jobs-job-job_controller.go-L497]. The helper is true when the partial scale-up gate is on, the Job is elastic, and the scale-up strategy annotation is `partial`[^pkg-controller-jobframework-utils.go-L349]. SparkApplication also uses this helper for dynamic allocation.

> **Superseded detail.** The `minReplicas` requirement above no longer holds: since [Partial scale-up: the baseline/target model](#partial-scale-up-the-baselinetarget-model) (pr-16209), `BuildPodSets` bootstraps a worker group's `MinCount` to its own `Replicas` whenever the partial annotation is set, and `MinReplicas` is not consulted at all[^pr-16209]. Since pr-16884 (backports pr-17366/0.20, pr-17367/0.19; shipped in v0.20.3 / v0.19.10 per the CHANGELOGs) that "own count" is `effectiveWorkerCount`, i.e. `Replicas` clamped to `[minReplicas, maxReplicas]`, not the raw `Replicas`; see [integration-rayjob](integration-rayjob.md)[^pr-16884].

## MultiKueue rejects an autoscaling elastic RayCluster

An elastic RayCluster (`ElasticJobsViaWorkloadSlices`) dispatched through [multikueue](multikueue.md) with `enableInTreeAutoscaling` set is now **rejected at admission** ([PR #14061](https://github.com/kubernetes-sigs/kueue/pull/14061), original #13244). Previously it was accepted and then deleted immediately after admission, because the autoscaler sidecar was accounted for inconsistently between the manager and the worker cluster.

## TAS interaction: the leader keeps its placement

Resizing an elastic Workload with a leader/workers PodSet group no longer recomputes the leader's `TopologyAssignment` — see [topology-aware-scheduling: Elastic workloads: the leader's assignment is preserved](topology-aware-scheduling.md#elastic-workloads-the-leaders-assignment-is-preserved) ([PR #14064](https://github.com/kubernetes-sigs/kueue/pull/14064), [PR #14076](https://github.com/kubernetes-sigs/kueue/pull/14076)). This now also covers workers scaling up **from zero**, which used to re-place the running leader[^pr-16776][^issue-16775]. It also fixes a scheduler panic when workers scale to the leader's count, because roles are inferred by count[^pr-16740]. Both shipped in v0.19.8 / v0.20.1.

Formerly open gap: a fully reclaimed elastic Workload could switch [resource-flavor](resource-flavor.md) when re-admitted at count zero ([issue #14792](https://github.com/kubernetes-sigs/kueue/issues/14792)). Fixed, see [Zero-count PodSets and flavor selection](#zero-count-podsets-and-flavor-selection).

## Partial scale-up: the baseline/target model

Applies to multi-PodSet elastic jobs (RayCluster worker groups, RayJob) with the Alpha `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` gate and the `partial` scale-up strategy. The replacement slice's `spec.podSets[i]` carries `count` = **target** (what the job now asks for) and `minCount` = **baseline** (the count the job last ran at), so each PodSet's admissible range is `[baseline, target]`.

- **Progress is required once per Workload, not once per PodSet.** Originally the controller set `minCount = granted + 1` on every growing PodSet, forcing every group to grow in the same admission. That blocked scale-up when one group had no room, sent spare capacity to the wrong group, and could stop an evicted job from being re-admitted at its old size. `minCount` is now the granted count itself, and `PodSetReducer.Reduce` takes a `mustGrow` flag that rejects the all-at-baseline assignment. The check runs **after** the give-back phase (with independently constrained flavors the ordered shrink often only fits once everything is at baseline). PR #15776 applied it while the replaced slice held quota, so classic `PartialAdmission` (user-authored `minCount`) is unaffected[^pr-15776]. At the fixed commit, the check applies only when the replaced slice is admitted (see the next item).[^pkg-scheduler-scheduler.go-mustgrow-a3b8]
- **`mustGrow` only when the predecessor is actually admitted.** The old code used `mustGrow := replaceableWorkloadSlice != nil`. If the predecessor held reserved quota but was still waiting on an AdmissionCheck (no replicas running), growth beyond `minCount` was demanded even when quota could not fit it, stalling the scale-up. Now the replacement may first be admitted at `minCount`; the larger target stays in `count` for later scale-up[^pr-15855]. `PodSetReducer` was later simplified: the `R` type parameter and the `refine` field were removed, and `giveBack` itself reports whether counts grew above the admitted baseline[^pr-15887].
- **`minCount` is copied forward, never ratcheted.** `prepareWorkloadSliceForScaleUp` copies the predecessor's *recorded* `minCount` verbatim, so it traces back to the chain's origin. Before, each step recomputed it from the predecessor's live grant, so a later quota shrink below the most recent grant (even to a level the job had already run at) left the probe pending. The scheduler's `effectiveReducerPodSets` swaps the live granted count in as the reducer baseline for the single `mustGrow` check, without mutating the persisted `MinCount`[^pr-16209].
- **PodSets are matched by name, not position.** Reordering worker groups used to swap minima between groups (RayCluster `analytics`/`serving` example) and adding a PodSet could panic or break the scale-up-probe naming chain. A matched PodSet inherits the predecessor's `minCount`; a new PodSet keeps its initialised `minCount`[^pr-16216][^pr-16242]. A helper `PreviousAdmittedPodSetCounts` in `pkg/workloadslicing` extracts the previous counts[^pr-16206].
- **`minCount` is capped at the PodSet's own `count`.** If one group shrinks while another grows in the same update, the copied-forward `minCount` could exceed `count`, giving the reducer a negative shrink budget and leaving the scale-up pending[^pr-16289].
- **Eviction mid scale-up needs no special code.** An evicted slice whose probe sibling is still pending: `normalizeActiveSlices` finishes only the evicted slice and keeps the probe as an ordinary pending replacement. Once the predecessor is gone, `mustGrow` no longer applies and the probe can be admitted at its own `minCount` floor. Known gap (covered by an integration spec): if ClusterQueue quota shrinks below what the job held before eviction, the probe stays pending until quota is restored to at least that floor[^pr-15417][^issue-15399].

## Evicted slices drain before quota is released

An elastic Job with a pending scale-up slice used to lose its reservation when preempted while its Pods still ran, so a higher-priority Job could be admitted before the victim stopped (with TAS on or off). The evicted slice is now returned to the Job reconciler while it still holds quota, unless an **admitted, non-evicted** replacement has taken over; the normal eviction path then suspends the Job and waits for it to become inactive before clearing the reservation. A replacement that only has quota reserved (waiting on admission checks) does not count as having taken over[^pr-15661] (backported to release-0.19 in [PR #15667](https://github.com/kubernetes-sigs/kueue/pull/15667)/[PR #15700](https://github.com/kubernetes-sigs/kueue/pull/15700)).

## Zero-count PodSets and flavor selection

With `count = 0` every request is scaled to zero, so every flavor "fits" and the first flavor in the ClusterQueue wins by position. Its `nodeLabels` are then stamped into the Job's pod template at unsuspend, and elastic Jobs never re-suspend, so a later scale-up can never be admitted elsewhere. This happens when an elastic Job is created at `parallelism: 0` as well as after a full drain. The fix probes each flavor against **one pod** of the PodSet (potential capacity, not currently available quota; the probe never enters the request map, so accounted usage stays zero) and skips flavors that cannot hold a single pod. If no flavor passes, assignment falls back to the old behaviour with a warning event, so workloads with only zero-count PodSets are still admitted. It does not repair an already-stuck Job because the damage is in the pod template[^pr-15444] (fixes [issue #14792](https://github.com/kubernetes-sigs/kueue/issues/14792); backports [PR #16078](https://github.com/kubernetes-sigs/kueue/pull/16078), [PR #16079](https://github.com/kubernetes-sigs/kueue/pull/16079)). A related TAS fix covers mixed groups containing zero-count PodSets[^pr-16174].

## Pod tracking and TAS across slices

- The tracker controller follows only the **active** WorkloadSlice; before, pod tracking could follow a finished or deleted origin slice[^pr-15531].
- With TAS, Pod annotations keep pointing at the **origin** slice. The topology ungater now resolves the latest active slice before reading its admission and records ungating expectations under the stable origin name; previously grown Pods stayed gated or reconcile reported `pending ungate operations`[^pr-15578] (backport [PR #15693](https://github.com/kubernetes-sigs/kueue/pull/15693)/[PR #15706](https://github.com/kubernetes-sigs/kueue/pull/15706)).
- Growing an elastic TAS Workload (e.g. 2 to 4 one-CPU Pods on a 4-CPU node) was classified as needing preemption because the snapshot already charged the old slice and elastic placement counted it again. The replaced slice's TAS usage is temporarily removed during placement, then the snapshot is restored[^pr-15579] (backports [PR #15586](https://github.com/kubernetes-sigs/kueue/pull/15586)/[PR #15634](https://github.com/kubernetes-sigs/kueue/pull/15634)).

## MultiKueue and elastic slices

- An evicted, quota-less scale-up slice was always treated as "scale-up in progress", so reconciliation returned before deleting its remote Workload and job. Evicted slices are now excluded from that shortcut so the normal no-quota-reservation path removes the remote objects[^pr-15871] (backports [PR #16178](https://github.com/kubernetes-sigs/kueue/pull/16178), [PR #16179](https://github.com/kubernetes-sigs/kueue/pull/16179)).
- For an autoscaling **RayJob** on a worker cluster, the live replica counts sit in the child RayCluster that KubeRay creates. MultiKueue now queues the manager Workload directly from child RayCluster events instead of waiting for KubeRay to mirror the change into `RayJob.status`. KubeRay copies the origin/prebuilt-workload markers onto the child; after the remote job is repointed to a replacement slice the child's marker is stale (names the finished origin), so the handler resolves it through the slice chain (index from pr-14703) and queues the **currently admitted** slice[^pr-16315][^issue-13243]. See [multikueue](multikueue.md).

## Replacement accounting within one scheduling cycle

Main #16125 (fixes [issue #16118](https://github.com/kubernetes-sigs/kueue/issues/16118), [issue #16119](https://github.com/kubernetes-sigs/kueue/issues/16119); backports pr-16601.md/0.20 and pr-16613.md/0.19; shipped v0.20.1 / v0.19.8). Before it, resizing an elastic job could let the scheduler admit *other* Workloads beyond a Cohort's quota in the same cycle. With `ElasticJobsViaWorkloadSlicesWithTAS`, the replaced slice's topology usage also deferred other Workloads to the next cycle. Now, within the cycle, the old slice's usage is **released exactly once** (`Snapshot.ReleaseWorkloadUsage`; since pr-17460 the cycle-local `released` set lives on the `ClusterQueueSnapshot`, not on `Snapshot`; source: raw/kueue/pkg/cache/scheduler/clusterqueue_snapshot.go) and the replacement is booked in full. Fair-sharing ranking still uses only the incremental request. The released slice stays in its ClusterQueue for replacement and fork detection. Simulated remove/add calls skip its usage, and a preemptor that selects it gains no capacity and keeps looking for other victims. With the TAS gate off, quota moves to the replacement but the old topology usage stays counted, because those Pods are still running[^pr-16125][^pkg-cache-scheduler-snapshot.go]. Details: [topology-aware-scheduling: Elastic (workload-slice) TAS fixes](topology-aware-scheduling.md#elastic-workload-slice-tas-fixes).

Follow-up for TAS preemption[^pr-17460] (backports [PR #17792](https://github.com/kubernetes-sigs/kueue/pull/17792)/0.20, [PR #17797](https://github.com/kubernetes-sigs/kueue/pull/17797)/0.19; shipped in v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8]): `Assignment.FindTopologyAssignments` now removes the predecessor slice's TAS usage exactly once, guarded by a same-UID check. Details on [topology-aware-scheduling](topology-aware-scheduling.md).

## Partial scale-up: a shrinking PodSet's minimum is capped at its new target

The baseline/target model above swaps the predecessor's **live grant** in as the reducer's `MinCount` (`effectiveReducerPodSets` in `pkg/scheduler/scheduler.go`). Example: a RayCluster slice was admitted with 1 head, 4 `workers-a` and 2 `workers-b` (quota 7). In one update `workers-a` shrinks to 1 and `workers-b` grows to 6 (target 8). The replacement capped `workers-a.minCount` at 1 correctly, but scheduling overwrote it with the old grant of 4. The minimum then exceeded the target, the reducer got a negative shrink budget, and the replacement stayed pending although a 7-Pod allocation (1 + 1 + 5) fits. Now `MinCount = min(old grant, new Count)`, matched by PodSet name. This only applies when `mustGrow` is set, i.e. the predecessor is **admitted**[^pr-16371][^pkg-scheduler-scheduler.go]. It shipped in v0.20.1 via backport #16892. It is not needed on 0.19, which lacks partial replica scale-up[^CHANGELOG-CHANGELOG-0.20.md][^pr-16371].

## Quota freed by a shrinking PodSet is visible to PodSets checked before it

Source: pr-16662.md (fixes issue-16657.md); backports pr-17561 (0.20) and pr-17580 (0.19). Shipped in **v0.20.3** (#17561) and **v0.19.10** (#17580)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. This needs only `ElasticJobsViaWorkloadSlices`; it is not specific to partial scale-up.

For a replacement slice, `FlavorAssigner.AssignFlavors` (`pkg/scheduler/flavorassigner/flavorassigner.go`) checks PodSet groups one at a time in `spec.podSets` order. The quota usage it checks against holds only replacement **deltas** (new request minus old request). A shrinking PodSet's negative delta was recorded by `Assignment.append` only after that PodSet had been visited. So when a growing PodSet came first, it was checked before the freed quota was credited.

Example (issue-16657.md): a ClusterQueue with `pods: 7` and an elastic RayCluster with head 1, then `workers-b: 2`, then `workers-a: 4`. Changing to `workers-b: 5`, `workers-a: 1` keeps the total at 7, but the replacement stayed pending with `couldn't assign flavors to pod set workers-b: insufficient unused quota for pods in flavor default, 3 more needed`. With the worker groups listed in the other order it was admitted. For a RayCluster, PodSet order is the worker-group order in the user's spec. This shape is typical of the Ray autoscaler on a full ClusterQueue: a scale-up waits for quota, then an idle group is scaled down to make room.

Fix[^pkg-scheduler-flavorassigner-flavorassigner.go]:

- `groupShrinkingQuotaDeltas(podSets)` compares each PodSet with the replaced slice's `TotalRequests` (matched by PodSet name) and sums `new - old` per `(old flavor, resource)`. It keeps only **negative** sums. It returns nil when the gate is off or there is no replaced slice. With `ElasticJobsViaWorkloadSlicesFlavorChangeFromZero` on, PodSets whose replaced count was 0 are skipped.
- Before the group loop, every group's shrinking deltas are summed into `unvisitedShrinkingUsage`. When a group is visited, its own delta is subtracted from that sum, because `findFlavorForPodSets` and `Assignment.append` already account for it directly. `findFlavorForPodSets`, including the zero-count probe fallback, then receives a **clone** of `assignment.Usage.Quota.Assigned` with the remaining pre-credit added.
- The pre-credit is speculative and never stored as assignment usage. The order of `groupedRequests.InOrder`, `Assignment.PodSets` and `FlavorScanState.TriedFlavors` is unchanged, so callers that index by PodSet order are unaffected.

The release-0.19 backport adapts the usage field and aligns `groupShrinkingQuotaDeltas` with that branch's `Assignment.findOldPodSetRequest`[^pr-17580].

## Flavor change for a PodSet that had zero Pods (`ElasticJobsViaWorkloadSlicesFlavorChangeFromZero`, Alpha)

A replacement slice must keep each PodSet's ResourceFlavor, so that a PodSet is never split across flavors. Kueue also gives a `count: 0` PodSet a flavor (see *Zero-count PodSets and flavor selection*). Together these pin an autoscaling workload to the flavor picked while the PodSet was empty. Example: a RayCluster worker group with `minReplicas: 0` in a ClusterQueue with `[reserved, flex]` flavors. Every scale-up was rejected on `flex` with `could not assign flex flavor since the original workload is assigned: reserved`, even with `reserved` out of quota, and the Workload stayed Pending. With the gate on, the flavor-consistency check in `flavorassigner.go` is skipped for a PodSet whose replaced slice has `Count == 0`. No Pods run on the old flavor, and the old requests are zero, so the usage delta stays correct. PodSets with running Pods keep the old behaviour. With `ElasticJobsViaWorkloadSlicesWithTAS`, `getPreviousTopologyAssignment` returns the stored topology assignment of the replaced PodSet. It has no zero-count or gate check. For a zero-count PodSet, that assignment has no Pods to keep, so TAS places the new Pods on the new flavor.[^pkg-scheduler-flavorassigner-tas_flavorassigner.go-prev-a3b8] The gate is Alpha/off in v0.20 and depends on `ElasticJobsViaWorkloadSlices`. The maintainer suggested it could become the default after integration tests are added[^pr-16400][^pkg-features-kube_features.go] (shipped v0.20.0).

Fixed by pr-16466 (backports pr-17107/0.20 and pr-17146/0.19, both merged; **correction (2026-10-21)**: earlier text said pr-17107 was still open): with the one-pod probe, an admission **retry** could make a zero-count PodSet resume the flavor scan *after* the suitable flavor it had chosen. It then fell back to a flavor with no capacity, and the later 0 to 1 scale-up stayed pending (issue-16443.md). The CHANGELOG lists the fix ("Kueue now selects a suitable flavor across retries") under v0.20.2 (#17107) / v0.19.9 (#17146) in the CHANGELOG at kueue@3bbb8cce4, releases cut after this snapshot[^issue-16443][^pr-16466][^pr-17107][^pr-17146][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. See [scheduler-internals](scheduler-internals.md) for the flavor-assigner side.

## ProvisioningRequest-backed elastic Pods get every admission-check annotation

With `ElasticJobsViaWorkloadSlicesForProvisioningRequests`, the elastic ungater stamps annotations on each gated Pod before removing the `kueue.x-k8s.io/elastic-job` scheduling gate. It used to stamp only `autoscaling.x-k8s.io/consume-provisioning-request` and relied on `autoscaling.x-k8s.io/provisioning-class-name` arriving through the job template. Pods created **before** the template was stamped, such as those of the first ProvisioningRequest-backed slice in a chain (e.g. a 0 to 1 GPU scale-up after a head-only slice), got the consume annotation without the class. GKE's provisioning-request mutator treats such a Pod as `queued-provisioning.gke.io`. It injects the immutable node selector `autoscaling.gke.io/provisioning-request=<id>` plus the `cloud.google.com/gke-queued` toleration. For `best-effort-atomic-scale-up.autoscaling.x-k8s.io` no node ever carries that label, and the cluster autoscaler ignores consume-annotated Pods for ordinary scale-up (`IgnoredInScaleUp`), so the Pod is Unschedulable forever. `admissionUpdateForPodSet` (`pkg/controller/elasticjobs/elastic_job_ungater.go`) now copies **every** annotation, and every node-selector entry, from the admission checks' `PodSetUpdates` for that PodSet. Conflicting values across updates are an error. `podAdmissionCompatible` compares only the consume annotation among the annotations, and also each node-selector entry; a stale class annotation from the template is overwritten[^pkg-controller-elasticjobs-elastic_job_ungater.go-compat-2e8a][^pr-16514][^pkg-controller-elasticjobs-elastic_job_ungater.go] (backport [PR #16543](https://github.com/kubernetes-sigs/kueue/pull/16543), shipped v0.20.1). See [provisioning-request](provisioning-request.md).

## A replaced slice keeps ProvisioningRequests whose booking is still live

Source: pr-17119.md; backport pr-17359/0.20, shipped in **v0.20.3** (#17359; source: CHANGELOG-0.20.md); not in the v0.19.10 CHANGELOG; gate `ElasticJobsViaWorkloadSlicesForProvisioningRequests` (Alpha, off, v0.20; depends on `ElasticJobsViaWorkloadSlices`).

Pods ungated by a slice stay bound to that slice's ProvisioningRequest through `autoscaling.x-k8s.io/consume-provisioning-request` (see the previous section). When a further scale-up replaced the slice, the provisioning controller deleted its requests at once, while the nodes they had triggered were still booting. The cluster autoscaler ignores Pods bound to a request that no longer exists (`MissingProvisioningRequest` / `IgnoredInScaleUp`), so those Pods stayed `Pending` until the job was deleted or the annotations removed. This was seen on GKE with KubeRay elastic RayClusters, where the Ray autoscaler stepping a GPU group one replica at a time replaced the slice every 20 to 70 s, and Pods waited 14 to 31 minutes per episode.

Now `determineProvisioningRequestsToKeep` (`pkg/controller/admissionchecks/provisioning/controller.go`) keeps, for a Workload finished as `WorkloadSliceReplaced`, the requests with a **live booking**: `Provisioned` and not `Failed`, `BookingExpired` or `CapacityRevoked` (`hasLiveBooking`). All other requests are deleted as before. The controller already owns ProvisioningRequests, so the status update that ends the booking (for example `BookingExpired` / `CapacityBookingConsumed` once the Pod lands) triggers the reconcile that deletes the request. Requests are kept only when all three hold:

- the slice is replaced (`workloadslicing.IsReplaced`);
- the replaced slice was **Admitted**. It keeps `Admitted=True` after `Finished/WorkloadSliceReplaced`, and the guard relies on that;
- `workloadslicing.IsEnabledForProvisioningRequests(wl)` (the gate).

The reason is that the next slice's request is sized as an increment over the last **admitted** slice. Keeping the booking of a slice replaced before admission (for example while another check was pending), or with the gate off (requests are not incremental), would book the same capacity twice. Other `Finished` reasons and eviction are unchanged. Detaching Pods from a request that ends after admission (stock-out, `BookingExpired`) is not part of this fix. See [provisioning-request](provisioning-request.md).

## TAS ungating after a scale-down keeps rank order

With `ElasticJobsViaWorkloadSlicesWithTAS`, Pods above the new count of a scaled-down elastic Workload have no domain in the truncated assignment. The topology ungater used to drop rank-based ordering for the whole PodSet then, and could ungate those Pods into lower ranks' domains. It now lends free domain capacity in ascending rank order[^pr-16771] (backports [PR #17339](https://github.com/kubernetes-sigs/kueue/pull/17339)/0.20, [PR #17341](https://github.com/kubernetes-sigs/kueue/pull/17341)/0.19; shipped in v0.20.3 / v0.19.10 per the CHANGELOGs). Details: [topology-aware-scheduling: Rank-based ungating (topology ungater)](topology-aware-scheduling.md#rank-based-ungating-topology-ungater).

After a scale-down, the topology ungater also trims the topology assignment. Since [PR #19237](https://github.com/kubernetes-sigs/kueue/pull/19237), a PodSet with a slice topology request releases each whole slice that no remaining Pod uses. This needs ranked Pods. A partly used slice stays reserved[^pr-19237]. Details: [topology-aware-scheduling: Elastic shrink releases whole unused slices](topology-aware-scheduling.md#elastic-shrink-releases-whole-unused-slices-pr-19237-fixes-issue-18371).

## PodsReady while a scale-up slice is pending

With `waitForPodsReady`, a scale-up could get the **admitted** slice evicted with `PodsReadyTimeout` while the replacement slice waited for quota. The eviction suspended the job, e.g. deleting the head of a RayCluster a user was working on. Three fixes work together. All were merged on main and backported to release-0.20 and release-0.19. The backports shipped in v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8]. Details: [wait-for-pods-ready: Elastic jobs: PodsReady stays on the admitted slice](wait-for-pods-ready.md#elastic-jobs-podsready-stays-on-the-admitted-slice).

- **Which slice gets the condition**[^pr-17643] (backports [PR #17765](https://github.com/kubernetes-sigs/kueue/pull/17765)/0.20, [PR #17772](https://github.com/kubernetes-sigs/kueue/pull/17772)/0.19). During a scale-up the job reconciler's selected Workload is the pending replacement slice, and it wrote `PodsReady` there. The admitted slice, where the workload controller runs the timeout, kept a stale `PodsReady=False`. Now `podsReadyWorkload` (`pkg/controller/jobframework/reconciler.go`) redirects the condition to `workloadslicing.FindLatestAdmittedWorkload(ctx, c, wl, true)` (ConcurrentAdmission variants excluded) when slicing is enabled for the job and the selected Workload is not admitted. If no admitted slice exists, the condition stays on the selected Workload. The timeout still applies during a scale-up: if the Pods never become ready, the admitted slice is evicted as before. An earlier revision skipped the timeout while a replacement was pending; review reverted it because that removed PodsReady protection during scale-up.
- **Readiness counts only admitted capacity** (contract, `GenericJob.PodsReady` doc in `pkg/controller/jobframework/interface.go`). An elastic job's `PodsReady` must consider only the Pods admitted by the latest admitted slice and ignore the Pods of a pending scale-up, such as scheduling-gated ones. Otherwise the admitted slice still gets `PodsReady=False` and can be evicted.
- **batch/v1 Job**[^pr-16754] (backports [PR #17816](https://github.com/kubernetes-sigs/kueue/pull/17816)/0.20, [PR #17874](https://github.com/kubernetes-sigs/kueue/pull/17874)/0.19). `PodsReady` became `PodsReady(ctx, c, options ...PodsReadyOption)`. The reconciler passes `WithWorkload(wl)` with the slice chosen above, and `PodsReadyWorkload(options...)` reads it back. `Job.PodsReady` lowers its target from `podsCount()` (`min(parallelism, completions)`) to the granted `main` PodSet count (`workload.ExtractGrantedPodSetCounts`) when slicing is enabled and the passed Workload is admitted. The Job is ready when `succeeded + ready + len(uncountedTerminatedPods.succeeded) >= target`. Other integrations accept the option and ignore it.
- **RayCluster**: `PodsReady` checks only the head behind `RayClusterHeadPodReady`[^pr-17591]; see [integration-rayjob: RayCluster PodsReady uses the head Pod (`RayClusterHeadPodReady`)](integration-rayjob.md#raycluster-podsready-uses-the-head-pod-rayclusterheadpodready).

## Replacement slices get their own scheduling-equivalence class

Source: pr-17161.md (fixes issue-14230.md); backports pr-17682 (0.20) and pr-17688 (0.19), shipped in v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8].

With `SchedulingEquivalenceHashing` (Beta, on since v0.18), a `NoFit` or `PreemptionNoCandidates` result for one Workload moves every Workload with the same hash to inadmissible. A replacement slice needs only the quota beyond what its replaced slice holds, but the hashed shape contained only the total requests. Example from the PR: two replacements each request 8 CPU and 2 CPU are free. `new-1` replaces a slice holding 6 CPU, so it needs 2 and fits. `new-2` replaces a slice holding 2 CPU, so it needs 6 and does not fit. They shared a hash, so `new-2`'s failure could defer `new-1`.

`computeSchedulingHash` (`pkg/workload/workload.go`) now adds `shape["replacementFor"]`, set to the value of `kueue.x-k8s.io/workload-slice-replacement-for`, when `ElasticJobsViaWorkloadSlices` is on. The replaced slice's key is unique per job, so each replacement gets its own class. The constant `WorkloadSliceReplacementForAnnotation` moved to `pkg/constants` to avoid an import cycle.

**The PR description is out of date.** It (and the 0.19 backport's copy of it) says replacements return `SchedulingHashUnknown`. That revision was reverted before merge. `SchedulingHashUnknown` is also the "cannot compare" value for `FlavorScanState.MatchesSchedulingShape`, so with `FlavorFungibilityPreserveScanProgress` a second rescale made while the first replacement is pending would reuse the first replacement's flavor-scan progress. The merged code uses the `replacementFor` shape key[^pr-17161][^pkg-workload-workload.go]. See [scheduler-internals](scheduler-internals.md).

## Slice-maintenance code structure and metric

- `workloadslicing.Manager` (`pkg/workloadslicing/manager.go`) holds the shared dependencies: client, clock, recorder, custom labels, role tracker. It is initialised once as `JobReconciler.workloadSlices`, and `EnsureWorkloadSlices` is now its method. The selection, update, eviction and normalisation behaviour is unchanged[^pr-16780] (prerequisite for [PR #16778](https://github.com/kubernetes-sigs/kueue/pull/16778)).
- `kueue_replaced_workload_slices_total` was defined and documented but never registered, so it never appeared on `/metrics`. It is now registered[^pr-16743] (fixes [issue #16623](https://github.com/kubernetes-sigs/kueue/issues/16623); backports [PR #16763](https://github.com/kubernetes-sigs/kueue/pull/16763)/0.20, [PR #16856](https://github.com/kubernetes-sigs/kueue/pull/16856)/0.19; shipped v0.20.1 / v0.19.8). The scale-up still emits the `WorkloadSliceReplaced` event on the old slice ("Replaced to accommodate a workload ... due to workload slice aggregation"; source: issue-16623.md). See [metrics](metrics.md).
- MultiKueue workers: the scheduler reserves quota for the replacement and then finishes the old slice. If that finish failed (e.g. update conflict), the ordinary job reconciler recovered, but the **prebuilt-workload path** used on MultiKueue workers did not, so the old slice kept quota on the worker. `FinishReplacedWorkloadSlices` now runs during prebuilt job reconciliation. It finishes a slice when some replacement points to it via `replacement-for` and that replacement holds quota and is neither evicted nor finished[^pr-16473] (backport [PR #16772](https://github.com/kubernetes-sigs/kueue/pull/16772), shipped v0.20.1).
- One lookup for a slice chain: the private `listMatchingWorkloadSlices(ctx, c, namespace, sliceName, keep)` in `pkg/workloadslicing/workloadslicing.go` lists the chain through the slice-name index (`WorkloadSliceNameKey`) and filters it with a predicate (`slicesutil.Pick`). `FindLatestAdmittedWorkloadForSlice` keeps admitted, non-evicted slices, excludes finished ones unless `WithFinishedWorkloads()` is passed, and optionally excludes ConcurrentAdmission variants. `FinishReplacedWorkloadSlices` keeps the slices that are not finished. No behaviour change, release note NONE. The 0.19 backport keeps that branch's `excludeVariants bool` API and has a single caller, because `FinishReplacedWorkloadSlices` does not exist there[^pr-17690][^pr-17700] (0.20 backport [PR #17692](https://github.com/kubernetes-sigs/kueue/pull/17692)).
- RayCluster webhook message: an autoscaling RayCluster that is not elastic is rejected with `a kueue-managed job can use autoscaling only as an elastic job: enable the ElasticJobsViaWorkloadSlices feature gate and set the "kueue.x-k8s.io/elastic-job": "true" annotation`. The text is built from `workloadslicing.EnabledAnnotationKey`/`Value`[^pr-13996][^pkg-controller-jobs-raycluster-common.go] (reworded by [#16071](https://github.com/kubernetes-sigs/kueue/issues/16071)).

## Older fixes backported in this batch

| Fix (main PR) | Release note | Shipped |
|---|---|---|
| #12931 | Same-second slice misordering: with 3+ slices created in the same second, a correctly admitted slice could be finished | v0.18.3, v0.17.7 (pr-12964, pr-12965) |
| #12766 (0.17 pick titled as #12959) | Scaling a Job below its accumulated succeeded count could wedge the Workload reconciler and leak quota | v0.17.7 (pr-12963) |
| #14261 | Worker Pods could stay `SchedulingGated` for up to ~90 s after a rollover when the ungater requeued an already-finished slice | v0.18.5 (pr-14283) |
| #14703 | Elastic RayService Pods stuck gated on `kueue.x-k8s.io/elastic-job` after the origin slice was deleted (Pods and Workload with different owners) | v0.18.7 (pr-15106) |

(Versions from CHANGELOG-0.17/0.18.md.)

## Known open gaps

~~`SchedulingEquivalenceHashing` does not yet handle slice-replacement state ([issue #14230](https://github.com/kubernetes-sigs/kueue/issues/14230))~~. **Update (2026-10-28)**: fixed by pr-17161, and issue-14230 is closed; see *Replacement slices get their own scheduling-equivalence class*[^pr-17161][^issue-14230].

**Update (2026-10-21)**: three gaps listed here earlier are fixed. Cohort over-commit on slice replacement ([issue #16118](https://github.com/kubernetes-sigs/kueue/issues/16118)) and a replaced slice staying in the TAS snapshot ([issue #16119](https://github.com/kubernetes-sigs/kueue/issues/16119)) are fixed by #16125; see *Replacement accounting within one scheduling cycle*. The panic when an elastic TAS group scales workers 0 to 1 ([issue #16239](https://github.com/kubernetes-sigs/kueue/issues/16239)) is fixed by pr-16740[^pr-16125][^pr-16740].

## The cache charges one slice per chain during replacement (pr-18397)

During scale-up the scheduler cache used to charge the ClusterQueue for both the replacement slice and the slice it replaces, from the moment the replacement is assumed until the replaced slice's `Finished` update arrives, so usage could exceed what the job runs, even exceed quota, and the scheduler admitted and preempted against inflated usage (issue-18396). Now each chain is charged once[^pr-18397]:

- A chain is identified by namespace, controller and the `kueue.x-k8s.io/workload-slice-name` annotation (every slice carries it); a `workloadSliceTracker` in the cache keeps the slices. A slice covered by another slice of its chain is not charged.
- The larger of two slices covers the smaller one; at equal usage the newer covers the older (ordered by creation time). Equal usage in the same second, or slices that each charge more of some resource, all stay charged: a tie can over-charge but never under-charge.
- A replacement can shrink while it waits for quota (e.g. Spark driver lowers its executor target); the larger slice keeps covering it until it finishes, so a failed admission of the smaller one cannot leave the ClusterQueue over quota.
- TAS slices keep the old accounting (a newer slice may be placed on other nodes than the older slice's running Pods).
- The job UID label is not used for identity because `ConstructWorkload` omits it when the UID is not a valid label value. Slices without controller or slice name (as in `TestSchedule`) keep the old accounting. Gate `ElasticJobsViaWorkloadSlices` off charges both.

## Replacement Pod stuck behind a Terminating Pod

Issue-17948 (closed 2026-11-02): an elastic Job's replacement Pod stayed gated while the evicted Pod was stuck `Terminating` on an unreachable node. The first fix PR (pr-18099) was closed without merging. [PR #18530](https://github.com/kubernetes-sigs/kueue/pull/18530) proposes an ungater follow-up for stuck-deleting Pods. The behaviour on main is not confirmed in the code[^issue-17948][^pr-18099].

## Elastic SparkApplication and partial scale-up

Partial scale-up now also exists for SparkApplication, with `minCount = spec.dynamicAllocation.minExecutors` (superseded by pr-19250: `minCount` is now the initial executor count, so the first slice is all-or-nothing); see [integration-spark: Elastic SparkApplication (v0.21.0)](integration-spark.md#elastic-sparkapplication-v0210)[^pr-18064]. Elastic RayCluster, RayJob, RayService and SparkApplication reject required/preferred topology at creation when `ElasticJobsViaWorkloadSlicesWithTAS` is on[^pr-18568][^pr-18569][^pr-18613].

## Partial scale-up: a pending scale-up slice follows scale-down below `minCount` (pr-19249, fixes issue-19247)

With the `partial` strategy a pending scale-up slice (the probe after a partial admission, or a slice not admitted yet) copies `minCount` from the admitted slice. When the job scaled down below that value, `EnsureWorkloadSlices` applied the new count to the pending slice and the API server rejected the update (`minCount should be less or equal to count`); the job reconcile then failed on every retry, the admitted slice kept its quota and was not finished when the job completed. `CanReduceMinCountOnScaleDown` (`pkg/workload/podsetscounts.go`) is now also true for a scale-up slice that is **not admitted yet** — a Workload carrying `kueue.x-k8s.io/workload-slice-replacement-for`, with or without a quota reservation (a slice can hold a reservation while waiting for admission checks) — and `ApplyPodSetCounts` caps its `minCount` at the new count. The Workload webhook, the other caller, calls it only when the old Workload has a reservation, and now allows the same reduction for a reserved-but-unadmitted scale-up slice.

- The **initial** Workload keeps its `minCount` until admitted, so its first admission stays all-or-nothing (lowering it would let a 4 → 1 → 5 sequence admit partially, a KEP-12100 non-goal).
- A lowered `minCount` on a pending slice does not permit a smaller admission while the replaced slice is admitted: the scheduler still requires the replacement to grow past the replaced slice's grant.
- For RayCluster this is the path the KubeRay autoscaler takes when it lowers `replicas` on an idle cluster[^pr-19249].

A scheduler panic when an elastic group's leader scales up from zero while the workers keep or reduce their count is fixed in [topology-aware-scheduling: Elastic PodSet group: leader scaling up from zero no longer panics (pr-20392)](topology-aware-scheduling.md#elastic-podset-group-leader-scaling-up-from-zero-no-longer-panics-pr-20392)[^pr-20392].

## A suspended job starts on the admitted slice that a pending probe replaces (pr-19219, fixes issue-19524)

With the `partial` strategy, the job reconciler gets the pending scale-up probe as the Workload of the job, while the slice that the probe replaces holds the admission. Before pr-19219, a suspended job stayed suspended in this state, and the admitted slice held quota. Example: a slice is evicted, then admitted again partially, and Kueue creates a new probe for it.[^pr-19219][^issue-19524]

Now `reconcileSuspendedJob` first calls `admittedSliceReplacedByProbe`. When workload slicing is on for the job, the Workload has `kueue.x-k8s.io/workload-slice-replacement-for` and no quota reservation, and the latest active slice is the replaced slice, is admitted, and has no `deletionTimestamp`, the job starts on that slice. A slice that is being deleted never starts the job. In that case the job starts when the scheduler admits the probe.[^pkg-controller-jobframework-reconciler.go-probe] Gate: `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` (Alpha, off).

## Known limitation: a second scale-up over a reserved, unadmitted slice can over-commit quota (issue-20997)

`effectiveReducerPodSets` (`pkg/scheduler/scheduler.go`) uses the granted counts of the replaced slice as the floor of the reducer only when `mustGrow` is true. `mustGrow` is true only when the replaced slice is admitted.[^pkg-scheduler-scheduler.go-reducer]

Scenario: slice `B` replaces admitted slice `A1`. `B` reserves quota and waits for AdmissionChecks (`QuotaReserved=True`, `Admitted=False`). The scheduler finishes `A1`, but the Pods of `A1` keep running. The job scales up again, and slice `C` replaces `B`. When the scheduler schedules `C`, `B` is not admitted, so the floor is the stored `minCount` of `C`. With two or more PodSets, the reducer can move quota away from a PodSet that has running Pods. The issue example runs 9 Pods on 6 CPUs of quota. The expected fix uses the granted counts of a reserved replacement slice as the floor too.[^issue-20997]

## Known limitation: scale-down of an initial slice below `minCount` fails validation (issue-19351, issue-20372)

With `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp`, `ApplyPodSetCounts` lowers `minCount` on a scale-down only when `CanReduceMinCountOnScaleDown` is true. That is true for an admitted Workload or for a scale-up slice (it has the `WorkloadSliceReplacementForAnnotation`). The initial Workload keeps its `minCount` until it is admitted[^pkg-workload-podsetscounts.go-mincount-a3b8]. Thus, these cases give `count < minCount`, the Workload update fails validation ("minCount should be less or equal to count"), and the job stays suspended while the reconcile retries:

- An initial Workload that is not admitted yet, and the job scales down below `minCount`[^issue-19351].
- An initial slice that was evicted after it held quota, or that reserved quota but waits for admission checks. For the second case, the Workload webhook also allows a `minCount` reduction only when `CanReduceMinCountOnScaleDown` is true[^issue-20372].

In the other direction, a scale-up of a blocked initial Workload keeps the old `minCount`. Thus, the initial admission can be partial, although the design wants it all-or-nothing. The issue lists batch/Job, RayCluster, RayJob and RayService[^issue-19351]. [PR #20426](https://github.com/kubernetes-sigs/kueue/pull/20426) proposes a fix for the evicted and quota-reserved cases.

## Known limitation: a ProvisioningRequest asks for too few Pods after an evicted scale-up slice (issue-19944)

With `ElasticJobsViaWorkloadSlicesForProvisioningRequests`, the ProvisioningRequest of a scale-up slice asks only for the increment over the previous slice. `PreviousAdmittedPodSetCounts` gives that baseline from `PreviousAdmittedSlice`, which finds the latest admitted slice, finished slices included[^pkg-workloadslicing-workloadslicing.go-prev-a3b8]. When slice B replaces slice A, A finishes as replaced but keeps its `Admitted` condition. If B is then evicted, the eviction stops the job and deletes all Pods. When B reserves quota again, the baseline is still A. Example from the issue: A has 3 Pods, B has 5 Pods, and the new ProvisioningRequest of B asks for 2 Pods instead of 5[^issue-19944]. [PR #19945](https://github.com/kubernetes-sigs/kueue/pull/19945) proposes to give no baseline for a slice that was evicted.

## Known limitation: the RayJob webhook does not gate elastic templates (issue-21092)

With `ElasticJobsViaWorkloadSlices`, the RayCluster webhook adds `kueue.ElasticJobSchedulingGate` to the head and worker templates in `Default`, and `ValidateCreate` / `ValidateUpdate` reject an elastic spec without it. The RayService webhook adds the gate in `Default`, but it does not validate it. The RayJob webhook does neither under `spec.rayClusterSpec`[^issue-21092][^pkg-controller-jobs-raycluster-raycluster_webhook.go-gate-a3b8]. [PR #21097](https://github.com/kubernetes-sigs/kueue/pull/21097) proposes shared helpers for the three webhooks. See [integration-rayjob](integration-rayjob.md).

## Related pages

- [workload](workload.md) — gets sliced when elastic.
- [admission](admission.md) — per-slice.
- [integration-rayjob](integration-rayjob.md) — primary elastic consumer.
- [integration-spark](integration-spark.md) — elastic SparkApplication.
- [integration-batchjob](integration-batchjob.md) — elastic `batch/v1` Job.
- [gang-scheduling](gang-scheduling.md) — the anti-pattern.
- [topology-aware-scheduling](topology-aware-scheduling.md) — elastic TAS placement and slice accounting.
- [provisioning-request](provisioning-request.md) — ProvisioningRequest-backed elastic slices.
- [multikueue](multikueue.md) — elastic slices on worker clusters.
- [metrics](metrics.md) — `kueue_replaced_workload_slices_total`.
- [wait-for-pods-ready](wait-for-pods-ready.md) — which slice carries `PodsReady` during a scale-up.
- [scheduler-internals](scheduler-internals.md) — scheduling-equivalence hash and flavor assignment.

[^pkg-workloadslicing-manager.go]: [`pkg/workloadslicing/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/manager.go)
[^pr-21176]: [PR #21176](https://github.com/kubernetes-sigs/kueue/pull/21176)
[^pr-21462]: [PR #21462](https://github.com/kubernetes-sigs/kueue/pull/21462)
[^pr-21464]: [PR #21464](https://github.com/kubernetes-sigs/kueue/pull/21464)
[^pkg-controller-jobframework-workload_names.go-354e]: [`pkg/controller/jobframework/workload_names.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/workload_names.go#L34-L124)
[^pr-16189]: [PR #16189](https://github.com/kubernetes-sigs/kueue/pull/16189)
[^pr-17224]: [PR #17224](https://github.com/kubernetes-sigs/kueue/pull/17224)
[^pr-16209]: [PR #16209](https://github.com/kubernetes-sigs/kueue/pull/16209)
[^pr-16884]: [PR #16884](https://github.com/kubernetes-sigs/kueue/pull/16884)
[^pr-16776]: [PR #16776](https://github.com/kubernetes-sigs/kueue/pull/16776)
[^issue-16775]: [issue #16775](https://github.com/kubernetes-sigs/kueue/issues/16775)
[^pr-16740]: [PR #16740](https://github.com/kubernetes-sigs/kueue/pull/16740)
[^pr-15776]: [PR #15776](https://github.com/kubernetes-sigs/kueue/pull/15776)
[^pr-15855]: [PR #15855](https://github.com/kubernetes-sigs/kueue/pull/15855)
[^pr-15887]: [PR #15887](https://github.com/kubernetes-sigs/kueue/pull/15887)
[^pr-16216]: [PR #16216](https://github.com/kubernetes-sigs/kueue/pull/16216)
[^pr-16242]: [PR #16242](https://github.com/kubernetes-sigs/kueue/pull/16242)
[^pr-16206]: [PR #16206](https://github.com/kubernetes-sigs/kueue/pull/16206)
[^pr-16289]: [PR #16289](https://github.com/kubernetes-sigs/kueue/pull/16289)
[^pr-15417]: [PR #15417](https://github.com/kubernetes-sigs/kueue/pull/15417)
[^issue-15399]: [issue #15399](https://github.com/kubernetes-sigs/kueue/issues/15399)
[^pr-15661]: [PR #15661](https://github.com/kubernetes-sigs/kueue/pull/15661)
[^pr-15444]: [PR #15444](https://github.com/kubernetes-sigs/kueue/pull/15444)
[^pr-16174]: [PR #16174](https://github.com/kubernetes-sigs/kueue/pull/16174)
[^pr-15531]: [PR #15531](https://github.com/kubernetes-sigs/kueue/pull/15531)
[^pr-15578]: [PR #15578](https://github.com/kubernetes-sigs/kueue/pull/15578)
[^pr-15579]: [PR #15579](https://github.com/kubernetes-sigs/kueue/pull/15579)
[^pr-15871]: [PR #15871](https://github.com/kubernetes-sigs/kueue/pull/15871)
[^pr-16315]: [PR #16315](https://github.com/kubernetes-sigs/kueue/pull/16315)
[^issue-13243]: [issue #13243](https://github.com/kubernetes-sigs/kueue/issues/13243)
[^pr-16125]: [PR #16125](https://github.com/kubernetes-sigs/kueue/pull/16125)
[^pkg-cache-scheduler-snapshot.go]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/snapshot.go)
[^pr-17460]: [PR #17460](https://github.com/kubernetes-sigs/kueue/pull/17460)
[^pr-16371]: [PR #16371](https://github.com/kubernetes-sigs/kueue/pull/16371)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go)
[^pr-17580]: [PR #17580](https://github.com/kubernetes-sigs/kueue/pull/17580)
[^pr-16400]: [PR #16400](https://github.com/kubernetes-sigs/kueue/pull/16400)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^issue-16443]: [issue #16443](https://github.com/kubernetes-sigs/kueue/issues/16443)
[^pr-16466]: [PR #16466](https://github.com/kubernetes-sigs/kueue/pull/16466)
[^pr-17107]: [PR #17107](https://github.com/kubernetes-sigs/kueue/pull/17107)
[^pr-17146]: [PR #17146](https://github.com/kubernetes-sigs/kueue/pull/17146)
[^pr-16514]: [PR #16514](https://github.com/kubernetes-sigs/kueue/pull/16514)
[^pkg-controller-elasticjobs-elastic_job_ungater.go]: [`pkg/controller/elasticjobs/elastic_job_ungater.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/elasticjobs/elastic_job_ungater.go)
[^pr-16771]: [PR #16771](https://github.com/kubernetes-sigs/kueue/pull/16771)
[^pr-17643]: [PR #17643](https://github.com/kubernetes-sigs/kueue/pull/17643)
[^pr-16754]: [PR #16754](https://github.com/kubernetes-sigs/kueue/pull/16754)
[^pr-17591]: [PR #17591](https://github.com/kubernetes-sigs/kueue/pull/17591)
[^pr-17161]: [PR #17161](https://github.com/kubernetes-sigs/kueue/pull/17161)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go)
[^pr-16780]: [PR #16780](https://github.com/kubernetes-sigs/kueue/pull/16780)
[^pr-16743]: [PR #16743](https://github.com/kubernetes-sigs/kueue/pull/16743)
[^pr-16473]: [PR #16473](https://github.com/kubernetes-sigs/kueue/pull/16473)
[^pr-17690]: [PR #17690](https://github.com/kubernetes-sigs/kueue/pull/17690)
[^pr-17700]: [PR #17700](https://github.com/kubernetes-sigs/kueue/pull/17700)
[^pr-13996]: [PR #13996](https://github.com/kubernetes-sigs/kueue/pull/13996)
[^pkg-controller-jobs-raycluster-common.go]: [`pkg/controller/jobs/raycluster/common.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/common.go)
[^issue-14230]: [issue #14230](https://github.com/kubernetes-sigs/kueue/issues/14230)
[^pr-18397]: [PR #18397](https://github.com/kubernetes-sigs/kueue/pull/18397)
[^issue-17948]: [issue #17948](https://github.com/kubernetes-sigs/kueue/issues/17948)
[^pr-18099]: [PR #18099](https://github.com/kubernetes-sigs/kueue/pull/18099)
[^pr-18064]: [PR #18064](https://github.com/kubernetes-sigs/kueue/pull/18064)
[^pr-18568]: [PR #18568](https://github.com/kubernetes-sigs/kueue/pull/18568)
[^pr-18569]: [PR #18569](https://github.com/kubernetes-sigs/kueue/pull/18569)
[^pr-18613]: [PR #18613](https://github.com/kubernetes-sigs/kueue/pull/18613)
[^pr-19249]: [PR #19249](https://github.com/kubernetes-sigs/kueue/pull/19249)
[^pr-20392]: [PR #20392](https://github.com/kubernetes-sigs/kueue/pull/20392)
[^pkg-workloadslicing-workloadslicing.go]: [`pkg/workloadslicing/workloadslicing.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workloadslicing/workloadslicing.go)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/validation.go)
[^pkg-controller-jobs-job-job_webhook.go]: [`pkg/controller/jobs/job/job_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_webhook.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pr-16921]: [PR #16921](https://github.com/kubernetes-sigs/kueue/pull/16921)
[^pkg-controller-jobs-job-job_controller.go-L497]: [`pkg/controller/jobs/job/job_controller.go#L497`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/job/job_controller.go#L497)
[^pkg-controller-jobframework-utils.go-L349]: [`pkg/controller/jobframework/utils.go#L349`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/utils.go#L349)
[^pr-19219]: [PR #19219](https://github.com/kubernetes-sigs/kueue/pull/19219)
[^issue-19524]: [Issue #19524](https://github.com/kubernetes-sigs/kueue/issues/19524)
[^issue-20997]: [Issue #20997](https://github.com/kubernetes-sigs/kueue/issues/20997)
[^pkg-controller-jobframework-reconciler.go-probe]: [`pkg/controller/jobframework/reconciler.go#L852`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L852)
[^pkg-scheduler-scheduler.go-reducer]: [`pkg/scheduler/scheduler.go#L1975`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1975)
[^pkg-workloadslicing-workloadslicing.go-a3b8]: [`pkg/workloadslicing/workloadslicing.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workloadslicing/workloadslicing.go#L449)
[^pr-13489]: [PR #13489](https://github.com/kubernetes-sigs/kueue/pull/13489)
[^pr-19237]: [PR #19237](https://github.com/kubernetes-sigs/kueue/pull/19237)
[^pkg-workload-podsetscounts.go-mincount-a3b8]: [`pkg/workload/podsetscounts.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workload/podsetscounts.go#L107-L139)
[^issue-19351]: [Issue #19351](https://github.com/kubernetes-sigs/kueue/issues/19351)
[^issue-20372]: [Issue #20372](https://github.com/kubernetes-sigs/kueue/issues/20372)
[^pkg-workloadslicing-workloadslicing.go-prev-a3b8]: [`pkg/workloadslicing/workloadslicing.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workloadslicing/workloadslicing.go#L206-L228)
[^issue-19944]: [Issue #19944](https://github.com/kubernetes-sigs/kueue/issues/19944)
[^issue-21092]: [Issue #21092](https://github.com/kubernetes-sigs/kueue/issues/21092)
[^pkg-controller-jobs-raycluster-raycluster_webhook.go-gate-a3b8]: [`pkg/controller/jobs/raycluster/raycluster_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/raycluster/raycluster_webhook.go#L100-L200)
[^pkg-controller-jobs-job-job_webhook.go-gate-a3b8]: [`pkg/controller/jobs/job/job_webhook.go#L71-L76`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/job/job_webhook.go#L71-L76)
[^pkg-controller-jobs-rayservice-rayservice_webhook.go-gate-a3b8]: [`pkg/controller/jobs/rayservice/rayservice_webhook.go#L111-L116`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayservice/rayservice_webhook.go#L111-L116)
[^pkg-controller-jobs-sparkapplication-sparkapplication_webhook.go-gate-a3b8]: [`pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go#L120`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/sparkapplication/sparkapplication_webhook.go#L120)
[^pkg-controller-jobframework-validation.go-gvks-a3b8]: [`pkg/controller/jobframework/validation.go#L74-L80`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/validation.go#L74-L80)
[^pkg-cache-scheduler-workload_slice_tracker.go-a3b8]: [`pkg/cache/scheduler/workload_slice_tracker.go#L38-L66`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/workload_slice_tracker.go#L38-L66)
[^pkg-cache-scheduler-clusterqueue.go-slices-a3b8]: [`pkg/cache/scheduler/clusterqueue.go#L582-L633`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go#L582-L633)
[^apis-config-v1beta2-configuration_types.go-wfpr-a3b8]: [`apis/config/v1beta2/configuration_types.go#L75-L81`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/config/v1beta2/configuration_types.go#L75-L81)
[^pkg-controller-constants-constants.go-wfpr-a3b8]: [`pkg/controller/constants/constants.go#L97-L101`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/constants/constants.go#L97-L101)
[^apis-kueue-v1beta2-workload_types.go-wfpr-a3b8]: [`apis/kueue/v1beta2/workload_types.go#L97-L103`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/workload_types.go#L97-L103)
[^pkg-workloadslicing-workloadslicing.go-cancel-a3b8]: [`pkg/workloadslicing/workloadslicing.go#L409-L447`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workloadslicing/workloadslicing.go#L409-L447)
[^CHANGELOG-CHANGELOG-0.20.md-a3b8]: [`CHANGELOG/CHANGELOG-0.20.md`, v0.20.4](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md#L377-L422)
[^CHANGELOG-CHANGELOG-0.19.md-a3b8]: [`CHANGELOG/CHANGELOG-0.19.md`, v0.19.11](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md#L256-L296)
[^pkg-scheduler-scheduler.go-admit-a3b8]: [`pkg/scheduler/scheduler.go#L1307-L1328`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1307-L1328)
[^pkg-scheduler-scheduler.go-mustgrow-a3b8]: [`pkg/scheduler/scheduler.go#L1955-L1959`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1955-L1959)
[^pkg-scheduler-flavorassigner-tas_flavorassigner.go-prev-a3b8]: [`pkg/scheduler/flavorassigner/tas_flavorassigner.go#L267-L278`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L267-L278)
[^pkg-scheduler-scheduler.go-admit-2e8a]: [`pkg/scheduler/scheduler.go#L1303-L1339`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L1303-L1339)
[^pkg-scheduler-scheduler.go-prepare-2e8a]: [`pkg/scheduler/scheduler.go#L1427-L1433`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L1427-L1433)
[^pkg-workloadslicing-workloadslicing.go-normalize-2e8a]: [`pkg/workloadslicing/workloadslicing.go#L353-L460`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/workloadslicing/workloadslicing.go#L353-L460)
[^pkg-controller-jobframework-workload_names.go-2e8a]: [`pkg/controller/jobframework/workload_names.go#L57-L123`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/controller/jobframework/workload_names.go#L57-L123)
[^pkg-controller-elasticjobs-elastic_job_ungater.go-compat-2e8a]: [`pkg/controller/elasticjobs/elastic_job_ungater.go#L253-L265`](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/controller/elasticjobs/elastic_job_ungater.go#L253-L265)
[^pkg-scheduler-scheduler.go-admit-e79c]: [`pkg/scheduler/scheduler.go#L1317-L1337`](https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/pkg/scheduler/scheduler.go#L1317-L1337)
[^pkg-workloadslicing-workloadslicing.go-replaced-e79c]: [`pkg/workloadslicing/workloadslicing.go#L314-L452`](https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/pkg/workloadslicing/workloadslicing.go#L314-L452)
