---
type: Feature
title: MultiKueue
description: "MultiKueue dispatches workloads from a **manager cluster** to one of several **worker clusters**. Users submit jobs on the manager as usual; MultiKueue (implemented as an admission-check) picks a worker cluster with capacity, forwards the job, and mirrors status back. It's how one Kueue installation governs a fleet of clusters."
tags: [advanced-scheduling]
sources:
  - id: pkg-controller-admissionchecks-multikueue-workload.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pkg-controller-workloaddispatcher-incrementaldispatcher.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/workloaddispatcher/incrementaldispatcher.go
  - id: pkg-features-kube_features.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pr-19991
    resource: https://github.com/kubernetes-sigs/kueue/pull/19991
  - id: pr-19990
    resource: https://github.com/kubernetes-sigs/kueue/pull/19990
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15288
    resource: https://github.com/kubernetes-sigs/kueue/pull/15288
  - id: pr-15962
    resource: https://github.com/kubernetes-sigs/kueue/pull/15962
  - id: pr-15986
    resource: https://github.com/kubernetes-sigs/kueue/pull/15986
  - id: pr-15989
    resource: https://github.com/kubernetes-sigs/kueue/pull/15989
  - id: pr-16140
    resource: https://github.com/kubernetes-sigs/kueue/pull/16140
  - id: pr-15871
    resource: https://github.com/kubernetes-sigs/kueue/pull/15871
  - id: pr-16315
    resource: https://github.com/kubernetes-sigs/kueue/pull/16315
  - id: pr-16235
    resource: https://github.com/kubernetes-sigs/kueue/pull/16235
  - id: issue-16172
    resource: https://github.com/kubernetes-sigs/kueue/issues/16172
  - id: issue-16010
    resource: https://github.com/kubernetes-sigs/kueue/issues/16010
  - id: issue-15380
    resource: https://github.com/kubernetes-sigs/kueue/issues/15380
  - id: issue-13243
    resource: https://github.com/kubernetes-sigs/kueue/issues/13243
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/multikueuecluster.go
  - id: pkg-metrics-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-13244
    resource: https://github.com/kubernetes-sigs/kueue/pull/13244
  - id: pr-13996
    resource: https://github.com/kubernetes-sigs/kueue/pull/13996
  - id: pr-16470
    resource: https://github.com/kubernetes-sigs/kueue/pull/16470
  - id: pr-16370
    resource: https://github.com/kubernetes-sigs/kueue/pull/16370
  - id: pr-14036
    resource: https://github.com/kubernetes-sigs/kueue/pull/14036
  - id: pr-15280
    resource: https://github.com/kubernetes-sigs/kueue/pull/15280
  - id: pr-15387
    resource: https://github.com/kubernetes-sigs/kueue/pull/15387
  - id: pr-16473
    resource: https://github.com/kubernetes-sigs/kueue/pull/16473
  - id: pr-16772
    resource: https://github.com/kubernetes-sigs/kueue/pull/16772
  - id: pr-13706
    resource: https://github.com/kubernetes-sigs/kueue/pull/13706
  - id: pr-15092
    resource: https://github.com/kubernetes-sigs/kueue/pull/15092
  - id: pkg-controller-jobs-raycluster-common.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/raycluster/common.go
  - id: pkg-controller-jobs-raycluster-raycluster_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/raycluster/raycluster_multikueue_adapter.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-17228
    resource: https://github.com/kubernetes-sigs/kueue/pull/17228
  - id: pr-17360
    resource: https://github.com/kubernetes-sigs/kueue/pull/17360
  - id: pr-17362
    resource: https://github.com/kubernetes-sigs/kueue/pull/17362
  - id: pr-17331
    resource: https://github.com/kubernetes-sigs/kueue/pull/17331
  - id: pr-17118
    resource: https://github.com/kubernetes-sigs/kueue/pull/17118
  - id: pr-17357
    resource: https://github.com/kubernetes-sigs/kueue/pull/17357
  - id: pr-17358
    resource: https://github.com/kubernetes-sigs/kueue/pull/17358
  - id: pr-16259
    resource: https://github.com/kubernetes-sigs/kueue/pull/16259
  - id: pr-17466
    resource: https://github.com/kubernetes-sigs/kueue/pull/17466
  - id: pr-17464
    resource: https://github.com/kubernetes-sigs/kueue/pull/17464
  - id: pr-17513
    resource: https://github.com/kubernetes-sigs/kueue/pull/17513
  - id: pr-17157
    resource: https://github.com/kubernetes-sigs/kueue/pull/17157
  - id: pkg-controller-admissionchecks-multikueue-clusterqueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/ba01cb6ba72a33f83ef8f821cd1c717aaa7cb46e/pkg/controller/admissionchecks/multikueue/clusterqueue.go
  - id: pkg-controller-admissionchecks-multikueue-controllers.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/controllers.go
  - id: pkg-controller-jobs-ray-ray_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/ray/ray_multikueue_adapter.go
  - id: pkg-controller-jobs-rayservice-rayservice_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayservice/rayservice_multikueue_adapter.go
  - id: apis-kueue-v1beta2-multikueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/multikueue_types.go
  - id: pr-16175
    resource: https://github.com/kubernetes-sigs/kueue/pull/16175
  - id: pr-17845
    resource: https://github.com/kubernetes-sigs/kueue/pull/17845
  - id: pr-16612
    resource: https://github.com/kubernetes-sigs/kueue/pull/16612
  - id: pr-17644
    resource: https://github.com/kubernetes-sigs/kueue/pull/17644
  - id: pr-17647
    resource: https://github.com/kubernetes-sigs/kueue/pull/17647
  - id: pr-17420
    resource: https://github.com/kubernetes-sigs/kueue/pull/17420
  - id: pr-17738
    resource: https://github.com/kubernetes-sigs/kueue/pull/17738
  - id: pr-17059
    resource: https://github.com/kubernetes-sigs/kueue/pull/17059
  - id: pr-17569
    resource: https://github.com/kubernetes-sigs/kueue/pull/17569
  - id: pr-17574
    resource: https://github.com/kubernetes-sigs/kueue/pull/17574
  - id: issue-17047
    resource: https://github.com/kubernetes-sigs/kueue/issues/17047
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-controller-admissionchecks-multikueue-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pkg-controller-jobframework-multikueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/multikueue.go
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/leaderworkerset/leaderworkerset_multikueue_adapter.go
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_multikueue_adapter.go
  - id: pr-16509
    resource: https://github.com/kubernetes-sigs/kueue/pull/16509
  - id: pr-16516
    resource: https://github.com/kubernetes-sigs/kueue/pull/16516
  - id: pr-19173
    resource: https://github.com/kubernetes-sigs/kueue/pull/19173
  - id: pr-19393
    resource: https://github.com/kubernetes-sigs/kueue/pull/19393
  - id: pr-17719
    resource: https://github.com/kubernetes-sigs/kueue/pull/17719
  - id: pr-17774
    resource: https://github.com/kubernetes-sigs/kueue/pull/17774
  - id: pr-17916
    resource: https://github.com/kubernetes-sigs/kueue/pull/17916
  - id: pr-17934
    resource: https://github.com/kubernetes-sigs/kueue/pull/17934
  - id: pr-18102
    resource: https://github.com/kubernetes-sigs/kueue/pull/18102
  - id: pr-18232
    resource: https://github.com/kubernetes-sigs/kueue/pull/18232
  - id: pr-18277
    resource: https://github.com/kubernetes-sigs/kueue/pull/18277
  - id: pr-18320
    resource: https://github.com/kubernetes-sigs/kueue/pull/18320
  - id: pr-18367
    resource: https://github.com/kubernetes-sigs/kueue/pull/18367
  - id: pr-18382
    resource: https://github.com/kubernetes-sigs/kueue/pull/18382
  - id: pr-18404
    resource: https://github.com/kubernetes-sigs/kueue/pull/18404
  - id: pr-18407
    resource: https://github.com/kubernetes-sigs/kueue/pull/18407
  - id: pr-18445
    resource: https://github.com/kubernetes-sigs/kueue/pull/18445
  - id: pr-18615
    resource: https://github.com/kubernetes-sigs/kueue/pull/18615
  - id: pr-18949
    resource: https://github.com/kubernetes-sigs/kueue/pull/18949
  - id: pr-19098
    resource: https://github.com/kubernetes-sigs/kueue/pull/19098
  - id: pr-17458
    resource: https://github.com/kubernetes-sigs/kueue/pull/17458
  - id: pr-17895
    resource: https://github.com/kubernetes-sigs/kueue/pull/17895
  - id: pr-17423
    resource: https://github.com/kubernetes-sigs/kueue/pull/17423
  - id: pkg-controller-admissionchecks-multikueue-capacityprovider-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/capacityprovider/reconciler.go
  - id: pr-19405
    resource: https://github.com/kubernetes-sigs/kueue/pull/19405
  - id: pr-18555
    resource: https://github.com/kubernetes-sigs/kueue/pull/18555
  - id: pr-20187
    resource: https://github.com/kubernetes-sigs/kueue/pull/20187
  - id: pr-20192
    resource: https://github.com/kubernetes-sigs/kueue/pull/20192
  - id: pr-20204
    resource: https://github.com/kubernetes-sigs/kueue/pull/20204
  - id: pr-20207
    resource: https://github.com/kubernetes-sigs/kueue/pull/20207
  - id: pr-19539
    resource: https://github.com/kubernetes-sigs/kueue/pull/19539
  - id: pr-19551
    resource: https://github.com/kubernetes-sigs/kueue/pull/19551
  - id: pr-19555
    resource: https://github.com/kubernetes-sigs/kueue/pull/19555
  - id: pr-19569
    resource: https://github.com/kubernetes-sigs/kueue/pull/19569
  - id: issue-19571
    resource: https://github.com/kubernetes-sigs/kueue/issues/19571
  - id: site-content-en-docs-concepts-multikueue.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/concepts/multikueue.md
  - id: issue-14973
    resource: https://github.com/kubernetes-sigs/kueue/issues/14973
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: pr-20294
    resource: https://github.com/kubernetes-sigs/kueue/pull/20294
  - id: pr-19738
    resource: https://github.com/kubernetes-sigs/kueue/pull/19738
  - id: issue-19737
    resource: https://github.com/kubernetes-sigs/kueue/issues/19737
  - id: pr-20113
    resource: https://github.com/kubernetes-sigs/kueue/pull/20113
  - id: pr-20118
    resource: https://github.com/kubernetes-sigs/kueue/pull/20118
  - id: pr-20214
    resource: https://github.com/kubernetes-sigs/kueue/pull/20214
  - id: issue-18107
    resource: https://github.com/kubernetes-sigs/kueue/issues/18107
  - id: pr-20298
    resource: https://github.com/kubernetes-sigs/kueue/pull/20298
  - id: issue-20267
    resource: https://github.com/kubernetes-sigs/kueue/issues/20267
  - id: pkg-controller-admissionchecks-multikueue-workload.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: pr-20451
    resource: https://github.com/kubernetes-sigs/kueue/pull/20451
  - id: issue-20446
    resource: https://github.com/kubernetes-sigs/kueue/issues/20446
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/multikueue/multikueuecluster.go
  - id: pkg-controller-admissionchecks-multikueue-workload.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/jobs/job/job_multikueue_adapter.go
  - id: cmd-kueue-app-server.go-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/cmd/kueue/app/server.go
  - id: charts-kueue-values.yaml-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/charts/kueue/values.yaml
  - id: config-default-kustomization.yaml-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/config/default/kustomization.yaml
  - id: CHANGELOG-CHANGELOG-0.19.md-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.20.md-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.21.md-631b
    resource: https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.21.md
  - id: pkg-controller-admissionchecks-multikueue-workload.go-d97b
    resource: https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/admissionchecks/multikueue/workload.go
  - id: CHANGELOG-CHANGELOG-0.20.md-d97b
    resource: https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.21.md-d97b
    resource: https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-12999
    resource: https://github.com/kubernetes-sigs/kueue/pull/12999
  - id: pr-13726
    resource: https://github.com/kubernetes-sigs/kueue/pull/13726
  - id: issue-20955
    resource: https://github.com/kubernetes-sigs/kueue/issues/20955
  - id: pr-17483
    resource: https://github.com/kubernetes-sigs/kueue/pull/17483
  - id: pr-19236
    resource: https://github.com/kubernetes-sigs/kueue/pull/19236
  - id: pr-19329
    resource: https://github.com/kubernetes-sigs/kueue/pull/19329
  - id: pr-17743
    resource: https://github.com/kubernetes-sigs/kueue/pull/17743
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L265
  - id: pkg-controller-admissionchecks-multikueue-workload.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/workload.go#L980
  - id: pkg-metrics-metrics.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/metrics/metrics.go#L1257
  - id: apis-kueue-v1beta2-multikueue_types.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/multikueue_types.go#L156
  - id: pkg-controller-jobframework-reconciler.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L2642
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L111
  - id: pr-20311
    resource: https://github.com/kubernetes-sigs/kueue/pull/20311
  - id: site-content-en-docs-tasks-manage-setup_multikueue.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/site/content/en/docs/tasks/manage/setup_multikueue.md#L29-L45
  - id: site-static-examples-multikueue-worker-setup.yaml-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/site/static/examples/multikueue/worker-setup.yaml#L12-L13
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connstate-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L230-L240
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-refresh-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L376-L394
  - id: pr-14020
    resource: https://github.com/kubernetes-sigs/kueue/pull/14020
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watch-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L366-L557
  - id: issue-20952
    resource: https://github.com/kubernetes-sigs/kueue/issues/20952
  - id: pkg-controller-jobs-job-job_multikueue_adapter.go-reset-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/job/job_multikueue_adapter.go#L236-L240
  - id: pr-14997
    resource: https://github.com/kubernetes-sigs/kueue/pull/14997
  - id: pkg-controller-admissionchecks-multikueue-workload.go-syncfailure-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/workload.go#L869-L888
  - id: pr-20212
    resource: https://github.com/kubernetes-sigs/kueue/pull/20212
  - id: issue-19572
    resource: https://github.com/kubernetes-sigs/kueue/issues/19572
  - id: pkg-controller-jobframework-reconciler.go-bb9d
    resource: https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L1056-L1078
  - id: pkg-features-kube_features.go-bb9d
    resource: https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/features/kube_features.go#L1164
  - id: pr-18125
    resource: https://github.com/kubernetes-sigs/kueue/pull/18125
  - id: issue-18115
    resource: https://github.com/kubernetes-sigs/kueue/issues/18115
  - id: pr-19181
    resource: https://github.com/kubernetes-sigs/kueue/pull/19181
  - id: pr-20670
    resource: https://github.com/kubernetes-sigs/kueue/pull/20670
  - id: pr-21442
    resource: https://github.com/kubernetes-sigs/kueue/pull/21442
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L408-L506
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watchloop-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L665-L791
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connstate-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L242-L309
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connmsg-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1444-L1465
  - id: pkg-controller-admissionchecks-multikueue-workload.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/workload.go#L1223-L1239
  - id: pkg-controller-admissionchecks-multikueue-workload.go-jobhandler-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/workload.go#L1752-L1795
  - id: pkg-config-validation.go-access-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/config/validation.go#L240-L250
  - id: pkg-controller-admissionchecks-multikueue-controllers.go-access-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/controllers.go#L165-L170
  - id: pr-12011
    resource: https://github.com/kubernetes-sigs/kueue/pull/12011
  - id: CHANGELOG-CHANGELOG-0.20.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "354e0027ed279b81d332a8688f1045f579cae25e"
---

# MultiKueue

## Topology

- **Manager cluster** — runs Kueue with MultiKueue configured. Has ClusterQueues, LocalQueues, Workloads, but no actual worker Pods.
- **Worker clusters** — run their own Kueue. They are registered on the manager via `MultiKueueCluster` (a connection config) and `MultiKueueConfig` (which worker clusters to use for a given AdmissionCheck).
- **AdmissionCheck** — a `MultiKueue`-typed AdmissionCheck on the manager's ClusterQueue gates admission on a worker cluster accepting the job.

## Flow

1. A user creates a Job on the manager cluster, labeled with a [local-queue](local-queue.md). The job webhook sets `spec.managedBy: kueue.x-k8s.io/multikueue` when the ClusterQueue has a MultiKueue AdmissionCheck.
2. The integration controller on the manager creates the Workload. The Kueue scheduler on the manager reserves quota for it. The MultiKueue check stays `Pending`.
3. The MultiKueue workload controller (`wlReconciler`) waits until all other AdmissionChecks of the Workload are `Ready` (`allNonMKAdmissionChecksReady`, [`pkg/controller/admissionchecks/multikueue/workload.go:2008`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L2008)).
4. The dispatcher nominates worker clusters in `status.nominatedClusterNames`: all connected clusters for AllAtOnce, a growing subset for Incremental, or a choice of an external controller. The manager creates a copy of the Workload in each nominated worker (`cloneForCreate`, [`pkg/controller/admissionchecks/multikueue/workload.go:1988`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1988)). The copy has the `kueue.x-k8s.io/multikueue-origin` label and, with `MultiKueueOrchestratedPreemption`, a closed preemption gate.
5. The Kueue of each worker admits its copy through its own pipeline. The manager picks the copy whose `Admitted` condition has the earliest `lastTransitionTime` (`bestMatchByCondition`, [`pkg/controller/admissionchecks/multikueue/workload.go:177`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L177)).
6. The manager deletes the copies on the other workers. It creates the Job copy on the chosen worker with the adapter's `SyncJob`. The Job copy points at the remote Workload with the `kueue.x-k8s.io/prebuilt-workload-name` label.
7. The manager sets the check to `Ready`, sets `status.clusterName`, and clears `status.nominatedClusterNames` (`syncAdmittingRemoteState`, [`pkg/controller/admissionchecks/multikueue/workload.go:1860`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1860)). The manager Workload is admitted, and the manager Job is unsuspended. No Pods run on the manager.
8. On each reconcile, `SyncJob` copies the status of the worker Job to the manager Job. When the remote Workload finishes, the manager Workload finishes, and the remote objects are deleted.[^pkg-controller-admissionchecks-multikueue-workload.go-272f]

## Code map

All links are at commit `272f3f31d`.

| Area | Type or function | Location |
|---|---|---|
| API | `MultiKueueClusterSpec` (`clusterSource.kubeConfig` or `clusterSource.clusterProfileRef`) | [`apis/kueue/v1beta2/multikueue_types.go:76`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/multikueue_types.go#L76) |
| API | `MultiKueueConfigSpec` (`clusters`; `quotaManagement` is deprecated and ignored) | [`apis/kueue/v1beta2/multikueue_types.go:149`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/multikueue_types.go#L149) |
| Config | `Configuration.multiKueue` (`gcInterval` 1m, `origin` `multikueue`, `workerLostTimeout` 15m, `dispatcherName`, `externalFrameworks`, `clusterProfile`, `incrementalDispatcherConfig`) | [`apis/config/v1beta2/configuration_types.go:387`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go#L387) |
| Setup | `SetupControllers` (cluster, AdmissionCheck, workload and, with `DQOMultiKueueCapacityProvider`, CapacityProvider reconcilers) | [`pkg/controller/admissionchecks/multikueue/controllers.go:138`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/controllers.go#L138) |
| AdmissionCheck | `ACReconciler.Reconcile` (sets `Active` from the `MultiKueueConfig` and its clusters) | [`pkg/controller/admissionchecks/multikueue/admissioncheck.go:56`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/admissioncheck.go#L56) |
| Workers | `clustersReconciler`, `remoteClient` (one for each `MultiKueueCluster`) | [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go:906`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L906), [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go:191`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L191) |
| Workers | `updateConfigAndRefreshWatchers` (connect, open the watches) | [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go:375`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L375) |
| Workers | `retryAfter`, `initialEstablishTimeout` (backoff) | [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go:118`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L118), [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go:99`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L99) |
| Workers | `remoteClient.runGC` (deletes remote objects whose manager Workload is gone) | [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go:819`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L819) |
| Workload sync | `wlReconciler`, `wlGroup` (local Workload, remote copies, remote clients, adapter) | [`pkg/controller/admissionchecks/multikueue/workload.go:100`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L100), [`pkg/controller/admissionchecks/multikueue/workload.go:131`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L131) |
| Workload sync | `wlReconciler.Reconcile` (adapter lookup, rejection, deleted Workloads) | [`pkg/controller/admissionchecks/multikueue/workload.go:323`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L323) |
| Workload sync | `reconcileGroup` (the steps below) | [`pkg/controller/admissionchecks/multikueue/workload.go:691`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L691) |
| Workload sync | `reconcileAdmittingRemote`, `reconcileAdmittingRemoteLost`, `reconcileRemoteEviction`, `reconcileRemoteFinished` | [`pkg/controller/admissionchecks/multikueue/workload.go:973`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L973), [`pkg/controller/admissionchecks/multikueue/workload.go:948`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L948), [`pkg/controller/admissionchecks/multikueue/workload.go:886`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L886), [`pkg/controller/admissionchecks/multikueue/workload.go:825`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L825) |
| Dispatch | `nominateAndSynchronizeWorkers` (AllAtOnce nomination, remote Workload creation) | [`pkg/controller/admissionchecks/multikueue/workload.go:1367`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1367) |
| Dispatch | `IncrementalDispatcherReconciler.Reconcile` (5 min round timeout, step size 3) | [`pkg/controller/workloaddispatcher/incrementaldispatcher.go:92`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/workloaddispatcher/incrementaldispatcher.go#L92) |
| Preemption | `openNextPreemptionGate`, `workloadToOpenPreemptionGate` | [`pkg/controller/admissionchecks/multikueue/workload.go:1052`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1052), [`pkg/controller/admissionchecks/multikueue/workload.go:1929`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1929) |
| Adapters | `jobframework.MultiKueueAdapter` (`SyncJob`, `DeleteRemoteObject`, `IsJobManagedByKueue`, `GVK`) and the optional interfaces | [`pkg/controller/jobframework/multikueue.go:31`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/multikueue.go#L31) |
| Adapters | Generic adapter for `externalFrameworks` | [`pkg/controller/admissionchecks/multikueue/externalframeworks/adapter.go:43`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/externalframeworks/adapter.go#L43) |

`reconcileGroup` runs these steps in order:

1. Skip a replaced elastic slice, or a slice that scales up.
2. If the local Workload is finished or has no quota reservation, delete the remote Workloads.
3. If a remote Workload is finished, finish the local Workload.
4. If a remote Workload is evicted, handle the eviction (`reconcileRemoteEviction`).
5. Update a remote Workload that is out of sync in a field that Kueue can change in place (priority, priority boost, tolerations, elastic scale-down). Delete the other out-of-sync remote Workloads. Since [PR #20670](https://github.com/kubernetes-sigs/kueue/pull/20670), `isRemoteSpecOutOfSync` ignores a difference in `spec.waitForPodsReady`.[^pkg-controller-admissionchecks-multikueue-workload.go-354e][^pr-20670] Without it, the upgrade-time move of the `kueue.x-k8s.io/wait-for-pods-ready` annotation into `spec.waitForPodsReady` made running remote Workloads look out of sync, and Kueue deleted them. PR #21442 backported the fix to release-0.21.[^pr-21442]
6. If a remote Workload is admitted, converge on it (`reconcileAdmittingRemote`). If the check is `Ready` but no admitted remote is visible, handle the lost worker (`reconcileAdmittingRemoteLost`). Else reset the status that the manager job copied from an earlier remote. The reset runs only when every worker cluster is reachable. While a worker is unreachable, an evicted Workload is requeued after `workerLostTimeout`.[^pkg-controller-admissionchecks-multikueue-workload.go-d97b]
7. Open the next preemption gate (`MultiKueueOrchestratedPreemption`).
8. Skip the nomination while an eviction is in progress (`workload.ShouldSkipClusterNomination`).
9. Copy the reasons why no worker reserved quota into the check message. Then nominate the workers and create the missing remote Workloads.[^pkg-controller-admissionchecks-multikueue-workload.go-272f]

## Why a check rather than a scheduler plugin

Using the [admission-check](admission-check.md) extension point kept MultiKueue out of Kueue's core scheduler. Any number of dispatch policies can be implemented as checks; MultiKueue is one such implementation. This is why there's no dedicated "MultiKueue controller" in the core — it reuses the existing check mechanism.

## Which integrations are supported

At `272f3f31d` these integrations have a MultiKueue adapter (`pkg/controller/jobs/*/*_multikueue_adapter.go`): batch/v1 Job, JobSet, plain Pod and Pod group, Kubeflow PyTorchJob, TFJob, XGBoostJob, PaddleJob and JAXJob, MPIJob, TrainJob, RayJob, RayCluster, RayService, AppWrapper, LeaderWorkerSet, StatefulSet and SparkApplication. Other CRDs can use the generic adapter through `multiKueue.externalFrameworks` (`MultiKueueAdaptersForCustomJobs`, Beta since v0.15). History of the rollout:

- batch/v1 Job, JobSet — early and stable.
- Kubeflow jobs (PyTorchJob, MPIJob, TFJob, etc.) — rolled out later.
- SparkApplication — adapter added in [PR #20214](https://github.com/kubernetes-sigs/kueue/pull/20214), merged to main on 2026-12-09 with the milestone v0.22. No release has it yet: `CHANGELOG-0.21.md` does not list it. See [integration-spark: MultiKueue support](integration-spark.md#multikueue-support).[^pr-20214]
- RayJob, RayCluster — worker-side reconciliation is complex because Ray's state is non-trivial.
- Plain Pods and PodGroups — added with caveats ([issue #2341](https://github.com/kubernetes-sigs/kueue/issues/2341), [issue #4719](https://github.com/kubernetes-sigs/kueue/issues/4719)).
- Priority class mutation on managed workloads ([issue #7429](https://github.com/kubernetes-sigs/kueue/issues/7429) — support mutating the priority class for workloads managed by MultiKueue).

A general tracking theme: "Fair Share Preemption with MultiKueue + Plain Pods - Preempted Pod not Terminated in the Manager Cluster" ([issue #5979](https://github.com/kubernetes-sigs/kueue/issues/5979)) captures the cross-cluster preemption mirroring problem.

## Worker cluster selection

Worker choice is per-Workload and made by the dispatcher that `multiKueue.dispatcherName` names:

| `dispatcherName` | Who nominates | Behaviour |
|---|---|---|
| `kueue.x-k8s.io/multikueue-dispatcher-all-at-once` (default) | `wlReconciler` | Nominates every connected cluster of the config. The first worker that admits the copy wins. |
| `kueue.x-k8s.io/multikueue-dispatcher-incremental` | `IncrementalDispatcherReconciler` | Nominates `stepSize` clusters (default 3) for each round. It adds more clusters when no worker admits within 5 minutes. With `MultiKueueIncrementalDispatcherRespectConfigOrder` (Beta, on) it follows the order of `spec.clusters`. |
| Any other value | An external controller | The controller writes `status.nominatedClusterNames`. Kueue only creates the copies. |

An elastic Workload that already has a `status.clusterName` always stays on that cluster.[^pkg-controller-workloaddispatcher-incrementaldispatcher.go][^pkg-features-kube_features.go-272f] Kueue does not query worker capacity before dispatching[^pkg-controller-admissionchecks-multikueue-workload.go][^site-content-en-docs-concepts-multikueue.md]. There's no cross-worker global optimization — each admission cycle picks independently.

## KEP tracker and graduation

MultiKueue was built under its own KEP; graduation work is tracked in recurring issues (representative: [issue #10626](https://github.com/kubernetes-sigs/kueue/issues/10626), [PR #10684](https://github.com/kubernetes-sigs/kueue/pull/10684), [PR #10656](https://github.com/kubernetes-sigs/kueue/pull/10656)). Priority-class mutation ([issue #7429](https://github.com/kubernetes-sigs/kueue/issues/7429)) is indicative of the feature area still being shaped.

## MultiKueueCluster reconnect mechanics

When a worker cluster's apiserver becomes unreachable, the manager's `clustersReconciler` retries on an exponential backoff (`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`).

**Backoff formula.** `retryAfter(n) = 2^(min(n, 7) - 1) * 5s`, where `n = failedConnAttempts`. Sequence: `5s, 10s, 20s, 40s, 80s, 160s, 320s`, capped at ~5m20s. `retryIncrement = 5s`, `retryMaxSteps = 7`.

**State.** `failedConnAttempts` is held on the `remoteClient`. It's incremented on each watch failure inside `setConfig` (now `updateConfigAndRefreshWatchers`) and reset to `0` only when the watch is successfully (re)established or when the kubeconfig itself changes. The connection state is `connState`, a `connectionState` struct with a `connected` bool and a `disconnectedSince` time. It replaced the old `connecting` and `disconnected` flags (#12837, then [PR #12999](https://github.com/kubernetes-sigs/kueue/pull/12999) added the struct)[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connstate-a3b8]. The state stays disconnected across failures. Thus, subsequent reconciles re-enter the connect path also when the config does not change[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-refresh-a3b8].

**Trigger sources for a reconcile.** A retry can be queued by any of:
- The `RequeueAfter` returned from the previous failed reconcile (this is the throttled path).
- A `watch-ended` event. Since [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125), a watch goroutine sends it in these cases: the Workload watch cannot open again, any watch ends on a worker that uses exec credentials, or an adapter watch starts or stops failing. Without exec credentials, a watch that ends opens again in its own goroutine and does not send the event.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watchloop-354e][^pr-18125]
- A deletion of the `MultiKueueCluster` object, or a change of its `metadata.generation` (a spec change). The `Update` predicate drops all other updates. The controller's own status write does not change the generation, so it does not enqueue a reconcile[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-631b].

**Reconciles inside the backoff window.** A reconcile of a disconnected cluster inside the backoff window does not try to connect. It does not increment `failedConnAttempts`. It returns the remaining wait as `RequeueAfter`. `updateStatus` always calls `Status().Update`, also when the condition did not change (PR #20246)[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-631b].

**Correction (2026-12-09)**: this page described a second reconcile in the same second, started by the controller's own status write. That reconcile incremented `failedConnAttempts` to 2. The current code does not do this.

### Reconnect triggers an immediate Workload resync

A re-established watch does not replay events missed while it was down. Before [PR #16175](https://github.com/kubernetes-sigs/kueue/pull/16175) (fixes [issue #16172](https://github.com/kubernetes-sigs/kueue/issues/16172)), remote changes made during the gap (`Admitted`, `Finished`, `Evicted`) reached the manager only through the `workerLostTimeout` requeue (default 15 min), even after the connection had recovered[^issue-16172][^pr-16175].

The code on `main` works like this[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go]:

- `updateConfigAndRefreshWatchers` now returns `(refreshed bool, retryAfter *time.Duration, err error)`. `refreshed` is true only when the client was rebuilt **and** the Workload watcher and, with `DQOMultiKueueCapacityProvider` (Alpha, off), the remote ClusterQueue and LocalQueue watchers were established. (Before pr-18382 removed it, `MultiKueueManagerQuotaAutomation` controlled the queue watchers.) Since [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125), an adapter watcher that fails to open does not fail the connection, unless the worker uses exec credentials. Its goroutine tries to open it again with the `retryAfter` backoff.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-354e] It is false on the no-op path (same config, still connected) and on every error or deferred attempt.
- `setRemoteClientConfig` runs under the per-cluster `updateConfigLock`. It records `hadClientBefore := client.getClient() != nil` before the refresh. A resync runs only when `hadClientBefore && refreshed`, which means a reconnect or a kubeconfig change of an existing client. The first connection does not trigger one.
- `requeueWorkloadsForCluster` lists the **manager** Workloads through the local client. Nothing is listed on the worker. It sends each Workload whose `status.clusterName` is the cluster, or whose `status.nominatedClusterNames` contains it, to `queueWorkloadEvent`, which resolves the active workload slice. It skips finished Workloads that are not being deleted (PR #18277)[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-631b]. The normal Workload reconcile then reads the remote state again. The List has no selector, so it covers every manager Workload.
- If the List fails, `remoteClient.resyncPending` stays true and the reconcile returns `RequeueAfter: resyncRetryInterval` (5s) with no error, so the new watches are kept. The next reconcile sees `refreshed == false`, but `resyncPending` makes it retry the resync anyway.
- Since [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125), the Workload watch goroutine also runs the resync each time it opens the Workload watch again after the watch ended. It retries a failed List every 5 seconds until the watch context is canceled.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watchloop-354e]
- The PR description says it lists remote Workloads by origin label. The merged commit lists manager Workloads instead.

Releases: on `main` as commit `bd6e48078` (part of kueue@966f00d21, committed 2026-10-27) and on release-0.20 via [PR #17845](https://github.com/kubernetes-sigs/kueue/pull/17845) (merged 2026-10-27). It shipped in v0.20.4 (#17845) and v0.19.11 (listed as #16175). [Issue #16172](https://github.com/kubernetes-sigs/kueue/issues/16172) is closed[^pr-16175][^pr-17845][^issue-16172][^CHANGELOG-CHANGELOG-0.20.md-631b][^CHANGELOG-CHANGELOG-0.19.md-631b].

### A hung remote watch no longer stalls all clusters

The `multikueuecluster` reconciler runs a **single worker**, and `Reconcile → setRemoteClientConfig` holds the controller-wide `clustersReconciler.lock` through the whole `setConfig → establishWatch → client.Watch()` chain. So if `client.Watch()` against one unreachable worker **hung**, that single worker was blocked indefinitely: every other cluster behind it never reconciled, stayed `connecting=true`, was excluded by the dispatcher, and **admission stopped cluster-wide** ([issue #11206](https://github.com/kubernetes-sigs/kueue/issues/11206)).

[PR #11207](https://github.com/kubernetes-sigs/kueue/pull/11207) (cherry-picked to 0.16/0.17) bounds the **watch-establishment** phase with a timeout (`establishWatch` with a timeout argument; the PR text called it `watchWithEstablishTimeout`): on timeout it cancels the in-flight `Watch` and returns `errWatchEstablishTimeout`, falling back to the normal `failedConnAttempts`/`retryAfter` backoff. The default was set to **10 minutes** (not seconds): `client.Watch()` returns once HTTP 200 headers arrive, but a server with a cold cache + conversion-webhook warmup can legitimately block sending headers for several minutes at high workload counts, so a short timeout would cancel-and-retry forever. Successful-watch stream lifetime is unchanged.

**Per-cluster locking (the real concurrency fix).** The 10-minute timeout still parked the single reconciler worker for up to 10 minutes per hung cluster, and bumping `controller.groupKindConcurrency["MultiKueueCluster.kueue.x-k8s.io"]` above 1 did *not* help — every worker serialized on the same controller-wide `clustersReconciler.lock` held across the synchronous watch-establishment ([issue #11297](https://github.com/kubernetes-sigs/kueue/issues/11297)). [PR #11305](https://github.com/kubernetes-sigs/kueue/pull/11305) (cherry-picked as [PR #11332](https://github.com/kubernetes-sigs/kueue/pull/11332)/0.16, [PR #11333](https://github.com/kubernetes-sigs/kueue/pull/11333)/0.17 — v0.16.9 / v0.17.4) narrows `c.lock` to just the `remoteClients` map find-or-insert (new `findOrCreateRemoteClient`) and introduces a per-cluster `setConfigLock` (renamed `updateConfigLock` in #12612) on each `remoteClient` to guard the slow connect path. Different clusters now reconcile genuinely in parallel, so one slow/unresponsive remote no longer blocks healthy ones.

**Exponential establish timeout (detect a hung remote in 1 minute).** [PR #11304](https://github.com/kubernetes-sigs/kueue/pull/11304) (cherry-picked as [PR #11328](https://github.com/kubernetes-sigs/kueue/pull/11328)/0.16, [PR #11329](https://github.com/kubernetes-sigs/kueue/pull/11329)/0.17 — v0.16.9 / v0.17.4, fixes [issue #11303](https://github.com/kubernetes-sigs/kueue/issues/11303)) replaces the static 10-minute establish timeout with an exponential schedule: it starts at **1 minute** and doubles per consecutive `failedConnAttempts`, capped at 10 minutes (`1m, 2m, 4m, 8m, 10m, 10m…`). Implemented via `pkg/util/wait.NewBackoff(initialEstablishTimeout, maxEstablishTimeout, 2, 0)` with `establishBackoff.WaitTime(int(rc.failedConnAttempts)+1)`; `establishWatch` now takes an explicit `timeout` argument. `failedConnAttempts` resets to zero on a successful establishment or on a config change. A truly hung remote is therefore caught in ~1 minute on the first failure instead of parking a worker for the full 10.

### A timed-out watch does not block the reconciler (pr-14020)

Before [PR #14020](https://github.com/kubernetes-sigs/kueue/pull/14020), `establishWatch` canceled the in-flight `Watch` on timeout, but then waited on the result channel until `client.Watch()` returned. Thus, a `Watch` call that did not stop at the cancel still blocked the caller, and the timeout did not bound the call[^pr-14020].

Now `establishWatch` returns `errWatchEstablishTimeout` at once, and a cleanup function reads the late result and stops the watcher[^pr-14020][^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watch-a3b8]:

- The cleanup runs in a goroutine only when the watch honors the cancel (`shouldWatchHonorsCancellation`). This is true when the `rest.Config` has no `ExecProvider`. With an exec credential plugin, the cleanup runs synchronously, as before.
- The `remoteClient` has a `watchEstablishing` flag (`atomic.Bool`) for each watch kind. Since [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125), it is a map, so that a slow open of one kind does not block the other kinds. `establishWatch` sets the flag with `CompareAndSwap`, and the cleanup clears it. A second call for the same kind while a cleanup still runs returns `errWatchEstablishInProgress`.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-354e]
- For that error on the Workload watch, or on an adapter watch with exec credentials, `updateConfigAndRefreshWatchers` calls `deferConnAttempt(retryIncrement)` (5 seconds). It does not increase `failedConnAttempts`, so the establish timeout does not grow because of the overlap. Without exec credentials, an adapter watch with this error is retried in its goroutine.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-354e]

### Reconnect backoff guardrail

[PR #11275](https://github.com/kubernetes-sigs/kueue/pull/11275) / [PR #11276](https://github.com/kubernetes-sigs/kueue/pull/11276) (cherry-picks of #10990) add a reconnect-backoff guardrail to the `MultiKueueCluster` reconciler. The reconcile still runs inside the backoff window (before `retryAfter` elapses). But `updateConfigAndRefreshWatchers` skips the connection attempt and returns the remaining wait. `setRemoteClientConfig` logs "Reconnect deferred, backoff not elapsed" at V(3) and requeues after that wait. This stops repeated connection attempts for a cluster that already waits to reconnect[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-631b].

### Worker-lost grace starts at the first connection loss (PR #12999)

Before [PR #12999](https://github.com/kubernetes-sigs/kueue/pull/12999), the manager measured the worker-lost grace from `LastTransitionTime` of the MultiKueue AdmissionCheck. That time changes only when the check state changes. A Workload that was `Ready` for more than `workerLostTimeout` (default 15 minutes) was therefore retried at once when a watch to its worker ended for a short time. The PR author saw RayClusters on a worker deleted and recreated with the message `Reserving remote lost` after a routine watch end[^pr-12999].

On main, each remote client holds a `connectionState` with `connected` and `disconnectedSince`, under one lock. `markDisconnected` records the time only if no time is recorded yet. Repeated failed reconnects therefore keep the time of the first loss. A successful connection clears it[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8]. Since [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125), the end of the Workload watch does not disconnect the worker at once (without exec credentials). The client records the end time as a pending loss (`recordPendingDisconnect`). If the watch opens again, the pending time is cleared. If it cannot open, `markDisconnected` uses the pending time as the loss time.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connstate-354e]

`reconcileAdmittingRemoteLost` runs when the check is `Ready` and no remote Workload is admitted. The result depends on the state of the admitting worker (`status.clusterName`)[^pkg-controller-admissionchecks-multikueue-workload.go-a3b8].

| Admitting worker | Result |
| :--- | :--- |
| Unreachable (in `unavailableClusters`) | Keep the Workload admitted. Requeue after `workerLostTimeout` minus the time since `admittingWorkerLostSince`. After that, set the check to `Retry` with the message `Admitting remote lost`. |
| `status.clusterName` is empty | Log at V(1) and set `Retry`. Normal admission cannot cause this state. |
| Reachable, but no admitted remote Workload (for example, `reconcileGroup` deleted it as out of sync) | Set `Retry` at once with the message `Admitting remote no longer exists`. |

`admittingWorkerLostSince` returns the current time when the manager has no remote client for the cluster, or when the client has no loss time[^pkg-controller-admissionchecks-multikueue-workload.go-a3b8].

Known limitation on main: if the `MultiKueueCluster` of the admitting worker is deleted while the worker stays in the `MultiKueueConfig`, the remote client is removed. `admittingWorkerLostSince` then returns the current time on each reconcile, so the grace never ends. The Workload stays `Ready`, keeps its quota and is not dispatched again. If the worker is also removed from the config, the Workload is retried at once ([issue #20955](https://github.com/kubernetes-sigs/kueue/issues/20955)). PR #20956 proposes a fix[^issue-20955].

### Reconnect progress in the `Active` condition (PR #13726)

While a `MultiKueueCluster` is not active, `clustersReconciler.updateStatus` adds the reconnect state to the message of the `Active` condition: `; connection attempts: <n>, next connection attempt: <RFC3339 UTC time>`. It adds this text only when `failedConnAttempts` is more than 0. The message of a connected cluster is `Connected`. Since [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125), `connectedMessage` adds `; unable to watch <kind> since <RFC3339 UTC time>` for each adapter watch that has failed for at least `workerLostTimeout`. The condition stays `True`.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connmsg-354e] [Issue #13091](https://github.com/kubernetes-sigs/kueue/issues/13091) asked for a separate `Connected` condition. The PR uses the `Active` condition instead, because a `Connected` condition would always have the same status[^pr-13726][^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8].

### `clustersReconciler` as an event-filter predicate

[PR #11153](https://github.com/kubernetes-sigs/kueue/pull/11153) (cherry-picks [PR #11271](https://github.com/kubernetes-sigs/kueue/pull/11271)/[PR #11272](https://github.com/kubernetes-sigs/kueue/pull/11272)) turns `clustersReconciler` into a `predicate.Predicate` wired via `WithEventFilter`, primarily to restore the **`replica-role`** field that was missing from this controller's logs (it now logs through `roletracker.WithReplicaRole` / a `LogConstructor`). It is also explicit prep for finer event filtering in follow-up #11001.

## Manager quota automation (KEP-9988, Alpha)

> **Removed on `main` (v0.21) by [PR #18382](https://github.com/kubernetes-sigs/kueue/pull/18382).** The `MultiKueueManagerQuotaAutomation` gate, the `MultiKueueManagerQuotaAutomation` ClusterQueue condition, the `cqReconciler` quota writer and the `multikueue_cluster_status` metric are gone. `MultiKueueConfig.spec.quotaManagement` is deprecated and **ignored**. The replacement is the MultiKueue `CapacityProvider` driven by [dynamic-quota-orchestration](dynamic-quota-orchestration.md): it writes the summed worker quota to `CapacityProvider.status.capacity`, DQO writes the manager ClusterQueue's `status.effectiveQuotas`, and the manager `spec` is never modified. ACTION REQUIRED: remove `MultiKueueManagerQuotaAutomation` from `--feature-gates` before upgrading (an unknown gate fails startup). The release-0.19/0.20 branches still carry the section below[^pr-18382][^pkg-features-kube_features.go]. The text below describes the removed v0.19/v0.20 behaviour.

[PR #11141](https://github.com/kubernetes-sigs/kueue/pull/11141) implemented the **Alpha1** scope of KEP-9988 behind the `MultiKueueManagerQuotaAutomation` feature gate (off by default; the gate is removed on `main`). It kept a manager [cluster-queue](cluster-queue.md)'s nominal quota equal to the **sum of the corresponding worker-cluster quotas**, so administrators don't hand-maintain the manager's quota to mirror the fleet.

- **Opt-in is per-config**: `MultiKueueConfig.spec.quotaManagement` is an enum (`Manual` | `Automated`). Unset means `Manual`. `Automated` takes effect only with the feature gate on[^apis-kueue-v1beta2-multikueue_types.go]. **Correction (2026-10-21)**: this page named the field `spec.quotaAutomation.mode` and said the default depends on the gate.
- A `CQReconciler` (the file `clusterqueue.go` in the MultiKueue package, removed on `main` by PR #18382) watched manager ClusterQueues, found the MultiKueue AdmissionCheck, resolved the `MultiKueueConfig`, and wrote the summed `nominalQuota` into the CQ's single flavor (only when changed).
- **Constraint**: the manager CQ must have **exactly one ResourceGroup with exactly one Flavor**, else the CQ gets condition `MultiKueueManagerQuotaAutomation=False` with reason `UnsupportedConfiguration`. Worker clusters that are still `connecting` are skipped in the sum.
- New CQ status **condition** `MultiKueueManagerQuotaAutomation` (reasons: `QuotaAutomated`, `NotRequested`, `UnsupportedConfiguration`). Remote ClusterQueue/LocalQueue reads use a new `SelectivelyCachingClient` + informers so reconciles fire only on relevant remote changes.

### How the `cqReconciler` aggregates worker quotas

Doc comments added in [PR #17118](https://github.com/kubernetes-sigs/kueue/pull/17118) (backports pr-17357, pr-17358; no behaviour change) and the code describe the reconcile order[^pkg-controller-admissionchecks-multikueue-clusterqueue.go]:

1. A ClusterQueue without a MultiKueue AdmissionCheck is skipped. Its worker-status metrics and its quota-automation condition are removed. A deleted ClusterQueue also has its worker-status series cleared.
2. Worker cluster status metrics are reported **before** any quota-automation check, so they exist for every manager ClusterQueue, including `Manual` ones.
3. A missing `MultiKueueConfig` → `UnsupportedConfiguration`. `quotaManagement` unset or `Manual` → `NotRequested`. More than one ResourceGroup or flavor → `UnsupportedConfiguration`.
4. `aggregateWorkerQuotas` takes the manager LocalQueues that point at this ClusterQueue. For each cluster in `spec.clusters` that has a client and is **connected** (others are skipped with a V(3) log), it finds the worker LocalQueues with the **same namespace and name**, takes the worker ClusterQueues they point at, and sums the `nominalQuota` of every resource across **all** their ResourceGroups and flavors. It sums across flavors because the manager's flavor assignment is not passed to workers. Both remote Lists go through the selectively caching client.
5. If a worker resource is missing from the manager's `coveredResources` → `UnsupportedConfiguration` ("manager-side coveredResources is missing resources configured on workers"). Otherwise the single flavor's quotas are rewritten for every covered resource (0 if no worker has it), with an `Update` only when they changed. The condition becomes `QuotaAutomated`.

## Incremental Dispatcher `stepSize` (KEP-9270)

The `IncrementalDispatcherReconciler` nominates worker clusters for a workload in **batches per round** (rather than all candidates at once). The batch size was previously hardcoded to 3. [PR #11208](https://github.com/kubernetes-sigs/kueue/pull/11208) adds the `multiKueue.incrementalDispatcherConfig.stepSize` config field (`*int32`, default 3, minimum 1) to make it configurable, behind the `MultiKueueIncrementalDispatcherConfig` gate (Beta, on by default). Defaulting only allocates the struct and sets `stepSize=3` when `dispatcherName` is the incremental dispatcher. **Selecting the dispatcher (docs fix, pr-19991).** `multiKueue.dispatcherName` defaults to the all-at-once dispatcher. Validation (`pkg/config/validation.go`) rejects `incrementalDispatcherConfig` unless `dispatcherName` is `kueue.x-k8s.io/multikueue-dispatcher-incremental`, and Kueue exits at startup when configuration validation fails, so an example that sets only `stepSize` does not start. `stepSize` is read only with `MultiKueueIncrementalDispatcherConfig` enabled. The field was added to `apis/config/v1beta2` (and v1beta1 was deliberately not extended further, to nudge migration to v1beta2).

## AllAtOnce dispatcher correctness (eviction races)

The default **AllAtOnce** dispatcher nominates *all* candidate worker clusters at once (`wlReconciler.nominateAndSynchronizeWorkers` in `pkg/controller/admissionchecks/multikueue/workload.go`) and writes the set into `Workload.Status.NominatedClusterNames`. Two v0.17.4 / v0.16.9 fixes harden it against stale-cache and ordering bugs; both are specific to AllAtOnce — the Incremental and External dispatchers copy the existing nominated list verbatim and are unaffected.

- **Wait for eviction before re-nomination** ([PR #11378](https://github.com/kubernetes-sigs/kueue/pull/11378) on main; cherry-picked manually as [PR #11472](https://github.com/kubernetes-sigs/kueue/pull/11472)/0.17, [PR #11473](https://github.com/kubernetes-sigs/kueue/pull/11473)/0.16). A workload evicted from a worker cluster could fail to be re-admitted: a stale informer cache still showed `Status.ClusterName` set from the prior nomination (with `NominatedClusterNames == nil`), so the dispatcher skipped its guard and unconditionally created a remote workload on another worker; once that worker admitted, an SSA status update looped forever against webhook validation. The nomination guard was changed to skip entirely whenever `NominatedClusterNames` already equals the target set, so the dispatcher waits for the in-flight eviction to complete (which clears both `ClusterName` and `NominatedClusterNames`) before starting a fresh nomination/re-admission cycle.
- **Order-insensitive nomination compare** ([PR #11497](https://github.com/kubernetes-sigs/kueue/pull/11497) on main; cherry-picked as [PR #11507](https://github.com/kubernetes-sigs/kueue/pull/11507)/0.17, [PR #11508](https://github.com/kubernetes-sigs/kueue/pull/11508)/0.16, fixes [issue #11453](https://github.com/kubernetes-sigs/kueue/issues/11453)). The check deciding whether to patch `Status.NominatedClusterNames` used the order-sensitive `equality.Semantic.DeepEqual`. Because the nominated set could be produced in a different order across reconciles, AllAtOnce issued spurious status patches even when the set was unchanged. A new helper `nominatedClusterSetsEqual(...)` sorts both lists before comparing, so the status is updated only when the actual set changes. #14571 later replaced the helper with an inline set comparison (`sets.New(...).Equal(...)`).

## RBAC: RayService on worker clusters

RayService has been a MultiKueue-managed integration since v0.17.0, but the worker-cluster ClusterRole generated by `create-multikueue-kubeconfig.sh` (Hugo-included into the MultiKueue setup docs) lacked `rayservices` / `rayservices/status` rules, so dispatched RayService workloads failed at the API level on the worker. [PR #11400](https://github.com/kubernetes-sigs/kueue/pull/11400) adds those rules. If you maintain a hand-written worker kubeconfig/ClusterRole, add `rayservices` and `rayservices/status` to it.

### Operational notes

- **Kubeconfigs.** The manager needs credentials to each worker. These live in a Secret (`clusterSource.kubeConfig`, `locationType: Secret`) or a file path (`locationType: Path`) referenced by `MultiKueueCluster`, or come from a `ClusterProfile` (`clusterSource.clusterProfileRef`).
- **Version skew.** Worker clusters must run a Kueue version compatible with the manager — cross-version mirror-Workload fields can drift.
- **Observability.** Metrics expose both manager-side admission and mirror-side dispatch; both should be scraped for end-to-end visibility. See [metrics](metrics.md).
- **Plain Pods caveat.** Because plain Pods aren't owned by a controller the manager can suspend, enabling MultiKueue for plain Pods required extra glue ([issue #2341](https://github.com/kubernetes-sigs/kueue/issues/2341)).

## Clearing `status.nominatedClusterNames` via MutatingAdmissionPolicy

External dispatchers nominate worker clusters with their **own** Server-Side Apply field manager (e.g. `fieldManager: "my-external-dispatcher"`). SSA then tracks ownership of `.status.nominatedClusterNames` under that manager, and Kueue's attempt to clear the field to `nil` under the `kueue-admission` manager lost to a field-manager conflict, leaving a stale nomination behind.

[PR #13749](https://github.com/kubernetes-sigs/kueue/pull/13749) (fixes #6185; cherry-picks [PR #14643](https://github.com/kubernetes-sigs/kueue/pull/14643), [PR #14659](https://github.com/kubernetes-sigs/kueue/pull/14659)) solves this **inside kube-apiserver** with a static **MutatingAdmissionPolicy** (MAP v1) rather than a mutating webhook — deliberately, to avoid the extra API-server latency and out-of-process call an UPDATE webhook would add:

- manifests live in `config/components/map/` (Kustomize) and `charts/kueue/templates/map/` (Helm). The MAP is off by default. Helm has `enableMutatingAdmissionPolicy: false` in `values.yaml` ("requires K8s 1.36+"). Kustomize `config/default` has the component commented out (`#- ../components/map`)[^charts-kueue-values.yaml-631b][^config-default-kustomization.yaml-631b];
- CEL `matchConditions` clear `status.nominatedClusterNames` when `status.clusterName` is **newly set** (the Workload was admitted) or when an `Evicted: True` condition is **newly added**;
- the earlier attempt to extend the `mworkload.kb.io` mutating webhook to UPDATE was reverted; it keeps `verbs=create`.

GitOps note: rendering the MAP templates with `helm template` is not yet supported everywhere ([issue #14592](https://github.com/kubernetes-sigs/kueue/issues/14592), open).

## Worker ClusterQueues should allow preemption (pr-20311)

The manager reserves quota against its own ClusterQueue. It does not know how the free quota is split across the workers. Thus, the manager can reserve quota for a Workload that no single worker can admit, because the free quota is fragmented. The setup guide now tells users to set `spec.preemption` on the worker ClusterQueues that receive Workloads from the manager. Then such a Workload can preempt lower-priority Workloads on a worker. If a worker has no lower-priority Workloads, the Workload can still stay pending. If the worker ClusterQueues share a Cohort, also set `reclaimWithinCohort`[^site-content-en-docs-tasks-manage-setup_multikueue.md-a3b8]. The example `site/static/examples/multikueue/worker-setup.yaml` sets `withinClusterQueue: LowerPriority`[^site-static-examples-multikueue-worker-setup.yaml-a3b8]. This is a documentation change only. It does not change the code[^pr-20311].

## Preemption gates are local to each cluster

MultiKueue no longer considers `spec.preemptionGates` when deciding whether a manager Workload and its remote copy are in sync ([PR #14258](https://github.com/kubernetes-sigs/kueue/pull/14258), original #12587). A difference in preemption gates is not treated as out-of-sync (`isRemoteSpecOutOfSync` clears them before the compare). `cloneForCreate` copies the full spec. With `MultiKueueOrchestratedPreemption` (Beta, on), when `nominateAndSynchronizeWorkers` creates copies on the nominated workers (`cloneForCreate(…, true)`), it clears the manager gates and adds the MultiKueue gate. When a component Workload goes to the cluster that its job already uses (`syncToSingleCluster`), and when the gate is off, the manager gates are copied to the worker[^pkg-controller-admissionchecks-multikueue-workload.go-631b]. Before the fix, creating a MultiKueue Workload that carried a preemption gate produced an infinite sync-and-delete loop on the worker clusters. See [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md).

## Worker Job TTL

MultiKueue used to copy `spec.ttlSecondsAfterFinished` from the manager Job onto the remote worker Job. The worker's TTL controller could then delete the completed remote Job **before** MultiKueue synced its terminal status back, so the manager saw the remote as missing and dispatched the completed Job again.

[PR #14734](https://github.com/kubernetes-sigs/kueue/pull/14734) omits the field when creating a remote Job, behind `MultiKueueBatchJobClearingTTLSecondsAfterFinishedOnWorkerCluster` (**Alpha/off**, also in v0.20: #15126 downgraded it before v0.20.0; the release-0.18 / release-0.19 backports [PR #14827](https://github.com/kubernetes-sigs/kueue/pull/14827), [PR #14828](https://github.com/kubernetes-sigs/kueue/pull/14828) are Alpha/off too). Existing remote Jobs are not modified. With the gate on, the lifecycle is:

1. the manager Job keeps its configured `spec.ttlSecondsAfterFinished`;
2. the remote Job is created without it;
3. the worker TTL controller leaves the completed remote Job alone, so MultiKueue can sync terminal status back;
4. the manager Job completes and is deleted by its own TTL policy;
5. MultiKueue removes the remote Job as part of manager-side cleanup.

The general problem — worker-side self-cleanup policies across all MultiKueue integrations — is tracked in [issue #14779](https://github.com/kubernetes-sigs/kueue/issues/14779) (open), and preserving fields the manager's typed struct does not model is [issue #14837](https://github.com/kubernetes-sigs/kueue/issues/14837) (open).

## AdmissionCheck `observedGeneration` is refreshed on config change

The MultiKueue AdmissionCheck reconciler skipped the status update whenever the `Active` condition's status, reason and message were unchanged. Updating the check's parameters to a *different but equally healthy* MultiKueueConfig therefore left `observedGeneration` pointing at the old generation, even though the new configuration had been evaluated successfully. [PR #14838](https://github.com/kubernetes-sigs/kueue/pull/14838) refreshes it (cherry-picks [PR #14914](https://github.com/kubernetes-sigs/kueue/pull/14914), [PR #14915](https://github.com/kubernetes-sigs/kueue/pull/14915), [PR #14931](https://github.com/kubernetes-sigs/kueue/pull/14931), [PR #14933](https://github.com/kubernetes-sigs/kueue/pull/14933), [PR #14934](https://github.com/kubernetes-sigs/kueue/pull/14934)).

`cmpConditionState` was intentionally **not** changed: event handlers use the same helper to detect meaningful health-state transitions, and broadening it would trigger extra reconciles.

## Manager → worker clients: `clientConnection` QPS/Burst now applies (v0.20, Beta)

`newClientWithWatch` (`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`) used to build each worker cluster's client from the kubeconfig without touching `restConfig.QPS`/`Burst`, so the manager→worker leg ran at client-go's defaults (**QPS 5 / Burst 10**) while Kueue's own client uses `clientConnection` (defaults 300/500). A burst of 1000 Workloads across 10 workers took ~15 minutes to admit; a PoC with QPS=Burst=500 brought it to ~1.5 minutes[^issue-14973].

Gate **`MultiKueueReuseClientConnectionConfigForWorkers`** (**Beta, default on since v0.20**, depends on `MultiKueue`) makes `clientConfig.toRESTConfig()` copy the Configuration's `clientConnection.qps`/`burst` into each worker `rest.Config`. Because `rest.Config` ignores QPS/Burst when a `RateLimiter` is already set, the code clears any existing limiter and installs a fresh **per-cluster** token bucket (unset values fall back to `rest.DefaultQPS/DefaultBurst`); a negative QPS disables throttling. The direct client and the remote informer cache built from that config share the same per-cluster budget. Disable the gate to restore the old 5/10 behaviour[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go][^pkg-features-kube_features.go]. See [performance-and-scale: Client-side rate limiting](performance-and-scale.md#client-side-rate-limiting).

Provenance and versions: [PR #15280](https://github.com/kubernetes-sigs/kueue/pull/15280) (fixes issue-14973) merged with the gate first written as `MultiKueueClientConnection` and renamed `MultiKueueReuseClientConnectionConfigForWorkers` in review. It is **Beta/on in v0.20.0**. The backports are **Alpha/off**: v0.19.4 and v0.18.8. The companion fix #15310 ("share one rate limiter across per-worker MultiKueue REST clients") makes the direct client and the remote informer cache of **one** worker draw from one token bucket, instead of each building its own. It shipped in v0.20.0, v0.19.4 (#15326) and v0.18.8 ([PR #15387](https://github.com/kubernetes-sigs/kueue/pull/15387))[^pr-15280][^pr-15387][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md]. With the gate on, the budget is therefore **per worker cluster**, not one global budget across all workers.

## A worker-local WorkloadPriorityClass can overwrite a remote Workload's priority

The manager owns the priority of a dispatched Workload; a same-named class on the worker with a different value can silently re-price it. See [workload-priority: Worker-cluster classes must not re-price MultiKueue remote Workloads](workload-priority.md#worker-cluster-classes-must-not-re-price-multikueue-remote-workloads).

## Elastic RayCluster with in-tree autoscaling

By default an elastic RayCluster with `enableInTreeAutoscaling` is rejected under MultiKueue ([elastic-jobs: MultiKueue rejects an autoscaling elastic RayCluster](elastic-jobs.md#multikueue-rejects-an-autoscaling-elastic-raycluster), pr-14061).

**Why the rejection exists ([PR #13244](https://github.com/kubernetes-sigs/kueue/pull/13244)).** An earlier change (#12885) cleared `enableInTreeAutoscaling` on the *remote* copy, but `BuildPodSets` on the manager still counted the autoscaler sidecar in the head PodSet. The worker then derived PodSets **without** the sidecar and judged the prebuilt Workload `OutOfSync`, finishing it right after admission. The manager reacted by creating a replacement slice and deleting the remote Workload. #13244 resolves the inconsistency by keeping that combination out of the system. The webhook rejects it (`validateElasticJob`), `copyJobSpec` now copies the spec unchanged (**no strip**), and `syncWorkerReplicas` syncs only each worker group's `Replicas` and `NumOfHosts`. Manual manager → worker replica edits with autoscaling off still work. Shipped in v0.20.0, v0.19.1 (#13563) and v0.18.5[^pr-13244][^pkg-controller-jobs-raycluster-raycluster_multikueue_adapter.go][^CHANGELOG-CHANGELOG-0.19.md]. **Correction (2026-10-21)**: this page used to say the adapter clears `enableInTreeAutoscaling` on the remote copy. That was true only before #13244.

**v0.20 adds an opt-in**: gate `MultiKueueRayInTreeAutoscaling` (**Alpha, off by default**, KEP-13243) allows worker-side Ray in-tree autoscaling for MultiKueue-managed elastic RayCluster/RayJob (#13435). On `main`, its dependencies are `MultiKueue` and `ElasticJobsViaWorkloadSlices` ([`kube_features.go:1164`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/features/kube_features.go#L1164))[^pkg-features-kube_features.go-bb9d]. History: [PR #16470](https://github.com/kubernetes-sigs/kueue/pull/16470) (v0.20.1, also in v0.21) added `SkipChildJobSuspension` as a third dependency. In those releases, Kueue fails startup validation if that gate is disabled or unset, because the generic child-job suspension raced with slice replacement and suspended the running child RayCluster. [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212) removed the dependency on `main`, because the child-job path now checks the slice chain. The release-0.20 backport, [PR #21172](https://github.com/kubernetes-sigs/kueue/pull/21172), shipped in v0.20.11 and removes the dependency there too[^CHANGELOG-CHANGELOG-0.20.md-354e] (see [Elastic job stopped when two scale-ups were admitted in quick succession](#elastic-job-stopped-when-two-scale-ups-were-admitted-in-quick-succession-v020--v019-backports))[^pr-20212]. See also [job-framework-interface: Child jobs: `SkipChildJobSuspension`](job-framework-interface.md#child-jobs-skipchildjobsuspension). Validation in the shared `raycluster` helper[^pkg-controller-jobs-raycluster-common.go]:

- `enableInTreeAutoscaling` without workload slicing is rejected with "a kueue-managed job can use autoscaling only as an elastic job: enable the ElasticJobsViaWorkloadSlices feature gate and set the "kueue.x-k8s.io/elastic-job": "true" annotation". This wording is from [PR #13996](https://github.com/kubernetes-sigs/kueue/pull/13996), and it is built from `workloadslicing.EnabledAnnotationKey/Value`, so it cannot drift from the constant.
- A MultiKueue-managed elastic job with autoscaling and the gate off is rejected with "in-tree autoscaling for a MultiKueue-managed elastic job requires enabling the MultiKueueRayInTreeAutoscaling feature gate". **Correction (2026-10-21)**: this page quoted the message as "...elastic RayCluster requires...".
- In v0.20.0–v0.20.2, a MultiKueue-managed **RayService** with in-tree autoscaling is always forbidden ("...is not supported"), even with the gate on. #16260 (v0.20.0) extended the rejection to RayJob and RayService. [PR #16259](https://github.com/kubernetes-sigs/kueue/pull/16259) lifts it for RayService on `main` and release-0.20 (see the next section). Worker-side replica changes flow back to the manager as runtime annotations; for a RayJob the reverse sync is triggered directly by the worker-side child RayCluster (pr-16315), and evicted elastic slices have their remote objects removed (pr-15871). See [elastic-jobs: MultiKueue and elastic slices](elastic-jobs.md#multikueue-and-elastic-slices).

## RayService worker autoscaling

[PR #16259](https://github.com/kubernetes-sigs/kueue/pull/16259) extends worker-side Ray autoscaling to RayService when workload slicing and `MultiKueueRayInTreeAutoscaling` (**Alpha, off**; requires `MultiKueue` and `ElasticJobsViaWorkloadSlices` on `main`, and also `SkipChildJobSuspension` in v0.20.1-v0.21) are on[^pr-16259][^pkg-controller-jobs-ray-ray_multikueue_adapter.go][^pkg-controller-jobs-rayservice-rayservice_multikueue_adapter.go]:

- `workerOwnsReplicas` is true for an elastic job with autoscaling and the gate on. Then the manager never pushes replica counts to the worker.
- On each `SyncJob`, `reflectRuntimeState` reads the worker's state and writes it onto the manager copy as runtime annotations (`SetRuntimeWorkerStateAnnotations`). For RayService, `fetchActiveRayClusterWorkerState` reads `status.activeServiceStatus.rayClusterName` on the worker RayService and returns that RayCluster's `WorkerGroupPodCounts` plus a revision (`<UID>-<generation>`). It returns nothing while the RayService is suspended or has no active cluster. The lookup checks that the RayService controls the active RayCluster and that the cluster has only worker groups the service declares.
- A change in the runtime counts produces a new or updated workload slice on the manager. After the replacement slice is admitted, `repointPrebuiltWorkload` points the worker RayService's prebuilt-workload marker at it. If the counts did not change in this pass, the repoint happens at once; otherwise it waits for the next reconcile.
- Limit: only the **active** RayCluster is followed. A pending RayCluster during a zero-downtime upgrade, and the period when both exist, are not handled (issue-17099, open; TODO in `fetchActiveRayClusterWorkerState`).

**`serveConfigV2` during autoscaling ([PR #17464](https://github.com/kubernetes-sigs/kueue/pull/17464)).** In autoscaling mode the Ray adapter returned right after syncing runtime counts. So a `serveConfigV2` edit on the manager never reached the worker. Now the adapter continues to the `MultiKueueRemoteSpecSync` step after the runtime sync, and KubeRay updates the active RayCluster in place. The deferred repoint is kept when runtime counts change. The e2e test drives worker counts `0 → 2 → 0 → 1` by changing only `serveConfigV2`, with the RayService and active RayCluster UIDs unchanged[^pr-17464].

Releases: `main` and release-0.20 only ([PR #17466](https://github.com/kubernetes-sigs/kueue/pull/17466) for #16259, [PR #17513](https://github.com/kubernetes-sigs/kueue/pull/17513) for #17464), merged 2026-10-20, after v0.20.2. Not on release-0.19. See [integration-rayjob: MultiKueue: RayService worker autoscaling](integration-rayjob.md#multikueue-rayservice-worker-autoscaling).

## Manager-side gate `MultiKueueRemoteSpecSync`

**Beta, default on since v0.20.** Forwards manager-side spec changes made after admission onto the worker copy. Today the only such change is a RayService `serveConfigV2` edit. The gate also watches the manager job so the change propagates promptly rather than on the next periodic requeue[^pkg-features-kube_features.go].

How it works ([PR #14036](https://github.com/kubernetes-sigs/kueue/pull/14036); source: pr-14036.md):

- Before this, a dispatched RayService was **create-once**. `SyncJob` copied status back but never re-applied the manager spec, so a `serveConfigV2` edit on the manager was silently dropped. KubeRay applies `serveConfigV2` *in place* to the existing RayCluster, moving deployments `UPDATING → HEALTHY`, with no new Pods.
- `RemoteSpecSyncer[PtrT]` (`NeedsSync` / `Apply`) plus the `WithRemoteSpecSync` option on the shared Ray MultiKueue adapter. The adapter owns the mechanism (detect on reconcile, patch the remote in place, keep the MultiKueue metadata). Each job type owns the policy. RayService forwards **only `serveConfigV2`**. Changes to `rayClusterConfig` and `upgradeStrategy` (zero-downtime upgrade) are **not** propagated; issue-17099 is open for that.
- Prompt trigger: the edit changes neither PodSets nor quota, so the Workload does not change and nothing would reconcile until the `workerLostTimeout` requeue (default 15 min). An optional adapter interface **`MultiKueueLocalJobWatcher`** (`NewEmptyLocalJob`; create-once adapters return `nil`) registers a watch on the manager job. `localJobHandler` acts only when the job's `metadata.generation` changes, so status-only updates cannot cause a sync feedback loop. It finds the Workloads of the job through the owner-reference index. Since [PR #19181](https://github.com/kubernetes-sigs/kueue/pull/19181), it enqueues one Workload for each worker. It skips Workloads without a worker, and finished, evicted or deleted Workloads.[^pkg-controller-admissionchecks-multikueue-workload.go-jobhandler-354e][^pr-19181]
- If the RayService CRD is not installed, the informer must not crash the manager. This was found during review.
- With worker-side autoscaling on, the spec sync now runs after the runtime-count sync instead of being skipped ([PR #17464](https://github.com/kubernetes-sigs/kueue/pull/17464); see [RayService worker autoscaling](#rayservice-worker-autoscaling)).
- Versions: Beta/on in v0.20.0. Backported to v0.19.1 and v0.18.5[^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md].

## Recovering a replaced slice that was not finished (worker side)

When a workload slice scales, the scheduler reserves quota for the replacement and then finishes the old slice. If that finish fails, for example on an update conflict, the old slice keeps holding quota. The ordinary job reconcile recovers from this, but the **prebuilt-workload** path used by MultiKueue workers did not. [PR #16473](https://github.com/kubernetes-sigs/kueue/pull/16473) adds `FinishReplacedWorkloadSlices` to prebuilt job reconciliation. A slice is finished there when some replacement points at it via `replacement-for` and that replacement holds quota and is neither evicted nor finished. Ordinary slice normalization is unchanged. Shipped in **v0.20.1** ([PR #16772](https://github.com/kubernetes-sigs/kueue/pull/16772))[^pr-16473][^CHANGELOG-CHANGELOG-0.20.md]. See [elastic-jobs: MultiKueue and elastic slices](elastic-jobs.md#multikueue-and-elastic-slices).

## Remote `OwnerNotFound` finishes are treated as sync failures

On main, `reconcileGroup` sets `isSyncFailure` for a remote `Finished` condition with reason `OwnerNotFound`, or with reason `OutOfSync` when the Workload is not elastic. Elastic Workloads use `OutOfSync` for the slice replacement, so that reason does not reset them. The worker side can see `OwnerNotFound` because of a race between its Pod reconciler and its Workload reconciler, which can decide that the Workload has no owner. For a sync failure, the controller always returns and never mirrors the `Finished` condition. It patches the check to `Retry` only while the check is `Ready`, with the message "Remote workload on worker cluster ... is out of sync with its user job, resetting for re-dispatch", and records a `Warning` event. The `Ready` condition prevents a second reconcile that sees `Retry` from finishing the Workload[^pr-14997][^pkg-controller-admissionchecks-multikueue-workload.go-syncfailure-a3b8].

A remote Workload that finished with reason `OwnerNotFound` was mirrored back verbatim. That permanently finished the manager Workload and left the manager Pod's scheduling gates stuck. Such a finish is now treated like `OutOfSync`: the admission check is reset and the Workload is re-dispatched (#14997). Shipped in v0.20.0, v0.19.3 and v0.18.7 ([PR #15092](https://github.com/kubernetes-sigs/kueue/pull/15092))[^pr-15092][^CHANGELOG-CHANGELOG-0.20.md].

## Remote cleanup for jobs with several Workloads (LeaderWorkerSet)

A LeaderWorkerSet creates one Workload per group, but all its groups share **one** LeaderWorkerSet on the worker. `wlGroup.RemoveRemoteObjects` deletes the remote controller object first, then the remote Workload. So when one group's Workload finished, was evicted, or was deleted by a scale-down, the shared remote LeaderWorkerSet was deleted, and the other groups still running there were stopped and then recreated ([PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612))[^pr-16612].

Since [PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612)[^pkg-controller-admissionchecks-multikueue-workload.go]:

- `jobHasMultipleWorkloads()` is true when the adapter implements `jobframework.MultiKueueMultiWorkloadAdapter`. At the snapshot that is only LeaderWorkerSet.
- `removeUnsharedRemoteObjects(cluster)` calls `removeUnsharedObjects`, which handles such jobs. If `hasOtherWorkloadsOnCluster` reports another Workload of the same job on that cluster, it deletes only the remote Workload (`deleteRemoteWorkload` removes the `ResourceInUse` finalizer, then deletes the Workload). Otherwise it falls back to the internal `removeRemoteObjects`[^pkg-controller-admissionchecks-multikueue-workload.go-631b].
- `hasOtherWorkloadsOnCluster` reads **manager** Workloads only (`listComponentWorkloads` on the local client), so nothing is listed on the worker. It skips the Workload itself and any Workload that is being deleted, is finished, or has no quota reservation. A Workload counts if `status.clusterName` is the cluster or `status.nominatedClusterNames` contains it.
- Only two call sites use the new helper: the deleted-Workload path in `Reconcile`, and step 2 of `reconcileGroup` (the local Workload is finished or has no quota reservation). The other `RemoveRemoteObjects` call sites are unchanged. They handle cases like removing remotes from clusters that were not chosen.
- Scale-down: the remote LeaderWorkerSet now survives, so it is no longer recreated at the new size. When a group Workload is deleted, `enqueueComponentWorkloads` sends the job's other Workloads to `wlUpdateCh`. The LeaderWorkerSet adapter's `SyncJob` then patches the remote `spec.replicas` **down** to the local value. It never raises it. See [integration-leaderworkerset: MultiKueue](integration-leaderworkerset.md#multikueue).

Releases: `main` (merged 2026-10-22), release-0.20 ([PR #17644](https://github.com/kubernetes-sigs/kueue/pull/17644)) and release-0.19 ([PR #17647](https://github.com/kubernetes-sigs/kueue/pull/17647), a manual cherry-pick). It shipped in v0.20.4 and v0.19.11[^pr-17644][^pr-17647][^CHANGELOG-CHANGELOG-0.20.md-631b][^CHANGELOG-CHANGELOG-0.19.md-631b].

## Manager-side status reset after a requeue (`MultiKueueLocalStatusResetter`)

The Pod adapter copies the worker Pod's status onto the gated manager Pod. When the Workload was evicted on the worker and requeued, the worker Pod was deleted, but the manager Pod kept the copied status (phase `Running`, Pod IP, container statuses) until it was dispatched again. So the manager reported a queued Pod as running ([PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420))[^pr-17420].

[PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420) adds the optional adapter interface `jobframework.MultiKueueLocalStatusResetter` with `ResetLocalStatus(ctx, localClient, key) error`. The reconciler calls it through `wlReconciler.resetLocalStatus`, which does nothing for adapters that do not implement it[^pkg-controller-jobframework-multikueue.go][^pkg-controller-admissionchecks-multikueue-workload.go]. It is called in two places:

1. **Step 2 of `reconcileGroup`**: the local Workload has no quota reservation and is not finished. The reset runs after the remote objects are removed, and its error is added to the returned errors.
2. **Step 6c**: no remote Workload is admitted (the AdmissionCheck is not `Ready`), and every worker cluster is reachable. This covers a Workload that gets quota again before any reconcile sees it without quota, in which case step 2 never runs. A failed reset does not block nomination. Its error is joined with the result of `nominateAndSynchronizeWorkers`, or returned when cluster nomination is skipped, so the reconcile is retried.

The interface contract: the reset may run on every reconcile, so it must not write when there is nothing to reset, and a missing local object is not an error. The Pod adapter implements it (see [integration-plain-pod: MultiKueue](integration-plain-pod.md#multikueue)). Since [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743) (fixes [issue #17485](https://github.com/kubernetes-sigs/kueue/issues/17485)), it also resets each Pod of a pod group, and `PodActivity` treats a gated Pod as inactive. Before, an evicted pod group on the manager kept its quota, because its gated Pods had the copied phase `Running` and counted as active (see [pod-group](pod-group.md))[^pr-17743][^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8]. Since PR #20298, the batch/Job adapter implements it too (see the next subsection).

### Known limitation: only batch/Job and Pod reset the local status (issue-20952)

On main, only the batch/Job and the Pod MultiKueue adapters implement `ResetLocalStatus`[^pkg-controller-jobs-job-job_multikueue_adapter.go-reset-a3b8]. For JobSet, TrainJob, SparkApplication, MPIJob, the Kubeflow training jobs and AppWrapper, `resetLocalStatus` does nothing. If such a Workload is evicted while the manager object still has the active status copied from the worker, and the remote objects disappear before the worker reports the end, the stale active status stays. Thus, the eviction does not finish, and `QuotaReserved` is not released on the manager[^issue-20952]. [PR #20953](https://github.com/kubernetes-sigs/kueue/pull/20953) proposes the adapters.

### batch/Job: the copied `active` count is reset (pr-20298, fixes issue-20267)

No job controller updates a manager Job that MultiKueue manages. The manager Job keeps the `status.active` that MultiKueue copied from the worker. If the remote Job is removed before its final status is copied back, `status.active` stays above zero. The job reconciler then sees an active Job, so an evicted Workload never releases its quota. On Kubernetes 1.36+ the stuck Job also gives repeated `restore info: ... field is immutable` errors[^pr-20298][^issue-20267].

The batch/Job `ResetLocalStatus` ([`job_multikueue_adapter.go:240`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/jobs/job/job_multikueue_adapter.go#L240)) does these steps[^pkg-controller-jobs-job-job_multikueue_adapter.go-68f4]:

1. It gets the local Job. A missing Job is not an error.
2. It does nothing if `spec.managedBy` is not `kueue.x-k8s.io/multikueue`, if the Job has a deletion timestamp, or if the Job is finished.
3. It does nothing if `status.active` is 0 and `status.ready` is 0 or nil.
4. Else it patches the status: `active` becomes 0, and `ready` becomes 0 when it is set. It changes no other field. The API server rejects a `ready` count that is larger than `active`.

Two guards in the Workload reconciler ([`workload.go`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/admissionchecks/multikueue/workload.go#L150-L179))[^pkg-controller-admissionchecks-multikueue-workload.go-68f4]:

- **Elastic Workloads are skipped.** `localStatusResetter` returns no resetter when `IsElasticWorkload()` is true. All slices of an elastic job share one job, and the remote job can still run while one slice has no admitted remote.
- **Step 6c waits for all workers.** Eviction clears `status.clusterName`, so the reconciler does not know which worker ran the Job. `mayHaveUnreadRemotes` is true when any worker cluster could not be read. Then step 6c does not reset the status. For an evicted Workload it returns `RequeueAfter: workerLostTimeout` (default 15 minutes) and does not continue to nomination. A code TODO proposes a check of only the clusters that can hold remote objects.

Step 2 (`deleteRemoteWorkloads`) does not have this guard. It resets the status of a Workload without quota reservation that is not finished, and it requeues after `workerLostTimeout` while a cluster is unavailable[^pkg-controller-admissionchecks-multikueue-workload.go-68f4].

The PR fixes the flake of the e2e test `Should allow to mutate kueue.x-k8s.io/priority-class (other workers)`. There, the remote of the preempted Job was deleted as out of sync while worker1 deactivated it, so the second Job was never admitted[^pr-20298][^issue-20267]. [PR #15682](https://github.com/kubernetes-sigs/kueue/pull/15682) proposes to keep the remote while an evicted Workload is still stopping. PR #20298 handles a remote that is gone for any reason. Merged to main on 2026-12-10, milestone v0.22[^pr-20298]. It shipped in v0.21.1 (#20909) and v0.20.10 (#20913)[^CHANGELOG-CHANGELOG-0.21.md-d97b][^CHANGELOG-CHANGELOG-0.20.md-d97b].

Releases: `main` (merged 2026-10-26) and release-0.20 ([PR #17738](https://github.com/kubernetes-sigs/kueue/pull/17738)). It shipped in v0.20.4 (#17738) and v0.21.0 (#17420). The 0.19 release notes do not list it[^pr-17420][^pr-17738][^CHANGELOG-CHANGELOG-0.20.md-631b][^CHANGELOG-CHANGELOG-0.21.md-631b].

## batch/Job: the manager's `status.failed` never decreases

A batch/Job that is re-dispatched after an eviction (for example `EvictedDueToNodeFailures`) gets a new worker Job that starts at `status.failed=0`. The adapter used to copy the remote status onto the manager Job as-is. On Kubernetes 1.35+ the API server rejects any status update that lowers `status.failed` on a `managedBy` Job ("cannot decrease the failed counter"). So the manager Job never showed the new worker's active and ready Pods, the Workload hit the `PodsReady` timeout, and it was evicted again, in a loop ([issue #17047](https://github.com/kubernetes-sigs/kueue/issues/17047))[^pr-17059][^issue-17047].

[PR #17059](https://github.com/kubernetes-sigs/kueue/pull/17059) routes every status-copying branch of `determineStatusUpdate` through `mergeJobStatus(local, remote)`. That function deep-copies the remote status and sets `Failed = max(local.Failed, remote.Failed)`. Everything else (active, ready, conditions, `succeeded`) is still copied from the worker. Since PR #20451, an unsuspended manager Job keeps its own `startTime` when it is set. The worker `startTime` is copied only when the manager has none (see the next section)[^pkg-controller-jobs-job-job_multikueue_adapter.go-631b]. On the manager, `status.failed` is informational only, because the worker enforces backoff limits. Only `failed` is clamped. Clamping `succeeded` was split out of the PR in review. A reviewer noted that `succeeded` can legitimately decrease when a Job shrinks, so it needs its own formula[^pr-17059][^pkg-controller-jobs-job-job_multikueue_adapter.go]. See [integration-batchjob: MultiKueue](integration-batchjob.md#multikueue).

Shipped in **v0.20.3** (#17569) and **v0.19.10** (listed as #17059; release-0.19 cherry-pick [PR #17574](https://github.com/kubernetes-sigs/kueue/pull/17574))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^pr-17569][^pr-17574].

## batch/Job: the manager's `status.startTime` is kept (pr-20451, fixes issue-20446)

The worker may preempt a Workload and re-admit it within a second. The manager does not see the eviction, so its Job stays unsuspended with the old `status.startTime`. The worker Job was suspended and resumed, so it has a new `startTime` (or none, while it is evicted). The adapter copied the worker status, and the API server then rejected every sync. The error is `status.startTime: Required value: startTime cannot be removed for unsuspended job`. The check is `RejectStartTimeUpdateForUnsuspendedJob` (Kubernetes 1.35+). It rejects any change of a non-nil `startTime`, not only a removal[^issue-20446].

Effect: the manager Job stays `active: 1`, the Workload stays `Admitted` and holds quota, and the final sync after the worker Job completes also fails. If the worker Job has `ttlSecondsAfterFinished`, the TTL controller deletes the finished worker Job later. The manager may then create the Job on the worker again, so a finished Job can run a second time. The workaround was to delete the manager Job by hand[^issue-20446].

[PR #20451](https://github.com/kubernetes-sigs/kueue/pull/20451) (merged 2026-12-09, milestone v0.22) changes `determineStatusUpdate`. It shipped in v0.21.1 (#20877)[^CHANGELOG-CHANGELOG-0.21.md-d97b]. Everything else still comes from the worker through `mergeJobStatus`. While the local Job is **unsuspended**, `status.startTime` follows these rules:

1. Keep the manager `startTime` when it is set. The API cannot change it, and on the manager it is informational only.
2. If the manager `startTime` is nil, take the worker value. Kueue does not set the manager `startTime`. The API allows nil to set. A finished Job without `startTime` is rejected (`RejectFinishedJobWithoutStartTime`).
3. If the worker `completionTime` is before the kept `startTime`, raise `completionTime` to the `startTime`. The clocks of the two clusters can differ. The API requires `completionTime >= startTime` (`RejectCompletionTimeBeforeStartTime`). The adapter logs the clamp at V(3).

There is no resume exception. The API server allows a `startTime` change while a Job resumes, but the `isJobResuming` exemption does not exist in Kubernetes 1.32.0-1.32.9, 1.33.0-1.33.5 and 1.34.0-1.34.1. It also depends on a sync landing inside the short suspension window. When the local Job is suspended, `startTime` is still synced as before[^pr-20451][^pkg-controller-jobs-job-job_multikueue_adapter.go-631b].

Constraint for new code: when you copy a worker status onto a `managedBy` Job, check which status fields the API server validates for an unsuspended Job (`failed`, `startTime`, `completionTime`). See [batch/Job: the manager's `status.failed` never decreases](#batchjob-the-managers-statusfailed-never-decreases).

## `MultiKueueKubeConfigPathValidation` is Beta (v0.20)

[PR #13706](https://github.com/kubernetes-sigs/kueue/pull/13706) (fixes #13704) graduated the gate to **Beta, on by default in v0.20** (Alpha since 0.19). `MultiKueueCluster` kubeconfigs with `locationType: Path` must then live under **`/etc/multikueue/kubeconfigs/`**. Disabling the gate restores any file path, which can expose sensitive files readable by the manager[^pr-13706][^pkg-features-kube_features.go]. See [security](security.md).

## Metrics: `multikueue_workloads_evicted_total`

pr-15288 adds counter `multikueue_workloads_evicted_total{cluster_queue, cluster, reason, replica_role}`, next to `multikueue_workloads_dispatched_total` and `multikueue_workloads_admitted_total`, so operators can see Workloads that keep being admitted on a worker and bounced back for re-admission, and attribute the churn to a specific worker and eviction reason. As with `admitted_total`, a Workload can be counted repeatedly if evicted and re-admitted[^pr-15288][^pkg-metrics-metrics.go]. See [metrics](metrics.md).

## `observedGeneration` refresh on unchanged status (v0.20; MultiKueueCluster and manager ClusterQueue)

The same pattern behind the AdmissionCheck fix above was found in two more reconcilers: they skipped the status write whenever the condition's status/reason/message were unchanged, so an updated spec that was evaluated and left the condition `True` left `observedGeneration` stale.

- **`MultiKueueCluster`** `Active` condition: refreshed after configuration updates that keep the connection healthy (pr-15962; backports pr-15986, pr-15989).
- **Manager `ClusterQueue`** `MultiKueueManagerQuotaAutomation` condition: refreshed after a spec change that leaves the condition unchanged (pr-16140). The condition is removed on `main` with the quota automation (pr-18382).

Clients that wait for `observedGeneration == metadata.generation` before trusting a condition depend on this. `cmpConditionState` (renamed `isConditionEqual` in pr-15985) is still used by event handlers to detect meaningful health transitions and must not be broadened.

## Beta: `MultiKueueOrchestratedPreemption`

Graduated to **Beta, on by default, in v0.20** (pr-16235, tracked by issue-13966.md). The KEP still notes that a concrete Configuration API for the preemption behaviour is planned under issue-9852. Details in [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md).

**Throughput regression fixed ([PR #17157](https://github.com/kubernetes-sigs/kueue/pull/17157)).** Workers no longer write a `Closed` state into `status.preemptionGates` for gates that were never opened, which removed two status writes per replicated Workload. A missing state still means closed. Backports pr-17468 / pr-17469, after v0.20.2 / v0.19.9. Details in [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md)[^pr-17157].

## ClusterProfile (`MultiKueueClusterProfile`, Beta in v0.21)

**Beta, enabled by default on `main` / v0.21** ([PR #18367](https://github.com/kubernetes-sigs/kueue/pull/18367), fixes issue-17133; criteria from the KEP-693 update). Before that it was Alpha (v0.15-v0.20). The bullets below describe the Alpha-era fixes that still apply.

- **CRD installed after startup ([PR #18404](https://github.com/kubernetes-sigs/kueue/pull/18404)).** Kueue previously ignored the `clusterprofiles.multicluster.x-k8s.io` CRD if it appeared after kueue-controller-manager started: a `MultiKueueCluster` with a `clusterProfile` ref stayed inactive (`BadClusterProfile`) until restart. Kueue now waits for the API with `jobframework.WaitForAPI` (the same helper as optional Job CRDs) and then starts the watch. The watch and ClusterProfile reads use a **cache scoped to the Kueue namespace**, because the manager cache has no ClusterProfile entry in this case and RBAC only allows reading them in that namespace. No new condition reason. Shipped in v0.20.6 and v0.19.13 (backports pr-18450, pr-18451)[^pr-18404][^CHANGELOG-CHANGELOG-0.20.md].
- With the gate off, a `MultiKueueCluster` using `clusterProfile` reports `MultiKueueClusterProfileFeatureDisabled`[^pr-18367].


- **No crash without the CRD ([PR #17228](https://github.com/kubernetes-sigs/kueue/pull/17228)).** With the `MultiKueueClusterProfile` gate (**Alpha, off**) on and the optional `clusterprofiles.multicluster.x-k8s.io` CRD not installed, the manager failed to start. `ConfigureClusterProfileCache` already skipped the cache entry, but the cluster controller registered the ClusterProfile watch based on the gate alone. The watch then synced against a cache entry that did not exist, and the manager exited. This also broke kubeconfig-based MultiKueue on such clusters. Kueue now detects the CRD (`config.ClusterProfileCRDPresent`, in `cmd/kueue/app/server.go` since #19568; first in `cmd/kueue/main.go`)[^cmd-kueue-app-server.go-631b] and passes it through `multikueue.WithClusterProfileCRDPresent`. The watch is registered only if the gate is on **and** the CRD exists. Backports: pr-17360 (release-0.20), pr-17362 (release-0.19), merged 2026-10-16, after v0.20.2 / v0.19.9. This is the first step of the Beta work tracked in issue-17133[^pr-17228][^pkg-controller-admissionchecks-multikueue-controllers.go].
- **`v1alpha2` ClusterProfile (`main` only, [PR #17331](https://github.com/kubernetes-sigs/kueue/pull/17331)).** Kueue now builds on `sigs.k8s.io/cluster-inventory-api` v0.2.0 and reads `ClusterProfile` as `multicluster.x-k8s.io/v1alpha2`, not the deprecated `v1alpha1`. It no longer reads `status.credentialProviders`. It applies `tls-server-name`, `insecure-skip-tls-verify` and `disable-compression` from `status.accessProviders[].cluster`. **ACTION REQUIRED** if you use the gate: before upgrading Kueue, upgrade the ClusterProfile CRD to cluster-inventory-api v0.2.0 or later, and make sure your cluster manager sets `status.accessProviders`[^pr-17331].
- **`clusterProfile.accessProviders` in the Kueue configuration ([PR #12011](https://github.com/kubernetes-sigs/kueue/pull/12011), v0.19).** The configuration field `multiKueue.clusterProfile.accessProviders` names the access (credential) plugins that Kueue runs for ClusterProfile clusters. The older `credentialsProviders` field is deprecated. Validation rejects a configuration that sets both fields. Both fields have the same validation rules. The MultiKueue controller uses `accessProviders` when it is set, else `credentialsProviders`[^pkg-config-validation.go-access-354e][^pkg-controller-admissionchecks-multikueue-controllers.go-access-354e]. Note: the PR description says that an `accessProviders` entry wins when both fields name the same provider. The release note of the same PR and the code reject the use of both fields together[^pr-12011].

- **Deleted ClusterProfile is reflected in `Active` (pr-20246; release-0.21 pick pr-20294, in v0.21.1; release-0.20 pick #20842, in v0.20.10).** `clustersReconciler.updateStatus` now always calls `Status().Update`. Before, the `Active` condition of a `MultiKueueCluster` could keep its previous status after the referenced ClusterProfile was deleted, instead of reporting that the ClusterProfile is not found[^pr-20294][^CHANGELOG-CHANGELOG-0.21.md-d97b][^CHANGELOG-CHANGELOG-0.20.md-d97b].

## Reconnect resync cost and dispatch latency (v0.20.5 - v0.20.7)

[PR #16175](https://github.com/kubernetes-sigs/kueue/pull/16175)'s reconnect resync is cheap per Workload but not in aggregate. The manager opens worker watches without a timeout, so the API server's routine expiry (`--min-request-timeout`, 30-60 min) ends a watch, counts as a reconnect, and requeues every manager Workload assigned to or nominated for that worker. The `multikueue_workload` controller runs **one worker**, and each reconcile of an admitted Workload reads the remote Workload from every worker (about 0.2-0.6 s each). On a production manager with ~2,900 Workloads, 2,468 of them replaced elastic slices, new Workloads waited up to ~10 minutes[^pr-18232][^pr-18277]. Four fixes, all merged:

1. **Replaced slices skip remote reads ([PR #18232](https://github.com/kubernetes-sigs/kueue/pull/18232)).** `Reconcile` returns before `readGroup` for a slice finished with reason `WorkloadSliceReplaced` that is not being deleted (`reconcileGroup` already did nothing for it). v0.20.5 / v0.19.12.
2. **Finished Workloads are not requeued by the resync ([PR #18277](https://github.com/kubernetes-sigs/kueue/pull/18277)).** The resync skips Workloads that are finished and not being deleted. This is safe because a re-established watch is opened without `resourceVersion`, so the API server replays `ADDED` for every remote object carrying the origin label and `handleWatchEvent` queues the owning Workload. A finished Workload whose remote objects still exist is therefore still reconciled and step 2 of `reconcileGroup` removes them; one whose remote objects are gone needs nothing. v0.20.5 / v0.19.12. Note: a draft variant of this PR set a `RemoteObjectsRemoved` condition; the merged version does not.
3. **Low-priority requeues ([PR #18407](https://github.com/kubernetes-sigs/kueue/pull/18407)).** Each workload event carries a workqueue priority. The reconnect resync, the remote `ADDED` events of a re-established watch, and the periodic `RequeueAfter: workerLostTimeout` sync of an admitted Workload use `handler.LowPriority`; real events (including new Workloads) are handled first. The priority queue keeps the **highest** priority and **earliest** time of a queued item, so a real event on a resynced Workload still runs at normal priority. The periodic sync had to be low priority too, otherwise every admitted Workload's default-priority timer promoted its low-priority reconnect item. v0.20.7 / v0.19.14.
4. **Initial-list AdmissionCheck events are low priority ([PR #18949](https://github.com/kubernetes-sigs/kueue/pull/18949)).** After a manager restart the AdmissionCheck informer reports every AC as created, and the old hand-written handler queued every Workload using the MultiKueue AC at default priority. The handler is now `handler.EnqueueRequestsFromMapFunc`, so initial-list events get `LowPriority` while a real AC creation or a MultiKueueConfig change still queues normally. AC events are now queued immediately instead of after `eventsBatchPeriod`. v0.20.7 only (release-0.19's workload controller does not watch AdmissionChecks). [PR #19098](https://github.com/kubernetes-sigs/kueue/pull/19098) does the same for the MultiKueueConfig handler (no priority change; filter drops resyncs)[^pr-18407][^pr-18949][^pr-19098][^CHANGELOG-CHANGELOG-0.20.md].

The worker watch timeout is not configurable. Before [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125) (fixes [issue #18115](https://github.com/kubernetes-sigs/kueue/issues/18115), merged 2026-12-17, milestone v0.22), one ended watch of any kind marked the whole worker disconnected and started `workerLostTimeout` for every Workload on it[^issue-18115][^pr-18125]. On `main`, without exec credentials, each watch goroutine opens its watch again when it ends. A watch that ends less than 10 seconds after it opened is opened again after the `retryAfter` backoff. Only the Workload watch decides whether the worker is connected. An adapter watch that cannot open does not disconnect the worker. With exec credentials, the end of any watch still disconnects the worker, and the reconciler reconnects it.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watchloop-354e] No `CHANGELOG/` file lists PR #18125 at kueue@354e0027e.

## No connected cluster: the Workload is retried ([PR #18320](https://github.com/kubernetes-sigs/kueue/pull/18320))

`nominateAndSynchronizeWorkers` nominates only connected clusters (`group.remotes`). With the AllAtOnce dispatcher and **no** connected cluster the nomination was empty, the not-connected check (which loops over nominated clusters) found nothing, and the reconcile returned without error or requeue. The reconnect resync only requeues Workloads whose `status.clusterName` / `nominatedClusterNames` contain the worker, and this Workload had neither, so it stayed `Pending` holding quota forever (e.g. a single worker reconnecting at watch expiry). Now it returns an error when no cluster is connected, so controller-runtime retries with backoff. `nominatedClusterNames` still lists only connected clusters. v0.20.6 / v0.19.13[^pr-18320][^CHANGELOG-CHANGELOG-0.20.md].

## Terminal RayJob status through a replaced slice (pr-18555; release-0.20 pick pr-20187)

An elastic MultiKueue RayJob can finish on the worker while a **replacement** slice still waits for worker quota. The worker RayJob keeps referencing the old slice, but the manager-side reconcile skips a slice finished with `WorkloadSliceReplaced`, so terminal status never reached the manager: the manager job stayed non-terminal, the replacement never finished and remote cleanup never ran. (Issue-18549.) Fix: an optional `jobframework.MultiKueueTerminalJobStatusSyncer` adapter interface, implemented only by the Ray adapter (RayJob completion and failure). For a replaced, non-deleted elastic Workload the MultiKueue workload controller calls it; it verifies the worker object's MultiKueue origin label, the slice's owner UID and that the worker job's prebuilt-workload reference is exactly that slice, then copies **only terminal status**. It does not modify the worker job, repoint slices, change quota or run normal replaced-slice reconciliation, so no extra worker quota is needed. The RayJob adapter registration moved into the Ray integration[^pr-18555][^pr-20187]. Complements the worker-side handling in [Recovering a replaced slice that was not finished (worker side)](#recovering-a-replaced-slice-that-was-not-finished-worker-side).

## Removing a worker from a MultiKueueConfig

Four layered fixes[^pr-16516][^pr-16509][^pr-19173][^pr-19393][^pr-19405][^pr-20192][^pr-20204][^pr-20207]:

- **[PR #16516](https://github.com/kubernetes-sigs/kueue/pull/16516) (v0.20.5 / v0.19.12):** when an eviction clears `status.clusterName`, the workload reconciler remembers the cluster in memory (`previousClusterNames`); if that cluster is no longer in the config it deletes the remote Workload and Job through the still-existing MultiKueueCluster. An earlier GC-based version was dropped because it wrongly deleted remote workloads when one worker was registered as several MultiKueueClusters. Not restart-safe.
- **[PR #16509](https://github.com/kubernetes-sigs/kueue/pull/16509) (v0.20.7 / v0.19.14; supersedes the "delete" intent for admitted workloads):** removing a cluster from the config now only stops **new dispatches**. The reconciler keeps reading the admitting cluster while its `MultiKueueCluster` object exists, so a Workload already admitted there keeps running until it finishes and its remote objects are cleaned up. A disconnected admitting cluster gets the usual `workerLostTimeout` grace; a Workload whose admitting cluster has no `MultiKueueCluster` object is still retried immediately. Before, the Workload was re-dispatched elsewhere while the original ran on, so the same job ran twice.
- **[PR #19173](https://github.com/kubernetes-sigs/kueue/pull/19173) (main; release-0.20 pick pr-20192 merged 2026-12-01):** restart-safe cleanup. The garbage collector, which already lists remote Workloads per worker, hands a worker to the workload reconciler when the local Workload neither names nor nominates it; the existing previous-cluster cleanup then deletes the remote objects within one `gcInterval` of the worker connecting. Regression fixed by [PR #19393](https://github.com/kubernetes-sigs/kueue/pull/19393): when two `MultiKueueCluster`s point at the same worker cluster, the GC of the cluster a workload does *not* name saw the workload's in-use remote objects as "left behind" and deleted them. Removal is now skipped when the remote Workload found via the previous cluster has the **same UID** as the one the workload reads through one of its own clusters.
- **[PR #19405](https://github.com/kubernetes-sigs/kueue/pull/19405) (follow-up to pr-19393; picks pr-20204 to release-0.21, pr-20207 to release-0.20, both merged 2026-12-01):** the same-UID check of pr-19393 works only if the workload can still read its remote Workload through its *own* cluster entry. When two `MultiKueueCluster` entries point at one worker and the entry the workload was admitted through disconnects, cleanup via the other entry saw the remote Workload as unclaimed and deleted the remote Workload **and running Job** within about a second, long before `workerLostTimeout`. Cleanup through another `MultiKueueCluster` is now **deferred** while the workload's own cluster is disconnected and the workload is unfinished; it is retried on reconnect (pr-19393 check runs again) or proceeds once the workload is evicted. Code: `pkg/controller/admissionchecks/multikueue/workload.go`. Pointing several entries at one worker is not an endorsed setup, but the e2e suites depend on it[^pr-19405].

## Admission check and event behaviour on the manager

- **Pending message names the worker reason ([PR #18102](https://github.com/kubernetes-sigs/kueue/pull/18102), fixes issue-17922; v0.20.6).** When no worker reserves quota the MultiKueue check used to stay `Pending` with an empty message. It now lists each worker's `QuotaReserved` reason and message (e.g. `DRAResourcesUnresolved`), identifies unreachable workers, refreshes when worker status changes, and is cleared once a worker reserves quota. Unrelated messages are preserved; admission behaviour is unchanged.
- **Admitted event only once ([PR #17934](https://github.com/kubernetes-sigs/kueue/pull/17934), fixes #17806; v0.20.5 / v0.19.12).** `syncAdmittingRemoteState` used to re-patch the check and emit `The workload was admitted on "<worker>"` on every reconcile, including the `workerLostTimeout` requeue. The patch only refreshed `LastTransitionTime`, which is no longer needed because worker loss is detected from connection state (`admittingWorkerLostSince`). It now updates the check only if it is `Pending`, or `Ready` with a missing/mismatched `status.clusterName` (unset: filled in; mismatched: the immutability error). The event fires only when the check was not `Ready` before the patch, so back-filling `clusterName` on a `Ready` check emits nothing.
- **DRA CEL selectors on the manager ([PR #17916](https://github.com/kubernetes-sigs/kueue/pull/17916), fixes #17769).** The manager has no worker `ResourceSlices`, so a Workload whose `ResourceClaimTemplate` has CEL selectors could stay inadmissible there. For Workloads whose target ClusterQueue has a MultiKueue AdmissionCheck the workload controller sets `skipDeviceCheck` in DRA resource calculation: CEL expressions are still compiled and type-checked (invalid ones rejected) but device availability is not evaluated; it happens on the worker. Counter- and capacity-based mappings still use manager `ResourceSlices`. Works even if the check is added after the Workload became inadmissible.

## `--cascade=orphan` on the manager ([PR #18445](https://github.com/kubernetes-sigs/kueue/pull/18445), fixes issue-15488)

Deleting a manager Job with `--cascade=orphan` makes GC strip the owner reference from the manager Workload. MultiKueue then found no adapter, set the check `Rejected`, and never cleaned the remote Job and Workload (they kept consuming worker quota). Now an orphaned Workload is **left alone until it is Finished** (`OwnerNotFound`); for **any finished or deleted Workload** MultiKueue skips the owner checks (adapter lookup, `IsJobManagedByKueue`) and only removes remote objects, locating the remote Job through the remote Workload's owner reference. Side effect: a finished Workload whose owner kind has no MultiKueue adapter is also cleaned up. v0.20.7 / v0.19.14[^pr-18445][^CHANGELOG-CHANGELOG-0.20.md].

## Ray autoscaling: slice repointing ([PR #17774](https://github.com/kubernetes-sigs/kueue/pull/17774), [PR #17719](https://github.com/kubernetes-sigs/kueue/pull/17719); v0.20.5)

With `MultiKueueRayInTreeAutoscaling`, a worker-side scale-up creates replacement slice N for old slice O and the manager repoints the remote RayCluster's prebuilt-workload marker at the slice it reconciles. Two bugs let worker pods run unaccounted while the manager held quota[^pr-17774][^pr-17719]:

- **Backward repoint.** The scheduler admits N and finishes O in two writes; until O is finished on the manager, O's reconcile could repoint the remote back to O, so the pointer flapped. If the job was evicted in that window the pointer froze on the finished O and the worker never stopped the job. `repointPrebuiltWorkload` now skips a repoint when the remote already points at a manager slice whose `workload-slice-replacement-for` is the reconciled slice (one Get against the manager cache; no worker read). Forward moves are still allowed.
- **Suspended manager.** When the manager preempted N and suspended its RayCluster before the repoint, the Ray adapter returned early in `SyncJob` on every reconcile, so the remote still pointed at the finished O. The adapter now still repoints while suspended (`SyncJob` is only reached for an evicted or finished remote in that state, so it never points onto a slice still queued on the worker).

## Other small behaviours

- **batch/Job `JobSuspended` workaround gate ([PR #18615](https://github.com/kubernetes-sigs/kueue/pull/18615)).** Kubernetes 1.36.0/1.36.1 reject spec updates on a suspended Job lacking `JobSuspended=True` (fixed in 1.36.2). The batch/Job adapter patches that condition on the local Job while the remote runs. New **Alpha** gate `MultiKueueJobSuspendedWorkaroundDisabled` (v0.21, default `false`) skips the patch for clusters on 1.36.2+.
- **Incremental dispatcher and deleted Workloads ([PR #17458](https://github.com/kubernetes-sigs/kueue/pull/17458), fixes #16515).** `IncrementalDispatcherReconciler` returned NotFound after clearing the round start time, so controller-runtime retried deleted Workloads with backoff (and logged an error) until restart. It now returns `nil`. v0.20.7.
- **Ephemeral containers on remote Pods ([PR #17895](https://github.com/kubernetes-sigs/kueue/pull/17895), fixes #17861).** The pod adapter deep-copied the manager Pod including `spec.ephemeralContainers` (e.g. from `kubectl debug`); the API server forbids them on create, so the remote create was retried forever. The remote copy now clears them.
- **JAXJob prebuilt-Workload allowlist (pr-16863; backports pr-19321, pr-19322).** A JAXJob dispatched by MultiKueue was rejected on the worker with `Is not supported for "kubeflow.org/v1, Kind=JAXJob"` because JAXJob was missing from the list of kinds that accept a prebuilt Workload.
- **Metric series cleanup ([PR #17423](https://github.com/kubernetes-sigs/kueue/pull/17423)).** `multikueue_workloads_dispatched_total`, `_admitted_total` and `_evicted_total` are cleared when a ClusterQueue is deleted (v0.20.7 / v0.19.14).
- **Metric series cleanup on `MultiKueueCluster` deletion ([PR #17483](https://github.com/kubernetes-sigs/kueue/pull/17483)).** `stopAndRemoveCluster` calls `metrics.ClearMultiKueueClusterMetrics`. This function deletes all series of the three counters above with the label `cluster` equal to the deleted cluster. Before the PR, these counters kept reporting a deleted worker[^pr-17483][^pkg-metrics-metrics.go-a3b8][^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8].
- **Up to 50 clusters ([PR #19236](https://github.com/kubernetes-sigs/kueue/pull/19236), v0.21).** `MultiKueueConfig.spec.clusters` and `Workload.status.nominatedClusterNames` both have `MaxItems=50` (before: 20). The two limits must be equal, because the AllAtOnce dispatcher nominates every cluster of the config[^pr-19236][^apis-kueue-v1beta2-multikueue_types.go-a3b8].

## Behaviours worth knowing (from open issues)

- **The manager's flavor assignment is not mirrored to the worker.** Kueue injects the admitted flavor's node labels into the manager's *local* copy; the mirrored Workload on the worker is admitted independently against the worker's own ClusterQueue and flavors. Manager-side per-flavor quota therefore need not describe where work ran[^issue-16010] (open feature/bug report).
- **Correction (2026-10-28)**: this list said a reconnecting worker watch is not resynced until the `workerLostTimeout` requeue ([issue #16172](https://github.com/kubernetes-sigs/kueue/issues/16172)). That is fixed on `main` and release-0.20. See [Reconnect triggers an immediate Workload resync](#reconnect-triggers-an-immediate-workload-resync).
- **RayJob + external AdmissionCheck `Retry`** can leave a manager Workload `Admitted` (holding quota) after the worker mirror is deleted, because the worker RayJob's `Suspended` status was not mirrored back first[^issue-15380] (open).

## Worker kubeconfig fails to load after a manager restart (pr-19539, fixes #18440)

The `MultiKueueCluster` reconciler used to load the worker's kubeconfig **before** registering a remote client for it. After a Kueue restart with an unloadable kubeconfig (for example a missing Secret) it returned early with no client, so nothing recorded when the connection was lost. The `workerLostTimeout` of every Workload admitted on that worker restarted on each reconcile: the Workloads stayed admitted, kept quota and were never retried elsewhere. The reconciler now adds the client first, then loads the config. A failed load leaves the cluster tracked as **disconnected** (the cluster still reports a `BadKubeConfig` condition), so admitted Workloads are retried once `workerLostTimeout` expires, exactly as for a lost connection without a restart. This covers only the restart case; delayed cleanup on removed workers and persisted cleanup history are not implemented[^pr-19539] (main).

## Elastic job stopped when two scale-ups were admitted in quick succession (v0.20 / v0.19 backports)

On a worker, the replacement slice is a prebuilt Workload the manager creates; the worker job owns it only after adopting it. If an admitted replacement finished the previous slice (`WorkloadSliceReplaced`) before the worker job adopted it, the job-level reconciler saw no matching Workload and stopped the job (for a RayJob, its RayCluster was lost). `handleJobWithNoWorkload` now keeps running a job whose prebuilt slice was replaced by an admitted slice of the same chain (main #19329; backports pr-19551 to release-0.20, pr-19555 to release-0.19). `admittedReplacementOfPrebuiltSlice` gets the prebuilt Workload. If the slice is finished as replaced, it returns the latest admitted, unfinished slice of the same chain (`workloadslicing.FindLatestAdmittedWorkload`, [`reconciler.go:2724`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L2724)). If there is one, the reconciler logs at V(3) and returns `ErrPrebuiltWorkloadNotFound`, so the reconcile is retried until the manager repoints the job. If there is none (for example, the new slice was evicted or deleted before the repoint), the job is stopped as before. The check applies only when `workloadslicing.Enabled` is true for the job (`ElasticJobsViaWorkloadSlices`, Beta, on)[^pr-19329][^pkg-controller-jobframework-reconciler.go-a3b8]. The same race for **child** jobs was a known limitation when `SkipChildJobSuspension` was off. `shouldSuspendChildJob` looks up the Workloads of the ancestor by owner reference. Before PR #20212, it suspended the child when the ancestor had no unfinished Workload ([issue #19572](https://github.com/kubernetes-sigs/kueue/issues/19572); issue-19571 is a duplicate)[^issue-19572]. [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212) fixed this on `main` (milestone v0.22; no `CHANGELOG/` file lists it at kueue@bb9d0e8ab). Now, when the ancestor has no unfinished Workload, `shouldSuspendChildJob` calls `admittedSliceOfPrebuiltWorkload`. For a workload-slice ancestor, this function reads its prebuilt Workload and returns the latest admitted, unfinished slice of that chain, also if the ancestor does not own the slice. The child job is suspended only when no such slice exists ([`reconciler.go:1072`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L1072), [`reconciler.go:2741`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L2741))[^pr-20212][^pkg-controller-jobframework-reconciler.go-bb9d]. The same PR removed `SkipChildJobSuspension` from the dependencies of `MultiKueueRayInTreeAutoscaling`[^pkg-features-kube_features.go-bb9d]. Replaced slices that the worker job never adopted have no owner reference, so only MultiKueue deletes them (manager deletes the remote copy; the MultiKueue GC removes remote Workloads whose manager Workload is gone)[^pr-19551][^pr-19555][^pr-19569][^issue-19571].

## No cluster nomination while the Workload is being evicted (pr-19738, fixes issue-19737)

`Evict` clears `status.clusterName` and `nominatedClusterNames` and resets the MultiKueue admission check to `Pending` while the Workload **still holds quota**; quota is released later, once the job is stopped. `ShouldSkipClusterNomination` recognised an ongoing eviction only by `clusterName` being set, so in that window both dispatchers nominated workers again: AllAtOnce created remote Workloads that were deleted once quota was released, and the incremental dispatcher left nominations and a round timer that carried into the next admission. It now also skips while the Workload is `Evicted=True` (it stays true until `SetQuotaReservation` resets it, so that is exactly the window between eviction and the next reservation), including elastic Workloads. The incremental dispatcher clears its round start time when it skips, so the next admission starts a new round. Backport pr-19852 to release-0.20[^pr-19738][^issue-19737].

## `managedBy` defaulting for jobs created in a held LocalQueue (pr-20113, fixes issue-19706; v0.20 pick pr-20118, v0.21 pick pr-20119)

The job webhooks default `spec.managedBy: kueue.x-k8s.io/multikueue` (`ApplyDefaultForManagedBy`) only when the job's ClusterQueue has a MultiKueue AdmissionCheck. That ClusterQueue used to be resolved through the **queue manager**, which drops LocalQueues with `stopPolicy: Hold` or `HoldAndDrain`. A job created while its LocalQueue was held therefore got no `managedBy`. Because `managedBy` is immutable, resuming the LocalQueue did not help: MultiKueue rejected the Workload (the job is not managed by MultiKueue), the Workload was deactivated, and the job never ran[^pr-20113][^pr-20118].

The lookup now uses a new `Cache.ClusterQueueForLocalQueue` on the scheduler cache, which keeps held LocalQueues. `ApplyDefaultForManagedBy` and every job webhook take the cache instead of the queue manager. Invariant to keep when touching webhook defaults: any decision about a field that is immutable after creation must not depend on queue-manager state that changes with `stopPolicy`[^pr-20113]. See [local-queue: Held or deleted LocalQueues and the ClusterQueue's HoldAndDrain](local-queue.md#held-or-deleted-localqueues-and-the-clusterqueues-holdanddrain), [cache-architecture](cache-architecture.md).

## Known gaps (open at 2026-12-01; not fixed behaviour)

- **Rejected worker check causes delete/recreate churn (issue-19773, duplicate issue-19770).** A worker AdmissionCheck going `Rejected` (for example a ProvisioningRequest check exhausting `retryStrategy.backoffLimitCount`) makes the worker deactivate the remote Workload (`spec.active: false`). The manager's `isRemoteSpecOutOfSync` sees the `spec.active` mismatch, deletes the remote Workload and, while its own check is `Pending` and the worker is still nominated, creates a new one with empty status. `retryCount` and the ProvisioningRequest attempt number restart, so `backoffLimitCount` ends each incarnation but never the cycle. No quota leaks (an inactive Workload is not counted). Found by code reading, not reproduced.
- **Deleting one elastic slice deletes the shared remote Job (issue-19721).** With `ElasticJobsViaWorkloadSlices`, deleting a slice on the manager runs `removeUnsharedRemoteObjects`, whose "is the remote object shared" check applies only to `MultiKueueMultiWorkloadAdapter` (for example LeaderWorkerSet). Slices of one Job share the Job name and skip it, and `DeleteRemoteObjectIfOwned` checks only the MultiKueue origin, so the remote Job is deleted even when its `kueue.x-k8s.io/prebuilt-workload-name` points to another admitted slice (for example after `objectRetentionPolicies.workloads.afterFinished` deletes a replaced slice). Unit-test evidence only.

**Docs fix (pr-19990).** The external frameworks page no longer calls `MultiKueueAdaptersForCustomJobs` Alpha or tells readers to patch the Deployment: it is Beta and on by default since v0.15[^pr-19990].


## Related pages

- [admission-check](admission-check.md) — MultiKueue is one.
- [workload](workload.md) — mirror workloads exist on each worker.
- [integrations](integrations.md) — which job types can be dispatched.
- [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md) — **[Beta]** serializes preemption across worker clusters to avoid duplicate disruption.
- [job-framework-interface](job-framework-interface.md)
- [integration-rayjob](integration-rayjob.md)
- [elastic-jobs](elastic-jobs.md)

[^pkg-controller-admissionchecks-multikueue-workload.go]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/workload.go)
[^site-content-en-docs-concepts-multikueue.md]: [`site/content/en/docs/concepts/multikueue.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/concepts/multikueue.md)
[^issue-16172]: [issue #16172](https://github.com/kubernetes-sigs/kueue/issues/16172)
[^pr-16175]: [PR #16175](https://github.com/kubernetes-sigs/kueue/pull/16175)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/multikueuecluster.go)
[^pr-17845]: [PR #17845](https://github.com/kubernetes-sigs/kueue/pull/17845)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-18382]: [PR #18382](https://github.com/kubernetes-sigs/kueue/pull/18382)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^apis-kueue-v1beta2-multikueue_types.go]: [`apis/kueue/v1beta2/multikueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/multikueue_types.go)
[^pkg-controller-admissionchecks-multikueue-clusterqueue.go]: Removed file `clusterqueue.go` of the MultiKueue package, at the last commit that had it, before PR #18382 removed it: [`pkg/controller/admissionchecks/multikueue/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/ba01cb6ba72a33f83ef8f821cd1c717aaa7cb46e/pkg/controller/admissionchecks/multikueue/clusterqueue.go)
[^issue-14973]: [issue #14973](https://github.com/kubernetes-sigs/kueue/issues/14973)
[^pr-15280]: [PR #15280](https://github.com/kubernetes-sigs/kueue/pull/15280)
[^pr-15387]: [PR #15387](https://github.com/kubernetes-sigs/kueue/pull/15387)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md)
[^pr-13244]: [PR #13244](https://github.com/kubernetes-sigs/kueue/pull/13244)
[^pkg-controller-jobs-raycluster-raycluster_multikueue_adapter.go]: [`pkg/controller/jobs/raycluster/raycluster_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/raycluster/raycluster_multikueue_adapter.go)
[^pkg-controller-jobs-raycluster-common.go]: [`pkg/controller/jobs/raycluster/common.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/raycluster/common.go)
[^pr-16259]: [PR #16259](https://github.com/kubernetes-sigs/kueue/pull/16259)
[^pkg-controller-jobs-ray-ray_multikueue_adapter.go]: [`pkg/controller/jobs/ray/ray_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/ray/ray_multikueue_adapter.go)
[^pkg-controller-jobs-rayservice-rayservice_multikueue_adapter.go]: [`pkg/controller/jobs/rayservice/rayservice_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayservice/rayservice_multikueue_adapter.go)
[^pr-17464]: [PR #17464](https://github.com/kubernetes-sigs/kueue/pull/17464)
[^pr-16473]: [PR #16473](https://github.com/kubernetes-sigs/kueue/pull/16473)
[^pr-15092]: [PR #15092](https://github.com/kubernetes-sigs/kueue/pull/15092)
[^pr-16612]: [PR #16612](https://github.com/kubernetes-sigs/kueue/pull/16612)
[^pr-17644]: [PR #17644](https://github.com/kubernetes-sigs/kueue/pull/17644)
[^pr-17647]: [PR #17647](https://github.com/kubernetes-sigs/kueue/pull/17647)
[^pr-17420]: [PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420)
[^pkg-controller-jobframework-multikueue.go]: [`pkg/controller/jobframework/multikueue.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/multikueue.go)
[^pr-17738]: [PR #17738](https://github.com/kubernetes-sigs/kueue/pull/17738)
[^pr-17059]: [PR #17059](https://github.com/kubernetes-sigs/kueue/pull/17059)
[^issue-17047]: [issue #17047](https://github.com/kubernetes-sigs/kueue/issues/17047)
[^pkg-controller-jobs-job-job_multikueue_adapter.go]: [`pkg/controller/jobs/job/job_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/job/job_multikueue_adapter.go)
[^pr-17569]: [PR #17569](https://github.com/kubernetes-sigs/kueue/pull/17569)
[^pr-17574]: [PR #17574](https://github.com/kubernetes-sigs/kueue/pull/17574)
[^pr-13706]: [PR #13706](https://github.com/kubernetes-sigs/kueue/pull/13706)
[^pr-15288]: [PR #15288](https://github.com/kubernetes-sigs/kueue/pull/15288)
[^pkg-metrics-metrics.go]: [`pkg/metrics/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go)
[^pr-17157]: [PR #17157](https://github.com/kubernetes-sigs/kueue/pull/17157)
[^pr-18404]: [PR #18404](https://github.com/kubernetes-sigs/kueue/pull/18404)
[^pr-18367]: [PR #18367](https://github.com/kubernetes-sigs/kueue/pull/18367)
[^pr-17228]: [PR #17228](https://github.com/kubernetes-sigs/kueue/pull/17228)
[^pkg-controller-admissionchecks-multikueue-controllers.go]: [`pkg/controller/admissionchecks/multikueue/controllers.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/controllers.go)
[^pr-17331]: [PR #17331](https://github.com/kubernetes-sigs/kueue/pull/17331)
[^pkg-config-validation.go-access-354e]: [`pkg/config/validation.go#L240-L250`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/config/validation.go#L240-L250)
[^pkg-controller-admissionchecks-multikueue-controllers.go-access-354e]: [`pkg/controller/admissionchecks/multikueue/controllers.go#L165-L170`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/controllers.go#L165-L170)
[^pr-12011]: [PR #12011](https://github.com/kubernetes-sigs/kueue/pull/12011)
[^CHANGELOG-CHANGELOG-0.20.md-354e]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.11)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md)
[^pr-20294]: [PR #20294](https://github.com/kubernetes-sigs/kueue/pull/20294)
[^pr-18232]: [PR #18232](https://github.com/kubernetes-sigs/kueue/pull/18232)
[^pr-18277]: [PR #18277](https://github.com/kubernetes-sigs/kueue/pull/18277)
[^pr-18407]: [PR #18407](https://github.com/kubernetes-sigs/kueue/pull/18407)
[^pr-18949]: [PR #18949](https://github.com/kubernetes-sigs/kueue/pull/18949)
[^pr-19098]: [PR #19098](https://github.com/kubernetes-sigs/kueue/pull/19098)
[^pr-18320]: [PR #18320](https://github.com/kubernetes-sigs/kueue/pull/18320)
[^pr-18555]: [PR #18555](https://github.com/kubernetes-sigs/kueue/pull/18555)
[^pr-20187]: [PR #20187](https://github.com/kubernetes-sigs/kueue/pull/20187)
[^pr-16516]: [PR #16516](https://github.com/kubernetes-sigs/kueue/pull/16516)
[^pr-16509]: [PR #16509](https://github.com/kubernetes-sigs/kueue/pull/16509)
[^pr-19173]: [PR #19173](https://github.com/kubernetes-sigs/kueue/pull/19173)
[^pr-19393]: [PR #19393](https://github.com/kubernetes-sigs/kueue/pull/19393)
[^pr-19405]: [PR #19405](https://github.com/kubernetes-sigs/kueue/pull/19405)
[^pr-20192]: [PR #20192](https://github.com/kubernetes-sigs/kueue/pull/20192)
[^pr-20204]: [PR #20204](https://github.com/kubernetes-sigs/kueue/pull/20204)
[^pr-20207]: [PR #20207](https://github.com/kubernetes-sigs/kueue/pull/20207)
[^pr-18445]: [PR #18445](https://github.com/kubernetes-sigs/kueue/pull/18445)
[^pr-17774]: [PR #17774](https://github.com/kubernetes-sigs/kueue/pull/17774)
[^pr-17719]: [PR #17719](https://github.com/kubernetes-sigs/kueue/pull/17719)
[^issue-16010]: [issue #16010](https://github.com/kubernetes-sigs/kueue/issues/16010)
[^issue-15380]: [issue #15380](https://github.com/kubernetes-sigs/kueue/issues/15380)
[^pr-19539]: [PR #19539](https://github.com/kubernetes-sigs/kueue/pull/19539)
[^pr-19551]: [PR #19551](https://github.com/kubernetes-sigs/kueue/pull/19551)
[^pr-19555]: [PR #19555](https://github.com/kubernetes-sigs/kueue/pull/19555)
[^pr-19569]: [PR #19569](https://github.com/kubernetes-sigs/kueue/pull/19569)
[^issue-19571]: [issue #19571](https://github.com/kubernetes-sigs/kueue/issues/19571)
[^pr-19738]: [PR #19738](https://github.com/kubernetes-sigs/kueue/pull/19738)
[^issue-19737]: [issue #19737](https://github.com/kubernetes-sigs/kueue/issues/19737)
[^pr-20113]: [PR #20113](https://github.com/kubernetes-sigs/kueue/pull/20113)
[^pr-20118]: [PR #20118](https://github.com/kubernetes-sigs/kueue/pull/20118)
[^pr-19990]: [PR #19990](https://github.com/kubernetes-sigs/kueue/pull/19990)
[^pr-20214]: [PR #20214](https://github.com/kubernetes-sigs/kueue/pull/20214)
[^issue-18107]: [Issue #18107](https://github.com/kubernetes-sigs/kueue/issues/18107)
[^pr-20451]: [PR #20451](https://github.com/kubernetes-sigs/kueue/pull/20451)
[^pr-20298]: [PR #20298](https://github.com/kubernetes-sigs/kueue/pull/20298)
[^issue-20267]: [Issue #20267](https://github.com/kubernetes-sigs/kueue/issues/20267)
[^pkg-controller-admissionchecks-multikueue-workload.go-68f4]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/admissionchecks/multikueue/workload.go#L790-L805)
[^pkg-controller-jobs-job-job_multikueue_adapter.go-68f4]: [`pkg/controller/jobs/job/job_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/job/job_multikueue_adapter.go#L236-L262)
[^issue-20446]: [Issue #20446](https://github.com/kubernetes-sigs/kueue/issues/20446)

[^pkg-controller-admissionchecks-multikueue-workload.go-272f]: [`pkg/controller/admissionchecks/multikueue/workload.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go)
[^pkg-controller-workloaddispatcher-incrementaldispatcher.go]: [`pkg/controller/workloaddispatcher/incrementaldispatcher.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/workloaddispatcher/incrementaldispatcher.go)
[^pkg-features-kube_features.go-272f]: [`pkg/features/kube_features.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-631b]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/multikueue/multikueuecluster.go)
[^pkg-controller-admissionchecks-multikueue-workload.go-631b]: [`pkg/controller/admissionchecks/multikueue/workload.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/admissionchecks/multikueue/workload.go)
[^pkg-controller-jobs-job-job_multikueue_adapter.go-631b]: [`pkg/controller/jobs/job/job_multikueue_adapter.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/pkg/controller/jobs/job/job_multikueue_adapter.go)
[^cmd-kueue-app-server.go-631b]: [`cmd/kueue/app/server.go` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/cmd/kueue/app/server.go)
[^charts-kueue-values.yaml-631b]: [`charts/kueue/values.yaml` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/charts/kueue/values.yaml)
[^config-default-kustomization.yaml-631b]: [`config/default/kustomization.yaml` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/config/default/kustomization.yaml)
[^CHANGELOG-CHANGELOG-0.19.md-631b]: [`CHANGELOG/CHANGELOG-0.19.md` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.20.md-631b]: [`CHANGELOG/CHANGELOG-0.20.md` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.21.md-631b]: [`CHANGELOG/CHANGELOG-0.21.md` at `631bb41e4`](https://github.com/kubernetes-sigs/kueue/blob/631bb41e4eeb0c0d7f6a9dbc468fe871fd95e113/CHANGELOG/CHANGELOG-0.21.md)
[^pkg-controller-admissionchecks-multikueue-workload.go-d97b]: [`pkg/controller/admissionchecks/multikueue/workload.go` at `d97b6344b`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/pkg/controller/admissionchecks/multikueue/workload.go#L789-L802)
[^CHANGELOG-CHANGELOG-0.20.md-d97b]: [`CHANGELOG/CHANGELOG-0.20.md` at `d97b6344b`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.21.md-d97b]: [`CHANGELOG/CHANGELOG-0.21.md` at `d97b6344b`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/CHANGELOG/CHANGELOG-0.21.md)
[^pr-12999]: [PR #12999](https://github.com/kubernetes-sigs/kueue/pull/12999)
[^pr-13726]: [PR #13726](https://github.com/kubernetes-sigs/kueue/pull/13726)
[^issue-20955]: [Issue #20955](https://github.com/kubernetes-sigs/kueue/issues/20955)
[^pr-17483]: [PR #17483](https://github.com/kubernetes-sigs/kueue/pull/17483)
[^pr-19236]: [PR #19236](https://github.com/kubernetes-sigs/kueue/pull/19236)
[^pr-19329]: [PR #19329](https://github.com/kubernetes-sigs/kueue/pull/19329)
[^pr-17743]: [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-a3b8]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L265)
[^pkg-metrics-metrics.go-a3b8]: [`pkg/metrics/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/metrics/metrics.go#L1257)
[^apis-kueue-v1beta2-multikueue_types.go-a3b8]: [`apis/kueue/v1beta2/multikueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/multikueue_types.go#L156)
[^pkg-controller-jobframework-reconciler.go-a3b8]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L2642)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8]: [`pkg/controller/jobs/pod/pod_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L111)
[^pkg-controller-admissionchecks-multikueue-workload.go-a3b8]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/workload.go#L980)
[^pr-20311]: [PR #20311](https://github.com/kubernetes-sigs/kueue/pull/20311)
[^site-content-en-docs-tasks-manage-setup_multikueue.md-a3b8]: [`site/content/en/docs/tasks/manage/setup_multikueue.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/site/content/en/docs/tasks/manage/setup_multikueue.md#L29-L45)
[^site-static-examples-multikueue-worker-setup.yaml-a3b8]: [`site/static/examples/multikueue/worker-setup.yaml`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/site/static/examples/multikueue/worker-setup.yaml#L12-L13)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connstate-a3b8]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L230-L240)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-refresh-a3b8]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L376-L394)
[^pr-14020]: [PR #14020](https://github.com/kubernetes-sigs/kueue/pull/14020)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watch-a3b8]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L366-L557)
[^issue-20952]: [Issue #20952](https://github.com/kubernetes-sigs/kueue/issues/20952)
[^pkg-controller-jobs-job-job_multikueue_adapter.go-reset-a3b8]: [`pkg/controller/jobs/job/job_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/job/job_multikueue_adapter.go#L236-L240)
[^pr-14997]: [PR #14997](https://github.com/kubernetes-sigs/kueue/pull/14997)
[^pkg-controller-admissionchecks-multikueue-workload.go-syncfailure-a3b8]: [`pkg/controller/admissionchecks/multikueue/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/multikueue/workload.go#L869-L888)
[^pr-20212]: [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212)
[^issue-19572]: [Issue #19572](https://github.com/kubernetes-sigs/kueue/issues/19572)
[^pkg-controller-jobframework-reconciler.go-bb9d]: [`pkg/controller/jobframework/reconciler.go` at `bb9d0e8ab`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/controller/jobframework/reconciler.go#L1056-L1078)
[^pkg-features-kube_features.go-bb9d]: [`pkg/features/kube_features.go` at `bb9d0e8ab`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/pkg/features/kube_features.go#L1164)
[^pr-18125]: [PR #18125](https://github.com/kubernetes-sigs/kueue/pull/18125)
[^issue-18115]: [Issue #18115](https://github.com/kubernetes-sigs/kueue/issues/18115)
[^pr-19181]: [PR #19181](https://github.com/kubernetes-sigs/kueue/pull/19181)
[^pr-20670]: [PR #20670](https://github.com/kubernetes-sigs/kueue/pull/20670)
[^pr-21442]: [PR #21442](https://github.com/kubernetes-sigs/kueue/pull/21442) (release-0.21 cherry-pick of PR #20670, with the release note)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-354e]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go` at `354e0027e`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L408-L506)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-watchloop-354e]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go` at `354e0027e`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L665-L791)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connstate-354e]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go` at `354e0027e`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L242-L309)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go-connmsg-354e]: [`pkg/controller/admissionchecks/multikueue/multikueuecluster.go` at `354e0027e`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1444-L1465)
[^pkg-controller-admissionchecks-multikueue-workload.go-354e]: [`pkg/controller/admissionchecks/multikueue/workload.go` at `354e0027e`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/workload.go#L1223-L1239)
[^pkg-controller-admissionchecks-multikueue-workload.go-jobhandler-354e]: [`pkg/controller/admissionchecks/multikueue/workload.go` at `354e0027e`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/multikueue/workload.go#L1752-L1795)
