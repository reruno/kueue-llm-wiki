---
type: Feature
title: Topology-Aware Scheduling (TAS)
description: "TAS lets a workload request placement within a topology domain — a rack, a block, a zone — so bandwidth-sensitive Pods (ML training, MPI) don't get scattered across a data center. A ResourceFlavor references a `Topology` object that declares the topology levels; PodSets carry required/preferred annotations; Kueue picks a domain at admission and pins each Pod to nodes in that domain."
tags: [advanced-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15262
    resource: https://github.com/kubernetes-sigs/kueue/pull/15262
  - id: pr-15436
    resource: https://github.com/kubernetes-sigs/kueue/pull/15436
  - id: pr-15447
    resource: https://github.com/kubernetes-sigs/kueue/pull/15447
  - id: pr-15456
    resource: https://github.com/kubernetes-sigs/kueue/pull/15456
  - id: pr-15571
    resource: https://github.com/kubernetes-sigs/kueue/pull/15571
  - id: pr-15578
    resource: https://github.com/kubernetes-sigs/kueue/pull/15578
  - id: pr-15579
    resource: https://github.com/kubernetes-sigs/kueue/pull/15579
  - id: pr-15640
    resource: https://github.com/kubernetes-sigs/kueue/pull/15640
  - id: pr-15678
    resource: https://github.com/kubernetes-sigs/kueue/pull/15678
  - id: pr-15689
    resource: https://github.com/kubernetes-sigs/kueue/pull/15689
  - id: pr-15856
    resource: https://github.com/kubernetes-sigs/kueue/pull/15856
  - id: pr-15857
    resource: https://github.com/kubernetes-sigs/kueue/pull/15857
  - id: pr-15860
    resource: https://github.com/kubernetes-sigs/kueue/pull/15860
  - id: pr-15861
    resource: https://github.com/kubernetes-sigs/kueue/pull/15861
  - id: pr-15862
    resource: https://github.com/kubernetes-sigs/kueue/pull/15862
  - id: pr-15885
    resource: https://github.com/kubernetes-sigs/kueue/pull/15885
  - id: pr-16003
    resource: https://github.com/kubernetes-sigs/kueue/pull/16003
  - id: pr-16039
    resource: https://github.com/kubernetes-sigs/kueue/pull/16039
  - id: pr-16061
    resource: https://github.com/kubernetes-sigs/kueue/pull/16061
  - id: pr-16152
    resource: https://github.com/kubernetes-sigs/kueue/pull/16152
  - id: pr-16174
    resource: https://github.com/kubernetes-sigs/kueue/pull/16174
  - id: pr-16248
    resource: https://github.com/kubernetes-sigs/kueue/pull/16248
  - id: pr-16273
    resource: https://github.com/kubernetes-sigs/kueue/pull/16273
  - id: pr-16306
    resource: https://github.com/kubernetes-sigs/kueue/pull/16306
  - id: pr-16321
    resource: https://github.com/kubernetes-sigs/kueue/pull/16321
  - id: pr-12728
    resource: https://github.com/kubernetes-sigs/kueue/pull/12728
  - id: pr-13108
    resource: https://github.com/kubernetes-sigs/kueue/pull/13108
  - id: pr-13555
    resource: https://github.com/kubernetes-sigs/kueue/pull/13555
  - id: pr-13622
    resource: https://github.com/kubernetes-sigs/kueue/pull/13622
  - id: pr-15111
    resource: https://github.com/kubernetes-sigs/kueue/pull/15111
  - id: pr-15365
    resource: https://github.com/kubernetes-sigs/kueue/pull/15365
  - id: pr-16347
    resource: https://github.com/kubernetes-sigs/kueue/pull/16347
  - id: pr-16350
    resource: https://github.com/kubernetes-sigs/kueue/pull/16350
  - id: pr-16362
    resource: https://github.com/kubernetes-sigs/kueue/pull/16362
  - id: pr-16421
    resource: https://github.com/kubernetes-sigs/kueue/pull/16421
  - id: pr-16462
    resource: https://github.com/kubernetes-sigs/kueue/pull/16462
  - id: pr-16468
    resource: https://github.com/kubernetes-sigs/kueue/pull/16468
  - id: pr-16625
    resource: https://github.com/kubernetes-sigs/kueue/pull/16625
  - id: pr-16658
    resource: https://github.com/kubernetes-sigs/kueue/pull/16658
  - id: pr-16688
    resource: https://github.com/kubernetes-sigs/kueue/pull/16688
  - id: pr-16695
    resource: https://github.com/kubernetes-sigs/kueue/pull/16695
  - id: pr-16740
    resource: https://github.com/kubernetes-sigs/kueue/pull/16740
  - id: pr-16753
    resource: https://github.com/kubernetes-sigs/kueue/pull/16753
  - id: pr-16776
    resource: https://github.com/kubernetes-sigs/kueue/pull/16776
  - id: pr-16788
    resource: https://github.com/kubernetes-sigs/kueue/pull/16788
  - id: pr-16801
    resource: https://github.com/kubernetes-sigs/kueue/pull/16801
  - id: pr-16839
    resource: https://github.com/kubernetes-sigs/kueue/pull/16839
  - id: pr-16858
    resource: https://github.com/kubernetes-sigs/kueue/pull/16858
  - id: pr-16859
    resource: https://github.com/kubernetes-sigs/kueue/pull/16859
  - id: pr-16904
    resource: https://github.com/kubernetes-sigs/kueue/pull/16904
  - id: pr-17052
    resource: https://github.com/kubernetes-sigs/kueue/pull/17052
  - id: pr-14446
    resource: https://github.com/kubernetes-sigs/kueue/pull/14446
  - id: pr-16125
    resource: https://github.com/kubernetes-sigs/kueue/pull/16125
  - id: issue-16661
    resource: https://github.com/kubernetes-sigs/kueue/issues/16661
  - id: issue-16775
    resource: https://github.com/kubernetes-sigs/kueue/issues/16775
  - id: pr-14443
    resource: https://github.com/kubernetes-sigs/kueue/pull/14443
  - id: pr-17327
    resource: https://github.com/kubernetes-sigs/kueue/pull/17327
  - id: pr-17335
    resource: https://github.com/kubernetes-sigs/kueue/pull/17335
  - id: issue-14437
    resource: https://github.com/kubernetes-sigs/kueue/issues/14437
  - id: pr-16771
    resource: https://github.com/kubernetes-sigs/kueue/pull/16771
  - id: pr-17339
    resource: https://github.com/kubernetes-sigs/kueue/pull/17339
  - id: pr-17341
    resource: https://github.com/kubernetes-sigs/kueue/pull/17341
  - id: pr-17289
    resource: https://github.com/kubernetes-sigs/kueue/pull/17289
  - id: pr-17512
    resource: https://github.com/kubernetes-sigs/kueue/pull/17512
  - id: pr-17516
    resource: https://github.com/kubernetes-sigs/kueue/pull/17516
  - id: pr-17375
    resource: https://github.com/kubernetes-sigs/kueue/pull/17375
  - id: pr-17502
    resource: https://github.com/kubernetes-sigs/kueue/pull/17502
  - id: pr-17503
    resource: https://github.com/kubernetes-sigs/kueue/pull/17503
  - id: issue-17372
    resource: https://github.com/kubernetes-sigs/kueue/issues/17372
  - id: pr-17048
    resource: https://github.com/kubernetes-sigs/kueue/pull/17048
  - id: pr-17172
    resource: https://github.com/kubernetes-sigs/kueue/pull/17172
  - id: pr-17241
    resource: https://github.com/kubernetes-sigs/kueue/pull/17241
  - id: issue-17045
    resource: https://github.com/kubernetes-sigs/kueue/issues/17045
  - id: pr-17081
    resource: https://github.com/kubernetes-sigs/kueue/pull/17081
  - id: pr-17394
    resource: https://github.com/kubernetes-sigs/kueue/pull/17394
  - id: pr-17403
    resource: https://github.com/kubernetes-sigs/kueue/pull/17403
  - id: issue-10824
    resource: https://github.com/kubernetes-sigs/kueue/issues/10824
  - id: pr-17167
    resource: https://github.com/kubernetes-sigs/kueue/pull/17167
  - id: issue-17164
    resource: https://github.com/kubernetes-sigs/kueue/issues/17164
  - id: pr-16482
    resource: https://github.com/kubernetes-sigs/kueue/pull/16482
  - id: pr-16483
    resource: https://github.com/kubernetes-sigs/kueue/pull/16483
  - id: pr-17181
    resource: https://github.com/kubernetes-sigs/kueue/pull/17181
  - id: pr-17183
    resource: https://github.com/kubernetes-sigs/kueue/pull/17183
  - id: pr-17188
    resource: https://github.com/kubernetes-sigs/kueue/pull/17188
  - id: pr-17209
    resource: https://github.com/kubernetes-sigs/kueue/pull/17209
  - id: pr-17250
    resource: https://github.com/kubernetes-sigs/kueue/pull/17250
  - id: pr-17268
    resource: https://github.com/kubernetes-sigs/kueue/pull/17268
  - id: pr-17083
    resource: https://github.com/kubernetes-sigs/kueue/pull/17083
  - id: pr-17278
    resource: https://github.com/kubernetes-sigs/kueue/pull/17278
  - id: pr-17286
    resource: https://github.com/kubernetes-sigs/kueue/pull/17286
  - id: pr-17397
    resource: https://github.com/kubernetes-sigs/kueue/pull/17397
  - id: pr-17400
    resource: https://github.com/kubernetes-sigs/kueue/pull/17400
  - id: pr-17437
    resource: https://github.com/kubernetes-sigs/kueue/pull/17437
  - id: pr-17499
    resource: https://github.com/kubernetes-sigs/kueue/pull/17499
  - id: issue-17112
    resource: https://github.com/kubernetes-sigs/kueue/issues/17112
  - id: pr-17579
    resource: https://github.com/kubernetes-sigs/kueue/pull/17579
  - id: pr-17623
    resource: https://github.com/kubernetes-sigs/kueue/pull/17623
  - id: pr-17624
    resource: https://github.com/kubernetes-sigs/kueue/pull/17624
  - id: pr-17398
    resource: https://github.com/kubernetes-sigs/kueue/pull/17398
  - id: pr-17617
    resource: https://github.com/kubernetes-sigs/kueue/pull/17617
  - id: pr-17620
    resource: https://github.com/kubernetes-sigs/kueue/pull/17620
  - id: pr-17640
    resource: https://github.com/kubernetes-sigs/kueue/pull/17640
  - id: pr-17666
    resource: https://github.com/kubernetes-sigs/kueue/pull/17666
  - id: pr-17672
    resource: https://github.com/kubernetes-sigs/kueue/pull/17672
  - id: pr-17689
    resource: https://github.com/kubernetes-sigs/kueue/pull/17689
  - id: pr-17730
    resource: https://github.com/kubernetes-sigs/kueue/pull/17730
  - id: pr-17731
    resource: https://github.com/kubernetes-sigs/kueue/pull/17731
  - id: pr-17862
    resource: https://github.com/kubernetes-sigs/kueue/pull/17862
  - id: pr-17871
    resource: https://github.com/kubernetes-sigs/kueue/pull/17871
  - id: pr-17872
    resource: https://github.com/kubernetes-sigs/kueue/pull/17872
  - id: pr-17460
    resource: https://github.com/kubernetes-sigs/kueue/pull/17460
  - id: pr-17792
    resource: https://github.com/kubernetes-sigs/kueue/pull/17792
  - id: pr-17797
    resource: https://github.com/kubernetes-sigs/kueue/pull/17797
  - id: pr-16578
    resource: https://github.com/kubernetes-sigs/kueue/pull/16578
  - id: pr-17737
    resource: https://github.com/kubernetes-sigs/kueue/pull/17737
  - id: pr-17739
    resource: https://github.com/kubernetes-sigs/kueue/pull/17739
  - id: pr-17550
    resource: https://github.com/kubernetes-sigs/kueue/pull/17550
  - id: pr-17581
    resource: https://github.com/kubernetes-sigs/kueue/pull/17581
  - id: pr-17608
    resource: https://github.com/kubernetes-sigs/kueue/pull/17608
  - id: pr-17605
    resource: https://github.com/kubernetes-sigs/kueue/pull/17605
  - id: pr-17153
    resource: https://github.com/kubernetes-sigs/kueue/pull/17153
  - id: pr-17419
    resource: https://github.com/kubernetes-sigs/kueue/pull/17419
  - id: pr-17527
    resource: https://github.com/kubernetes-sigs/kueue/pull/17527
  - id: pr-17673
    resource: https://github.com/kubernetes-sigs/kueue/pull/17673
  - id: pr-17551
    resource: https://github.com/kubernetes-sigs/kueue/pull/17551
  - id: pr-17621
    resource: https://github.com/kubernetes-sigs/kueue/pull/17621
  - id: pr-17809
    resource: https://github.com/kubernetes-sigs/kueue/pull/17809
  - id: pr-17870
    resource: https://github.com/kubernetes-sigs/kueue/pull/17870
  - id: pr-17812
    resource: https://github.com/kubernetes-sigs/kueue/pull/17812
  - id: pr-17815
    resource: https://github.com/kubernetes-sigs/kueue/pull/17815
  - id: pr-17678
    resource: https://github.com/kubernetes-sigs/kueue/pull/17678
  - id: pr-17554
    resource: https://github.com/kubernetes-sigs/kueue/pull/17554
  - id: pr-17613
    resource: https://github.com/kubernetes-sigs/kueue/pull/17613
  - id: pr-17614
    resource: https://github.com/kubernetes-sigs/kueue/pull/17614
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pkg-cache-scheduler-tas_spread_tree_count.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_spread_tree_count.go
  - id: pkg-cache-scheduler-tas_spreading.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_spreading.go
  - id: pkg-cache-scheduler-was-virtual_podgroups.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/was/virtual_podgroups.go
  - id: pkg-cache-scheduler-podtracker-pod_tracker.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/podtracker/pod_tracker.go
  - id: pkg-scheduler-flavorassigner-assignment.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/assignment.go
  - id: pkg-controller-jobs-mpijob-mpijob_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/mpijob/mpijob_webhook.go
  - id: pkg-controller-jobs-trainjob-trainjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/trainjob/trainjob_controller.go
  - id: pkg-controller-tas-topology_ungater.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/tas/topology_ungater.go
  - id: pkg-scheduler-assignment-was-was_planner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/assignment/was/was_planner.go
  - id: pkg-util-tas-spreading.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/tas/spreading.go
  - id: apis-kueue-v1beta2-topology_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/topology_types.go
  - id: issue-14438
    resource: https://github.com/kubernetes-sigs/kueue/issues/14438
  - id: issue-17783
    resource: https://github.com/kubernetes-sigs/kueue/issues/17783
  - id: issue-18114
    resource: https://github.com/kubernetes-sigs/kueue/issues/18114
  - id: issue-18438
    resource: https://github.com/kubernetes-sigs/kueue/issues/18438
  - id: issue-18443
    resource: https://github.com/kubernetes-sigs/kueue/issues/18443
  - id: issue-18453
    resource: https://github.com/kubernetes-sigs/kueue/issues/18453
  - id: issue-18597
    resource: https://github.com/kubernetes-sigs/kueue/issues/18597
  - id: issue-18867
    resource: https://github.com/kubernetes-sigs/kueue/issues/18867
  - id: pr-18118
    resource: https://github.com/kubernetes-sigs/kueue/pull/18118
  - id: pr-18123
    resource: https://github.com/kubernetes-sigs/kueue/pull/18123
  - id: pr-18193
    resource: https://github.com/kubernetes-sigs/kueue/pull/18193
  - id: pr-18215
    resource: https://github.com/kubernetes-sigs/kueue/pull/18215
  - id: pr-18454
    resource: https://github.com/kubernetes-sigs/kueue/pull/18454
  - id: pr-18500
    resource: https://github.com/kubernetes-sigs/kueue/pull/18500
  - id: pr-18501
    resource: https://github.com/kubernetes-sigs/kueue/pull/18501
  - id: pr-18503
    resource: https://github.com/kubernetes-sigs/kueue/pull/18503
  - id: pr-18516
    resource: https://github.com/kubernetes-sigs/kueue/pull/18516
  - id: pr-18543
    resource: https://github.com/kubernetes-sigs/kueue/pull/18543
  - id: pr-18568
    resource: https://github.com/kubernetes-sigs/kueue/pull/18568
  - id: pr-18569
    resource: https://github.com/kubernetes-sigs/kueue/pull/18569
  - id: pr-18598
    resource: https://github.com/kubernetes-sigs/kueue/pull/18598
  - id: pr-18600
    resource: https://github.com/kubernetes-sigs/kueue/pull/18600
  - id: pr-18613
    resource: https://github.com/kubernetes-sigs/kueue/pull/18613
  - id: pr-18746
    resource: https://github.com/kubernetes-sigs/kueue/pull/18746
  - id: pr-18868
    resource: https://github.com/kubernetes-sigs/kueue/pull/18868
  - id: pr-19187
    resource: https://github.com/kubernetes-sigs/kueue/pull/19187
  - id: pr-18982
    resource: https://github.com/kubernetes-sigs/kueue/pull/18982
  - id: pr-19667
    resource: https://github.com/kubernetes-sigs/kueue/pull/19667
  - id: pr-19668
    resource: https://github.com/kubernetes-sigs/kueue/pull/19668
  - id: pr-19963
    resource: https://github.com/kubernetes-sigs/kueue/pull/19963
  - id: issue-19962
    resource: https://github.com/kubernetes-sigs/kueue/issues/19962
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-17455
    resource: https://github.com/kubernetes-sigs/kueue/pull/17455
  - id: issue-16624
    resource: https://github.com/kubernetes-sigs/kueue/issues/16624
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_flavor_snapshot.go
  - id: pkg-cache-scheduler-snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/snapshot.go
  - id: pkg-cache-scheduler-tas_flavor.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_flavor.go
  - id: pkg-cache-scheduler-clusterqueue_snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue_snapshot.go
  - id: pr-11210
    resource: https://github.com/kubernetes-sigs/kueue/pull/11210
  - id: pkg-scheduler-preemption-config-evaluator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/evaluator.go
  - id: pkg-util-tas-spreading_validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/tas/spreading_validation.go
  - id: pkg-controller-jobframework-tas-tas_validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas_validation.go
  - id: keps-13746-tas-topology-spreading-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/13746-tas-topology-spreading/README.md
  - id: pr-16601
    resource: https://github.com/kubernetes-sigs/kueue/pull/16601
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go
  - id: pkg-controller-jobframework-tas-tas.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas.go
  - id: pkg-resources-requests.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/resources/requests.go
  - id: pkg-webhooks-workload_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/webhooks/workload_webhook.go
  - id: pkg-controller-tas-pod_usage_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/tas/pod_usage_controller.go
  - id: pkg-cache-scheduler-simulator-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/simulator/interface.go
  - id: pkg-cache-scheduler-was-simulator_factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/was/simulator_factory.go
  - id: pr-16847
    resource: https://github.com/kubernetes-sigs/kueue/pull/16847
  - id: pr-20392
    resource: https://github.com/kubernetes-sigs/kueue/pull/20392
  - id: pr-20547
    resource: https://github.com/kubernetes-sigs/kueue/pull/20547
  - id: pr-20539
    resource: https://github.com/kubernetes-sigs/kueue/pull/20539
  - id: pr-20541
    resource: https://github.com/kubernetes-sigs/kueue/pull/20541
  - id: pr-20405
    resource: https://github.com/kubernetes-sigs/kueue/pull/20405
  - id: pr-20580
    resource: https://github.com/kubernetes-sigs/kueue/pull/20580
  - id: pr-20589
    resource: https://github.com/kubernetes-sigs/kueue/pull/20589
  - id: pr-20699
    resource: https://github.com/kubernetes-sigs/kueue/pull/20699
  - id: pr-20708
    resource: https://github.com/kubernetes-sigs/kueue/pull/20708
  - id: pr-20717
    resource: https://github.com/kubernetes-sigs/kueue/pull/20717
  - id: pr-20716
    resource: https://github.com/kubernetes-sigs/kueue/pull/20716
  - id: issue-20705
    resource: https://github.com/kubernetes-sigs/kueue/issues/20705
  - id: pr-20591
    resource: https://github.com/kubernetes-sigs/kueue/pull/20591
  - id: pr-20592
    resource: https://github.com/kubernetes-sigs/kueue/pull/20592
  - id: apis-kueue-v1beta2-topology_types.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/topology_types.go
  - id: pkg-features-kube_features.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-cache-scheduler-native_node_evaluator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/native_node_evaluator.go
  - id: pkg-cache-scheduler-tas_nodes_cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_nodes_cache.go
  - id: pr-19152
    resource: https://github.com/kubernetes-sigs/kueue/pull/19152
  - id: pr-19877
    resource: https://github.com/kubernetes-sigs/kueue/pull/19877
  - id: pr-19154
    resource: https://github.com/kubernetes-sigs/kueue/pull/19154
  - id: pr-17679
    resource: https://github.com/kubernetes-sigs/kueue/pull/17679
  - id: pr-17680
    resource: https://github.com/kubernetes-sigs/kueue/pull/17680
  - id: pr-17681
    resource: https://github.com/kubernetes-sigs/kueue/pull/17681
  - id: pr-15263
    resource: https://github.com/kubernetes-sigs/kueue/pull/15263
  - id: pr-20355
    resource: https://github.com/kubernetes-sigs/kueue/pull/20355
  - id: pr-20656
    resource: https://github.com/kubernetes-sigs/kueue/pull/20656
  - id: pr-20878
    resource: https://github.com/kubernetes-sigs/kueue/pull/20878
  - id: pr-20890
    resource: https://github.com/kubernetes-sigs/kueue/pull/20890
  - id: issue-20886
    resource: https://github.com/kubernetes-sigs/kueue/issues/20886
  - id: issue-20887
    resource: https://github.com/kubernetes-sigs/kueue/issues/20887
  - id: pkg-cache-scheduler-snapshot.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/snapshot.go
  - id: pkg-cache-scheduler-tas_nodes_cache.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_nodes_cache.go
  - id: pkg-cache-scheduler-tas_flavor.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_flavor.go
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_flavor_snapshot.go
  - id: pr-20870
    resource: https://github.com/kubernetes-sigs/kueue/pull/20870
  - id: pkg-util-waitforpodsready-waitforpodsready.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/util/waitforpodsready/waitforpodsready.go
  - id: issue-21120
    resource: https://github.com/kubernetes-sigs/kueue/issues/21120
  - id: pr-21157
    resource: https://github.com/kubernetes-sigs/kueue/pull/21157
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-groupsize
    resource: https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/cache/scheduler/tas_flavor_snapshot.go#L1031-L1045
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-findleader
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_flavor_snapshot.go#L1370
  - id: pkg-controller-jobframework-tas-tas_validation.go-grouping
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/tas/tas_validation.go#L260
  - id: pr-15575
    resource: https://github.com/kubernetes-sigs/kueue/pull/15575
  - id: issue-14304
    resource: https://github.com/kubernetes-sigs/kueue/issues/14304
  - id: pr-16339
    resource: https://github.com/kubernetes-sigs/kueue/pull/16339
  - id: pr-20740
    resource: https://github.com/kubernetes-sigs/kueue/pull/20740
  - id: issue-20299
    resource: https://github.com/kubernetes-sigs/kueue/issues/20299
  - id: pr-19237
    resource: https://github.com/kubernetes-sigs/kueue/pull/19237
  - id: pkg-util-tas-node.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/tas/node.go#L23-L38
  - id: pkg-controller-tas-node_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/node_controller.go#L150-L170
  - id: pkg-controller-tas-node_controller.go-podhandler-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/node_controller.go#L808-L828
  - id: pkg-controller-tas-indexer-indexer.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/indexer/indexer.go#L81-L87
  - id: pkg-cache-scheduler-tas_residual_pods.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_residual_pods.go
  - id: pkg-cache-scheduler-tas_non_tas_pod_cache.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_non_tas_pod_cache.go#L338-L392
  - id: pkg-cache-scheduler-snapshot.go-residual-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L735-L770
  - id: pkg-scheduler-scheduler.go-deferredfit-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L677-L712
  - id: pkg-cache-queue-cluster_queue.go-preemptor-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L552-L568
  - id: pkg-controller-tas-topology_ungater.go-shrink-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/topology_ungater.go#L343-L524
  - id: pkg-features-kube_features.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1452-L1454
  - id: pkg-util-tas-tas.go-istas-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/tas/tas.go#L98-L106
  - id: issue-20964
    resource: https://github.com/kubernetes-sigs/kueue/issues/20964
  - id: issue-20964-gola
    resource: https://github.com/kubernetes-sigs/kueue/issues/20964#issuecomment-7650822824
  - id: pr-21027
    resource: https://github.com/kubernetes-sigs/kueue/pull/21027
  - id: pr-21029
    resource: https://github.com/kubernetes-sigs/kueue/pull/21029
  - id: pr-20976
    resource: https://github.com/kubernetes-sigs/kueue/pull/20976
  - id: pkg-cache-scheduler-tas_nodes_cache.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_nodes_cache.go#L92-L115
  - id: pkg-cache-scheduler-snapshot.go-setuptas-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L479-L550
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-sorted-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_flavor_snapshot.go#L3016-L3070
  - id: pkg-controller-tas-node_controller.go-health-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/node_controller.go#L385-L483
  - id: CHANGELOG-CHANGELOG-0.20.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-20675
    resource: https://github.com/kubernetes-sigs/kueue/pull/20675
  - id: pr-20416
    resource: https://github.com/kubernetes-sigs/kueue/pull/20416
  - id: issue-20415
    resource: https://github.com/kubernetes-sigs/kueue/issues/20415
  - id: pr-21412
    resource: https://github.com/kubernetes-sigs/kueue/pull/21412
  - id: pr-21413
    resource: https://github.com/kubernetes-sigs/kueue/pull/21413
  - id: pkg-scheduler-flavorassigner-flavorassigner.go-assigntopology-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/flavorassigner/flavorassigner.go#L606-L663
  - id: pkg-scheduler-assignment-was-was_planner.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/assignment/was/was_planner.go#L121-L148
  - id: pkg-scheduler-scheduler.go-blockpreempt-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L668-L693
  - id: pkg-scheduler-scheduler.go-blockpreempt-2e8a
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L668-L683
  - id: pkg-scheduler-flavorassigner-assignment.go-blockedreason-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/flavorassigner/assignment.go#L446-L463
  - id: pr-15219
    resource: https://github.com/kubernetes-sigs/kueue/pull/15219
  - id: pkg-workload-workload.go-tasusage-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go#L649-L670
  - id: pr-17515
    resource: https://github.com/kubernetes-sigs/kueue/pull/17515
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-groupanchor-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_flavor_snapshot.go#L1271-L1300
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-requiredreplacement-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_flavor_snapshot.go#L1616-L1671
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-findreplacement-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_flavor_snapshot.go#L1404-L1423
  - id: pr-21178
    resource: https://github.com/kubernetes-sigs/kueue/pull/21178
  - id: pkg-cache-scheduler-tas_balanced_placement.go-prune-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_balanced_placement.go#L401-L422
  - id: CHANGELOG-CHANGELOG-0.21.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.21.md
  - id: CHANGELOG-CHANGELOG-0.20.md-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-19570
    resource: https://github.com/kubernetes-sigs/kueue/pull/19570
  - id: pkg-cache-scheduler-clusterqueue.go-capacitybuffer-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L505-L521
  - id: pkg-cache-scheduler-clusterqueue.go-delayflavors-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L966-L984
  - id: pr-21153
    resource: https://github.com/kubernetes-sigs/kueue/pull/21153
  - id: pkg-cache-scheduler-clusterqueue.go-istasviolated-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L452-L460
  - id: issue-20340
    resource: https://github.com/kubernetes-sigs/kueue/issues/20340
  - id: pkg-podset-podset.go-fromassignment-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/podset/podset.go#L74-L82
  - id: pkg-controller-jobs-pod-pod_controller.go-prepare-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/pod/pod_controller.go#L1988-L1995
  - id: issue-20396
    resource: https://github.com/kubernetes-sigs/kueue/issues/20396
generated: { by: kueue-llm-wiki/claude, at: "2026-12-23T09:41:34Z" }
x-code-commit: "2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d"
---

# Topology-Aware Scheduling (TAS)

## Motivation

AI/ML researchers had no way to say "run this workload so that all Pods are on nodes within a rack (or block)" ([issue #2724](https://github.com/kubernetes-sigs/kueue/issues/2724)). Scattered Pods translate to longer training times and higher cost — cross-rack bandwidth is often the bottleneck.

TAS shipped as Alpha in Kueue v0.9 ([issue #2724](https://github.com/kubernetes-sigs/kueue/issues/2724) — Topology Aware Scheduling (Alpha)) and graduated to Beta tracked under [issue #3450](https://github.com/kubernetes-sigs/kueue/issues/3450).

## Shape of the API

- **`Topology`** (cluster-scoped CRD) — declares an ordered list of 1 to 16 levels, from the highest to the lowest (e.g. `[block, rack, kubernetes.io/hostname]`). Each level is a node label key. `kubernetes.io/hostname` can only be the lowest level, and the levels are mutable only when it is the lowest level before and after the change.[^apis-kueue-v1beta2-topology_types.go-272f] A node belongs to a TAS flavor only when it has a label for every level (`nodesSnapshot.find`, [`tas_nodes_cache.go#L62`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_nodes_cache.go#L62)).
- **ResourceFlavor opt-in** — a [resource-flavor](resource-flavor.md) with `spec.topologyName: <topology>` participates in TAS. Only flavors that reference a Topology run through the TAS algorithm.
- **Workload PodSet annotations** — the PodSet template carries them (constants in [`topology_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/topology_types.go#L28)). The job integration copies them into `spec.podSets[].topologyRequest` (`NewPodSetTopologyRequest`, [`jobframework/tas/tas.go#L65`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas.go#L65)):
  - `kueue.x-k8s.io/podset-required-topology` — all Pods of the PodSet must fit in one domain of this level, or the placement fails.
  - `kueue.x-k8s.io/podset-preferred-topology` — Kueue tries one domain of this level first. If no domain fits, it tries the next higher level. At the highest level it can split the PodSet over several domains.
  - `kueue.x-k8s.io/podset-unconstrained-topology: "true"` — the PodSet uses TAS without a locality request. Kueue places it with the LeastFreeCapacity order to fill the most used domains first and so keep free domains whole.
  - `kueue.x-k8s.io/podset-slice-required-topology` and `kueue.x-k8s.io/podset-slice-size` — each slice of `size` Pods must fit in one domain of the slice level. `kueue.x-k8s.io/podset-slice-required-topology-constraints` gives up to 3 slice layers (`TASMultiLayerTopology`).
  - `kueue.x-k8s.io/podset-group-name` — two PodSets with the same group name (for example a leader and its workers) are placed together.
- **Implicit TAS** — if every flavor of the ClusterQueue is a TAS flavor, a PodSet without a TAS annotation uses TAS as if it were unconstrained (`isTASImplied`, [`tas_flavorassigner.go#L257`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L257)).
- **Rank-based ordering** — some jobs (MPI-style) need Pod rank → topology-domain assignment stability. Support for rank-based ordering is tracked per integration ([issue #3533](https://github.com/kubernetes-sigs/kueue/issues/3533) for Pods, [issue #3663](https://github.com/kubernetes-sigs/kueue/issues/3663) for custom CRDs). How the topology ungater maps ranks to domains, and the fixes of October 2026, are in *Rank-based ungating* below.

## What Kueue picks, what kube-scheduler does

At [admission](admission.md) time, TAS:

1. Builds one `TASFlavorSnapshot` for each TAS flavor at the start of the scheduling cycle. The free capacity of a leaf is the node allocatable minus the usage of non-TAS Pods (DaemonSets, static Pods). The TAS usage of admitted Workloads is tracked separately.
2. Places each PodSet, or each PodSet group, one at a time. Usage that earlier PodSets of the same Workload took counts against later ones. PodSet groups are placed in group order, and flavors in sorted order.
3. For each PodSet, it counts how many Pods and slices fit in each domain (phase 1), picks the fit level and domains (phase 2a), and goes down level by level to the leaves (phase 2b). With required and preferred requests it uses the BestFit order. With unconstrained requests it uses LeastFreeCapacity. The diagram below shows the choice.
4. Writes `status.admission.podSetAssignments[].topologyAssignment`: `levels` (the level keys) plus compressed `slices`, each with `domainCount`, `valuesPerLevel` (one universal or per-domain value list per level) and `podCounts` (universal or per-domain)[^apis-kueue-v1beta2-workload_types.go].
5. Before it admits, the scheduler checks the assignment again against the usage of Workloads that it admitted earlier in the same cycle (`ClusterQueueSnapshot.Fits`, then `TASFlavorSnapshot.Fits`). A failure gives `FitsCheckNoTAS`.
6. Pods start with the `kueue.x-k8s.io/topology` scheduling gate. The topology ungater assigns each Pod to a domain of the assignment, adds that domain's level labels to the Pod's `nodeSelector`, and removes the gate, so `kube-scheduler` places it only on nodes within the domain[^pkg-controller-tas-topology_ungater.go].

The level choice in phase 2a (`findLevelWithFitDomains`):

```mermaid
flowchart TD
    A["Search the requested level"] --> U{"Unconstrained?"}
    U -- yes --> L{"A domain holds the PodSet?<br/>(LeastFreeCapacity order)"}
    L -- yes --> OK["Use that one domain"]
    L -- no --> S["Split over several domains<br/>at this level"]
    U -- no --> B{"Best-fit domain holds the PodSet?"}
    B -- yes --> OK
    B -- no --> R{"Required?"}
    R -- yes --> F["Fail: topology does not allow to fit"]
    R -- no --> T{"Is there a higher level?"}
    T -- yes --> UP["Search one level higher"] --> B
    T -- no --> S
```

With `TASBalancedPlacement` (Alpha, off), a preferred request without a tail slice tries balanced placement before this flow. If balanced placement fails, the flow above runs.

On main, `findLevelWithFitDomains` only makes the decision. Helpers do each part: `sortedLevelDomains` (the domains that spreading does not ban, in placement order), `topFitDomain` and `bestFitDomain` (the domain for the whole PodSet), `firstFittingDomainIdx` and `reorderedFitDomain` (a later fitting domain after a reorder by preferred affinity or spreading), `levelNotFitReason` (the failure message), and `selectDomainsForSlices` (the split: leaders first, then workers, then a domain for the partial slice). `selectLeaderDomains` and `selectWorkerDomains` share `selectSliceDomain`. When the best-fit algorithm is in use and the first candidate can hold all remaining slices, it picks the best-fit domain of the top spreading tier instead (`findBestFitDomainForSlices`) ([`tas_flavor_snapshot.go:2445`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_flavor_snapshot.go#L2445)). PR #20656 and PR #20878 made this split with no change of behaviour. The author of PR #20656 found two paths that the unit tests do not catch: a `levelNotFitReason` that does not count the partial slice, and a `selectLeaderDomains` that skips best fit[^pr-20656][^pr-20878][^pkg-cache-scheduler-tas_flavor_snapshot.go-68f4].

## Code map

All links are at commit `272f3f31d`.

| Area | Type or function | Location |
|---|---|---|
| Controller setup | `SetupControllers` (Topology, ResourceFlavor, Node, Pod usage, ungater) | [`pkg/controller/tas/controllers.go:55`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/controllers.go#L55) |
| Cache | `tasCache` (flavors, topologies, `nonTasUsageCache`, `nodesCache`, reservations) | [`pkg/cache/scheduler/tas_cache.go:37`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_cache.go#L37) |
| Cache | `TASFlavorCache` (TAS usage per domain, cached `topologyTree`) | [`pkg/cache/scheduler/tas_flavor.go:71`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor.go#L71) |
| Cache | `nonTasUsageCache` (non-TAS and bound TAS Pod usage per node) | [`pkg/cache/scheduler/tas_non_tas_pod_cache.go:40`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_non_tas_pod_cache.go#L40) |
| Cache | `nodesCache` (stripped Nodes, unschedulable or NotReady set) | [`pkg/cache/scheduler/tas_nodes_cache.go:79`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_nodes_cache.go#L79) |
| Snapshot | `Cache.snapshotTASFlavors` (cross-flavor usage, residual Pods) | [`pkg/cache/scheduler/snapshot.go:386`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/snapshot.go#L386) |
| Snapshot | `TASFlavorCache.snapshot` | [`pkg/cache/scheduler/tas_flavor.go:176`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor.go#L176) |
| Snapshot | `topologyTree` (shared, read-only domain tree) | [`pkg/cache/scheduler/tas_topology_tree.go:79`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_topology_tree.go#L79) |
| Snapshot | `TASFlavorSnapshot` | [`pkg/cache/scheduler/tas_flavor_snapshot.go:281`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L281) |
| Snapshot | `domainState`, `leafCapacity`, `obligationMask` | [`tas_flavor_snapshot.go:105`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L105), [`:231`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L231), [`:61`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L61) |
| Scheduler entry | `FlavorAssigner.AssignTopology` (Fit and Preempt modes) | [`pkg/scheduler/flavorassigner/flavorassigner.go:608`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go#L608) |
| Scheduler entry | `Assignment.WorkloadsTopologyRequests` | [`pkg/scheduler/flavorassigner/tas_flavorassigner.go:37`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/tas_flavorassigner.go#L37) |
| Scheduler entry | `Assignment.FindTopologyAssignments` (removes the TAS usage of a replaced slice) | [`pkg/scheduler/flavorassigner/assignment.go:93`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/assignment.go#L93) |
| Placement | `ClusterQueueSnapshot.FindTopologyAssignmentsForWorkload` (loop over flavors) | [`pkg/cache/scheduler/clusterqueue_snapshot.go:237`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue_snapshot.go#L237) |
| Placement | `TASFlavorSnapshot.FindTopologyAssignmentsForFlavor` (loop over PodSet groups) | [`tas_flavor_snapshot.go:977`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L977) |
| Placement | `findTopologyAssignment` (phases 1, 2a, 2b) | [`tas_flavor_snapshot.go:1825`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L1825) |
| Placement | `fillInCounts`, `findFitDomains`, `findLevelWithFitDomains`, `descendToLeaves` | [`:3071`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L3071), [`:2040`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L2040), [`:2445`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L2445), [`:2084`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L2084) |
| Placement | Domain order: `sortedDomainsWithAncestorTieBreak` (BestFit or LeastFreeCapacity) | [`tas_flavor_snapshot.go:3020`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L3020) |
| Placement | Balanced placement: `tryBalancedPlacement`, `findBestDomainsForBalancedPlacement` | [`tas_flavor_snapshot.go:2070`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L2070), [`tas_balanced_placement.go:259`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_balanced_placement.go#L259) |
| Placement | Failed-node replacement: `findReplacementAssignment` | [`tas_flavor_snapshot.go:1396`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L1396) |
| Placement | Node filter without the scheduler library: `nativeNodeEvaluator.FindFeasibleNodes` | [`pkg/cache/scheduler/native_node_evaluator.go:41`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/native_node_evaluator.go#L41) |
| Result | `TASAssignmentsResult` (`Failure()` picks the first failed PodSet by name) | [`pkg/cache/scheduler/tas_assignments_result.go:39`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_assignments_result.go#L39) |
| Final check | `ClusterQueueSnapshot.Fits`, `TASFlavorSnapshot.Fits` | [`clusterqueue_snapshot.go:167`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue_snapshot.go#L167), [`tas_flavor_snapshot.go:718`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L718) |
| Ungating | `topologyUngater.Reconcile`, `assignGatedPodsToDomains`, `rankToDomainID` | [`pkg/controller/tas/topology_ungater.go:191`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/topology_ungater.go#L191), [`:512`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/topology_ungater.go#L512), [`:714`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/topology_ungater.go#L714) |
| Node failures | `nodeReconciler.Reconcile` (unhealthy nodes, taints, eviction) | [`pkg/controller/tas/node_controller.go:149`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/node_controller.go#L149) |
| Cache feeders | `rfReconciler`, `topologyReconciler`, `PodUsageReconciler` | [`resource_flavor.go:217`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/resource_flavor.go#L217), [`topology_controller.go:98`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/topology_controller.go#L98), [`pod_usage_controller.go:121`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/tas/pod_usage_controller.go#L121) |
| Job webhooks | `ValidateTASPodSetRequest` | [`pkg/controller/jobframework/tas/tas_validation.go:36`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas_validation.go#L36) |
| Assignment format | `utiltas.TopologyAssignment` (internal, uncompressed form) | [`pkg/util/tas/tas_assignment.go:34`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/tas/tas_assignment.go#L34) |

## Supported integrations

Not all job integrations shipped TAS support at once. "TAS: support all Job CRDs (including Pods)" ([issue #3372](https://github.com/kubernetes-sigs/kueue/issues/3372)) tracked the rollout; [issue #3886](https://github.com/kubernetes-sigs/kueue/issues/3886) enumerates supported frameworks. RayJob + TAS had dedicated e2e ([issue #3716](https://github.com/kubernetes-sigs/kueue/issues/3716)).

## Operational pain points

- **Memory usage.** The per-domain cache is a hot structure; "Optimize memory usage of TAS" ([issue #3522](https://github.com/kubernetes-sigs/kueue/issues/3522)) addresses it.
- **Node events vs cache staleness.** If a Node's labels change (or a ResourceFlavor's `nodeTaints`/`tolerations` change), the TAS cache must update ([issue #3733](https://github.com/kubernetes-sigs/kueue/issues/3733)). Topology updates/deletions likewise ([issue #3614](https://github.com/kubernetes-sigs/kueue/issues/3614)). Since v0.20.0, `spec.tolerations` of a ResourceFlavor with `spec.topologyName` set is **mutable**: the CRD rule blocking it was removed, and the TAS ResourceFlavor controller applies the new tolerations to the existing flavor cache in place (`TASFlavorCache.updateTolerations`, under the cache lock) *before* retrying inadmissible Workloads, so topology usage and per-Workload usage stay accounted across additions and removals[^pr-13622] (part of [issue #3733](https://github.com/kubernetes-sigs/kueue/issues/3733)). `spec.topologyName` stays immutable; the v0.20.0 CHANGELOG also lists separate changes making `spec.nodeLabels` updatable and `Topology.spec.levels` mutable when `kubernetes.io/hostname` is the lowest level[^CHANGELOG-CHANGELOG-0.20.md] (those PRs are not in this batch, and [PR #13622](https://github.com/kubernetes-sigs/kueue/pull/13622) still describes `nodeLabels` as immutable).
- **Cold leader start double-booking (fixed).** After a cold leader start the scheduler could admit TAS Workloads before every ClusterQueue's admitted Workloads were in the cache. `isTASSynced` only checks the queue being added, so nodes already occupied by another, not-yet-cached ClusterQueue's Workloads looked free and were double-booked. Since pr-16630 (0.20 backport pr-17455), `Scheduler.Start` blocks on `Cache.WaitForInitialSync` before its first cycle; see [scheduler-internals: Phase 0: wait for the initial cache sync (pr-16630)](scheduler-internals.md#phase-0-wait-for-the-initial-cache-sync-pr-16630). Shipped in v0.20.3 (#17455) and v0.19.10 (listed as #16630)[^pr-16630][^pr-17455][^issue-16624][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].
- **Non-ready nodes.** Excluding them at the TAS layer was an explicit ask ([issue #3401](https://github.com/kubernetes-sigs/kueue/issues/3401)) so admission doesn't promise capacity that's unavailable.
- **Panics during reconcile.** Node reconciler has had crash bugs ([issue #3706](https://github.com/kubernetes-sigs/kueue/issues/3706), [issue #10640](https://github.com/kubernetes-sigs/kueue/issues/10640), [issue #10033](https://github.com/kubernetes-sigs/kueue/issues/10033)).
- **Terminating pods.** TAS capacity accounting didn't track terminating Pods, so scheduling could fail until they fully disappeared ([issue #10076](https://github.com/kubernetes-sigs/kueue/issues/10076)).
- **Oversubscription with multiple flavors on same nodes.** A Node in two TAS ResourceFlavors led to over-counting ([issue #10659](https://github.com/kubernetes-sigs/kueue/issues/10659)) — **fixed in v0.18** behind the `TASHandleOverlappingFlavors` gate (see *Overlapping ResourceFlavors* below).
- **TAS + cohorts/preemption.** Reclaiming capacity within a topology domain constrains preemption more than the cohort-level case ([issue #3761](https://github.com/kubernetes-sigs/kueue/issues/3761) — make TAS compatible with cohorts and preemption; [issue #10497](https://github.com/kubernetes-sigs/kueue/issues/10497) — preemption can under-select candidates needed to free a topology domain).

## Bin-packing quality

Default placement is greedy. "Optimal bin-packing in TAS" ([issue #10574](https://github.com/kubernetes-sigs/kueue/issues/10574)) tracks algorithmic improvements; "Better accuracy of scheduling by tighter integration with kube-scheduler" ([issue #3755](https://github.com/kubernetes-sigs/kueue/issues/3755)) discusses reducing the split between Kueue's topology choice and the scheduler's node choice.

### Balanced placement → BestFit fallback

There are two placement algorithms in `findTopologyAssignment` (`pkg/cache/scheduler/tas_flavor_snapshot.go`): **BestFit** (pack tightly) and **Balanced Placement** (spread pods across domains to meet a per-domain `bestThreshold`). Balanced placement is not a PodSet annotation. It runs only with the `TASBalancedPlacement` gate (Alpha, off since v0.15), and only for a preferred request without a tail slice (`findFitDomains`, [`tas_flavor_snapshot.go#L2040`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L2040))[^pkg-features-kube_features.go-272f]. Before [PR #11136](https://github.com/kubernetes-sigs/kueue/pull/11136), if Balanced Placement could not satisfy the precomputed threshold it returned the failure reason and the assignment failed outright. Now it logs `Balanced placement algorithm failed, falling back to Best Fit` at V(3) and proceeds with BestFit instead of failing.

The non-obvious trigger this fixed (part of #7494): `bestThreshold` is computed *earlier* in the flow while more candidate domains are still in play, then placement is narrowed (e.g. a leader pod that only fits on one node forces the assignment into a single block), at which point the original threshold can become unsatisfiable. Example: a LeaderWorkerSet leader consuming most of one node's capacity narrows the workers to a single block where the previously-computed spread threshold can no longer be met — Balanced Placement fails, BestFit succeeds.

## Snapshot internals (`tas_flavor_snapshot.go`)

TAS placement is computed off a per-cycle topology snapshot. At the time of the fixes below, each topology domain (region/spine/hostname leaf) carried three counters. At `272f3f31d` the per-snapshot state of a domain is `domainState` ([`tas_flavor_snapshot.go#L105`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_flavor_snapshot.go#L105)): `podCount [2]int32` (indexed by `obligationNone` and `obligationLeader`), `sliceCount [4]int32` (every combination of the leader and tail obligations; see *Partial slices*), `leaderCount`, `affinityScore`, `devicePodLimit`, `spread` and `capacityBound`. The domain tree itself (`topologyTree`) is shared and read-only. The old counters were:

- `state` — capacity assuming a non-leader pod (worker-only).
- `stateWithLeader` — capacity assuming a leader pod is also placed in the domain. Smaller than `state` because the leader consumes some quota.
- `leaderState` — whether the domain (or any descendant) can host a leader at all (i.e. the domain has free capacity ≥ leader request on at least one node).

`fillInCounts` aggregates these from leaves up; `fillInCountsHelper` rolls a parent's `stateWithLeader` from its children's `state - stateWithLeader` differences. Two recurring bug classes have been fixed in this code:

### Empty-children over-estimation in `stateWithLeader` (v0.16.7 / v0.17.2)

Aggregation iterated **all** children including `state=0, stateWithLeader=0` reserved nodes, contributing a zero penalty that became the running minimum. Parent `stateWithLeader` then equalled `state`, so the scheduler believed a spine could host both a leader and the workers when in reality the only free node could only host one of them. Symptom: an infinite scheduling loop logging `unexpected remainingCount` / `code assumptions violated` followed by `topologyAssignment.slices: Required value` from CRD validation. Triggered on PodSet groups (e.g. PyTorchJob master + workers) when:

1. `leaderRequest ≤ nodeCapacity` (leader fits)
2. `workerCount × workerRequest ≤ nodeCapacity` (workers fit alone)
3. `leaderRequest + workerCount × workerRequest > nodeCapacity` (together they don't)

In the current code, `stateWithLeader` is `podCount[obligationLeader]` and `leaderState` is `leaderCount`. The fix in [PR #10841](https://github.com/kubernetes-sigs/kueue/pull/10841) (cherry-pick of #10783; preparatory cleanups [PR #10843](https://github.com/kubernetes-sigs/kueue/pull/10843)) restricts the penalty computation to children with `leaderState > 0` and clamps `stateWithLeader` to 0 when no child can host a leader. Tracked under [issue #10778](https://github.com/kubernetes-sigs/kueue/issues/10778); #7446 still tracks the broader phase-1/phase-2 inconsistency. A follow-up cleanup ([issue #10812](https://github.com/kubernetes-sigs/kueue/issues/10812)) is decoupling non-leader TAS from `stateWithLeader` plumbing.

### Negative state propagating into `TopologyAssignment.podCounts.individual`

`CountInWithLimitingResource` could return a negative `int32` when `tasUsage` (or `tasUsage + assumedUsage` during preempt-mode) exceeded `freeCapacity`. That value was stored verbatim on `leaf.state` and propagated through `fillInCountsHelper` (`childrenCapacity += child.state`), eventually emitting a negative `Count` that the apiserver rejected with `podCounts.individual[*]` `Invalid value: -1: should be greater than or equal to 1`. The Workload would then re-queue with `requeueReason: FailedAfterNomination` indefinitely.

[PR #10949](https://github.com/kubernetes-sigs/kueue/pull/10949) adds two regression tests:
- `TestBuildTopologyAssignmentForLevels_DropsNonPositiveStateDomains` — output-side filter in `buildTopologyAssignmentForLevels` skips domains with `state ≤ 0`.
- `TestFillInCounts_ClampsNegativeRemainingCapacity` — source-side fix in `fillInCounts` clamps `leaf.state` to 0 when remaining capacity goes negative (covers both `tasUsage` over-subscription and the `assumedUsage` preempt-mode case).

### Multi-resource second-pass double-counting

The seed loop in `flavorassigner.assignFlavors` previously copied only the **first** preexisting flavor per PodSet. On the second scheduling pass (used for ProvisioningRequests and TAS NodeHotSwap), the remaining resources fell through to `fitsResourceQuota`, which double-counted the workload's own first-pass reservation. Multi-resource workloads (e.g. CPU + memory together) could fail admission for a resource that they had already correctly reserved in the first pass.

[PR #11005](https://github.com/kubernetes-sigs/kueue/pull/11005) preserves all preexisting flavor assignments for the PodSet so the second pass correctly accounts for the workload's already-reserved resources. The TAS scheduler test framework was updated to seed reserved-but-not-admitted workloads into the `cqCache` so the regression is observable in unit tests. Fixes #9048.

### Cumulative Pod-count across PodSets (`addAssumedUsage`)

When a Workload has **multiple PodSets**, each PodSet is fit into the topology one at a time. The fix in [PR #11293](https://github.com/kubernetes-sigs/kueue/pull/11293) (cherry-picked as [PR #11326](https://github.com/kubernetes-sigs/kueue/pull/11326)/0.17, [PR #11331](https://github.com/kubernetes-sigs/kueue/pull/11331)/0.16, fixes [issue #11287](https://github.com/kubernetes-sigs/kueue/issues/11287)) makes the per-node `pods` capacity respected *cumulatively* across PodSets: previously the assumed-usage accounting did not include the Pods of already-placed PodSets when fitting a later PodSet, so a node whose `pods` capacity was 1 could be assigned two single-Pod PodSets from the same Workload. Previous-pod capacity accounting is now routed through a unified `addAssumedUsage()` helper backed by `utiltas.ComputeUsagePerDomain`, which folds the `pods` resource (and all others) across every PodSet per topology domain. The reproduction: a node with `pods` capacity 1 and a two-PodSet Workload (each 1 Pod) now stays pending with `topology "tas-single-level" doesn't allow to fit any of 1 pod(s). Total nodes: 1; excluded: resource "pods": 1`.

## Performance: incremental non-TAS usage cache

Building the topology snapshot dominates scheduler-cycle latency on large clusters. PR #10366 (cherry-picked to release-0.16/0.17 in [PR #11074](https://github.com/kubernetes-sigs/kueue/pull/11074) / [PR #11041](https://github.com/kubernetes-sigs/kueue/pull/11041)) replaces the per-cycle full scan over non-TAS Pods with **incremental per-node aggregation in `nonTasUsageCache`**. The cache pre-aggregates non-TAS Pod usage per node and is updated event-by-event on Pod create/update/delete; the snapshot reads pre-computed totals instead of walking every Pod.

**Terminal-Pod cache leak.** Because the cache is event-driven, a non-TAS Pod that reaches a terminal phase (`Succeeded`/`Failed`) **without Kueue observing the expected status-update event** never had its usage removed, leaving stale per-node usage in the TAS cache (the node looked busier than it was). PR #11033 (cherry-picked in [PR #11145](https://github.com/kubernetes-sigs/kueue/pull/11145) / [PR #11146](https://github.com/kubernetes-sigs/kueue/pull/11146) to 0.16/0.17) fixes the Pod controller's **delete predicate** to also reconcile terminal Pods so their usage is released.

## NodeHotSwap "late pods"

When a node is marked unhealthy and a workload is partially evicted, replacement pods can land on the new healthy node before the unhealthy state is fully reconciled. The original NodeHotSwap logic added these "late pods" to `UnhealthyNodes` even though they belonged to the new topology assignment, polluting the unhealthy set on subsequent reconciles. The fix (PR #10760, cherry-picked in [PR #10837](https://github.com/kubernetes-sigs/kueue/pull/10837) / [PR #10838](https://github.com/kubernetes-sigs/kueue/pull/10838)) refines NodeHotSwap so `UnhealthyNodes` is only updated for workloads currently assigned to the node via a topology assignment — late pods from stale topologies no longer trigger inaccurate health reporting.

## NodeHotSwap: node-taint relocation uses effective tolerations

Behind the `TASReplaceNodeOnNodeTaints` gate, TAS NodeHotSwap relocates an admitted Workload's pods when a node it is placed on gains a `NoSchedule`/`NoExecute` taint. The classifier originally tested the taint only against `Workload.Spec.PodSets[*].Template.Spec.Tolerations` — the *raw* PodSet template. But an admitted Pod also carries tolerations injected from (1) the assigned [resource-flavor](resource-flavor.md) and (2) AdmissionCheck `PodSetUpdates`. So a healthy tainted node that the *effective* PodSpec actually tolerates was misclassified as unhealthy and the Workload was wrongly evicted with `NodeFailures`.

[PR #11185](https://github.com/kubernetes-sigs/kueue/pull/11185) (fixes [issue #11152](https://github.com/kubernetes-sigs/kueue/issues/11152); cherry-picks [PR #11227](https://github.com/kubernetes-sigs/kueue/pull/11227)/[PR #11228](https://github.com/kubernetes-sigs/kueue/pull/11228)) fixes `nodeReconciler` (`pkg/controller/tas/node_controller.go`) to build the **effective PodSet** — spec tolerations + ResourceFlavor tolerations (via `podsetinfo.FromAssignment`) + matching `wl.Status.AdmissionChecks[*].PodSetUpdates[*].Tolerations` — before evaluating taints (`hasSchedulingTaints`). **Invariant**: taint tolerance for an *admitted* Workload must be evaluated against the post-admission effective toleration set, never the raw template.

## Overlapping ResourceFlavors on shared nodes (`TASHandleOverlappingFlavors`)

The TAS cache historically assumed **ResourceFlavor : Node = 1 : N** — each node belongs to exactly one ResourceFlavor, so each `TASFlavorCache` tracked its own per-domain `usage` independently. In reality, two ResourceFlavors can reference the **same Topology and overlap on the same physical nodes** (e.g. identical `nodeLabels`, differentiated only by flavor-level `nodeTaints`). Under the old model each sibling flavor counted usage separately, so a node fully consumed via flavor A still looked free to flavor B → **node over-subscription** ([issue #10659](https://github.com/kubernetes-sigs/kueue/issues/10659)).

[PR #11210](https://github.com/kubernetes-sigs/kueue/pull/11210) adds the **`TASHandleOverlappingFlavors`** feature gate (Beta, on by default since v0.18; disabling it restores the old per-flavor behaviour). When enabled, sibling flavors that share a Topology aggregate usage at the **hostname-leaf** level:

- **Snapshot-time aggregation** (`Cache.snapshotTopologyDomainUsages`): when the snapshot is built, the per-domain usage of every TAS flavor cache whose lowest level is `kubernetes.io/hostname` is summed into one `aggregatedDomainUsages` map, which those flavors' snapshots use instead of their own usage. `TASFlavorCache.updateUsage` still updates only its own flavor's map[^pkg-cache-scheduler-snapshot.go][^pkg-cache-scheduler-tas_flavor.go].
- **In-cycle propagation** (`Snapshot.updateOverlappingTASUsage`): adding or removing usage on one flavor is mirrored into every other flavor in `hostnameLeafTASFlavors`, so preemption and fair-sharing simulations stay consistent without touching the live cache[^pkg-cache-scheduler-snapshot.go].
- **In-flight reservations** (`FindTopologyAssignmentsForWorkload`): one per-Workload `aggregatedDomainUsages` map (`WithAggregatedDomainUsages`) is shared by flavors that declare a hostname level, so PodSets on different flavors do not overlap on a shared node. Flavors are iterated in sorted order, so placements are reproducible[^pkg-cache-scheduler-clusterqueue_snapshot.go].
- The PR's proof-of-concept revision used a per-Topology `SyncMap`, `snapshotTopologyUsages()` and a `sharedAssumed` map; none of these merged[^pr-11210].

Cross-flavor overlap is only supported when both flavors reference the **same** Topology; overlapping flavors with different topologies on the same node is explicitly unsupported.

**Preemption candidates on overlapping flavors**[^pr-16695] (fixes [issue #16141](https://github.com/kubernetes-sigs/kueue/issues/16141); backport [PR #16919](https://github.com/kubernetes-sigs/kueue/pull/16919); listed under v0.20.2 in CHANGELOG-0.20.md at kueue@3bbb8cce4, a release cut after this snapshot). Usage was shared, but configurable preemption ([configurable-preemptions](configurable-preemptions.md)) still picked only Workloads using one of the exact `{flavor, resource}` pairs that needed preemption. So a `PreemptionConfig` rule with the `QuotaFeasibleAndInsufficientTopology` trigger could never pick a Workload of a *sibling* flavor sitting on the nodes the preemptor needed. The preemptor stayed pending and the topology could not be defragmented. The merged fix adds `Snapshot.UsesTASNodesOf(wl, flavors)`, which reports whether a Workload holds TAS capacity, on any hostname-leaf TAS flavor, on nodes of one of the flavors needing preemption. It matches by flavor and node domain, not by resource name. For every trigger, a candidate now qualifies if it uses one of the `{flavor, resource}` pairs needing preemption **or** `UsesTASNodesOf` is true (`addMatchingCandidates` in `pkg/scheduler/preemption/config/evaluator.go`). The PR description's topology-trigger-only `UsesOverlappingTASCapacity`/`propagatesTASUsage` design was not what merged[^pkg-cache-scheduler-snapshot.go][^pkg-scheduler-preemption-config-evaluator.go]. Candidate selectors, the removal simulation and the minimality pass are unchanged, so sibling-flavor Workloads that are not needed for the fit are not preempted. The fix has no effect with `TASHandleOverlappingFlavors` off.

## Defaults

"TAS: reduce friction by defaulting the PodSet annotations" ([issue #3754](https://github.com/kubernetes-sigs/kueue/issues/3754)) asked to default the annotation to "unconstrained" on a TAS flavor. The shipped form is implicit TAS: on a ClusterQueue whose flavors are all TAS flavors (`ClusterQueueSnapshot.IsTASOnly`), a PodSet without a TAS annotation is placed as unconstrained at the lowest level (`isTASImplied`, `levelKeyWithImpliedFallback`). See *Shape of the API*.

## Cached topology trees (`TASCacheTopologyTree`)

Before [PR #13819](https://github.com/kubernetes-sigs/kueue/pull/13819) every scheduling cycle rebuilt the entire TAS topology tree from scratch — domain hierarchy, node-to-domain mapping, leaf capacities — even though almost none of it changes between cycles.

The gate (**Beta/on from v0.20, Alpha/off on release-0.19** — cherry-picks [PR #14639](https://github.com/kubernetes-sigs/kueue/pull/14639), [PR #14644](https://github.com/kubernetes-sigs/kueue/pull/14644)) makes the cache hold an **immutable tree per TAS flavor**:

- the tree is reused while scheduling-relevant Node data is unchanged;
- **mutable** scheduling state stays in each snapshot, so concurrently created snapshots remain isolated;
- invalidation is driven by *semantic* node changes. On main, `nodesCache.generation` increments when a node is added or removed, when its labels, taints, allocatable resources or `spec.unschedulable` change, and when it turns Ready or not Ready. Node updates that cannot affect TAS placement do not invalidate[^pkg-cache-scheduler-tas_nodes_cache.go-68f4].

Benchmark, 2,500 nodes / 15 TAS flavors / one non-TAS pod per node:

| Scenario | CPU time | Allocated bytes | Allocations |
|---|---|---|---|
| Cached tree reused | −71.74% | −60.96% | −64.50% |
| Invalidated every cycle | +5.55% | +10.54% | +23.57% |
| Invalidated every 2nd cycle | −32.54% | −25.05% | −20.28% |

The pathological case (invalidation every cycle) is a small *regression*, which is why the gate ships off on the release branch.

### One node snapshot for each scheduling cycle (pr-20355)

`Cache.Snapshot` takes one immutable `nodesSnapshot` of the node cache when `TopologyAwareScheduling` is on ([`snapshot.go:333`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/snapshot.go#L333)). All TAS parts of the cycle read nodes from it: the native node evaluator, the scheduler simulator (`SchedulerLibraryIntegration`, Alpha), the DRA checker (`KueueDRADeviceFeasibility`, Alpha) and the flavor snapshots[^pkg-cache-scheduler-snapshot.go-68f4][^pr-20355].

- **The bug that it fixes.** `nodesCache` has its own lock, separate from the `Cache` lock. Before PR #20355, `setupTAS` read the nodes with `getAllNodes`, and each flavor called `find` on the live cache later. A node event between these reads gave different node sets in one cycle. For example, a node that turned Ready could be in the topology tree of a flavor but not in the ready set of the native evaluator. Two flavors could also see different nodes[^pr-20355].
- **`nodesSnapshot`** ([`tas_nodes_cache.go:33`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_nodes_cache.go#L33)) holds the cache `generation`, the stripped nodes, and `unschedulableOrNotReadyNodes`. The set is `nil` when all nodes are schedulable and Ready, so a snapshot does not clone a large map. `isSchedulableAndReady` returns `false` for a nil snapshot[^pkg-cache-scheduler-tas_nodes_cache.go-68f4].
- **The cache tracks the bad nodes, not the good ones.** `nodesCache` now keeps `unschedulableOrNotReadyNodes` (it was `schedulableAndReadyNodes`). With `SchedulerLibraryIntegration` off, `sync` deletes an unschedulable or not-Ready node from the cache, so the set stays empty. With the gate on, the node stays in the cache and in the set. `find` then skips it, except when the lowest topology level is the hostname[^pkg-cache-scheduler-tas_nodes_cache.go-68f4].
- **`setupTAS` returns early** when no active ClusterQueue with TAS flavors uses the `KubeSchedulerShallowIntegration` or `KubeSchedulerDeepIntegration` planner (`needsSimulator`), and `KueueDRADeviceFeasibility` is off. With `SchedulerLibraryIntegration` off, all ClusterQueues use `KueueNative`. It then sets only the native evaluator, and it does not read the node list or the assumed Workloads[^pkg-cache-scheduler-snapshot.go-setuptas-a3b8].
- **`storeTree` keeps the newest tree** ([`tas_flavor.go:247`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_flavor.go#L247)). A tree with a higher generation replaces the cached tree. For an equal generation, the caller gets the cached tree. For a lower generation (a concurrent caller with an older `nodesSnapshot`), the cache keeps the newer tree, and the caller gets its own tree, which agrees with its evaluators. With `TASCacheTopologyTree` off, `cachedOrBuiltTree` neither reads nor writes the cache[^pkg-cache-scheduler-tas_flavor.go-68f4].

The release note of PR #20355 describes it as a race fix. Merged to main for v0.22[^pr-20355].

## Elastic workloads: the leader's assignment is preserved

For an elastic Workload (`ElasticJobsViaWorkloadSlicesWithTAS`) with a leader/workers PodSet group, recomputing placement on a resize must not move the leader.

- **Scale-up** ([PR #14064](https://github.com/kubernetes-sigs/kueue/pull/14064), original #13574): a scale-up recomputed the placement for the whole group and **overwrote the running leader Pod's `TopologyAssignment`**, so the leader Pod was restarted and lost its state. Kueue now keeps the leader's existing assignment and places only the newly added workers.
- **Same-count and scale-down** ([PR #14076](https://github.com/kubernetes-sigs/kueue/pull/14076), original #12436): leader PodSet assignments *and* their capacity accounting are preserved when the worker count stays the same or shrinks.
- **Workers scaling up from zero**[^pr-16776] (fixes [issue #16775](https://github.com/kubernetes-sigs/kueue/issues/16775); backports [PR #16817](https://github.com/kubernetes-sigs/kueue/pull/16817)/0.19, [PR #16820](https://github.com/kubernetes-sigs/kueue/pull/16820)/0.20; shipped v0.19.8 / v0.20.1). Workers that had zero Pods have no `PreviousAssignment`, so `handleElasticWorkload` returned early. The whole group then went through fresh placement and the **running leader could be moved** to another domain. Now, when the workers have no previous assignment but the leader has one, the request is treated as a scale-up from zero and goes through `handleScaleUp`, which keeps the leader's assignment and places only the new workers.
- **Scheduler panic when workers reach the leader's count**[^pr-16740] (fixes [issue #16239](https://github.com/kubernetes-sigs/kueue/issues/16239); backports [PR #16810](https://github.com/kubernetes-sigs/kueue/pull/16810)/0.20, [PR #16812](https://github.com/kubernetes-sigs/kueue/pull/16812)/0.19; shipped v0.19.8 / v0.20.1). `findLeaderAndWorkers` infers roles **by count**: the PodSet with fewer Pods is the leader. On a tie (leader 1, workers 0 to 1) it kept the *second* PodSet as leader, so with the leader listed first the workers were taken as the leader. Their nil `PreviousAssignment` was then dereferenced in `finalizeElasticAssignment`. On a tie, the PodSet that already has a previous assignment is now the leader. `PreviousAssignment` is set only for elastic slice replacements, so other Workloads are unaffected. Removing count-based role inference altogether is tracked in issue-16265. A scale-up from 0 to 1 needs both fixes.
- `TruncateAssignment` (`pkg/util/tas/tas_assignment.go`) handled `ta == nil` and `newCount <= 0` in one branch that dereferenced `ta.Levels`, so a nil assignment panicked. It now returns nil for a nil input. This path is not reachable today because `handleScaleDown` runs only after the nil-`PreviousAssignment` early return[^pr-14446] (backports [PR #16755](https://github.com/kubernetes-sigs/kueue/pull/16755)/0.19, [PR #16756](https://github.com/kubernetes-sigs/kueue/pull/16756)/0.20).

## `ComputeTASNetUsage` ignores shrinking domain counts

`ComputeTASNetUsage` **skips** a topology domain whose recomputed count is lower than what the previous admission already accounted for — i.e. a negative delta contributes zero rather than a negative usage. This defensive branch was added by #14572 for a state that should not arise normally; [PR #14754](https://github.com/kubernetes-sigs/kueue/pull/14754) / [PR #14759](https://github.com/kubernetes-sigs/kueue/pull/14759) / [PR #14760](https://github.com/kubernetes-sigs/kueue/pull/14760) (fixes [issue #14645](https://github.com/kubernetes-sigs/kueue/issues/14645)) added the dedicated test case, and [PR #14762](https://github.com/kubernetes-sigs/kueue/pull/14762) dropped `EquateEmpty` from it so an empty-vs-nil result is not silently accepted.

## Topology domains are held across scheduling cycles for a preemptor

With `PrioritizePreemptorWorkloads` on, a preemptor waiting for several staggered evictions keeps its chosen nodes/blocks across cycles: it is evaluated first, `cq.AddUsage` re-locks the domains in `TASFlavorSnapshot`, and interim pending Workloads fail `FitsCheckNoTAS`. Placement is stable across cycles because `updateAssignmentForTAS` simulates removal of the remaining targets and `sortedDomains` falls back to the deterministic `compareDomainLevelValues` tie-break. See [scheduler-internals: Preemptor prioritization](scheduler-internals.md#preemptor-prioritization) ([PR #13797](https://github.com/kubernetes-sigs/kueue/pull/13797), covered by [PR #14687](https://github.com/kubernetes-sigs/kueue/pull/14687)).

## `TASRecomputeAssignmentWithinSchedulingCycle` requires TAS

The gate could previously be enabled with `TopologyAwareScheduling` off, which is meaningless. [PR #14256](https://github.com/kubernetes-sigs/kueue/pull/14256) (original #14237) makes it depend on the TAS gate. **Action required**: if you disable `TopologyAwareScheduling`, also set `TASRecomputeAssignmentWithinSchedulingCycle=false` before upgrading, or the manager rejects the configuration at startup.

## Node health filtering can be delegated (`SchedulerLibraryIntegration`, Alpha)

With the Alpha `SchedulerLibraryIntegration` gate on, Kueue no longer applies node-readiness and `spec.unschedulable` checks when building the TAS node cache — the scheduler library performs them instead ([PR #14203](https://github.com/kubernetes-sigs/kueue/pull/14203), [PR #14613](https://github.com/kubernetes-sigs/kueue/pull/14613)). With the gate off (the default) TAS keeps doing its own filtering.

With `SchedulerLibraryIntegration` off (the default), the node cache deletes an unschedulable or NotReady node, and the set of such nodes stays empty. With the gate on, the node cache keeps all nodes and records the unschedulable or NotReady ones in the set[^pkg-cache-scheduler-tas_nodes_cache.go-a3b8]. The native evaluator skips those nodes during feasibility[^pkg-cache-scheduler-native_node_evaluator.go]. `nodesSnapshot.find` drops them from the tree only when the lowest level is not `kubernetes.io/hostname`[^pkg-cache-scheduler-tas_nodes_cache.go].

## Feature-gate stages (main, commit `272f3f31d`)

Stages read from `pkg/features/kube_features.go` at `272f3f31d`[^pkg-features-kube_features.go-272f]. "Lock" means GA with `LockToDefault: true`: the gate cannot be turned off. "Dep" marks the gates that `defaultFeatureGateDependencies` ties to `TopologyAwareScheduling`, so the manager rejects a configuration that enables them with TAS off. A locked GA gate cannot depend on a Beta gate, so `TASProfileMixed` and `TASHandleOverlappingFlavors` have no dependency entry, and their code stays inactive with TAS off[^pr-18193].

| Gate | History | Effect |
|---|---|---|
| `TopologyAwareScheduling` | Alpha 0.9, Beta/on 0.14 | The whole TAS feature |
| `TASProfileMixed` | Alpha 0.10, Beta/on 0.15, GA lock 0.21 | BestFit for required and preferred, LeastFreeCapacity for unconstrained |
| `TASFailedNodeReplacement` | Alpha 0.12, Beta/on 0.14, dep | Replace a failed node of an admitted Workload (second pass) |
| `TASFailedNodeReplacementFailFast` | Alpha 0.13, Beta/on 0.14, dep | Evict when the first replacement attempt fails |
| `TASReplaceNodeOnPodTermination` | Alpha 0.13, Beta/on 0.14, dep | Treat a NotReady node as failed once its Pods terminate |
| `TASNodeReplacementDeferFailFastWhenUsefulInflightEvictions` | Beta/on 0.21 | Defer fail-fast eviction while useful evictions are in flight |
| `TASBalancedPlacement` | Alpha/off 0.15, dep | Balanced placement for preferred requests |
| `ElasticJobsViaWorkloadSlicesWithTAS` | Alpha/off 0.17, dep | TAS for elastic workload slices; also needs `ElasticJobsViaWorkloadSlices` |
| `TASReplaceNodeOnNodeTaints` | Beta/on 0.17, dep | Relocate when an assigned node gets an untolerated taint |
| `TASMultiLayerTopology` | Alpha 0.17, Beta/on 0.19, dep | Up to 3 slice layers |
| `TASHandleOverlappingFlavors` | Beta/on 0.18, GA lock 0.21 | Shared hostname-level usage for flavors on the same nodes |
| `TASRespectNodeAffinityPreferred` | Alpha/off 0.18, dep | Use preferred node affinity scores in the domain order |
| `TASAssignmentsEncodingByHostnamePrefix` | Beta/on 0.19 | Compress `valuesPerLevel` with a common hostname prefix |
| `TASRecomputeAssignmentWithinSchedulingCycle` | Beta/on 0.19, dep | Recompute an assignment in the same cycle when it does not fit |
| `TASCacheNodeMatchResults` | Beta/on 0.19 | Reuse node-match results within a cycle |
| `TASCachingRemainingResources` | Beta/on 0.19 | Cache the remaining capacity of leaves in the snapshot |
| `SchedulerLibraryIntegration` | Alpha/off 0.19, dep | Node feasibility from the scheduler library (see *Workload-aware scheduling simulator*); depends on `TopologyAwareScheduling` since v0.20.0[^pr-16362] |
| `TASReplaceMultipleFailedNodes` | Alpha/off 0.20, dep | Up to 8 unhealthy nodes per Workload |
| `TASNodeFeasibilityForAllLevels` | Beta/on 0.20, dep | Per-node capacity checks when the lowest level is not `kubernetes.io/hostname` |
| `TASLeaderPodSetFeasibility` | Beta/on 0.20, dep | The leader PodSet's own node filters when a domain is picked for a group |
| `TASCacheTopologyTree` | Beta/on 0.20 | Reuse the topology tree across cycles |
| `TASGroupedPodSetSlicing` | Beta/on 0.20, dep | Slicing together with PodSet groups |
| `TASPartialSlices` | Beta/on 0.20, dep | A slice size that does not divide the PodSet count |
| `TASTopologySpreading` | Alpha/off 0.20, dep | Cross-Workload spreading annotation |
| `TASRejectFalseUnconstrainedTopology` | Alpha/off 0.20, dep | Reject `podset-unconstrained-topology: "false"` |
| `TASValidateWorkloadSliceSize` | Beta/on 0.20, GA lock 0.21 | Reject non-positive slice sizes on Workloads (see *Slice-size and subGroupCount validation*); removal planned for 0.22[^pr-17167] |
| `TASResidualPodAccounting` | Beta/on 0.21, dep | Charge bound Pods after their reservation ends |
| `TASRejectInvalidPodIndexLabel` | Beta/on 0.21 | Reject a Pod whose `pod-group-pod-index-label` does not hold its index in the group |
| `TASAncestorCapacityTieBreak` | Beta/on 0.21 | Break domain ties by ancestor free capacity |
| `SchedulerLibraryDeepIntegration` | Alpha/off 0.21 | Lets a ClusterQueue select the WAS planner (`ScheduleWorkload()`) for the assignment and preemption; depends on `SchedulerLibraryIntegration`. The planner rejects a preferred topology. See [workload-aware-scheduling](workload-aware-scheduling.md)[^pr-16347][^pr-19877] |
| `KubeRayEvictOnInconsistentTopologyRequest` | Alpha/off 0.21 | Strict Ray topology-request comparison |

`TASReplaceNodeDueToNotReadyOverFixedTime` is removed in v0.21 (see *Node-failure delay*).

## Annotations belong on the PodTemplate

TAS annotations are read from the PodSet **template** metadata. For a `batch/v1` Job they must be in `spec.template.metadata.annotations`; an annotation on the Job's own `metadata.annotations` is silently ignored, with no error, event or condition. The docs for topology spreading, multi-layer topology and balanced placement were corrected to say this ([PR #15816](https://github.com/kubernetes-sigs/kueue/pull/15816), fixes [issue #15791](https://github.com/kubernetes-sigs/kueue/issues/15791)).

## Unconstrained annotation: `"false"` is rejected

`kueue.x-k8s.io/podset-unconstrained-topology` is an opt-in whose only meaningful value is `"true"`. Before [PR #15262](https://github.com/kubernetes-sigs/kueue/pull/15262), `"false"` passed validation and the JobFramework builder produced `TopologyRequest.Unconstrained=&false`. That counts as an explicit TAS request (so implicit TAS fallback is skipped) but selects no level, so the Workload could never be admitted (`topology level not specified`). Behind `TASRejectFalseUnconstrainedTopology` it is now rejected in the webhook **and** in the topology request builder (defense in depth for objects that bypassed the webhook). [PR #15856](https://github.com/kubernetes-sigs/kueue/pull/15856) added the same rule to the Workload webhook for `spec.podSets[].topologyRequest.unconstrained: false` on create and update. Open follow-up: the gate has no declared dependency on the other TAS gates in the same way in all paths ([issue #15873](https://github.com/kubernetes-sigs/kueue/issues/15873)).

## StatefulSet TAS validation

The StatefulSet reconciler builds `podSet.TopologyRequest` from the Pod template (`jobframework.NewPodSetTopologyRequest(...).PodIndexLabel(...)`), but its validating webhook did not validate those annotations. [PR #15857](https://github.com/kubernetes-sigs/kueue/pull/15857) validates them on create and [PR #16039](https://github.com/kubernetes-sigs/kueue/pull/16039) on update (fixes [issue #15880](https://github.com/kubernetes-sigs/kueue/issues/15880)); both only run when `TopologyAwareScheduling` is enabled. Backported to 0.18/0.19 ([PR #15881](https://github.com/kubernetes-sigs/kueue/pull/15881), [PR #15882](https://github.com/kubernetes-sigs/kueue/pull/15882), [PR #16104](https://github.com/kubernetes-sigs/kueue/pull/16104), [PR #16105](https://github.com/kubernetes-sigs/kueue/pull/16105)).

## Topology spreading (`TASTopologySpreading`, Alpha)

Cross-**Workload** spreading (KEP 13746, [issue #13746](https://github.com/kubernetes-sigs/kueue/issues/13746)): limits how many Workloads matching a label selector may occupy one domain. It is driven by the PodTemplate annotation `kueue.x-k8s.io/podset-topology-spreading` holding JSON[^apis-kueue-v1beta2-topology_types.go][^pkg-util-tas-spreading.go]:

- `workloadLabelSelectors` — list of `LabelSelectorRequirement`s selecting, among Workloads **in the same namespace**, which count against each other (empty means the default group). Alpha validation (`validateSpreadingSelectors`) accepts at most one requirement (`maxSpreadingSelectorRequirements`), only with operator `In` and at least one value[^pkg-util-tas-spreading_validation.go].
- `rules` — 1 to 2 entries (`minSpreadingRules=1`, `maxSpreadingRules=2`), each `{topologyKey, maxShareAllowingPlacement, enforcementMode}`. `maxShareAllowingPlacement` must be strictly in (0, 1). `enforcementMode` is `Required` (default, applied at parse time; domains over the share are excluded) or `Preferred` (over-share domains are only deprioritised by spread-aware ordering).
- Must be combined with `podset-required-topology`: a PodSet group is counted as occupying one domain per rule level, which only holds for required topology. A Job without it is rejected by the job webhook (`may only be set together with 'kueue.x-k8s.io/podset-required-topology'`). A rule whose level is **below** the requested level is not caught by the webhook, which cannot know the flavor's Topology. At scheduling time the placement fails with `topology spreading level ... is below the podset topology ...` and the Workload stays pending with `TopologyPlacementFailed`[^pkg-controller-jobframework-tas-tas_validation.go][^pkg-cache-scheduler-tas_spreading.go][^pr-16578].
- `ExceedsShare(count,total)` is `count > maxShare * total` in exact `inf.Dec` arithmetic; `total == 0` (cold start) never exceeds. Before [PR #15862](https://github.com/kubernetes-sigs/kueue/pull/15862) it used `Quantity.ScaledValue(milli)`, which rounds *up*, so `0.4501` became `451m` and 45.1% was allowed (fixes [issue #15789](https://github.com/kubernetes-sigs/kueue/issues/15789)).
- `NewSpreadingSpec` now defaults an empty enforcement mode to `Required` like `ParseSpreadingAnnotation` (and clones its input) so `HasRequiredSpreadingLevels` and placement checks do not skip those rules ([PR #15860](https://github.com/kubernetes-sigs/kueue/pull/15860), [issue #15788](https://github.com/kubernetes-sigs/kueue/issues/15788)).
- **PodSet-group constraint**: a shared group used for spreading must have exactly two PodSets, at least one with `Count == 1` (`ValidatePodSetGroupingTopology`; documented in [PR #15859](https://github.com/kubernetes-sigs/kueue/pull/15859)).

**Shipped v0.20 semantics**[^pr-16578] (docs-only, release note NONE; cherry-picked to release-0.20 as [PR #17737](https://github.com/kubernetes-sigs/kueue/pull/17737) and to the website as [PR #17739](https://github.com/kubernetes-sigs/kueue/pull/17739)). QA on v0.20.0-rc.2 found that KEP-13746 no longer matched the code, and this PR corrected the KEP and user docs. Verified against tas_spread_tree_count.go, tas_spreading.go and spreading.go:

- **Who counts against whom.** `topologySpreadCountsForFlavor` counts, for each spreading PodSet group of the incoming Workload, the Workloads in **the same ClusterQueue snapshot** (`c.Workloads`) and **the same namespace** whose labels match the selector. Only their PodSet groups with the **same group key** (`GroupKeyForPodSet`: `podset-group-name` if set, otherwise the PodSet name) and a `TopologyAssignment` **on the same flavor** are counted. The incoming Workload itself is skipped, so an elastic scale-up or a re-nomination does not count its own placement against itself. Matching Workloads in another ClusterQueue or on another flavor are skipped silently. Example: two TAS flavors (reservation and spot) sharing racks do not see each other's groups, so a rack can exceed `maxShareAllowingPlacement`. A reviewer raised this after merge, and the docs do not yet state it ([PR #16578](https://github.com/kubernetes-sigs/kueue/pull/16578) review). The KEP's Story 3 had given each PodGroup its own `podset-group-name`, so the groups were never spread. The story was corrected.
- **Default selector.** With `workloadLabelSelectors` omitted, the selector is compiled to `kueue.x-k8s.io/job-uid In [<parent job UID>]` when the spec is built from the Workload, not by a mutating webhook (a prebuilt Workload would never be defaulted). A Workload with no parent job gets `labels.Nothing()`, so it schedules as if it had no spreading. With `DeploymentJobUIDLabel` (Beta, on in v0.20) a Deployment's replicas share the job-uid, so the default groups them. The user docs had said the opposite.
- **Threshold.** A domain is over its share when `count > maxShareAllowingPlacement × N`, where `N` is the count in the domain's **parent** domain. Only at the topology's root level is `N` the number of matching Workloads (`SpreadTreeCount.Total`, each Workload counted once) (`populateSpreadCounts`, `evaluateSpreadRule`). `occupiedDomainsForGroup` records both the rule-level domain and its parent for this. A Workload placed above a rule's level pins no domain at that level and is not counted there. `bannedBySpreading` also checks ancestors, so an over-share block bans all its racks.
- **Unknown `topologyKey`.** For a `Required` rule whose key is not a level of the flavor's Topology, `HasRequiredSpreadingLevels` is false. `checkRequiredSpreadingLevels` rejects the flavor (`Flavor "<f>" does not contain a topology level required by topology spreading`), giving `NoMatchingFlavor` if no flavor remains. A `Preferred` rule with an unknown key is skipped, with a `V(3)` log. That way one annotation can be used across flavors whose topologies differ.
- **Gate off.** The job webhook leaves the annotation unvalidated and the scheduler ignores it, so it can be staged before the gate is enabled.
- **Visibility.** There is no dedicated condition. The planned `TopologySpreadKeyNotFound` and `TopologySpreadingNotApplied` conditions were never implemented. Blocked Workloads show the placement message with the `topology spreading excluded N topology domain(s)` suffix and the `V(3)` log described below.
- **Integrations.** In Alpha the annotation is supported for Deployment, plain Pods and LeaderWorkerSet only. Other integrations (e.g. Job, JobSet) do not reject it, and the shared `jobframework` TAS validation still checks its value, but they are untested and unsupported[^keps-13746-tas-topology-spreading-README.md].
- **Interaction with `SchedulingEquivalenceHashing`.** The scheduling hash includes the resolved spreading selector, namespace and PodSet group, so a failed spreading placement for one parent job no longer makes Workloads of other groups inadmissible in a `BestEffortFIFO` queue; see [scheduler-internals](scheduler-internals.md)[^pr-19963][^issue-19962].
- **Rolling updates** can leave replicas spread over fewer domains than a fresh scale-up would, because old replicas still count while new ones are placed (documented drawback).

Validation and enforcement points hardened in this cycle:

- Annotation validation moved from `jobframework` to `pkg/util/tas` as `ValidateSpreadingAnnotation` (selectors, topology keys, share values, enforcement modes, duplicate keys) ([PR #16248](https://github.com/kubernetes-sigs/kueue/pull/16248)).
- Directly created or prebuilt Workloads used to bypass it. [PR #15885](https://github.com/kubernetes-sigs/kueue/pull/15885) runs the same validation in the Workload webhook when the gate is on: requires structured `topologyRequest.required`, consistent annotations within a named PodSet group (equivalent JSON is accepted, not only byte-identical), with ratcheting per PodSet and per group so unrelated updates are not blocked by pre-existing errors ([issue #15784](https://github.com/kubernetes-sigs/kueue/issues/15784)). Broader TAS checks (group size) were deliberately left out.
- **TAS-implied workloads**: on a ClusterQueue whose flavors are all TAS, TAS is implied even without `RequiredTopologyRequest`; flavor assignment skipped topology-level checks there, so a flavor lacking a required spreading level could match. `checkRequiredSpreadingLevels` in `tas_flavorassigner.go` now covers both explicit and implied paths ([PR #16003](https://github.com/kubernetes-sigs/kueue/pull/16003), [issue #15786](https://github.com/kubernetes-sigs/kueue/issues/15786)).
- **Preemption**: spreading bans blocked preemption. In the `Preempt` representative-mode check `FindTopologyAssignmentsForWorkload` runs with `simulateEmpty=true` but `topologySpreadCountsForFlavor` ignored it and counted existing Workloads, banning domains and yielding `NoFit`; and `updateAssignmentForTAS` used `SimulateWorkloadUsageRemoval`, which left victims in `cq.Workloads`. Fix: spread counts are zero when `simulateEmpty`, and `SimulateWorkloadRemoval` removes victims (and their Pods) from `cq.Workloads` during assignment then restores them ([PR #16061](https://github.com/kubernetes-sigs/kueue/pull/16061), [issue #16021](https://github.com/kubernetes-sigs/kueue/issues/16021)).
- The two `filterOutBannedDomains` calls in the descent loops of `findTopologyAssignment` were no-ops and were removed; the only ban filter is in `findLevelWithFitDomains` (`bannedBySpreading` walks ancestors; counts are filled once in `fillInCounts`). Invariants: spreading rules exist only in Required mode (so the fit level equals the requested level), balanced placement requires `!required`, and rules below the requested level are rejected ([PR #16306](https://github.com/kubernetes-sigs/kueue/pull/16306), [issue #16305](https://github.com/kubernetes-sigs/kueue/issues/16305)).
- **Observability of spreading bans**[^pr-16421] (refactor with release-note NONE). When a Required rule banned domains and the rest lacked capacity, the pending message only mentioned capacity. `filterOutBannedDomains` now returns both the allowed and the banned domains. The banned ones are kept on the placement state (`spreadBannedDomains`), and the failure reason gets a suffix such as `; topology spreading excluded 1 topology domain(s) at level: cloud.com/topology-block`. A `V(3)` log also lists the Workload, PodSet, searched level, banned domains and rules[^pkg-cache-scheduler-tas_flavor_snapshot.go]. `domainIDs` moved from test code into production code for this log.
- **Known problem: same-cycle placements are not counted.** `topologySpreadCountsForFlavor` counts only the Workloads in the ClusterQueue snapshot. Two cases are reported where a `Required` rule is violated:
  - With `FairSharingRefill` (Alpha, off), a Workload that the refill admits in the same cycle does not see the Workloads admitted earlier in that cycle. Two Workloads with `maxShareAllowingPlacement: "0.5"` can go to the same block ([issue #20886](https://github.com/kubernetes-sigs/kueue/issues/20886)). PR #20890 proposes a fix[^issue-20886][^pr-20890].
  - Without the refill, Workloads with delayed topology requests can get their second-pass assignments in the same cycle. These assignments are computed before any of the Workloads is admitted, so they do not see each other. The reporter saw this with `TASRecomputeAssignmentWithinSchedulingCycle` on and off ([issue #20887](https://github.com/kubernetes-sigs/kueue/issues/20887)). The reporter reproduced both cases in scheduler unit tests. Not confirmed in the code by this wiki[^issue-20887].
- Known gap closed as not planned: with *Preferred* topology, a parent domain whose capacity lies only in children banned by a Required spreading rule can yield an incomplete assignment without failure reason ([issue #15787](https://github.com/kubernetes-sigs/kueue/issues/15787)). Tracker for remaining work: [issue #15740](https://github.com/kubernetes-sigs/kueue/issues/15740).

## Partial slices (`TASPartialSlices`, Beta/on in v0.20)

A PodSet with slice topology previously required `count % sliceSize == 0`; with 10 Pods and slice size 4 only 8 Pods entered `TopologyAssignment` and the trailing 2 stayed scheduling-gated forever ([PR #15640](https://github.com/kubernetes-sigs/kueue/pull/15640); backports [PR #16121](https://github.com/kubernetes-sigs/kueue/pull/16121), [PR #16122](https://github.com/kubernetes-sigs/kueue/pull/16122)). With the gate, the trailing Pods form one incomplete **tail slice** in a single domain:

- Each domain carries four whole-slice capacities: plain, with leader, with tail, and with leader plus tail. Child penalties are tracked jointly by `tailPenaltyTracker`, so a co-located leader and tail can be compared with a split one. **Update (2026-10-21)**: the four capacities were separate fields (`sliceCount`, `sliceCountWithLeader`, `sliceCountWithTail`, `sliceCountWithLeaderAndTail`). They are now one array, `domainState.sliceCount [4]int32`, indexed by an `obligationMask` (`obligationNone`, `obligationLeader = 1<<0`, `obligationTail = 1<<1`; `obligationMaskFor(withLeader, withTail)`) and read through `sliceCapacity(mask)`. This is a pure refactor and replaces the "leaderDomainState" idea from issue-15981, which could not cleanly capture the tail combinations[^pr-16350][^pkg-cache-scheduler-tas_flavor_snapshot.go] (fixes [issue #15981](https://github.com/kubernetes-sigs/kueue/issues/15981); backport [PR #16434](https://github.com/kubernetes-sigs/kueue/pull/16434)/0.19).
- Whole slices are placed greedily first, then `placeTail` finds a home, preferring domains already hosting whole slices.
- `normalizeTailLast` reorders the published assignment so the domain with the incomplete slice is **last**, preserving the ungater's `RankToDomainID` contract (otherwise a partial slice would fragment later whole slices in rank space).
- Multi-layer slice constraints (`podset-slice-required-topology-constraints`) are rejected when the count is not divisible by the **outermost** slice size.
- Not supported for partial slices in this first part: failed-node replacement (falls back to full requeue), balanced placement (falls back to best-fit) and elastic scale-up. Interaction with PartialAdmission is open ([issue #16116](https://github.com/kubernetes-sigs/kueue/issues/16116)). The PR description calls the gate Alpha but its final release note says Beta/on; the code says Beta/on[^pr-15640][^pkg-features-kube_features.go].

## Leader/worker PodSet groups: feasibility fixes

- **Leader's own filters** (`TASLeaderPodSetFeasibility`, [PR #15447](https://github.com/kubernetes-sigs/kueue/pull/15447), fixes #15373): domains for a PodSet group were chosen with the workers' node selector/tolerations/affinity only, so a leader with a different template was admitted where it could not run and stayed Pending holding quota. Leader selector, tolerations, node affinity and DRA feasibility are now checked. Backport [PR #15690](https://github.com/kubernetes-sigs/kueue/pull/15690).
- **Leader on its own node** ([PR #15678](https://github.com/kubernetes-sigs/kueue/pull/15678), fixes [issue #15636](https://github.com/kubernetes-sigs/kueue/issues/15636)): with virtual-hostname topologies (no explicit hostname level) the leader and workers may take different feasible nodes inside one domain (e.g. a rack).
- **Leader leaf cache** ([PR #15689](https://github.com/kubernetes-sigs/kueue/pull/15689), fixes [issue #15685](https://github.com/kubernetes-sigs/kueue/issues/15685)): the leader's feasible leaves are cached alongside the workers'; reused across preemption simulations (500 nodes: 348us to 243us; 2500 nodes: 1.88ms to 1.26ms). Backport [PR #15852](https://github.com/kubernetes-sigs/kueue/pull/15852).
- **Worker-only path decoupled** ([PR #15861](https://github.com/kubernetes-sigs/kueue/pull/15861), fixes [issue #10812](https://github.com/kubernetes-sigs/kueue/issues/10812)): with no leader, placement uses worker slice counts and no longer reads `stateWithLeader`; leader-specific capacity/retry logic is gated on a leader being required. The follow-up to isolate leader state ([issue #15981](https://github.com/kubernetes-sigs/kueue/issues/15981)) was closed by the `obligationMask` refactor (see *Partial slices*; source: pr-16350.md).
- **Zero-count PodSets** ([PR #16174](https://github.com/kubernetes-sigs/kueue/pull/16174), regression fix for [issue #16083](https://github.com/kubernetes-sigs/kueue/issues/16083); backports [PR #16246](https://github.com/kubernetes-sigs/kueue/pull/16246), [PR #16247](https://github.com/kubernetes-sigs/kueue/pull/16247)): the "probe" that fits hypothetical Pods for zero-count members now applies only when **every** effective count in the group is zero; mixed groups pick flavors from actual requests. TAS checks placement after choosing a flavor and never retries a skipped flavor, which is why the probe steered admission wrongly. The panic when an elastic group scales workers 0 to 1 with a tied count ([issue #16239](https://github.com/kubernetes-sigs/kueue/issues/16239)) is fixed; see *Elastic workloads* above[^pr-16740].
- **Non-adjacent group members** ([PR #16273](https://github.com/kubernetes-sigs/kueue/pull/16273), part of [issue #16266](https://github.com/kubernetes-sigs/kueue/issues/16266); backports [PR #16286](https://github.com/kubernetes-sigs/kueue/pull/16286), [PR #16287](https://github.com/kubernetes-sigs/kueue/pull/16287)): flavor assignment and a replaced slice's admission are in *group* order, not Workload order. `TotalRequestsFor` and the workload-slice replacement flavor check paired PodSets by position, which could use another PodSet's counts/flavors, panic the scheduler in preemption or leave the Workload Pending. They now match PodSets **by name**; other positional consumers remain to be converted. **Update (2026-10-21)**: two more were converted, see *Non-adjacent PodSet groups: remaining positional pairings* below[^pr-16658][^pr-17052].

## Elastic (workload-slice) TAS fixes

- **Ungating across slices** ([PR #15578](https://github.com/kubernetes-sigs/kueue/pull/15578)): Pod events reference the *origin* slice, but expectations were recorded under the replacement's name, so they never cleared and late Pods stayed gated (`pending ungate operations`). The controller resolves the latest active slice before reading its admission and uses the stable origin name (`kueue.x-k8s.io/workload-slice-name`) for ungating expectations. Backports [PR #15693](https://github.com/kubernetes-sigs/kueue/pull/15693), [PR #15706](https://github.com/kubernetes-sigs/kueue/pull/15706).
- **Double-counting** ([PR #15579](https://github.com/kubernetes-sigs/kueue/pull/15579)): growing 2 to 4 one-CPU Pods on a 4-CPU node was classified `Preempt` because the snapshot already charged the old slice and placement charged it again. The replaced slice's TAS usage is temporarily removed during placement and the snapshot restored afterwards; quota accounting and other Workloads' usage are untouched. Backports [PR #15586](https://github.com/kubernetes-sigs/kueue/pull/15586), [PR #15634](https://github.com/kubernetes-sigs/kueue/pull/15634).
- **Replacement accounting within one scheduling cycle** (main #16125, fixes [issue #16118](https://github.com/kubernetes-sigs/kueue/issues/16118) and [issue #16119](https://github.com/kubernetes-sigs/kueue/issues/16119), both listed here as open before; backports pr-16601.md/0.20 and pr-16613.md/0.19; shipped v0.20.1 / v0.19.8). Two bugs: a resize could let the scheduler admit other Workloads beyond a Cohort's quota in the same cycle, and the replaced slice's TAS usage stayed in the cycle snapshot and pushed other Workloads to the next cycle. Now the old slice's usage is **released once** and the replacement is booked in full, while fair-sharing ranking still uses only the incremental request. `Snapshot.ReleaseWorkloadUsage` records the slice in a cycle-local `released` set. The slice stays in its ClusterQueue, so replacement and fork detection still find it, and later `RemoveWorkload`/`AddWorkload` calls in preemption or fit simulations skip its usage, so it is never released twice. A later preemptor that picks an already-released slice gains nothing from it and keeps looking for other victims. With `ElasticJobsViaWorkloadSlicesWithTAS` **off**, quota still moves to the replacement, but the old topology usage stays counted because those Pods are still running[^pr-16125][^pr-16601][^pkg-cache-scheduler-snapshot.go]. **Update (2026-10-28)**: the `released` set now lives on each `ClusterQueueSnapshot`, not on `Snapshot` (moved by pr-17460, below).
- **Predecessor counted twice during preemption**[^pr-17460] (backports [PR #17792](https://github.com/kubernetes-sigs/kueue/pull/17792)/0.20, [PR #17797](https://github.com/kubernetes-sigs/kueue/pull/17797)/0.19 (manual); shipped v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8]). Elastic placement accounts for the predecessor slice through the replacement's `PreviousAssignment`. pr-15579 therefore removed the predecessor's cached TAS usage, but only inside `FlavorAssigner.AssignTopology`. Preemption feasibility (`workloadTopologyFits` in `preemption.go`) and the native planner's recomputation (`nativePlanner.updateAssignmentForTAS`) still called `FindTopologyAssignmentsForWorkload` with the predecessor in the snapshot, so its reservation counted twice. A feasible scale-up was rejected. Example: on one four-CPU node, a two-CPU predecessor and a two-CPU lower-priority Workload are running. A four-CPU replacement should fit after preempting the lower-priority Workload, but it was rejected. All callers now go through **`Assignment.FindTopologyAssignments(ctx, cq, tasRequests, opts...)`** (`pkg/scheduler/flavorassigner/assignment.go`). When `TopologyAwareScheduling` and `ElasticJobsViaWorkloadSlicesWithTAS` are on and `cq.WorkloadUsageIsAccounted(replaceWorkloadSlice)` is true, it removes the predecessor's **TAS usage only** with `SimulateUsageRemoval` and restores it after the query. Quota usage is not touched. `WorkloadUsageIsAccounted` requires that the Workload is in `cq.Workloads` with the **same UID** and is not in the cycle-local `released` set, so usage that `ReleaseWorkloadUsage` already released is never deducted a second time. The preemption context now carries the `Assignment` (`preemptionCtx.assignment`) for this. The release-0.19 backport has no native planner and applies the same helper in `assignFlavors`, `workloadFits` and `updateAssignmentForTAS`[^pr-17797]. The PR does not track leftover bound Pods of the predecessor (issue-16337 area).
- Evicted slices are drained before releasing quota ([PR #15661](https://github.com/kubernetes-sigs/kueue/pull/15661)).

## Node replacement and second pass

- **Required domain must be known** ([PR #16321](https://github.com/kubernetes-sigs/kueue/pull/16321), fixes [issue #16291](https://github.com/kubernetes-sigs/kueue/issues/16291)): with `TASReplaceMultipleFailedNodes` a remaining assigned node can be missing from the snapshot before entering `UnhealthyNodes`; an undeterminable required domain was treated as unrestricted and replacement Pods could land outside the required rack. Replacement is now rejected (a replacement-failure event; original assignment unchanged) when a *required* request still has a remaining assignment but no known domain. Preferred requests and replacing the whole assignment remain allowed.
- **Reservation-free marked Workloads** ([PR #15571](https://github.com/kubernetes-sigs/kueue/pull/15571), fixes [issue #15504](https://github.com/kubernetes-sigs/kueue/issues/15504); backports [PR #15655](https://github.com/kubernetes-sigs/kueue/pull/15655), [PR #15656](https://github.com/kubernetes-sigs/kueue/pull/15656)): a Workload with `status.unhealthyNodes` but `status.admission == nil` took the node-replacement branch in `FindTopologyAssignmentsForFlavor`, skipped every PodSet as having no prior assignment, and returned a vacuous success, so TAS-only ClusterQueues committed flavors without a `TopologyAssignment`. The replacement branch now requires a current admission; otherwise fresh placement (or a real failure reason). The second-pass queue now requeues by key and **re-reads the live Workload** when the backoff elapses, so `NeedsSecondPass` and the release path act on current state; healed or deleted entries are skipped without a status write. Follow-ups on the same race: [issue #15658](https://github.com/kubernetes-sigs/kueue/issues/15658), [issue #16330](https://github.com/kubernetes-sigs/kueue/issues/16330) (fixed by pr-16462, below), [issue #16331](https://github.com/kubernetes-sigs/kueue/issues/16331).
- **Second-pass hardening** (all shipped v0.19.8 / v0.20.1; the second pass covers delayed topology assignment and failed-node replacement):
  - *Keep the reservation when a pass is already pending*[^pr-16462] (fixes [issue #16330](https://github.com/kubernetes-sigs/kueue/issues/16330); backports [PR #16491](https://github.com/kubernetes-sigs/kueue/pull/16491)/0.20, [PR #16494](https://github.com/kubernetes-sigs/kueue/pull/16494)/0.19; regression). `QueueSecondPassIfNeeded` returned `false` when the Workload was already prequeued. `requeueAndUpdate` read that as "not requeued", and because `RequeueWorkload` refuses a Workload that still holds a reservation, a `notNominated` or `skipped` entry fell through and **unset the quota reservation**. For a failed-node replacement it could also clear the **admission**. An already-prequeued pass now counts as handled (`true`): the pending pass re-reads and retries the Workload, and `prequeueIfAbsent` still keeps a single pending timer (the #13745 behaviour).
  - *No lost request during re-read*[^pr-16468] (related [issue #15658](https://github.com/kubernetes-sigs/kueue/issues/15658); backports [PR #16503](https://github.com/kubernetes-sigs/kueue/pull/16503)/0.20, [PR #16533](https://github.com/kubernetes-sigs/kueue/pull/16533)/0.19). `queueSecondPass` re-reads the Workload before deciding. A new request arriving between that read and the decision saw the old pass as pending, and the old pass then dropped the Workload based on its earlier read, so the retry was lost until the Workload changed again. The `secondPassQueue` lock is now held across the re-read and the queue decision, nested under the manager lock. This works because informer updates are stored before handlers run: a concurrent request is either seen by the re-read or arrives later and arms a new pass.
  - *Abort a stale admission write* (main #15761, carried here by backports pr-16858.md/0.20 and pr-16859.md/0.19). A second pass computed from an outdated Workload could overwrite a newer admission or drop status set in the meantime, such as an `Evicted` condition. When `workload.NeedsSecondPass(wl)`, `patchWorkloadAdmission` now sends the Workload's `resourceVersion` **without retry-on-conflict**, so an outdated write fails with `Conflict`. On that conflict the scheduler puts the version it read back into the cache with `Cache.UpdateWorkloadIfUnchanged`. That call stores it only if the cache still holds the same `resourceVersion`, so it is skipped when an event already replaced or removed the entry. The reservation is kept, a Warning event `OutdatedScheduleCycle` is emitted ("Skipped admission write because the workload changed while it was being scheduled"), and the pass is requeued[^pkg-scheduler-scheduler.go][^pkg-cache-scheduler-cache.go]. On release-0.19 `admit()` picks the strict patch options itself, and its `UnhealthyNodes` clearing applies only to the version the pass read.
- **Node replacement waited on unrelated Pods**[^pr-15365] (fixes [issue #15360](https://github.com/kubernetes-sigs/kueue/issues/15360); shipped v0.20.0, cherry-pick to 0.18/0.19 requested). `workloadslicing.ListPodsForWorkloadSlice` dropped the caller's field selectors. With `TASReplaceNodeOnPodTermination`, replacement therefore waited for running Pods of *other* Workloads or unmanaged Pods on the failed node. Only the affected Workload's Pods are checked now.
- **Ungater ignores stuck Pods outside the current assignment**[^pr-16788] (backports [PR #16795](https://github.com/kubernetes-sigs/kueue/pull/16795)/0.19, [PR #16796](https://github.com/kubernetes-sigs/kueue/pull/16796)/0.20; shipped v0.19.8 / v0.20.1). Before assigning domains by rank, the topology ungater lists the Workload's non-terminated Pods. That list can include a Pod from a previous admission still **terminating on a failed node**. If it shares a rank with a new Pod, `readRanksIfAvailable` fails and the ungater falls back to greedy assignment, breaking rank-based placement after node replacement or re-admission. Pods that are already ungated and placed in a domain outside the current `TopologyAssignment` (`sets.New(slices.Collect(utiltas.DomainIDs(psa.TopologyAssignment))...)`) are now ignored, with a `V(3)` log. **Update (2026-10-21)**: the gap listed here before, keeping rank-based ordering when a Pod's rank has no domain, is fixed for elastic Workloads by pr-16771 (see *Rank-based ungating* below).
- **Replacement never completed once some Pods had succeeded**[^pr-17375] (fixes [issue #17372](https://github.com/kubernetes-sigs/kueue/issues/17372); backports [PR #17502](https://github.com/kubernetes-sigs/kueue/pull/17502)/0.20 and [PR #17503](https://github.com/kubernetes-sigs/kueue/pull/17503)/0.19, both manual; shipped v0.20.3 / v0.19.10 per CHANGELOG-0.20.md, CHANGELOG-0.19.md). With `status.reclaimablePods` set, the failed-node second pass built its PodSet assignments from requests scaled down by the reclaimable Pods, e.g. `count` 3 to 1 and `resourceUsage` 30m to 10m. The Workload webhook lets only `topologyAssignment` and `delayedTopologyRequest` change on an existing admission, so every retry was rejected with `status.admission: Invalid value: ...: field is immutable`. The failed node stayed in `status.unhealthyNodes` and the recreated Pod stayed `SchedulingGated` although free nodes existed. Now `Assignment.ToAPI(log, wl)` (`pkg/scheduler/flavorassigner/assignment.go`) checks `workload.NeedsSecondPass(wl)`. If true, it deep-copies the admitted `PodSetAssignments` and overwrites only `TopologyAssignment` and `DelayedTopologyRequest`, matched by PodSet name. The first admission does not take this path. Invariant: a second pass may change only the two topology fields of an admission[^pkg-scheduler-flavorassigner-assignment.go][^pkg-scheduler-scheduler.go].
- **Requeue scope** ([PR #16152](https://github.com/kubernetes-sigs/kueue/pull/16152); backports [PR #16161](https://github.com/kubernetes-sigs/kueue/pull/16161), [PR #16162](https://github.com/kubernetes-sigs/kueue/pull/16162)): a Node-triggered TAS ResourceFlavor reconcile requeued inadmissible Workloads of *every* active ClusterQueue (also resetting their equivalence-hash cache). Now only ClusterQueues using that flavor are requeued (Cohort members are still reached because `NotifyRetryInadmissible` requeues the whole Cohort tree); `Cache.ActiveClusterQueues()` was removed.

## Rank-based ungating (topology ungater)

The topology ungater (`pkg/controller/tas/topology_ungater.go`) removes `kueue.x-k8s.io/topology` scheduling gates and pins each Pod to a domain of the `TopologyAssignment`. With a PodSet's `PodIndexLabel` set, it reads each Pod's rank (`index - offset`) and puts rank *r* into the *r*-th domain slot (`rankToDomainID`). If ranks cannot be read or do not match, it falls back to **greedy** assignment, which only counts Pods per domain. Fixes below:

**Ranks without a domain on elastic Workloads**[^pr-16771] (part of [issue #13919](https://github.com/kubernetes-sigs/kueue/issues/13919); backports [PR #17339](https://github.com/kubernetes-sigs/kueue/pull/17339)/0.20, [PR #17341](https://github.com/kubernetes-sigs/kueue/pull/17341)/0.19; shipped v0.20.3 / v0.19.10). One rank outside the assignment used to switch the whole PodSet to greedy. That happens after an elastic scale-down, because the replacement slice gets the previous assignment truncated to the lowest ranks (`TruncateAssignment`) while the Pods above the new count still exist. Greedy could then ungate one of those Pods into the domain of a lower rank, for example a Pod being recreated. With `ElasticJobsViaWorkloadSlicesWithTAS` on **and** `workload.IsElasticWorkload(wl)`, the ungater uses `assignGatedPodsToDomainsByRanksLendingFreeCapacity`:

- Free capacity per domain = the domain's count in the assignment minus the ungated Pods whose node selector points there.
- A gated Pod goes to its own rank's domain while that domain has room.
- The capacity left is **lent in ascending rank order**: first to Pods whose rank's domain is full, then to Pods whose rank has no domain. Domains are visited in assignment order. A `V(3)` log `rank-based ordering left some pods without a domain or free capacity` reports the counts.
- On this path the domain-mismatch check for running Pods is skipped, because a lent Pod legitimately runs outside its rank's domain.

Lending is also what keeps an Indexed Job with `completions > parallelism` running: Pods at higher completion indexes have no domain and take the domains freed by succeeded Pods. With the gate off, or for a non-elastic Workload, placement is unchanged. A rank at or above the PodSet count now logs at `V(3)` (`pod rank is out of range for the assigned topology domains, falling back to greedy assignment`) rather than the `failed to read rank information from pods` error on every reconcile. The slice-size variant of issue-13919 (`TASPartialSlices` off) is not covered.

**PodSet groups whose indexes start from 0**[^pr-17289] (backports [PR #17512](https://github.com/kubernetes-sigs/kueue/pull/17512)/0.20, [PR #17516](https://github.com/kubernetes-sigs/kueue/pull/17516)/0.19; shipped v0.20.3 / v0.19.10). In a two-PodSet group, the ungater gives the smaller PodSet offset 0 and shifts the larger by the smaller one's count. That only matches LeaderWorkerSet and MPIJob with `runLauncherAsWorker`, whose worker indexes start at 1. For JobSet and RayCluster groups the first worker got rank -1, so the PodSet fell back to greedy and a `podset-slice-required-topology` slice could be split across domains. Now:

- If the first listed Pod carries `kueue.x-k8s.io/pod-index-offset`, that value **replaces** the group offset (a non-integer value is a reconcile error). Without the annotation the old group offset applies, so existing LWS and MPIJob Workloads are unchanged.
- `jobframework.DefaultPodIndexOffsetForPodSetGroup` sets `pod-index-offset: "0"` on a Pod template that has `kueue.x-k8s.io/podset-group-name` and no offset, only when `TopologyAwareScheduling` is on. JobSet (`jobset_controller.go`) and RayCluster/RayJob (`raycluster/common.go`, head and workers) call it **when Kueue starts an admitted job**, after `podset.Merge`. It is not done in the webhook, so during a rolling upgrade an old replica that still rejects the annotation fails a retried job update, not the user's request. So only Workloads admitted after the upgrade benefit.
- Validation (`validatePodIndexOffsetAnnotation`) now allows the annotation next to `podset-group-name`; it must be a non-negative int32. The LWS webhook still sets `"1"` and the MPIJob webhook sets the worker offset[^pkg-controller-jobframework-tas-tas.go][^pkg-controller-jobframework-tas-tas_validation.go][^pkg-controller-tas-topology_ungater.go].

Contradiction: a PR comment says the JobSet and Ray *webhooks* set the annotation; the merged code and release note set it at job start. Follow the code.

**The same default for Kubeflow v1 Jobs, MPIJobs and TrainJobs** (backported to 0.20 and 0.19; shipped v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8]). pr-17289 covered only JobSet and Ray. Other integrations whose worker indexes start from 0 had the same bug: the first worker got rank -1, the ungater fell back to greedy, and it logged an error on every reconcile.

- *Kubeflow v1 Jobs* (e.g. a PyTorchJob with a grouped Master and Worker) and *MPIJobs without `runLauncherAsWorker`*: `RunWithPodSetsInfo` now calls `DefaultPodIndexOffsetForPodSetGroup` on every replica template after `podset.Merge` (`kubeflowjob_controller.go`, `mpijob_controller.go`). For an MPIJob the call is skipped when `runLauncherAsWorker` is true, because its worker indexes start from 1 and already match the group offset[^pr-17689] (backports [PR #17730](https://github.com/kubernetes-sigs/kueue/pull/17730)/0.20, [PR #17731](https://github.com/kubernetes-sigs/kueue/pull/17731)/0.19).
- *TrainJob*: Kueue does not edit a TrainJob's Pod templates directly. It writes them through its own Trainer RuntimePatch. Trainer runs a TrainJob as a JobSet, so each replicated job numbers Pods from 0. The PodSet group can come from the runtime or from a user RuntimePatch, so the check runs on the **resolved** replicated-job Pod template (`jobframework.NeedsDefaultPodIndexOffset`, split out of `DefaultPodIndexOffsetForPodSetGroup` for this). If it is grouped and has no offset, `pod-index-offset: "0"` is added to the annotations of the Kueue `ReplicatedJobPatch`. Admission-provided annotations are copied over it, so they win[^pr-17862][^pkg-controller-jobs-trainjob-trainjob_controller.go] (backports [PR #17871](https://github.com/kubernetes-sigs/kueue/pull/17871)/0.20, [PR #17872](https://github.com/kubernetes-sigs/kueue/pull/17872)/0.19).
- As with JobSet and Ray, this happens when Kueue starts the job and applies only to Workloads admitted after the upgrade. `NeedsDefaultPodIndexOffset` is false when `TopologyAwareScheduling` is off, when the template has no `podset-group-name`, or when it already carries an offset[^pkg-controller-jobframework-tas-tas.go].

**`pod-index-offset` in the elastic ungater**[^pr-18982] (backports [PR #19668](https://github.com/kubernetes-sigs/kueue/pull/19668)/0.20 and [PR #19667](https://github.com/kubernetes-sigs/kueue/pull/19667)/0.19; shipped v0.20.8 / v0.19.15[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8]). For an elastic Workload, Pods are ungated by `ElasticJobUngater` (`pkg/controller/elasticjobs/elastic_job_ungater.go`), not by `TopologyUngater`. Only `TopologyUngater` used to honour `kueue.x-k8s.io/pod-index-offset` (the private `podIndexOffsetFromAnnotation`). For a grouped PodSet whose Pods are indexed from 0 (offset `"0"`), `ElasticJobUngater` subtracted the positive group offset from `PodSetRankOffsets`, got negative ranks and **silently** fell back to name-based ordering, so rank order was not kept (TAS x `ElasticJobsViaWorkloadSlices`). Offset resolution (`resolveOffset`, `ErrParseOffsetAnnotation`) now lives in the shared `utiltasranks.ReadRanksForLabels` (`pkg/util/tas/ranks/ranks.go`), which both ungaters call. The error contract differs by caller: `TopologyUngater` propagates `ErrParseOffsetAnnotation` as a reconcile error, `ElasticJobUngater` only logs it and falls back to name order. When adding another ungater or rank reader, go through `ReadRanksForLabels` instead of computing offsets locally.

**Regression fix: grouped MPIJobs with `runLauncherAsWorker` stayed suspended**[^pr-17640] (`kind/regression`; backports [PR #17666](https://github.com/kubernetes-sigs/kueue/pull/17666)/0.20, [PR #17672](https://github.com/kubernetes-sigs/kueue/pull/17672)/0.19 (manual); shipped v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8]). pr-17289, shipped in v0.20.3 / v0.19.10, let `pod-index-offset` sit next to `podset-group-name` at creation. The MPIJob webhook still required an **empty** Worker offset on update for a grouped MPIJob with `runLauncherAsWorker`. Such an MPIJob was created and admitted, but the update that starts it (unsuspend) was rejected, so it stayed suspended **while holding quota**. Now `validateWorkerPodIndexOffset` (`mpijob_webhook.go`) runs on create and update when TAS is on:

- With `runLauncherAsWorker` and no group (the launcher has no `podset-group-name`), the defaulting webhook sets the Worker offset to `"1"`, and validation requires exactly that value (`must be "1", the value the defaulting webhook would set`).
- With `runLauncherAsWorker` and a group, defaulting sets nothing. Validation accepts an unset value or `"1"`, which matches the Worker offset that the group implies. Any other value is rejected with `must be "1" or unset when 'kueue.x-k8s.io/podset-group-name' is specified`. Release note: remove the annotation from existing MPIJobs that use another value.
- Without `runLauncherAsWorker` the MPIJob webhook does not check the offset.

Reviewers chose to accept `"1"` permanently instead of a version-specific compatibility branch. It only rejects combinations that could not work anyway.

## Final fit check (`TASFlavorSnapshot.Fits`)

Nomination computes every TAS assignment against the snapshot taken at the start of the cycle. Before admitting, the scheduler calls `TASFlavorSnapshot.Fits(flavorUsage)` to check the assignment still holds after Workloads admitted earlier in the same cycle. That check was weaker than the assignment path in two ways[^pr-14443] (fixes [issue #14437](https://github.com/kubernetes-sigs/kueue/issues/14437); backports [PR #17327](https://github.com/kubernetes-sigs/kueue/pull/17327)/0.20 and [PR #17335](https://github.com/kubernetes-sigs/kueue/pull/17335)/0.19, manual; shipped v0.20.3 / v0.19.10):

- **It ignored Pod slots.** `findTopologyAssignment` adds `resources.OnePodRequest` per Pod and records `pods` usage, but `Fits` used `SinglePodRequests` from the Pod spec, and `CountIn` only constrains resources the request names. A node with no Pod slot left still fitted. For the same reason a PodSet whose Pods request nothing could never pass, so a ClusterQueue with a `pods` quota never admitted one.
- **It measured each PodSet alone.** Two PodSets of one Workload in the same domain were each compared with the full remaining capacity.

Now each entry adds the Pod slot (`perPod.Add(resources.OnePodRequest)`), and an `assumed` map per domain subtracts what earlier entries took before the next entry is checked. With `TASNodeFeasibilityForAllLevels` and no hostname level (`virtualHostname`), the per-domain sum is applied at the declared domain (`domainRemainingCapacity`), and each PodSet is still checked against the domain's nodes on its own, because the assignment does not publish which nodes it picked. A node without `pods` allocatable now fits nothing here, as in the assignment. The check still runs once per flavor, so PodSets that meet on one node through two different flavors are still measured separately. The fix waited for pr-16625 (see *DRA-backed extended resources counted between PodSets*), without which the stricter check would have rejected some DRA Workloads in every cycle. The 0.19 backport keeps the inline leaf lookup because that branch has no `usageDomain`/`leavesOf`/virtual hostname[^pr-17335][^pkg-cache-scheduler-tas_flavor_snapshot.go]. An earlier Pod-slot-only PR (pr-17140) was closed unmerged.

## Required-topology failure message

With a required topology, `notFitMessage` now appends `; all pods must fit in a single "<level>" topology domain` after `topology "<name>" allows to fit only N out of M pod(s)` (or `doesn't allow to fit any of ...`), before the `. Total nodes: ...; excluded: ...` stats. Before, two hosts with one free GPU each looked like an aggregate shortage for a 2-Pod hostname-required PodSet. Placement, preferred/unconstrained messages and the multi-layer messages are unchanged[^pr-17048][^pkg-cache-scheduler-tas_flavor_snapshot.go] (fixes [issue #17045](https://github.com/kubernetes-sigs/kueue/issues/17045); backports [PR #17172](https://github.com/kubernetes-sigs/kueue/pull/17172) in v0.20.2, [PR #17241](https://github.com/kubernetes-sigs/kueue/pull/17241) in v0.19.9 per the CHANGELOGs).

## Which PodSet failure is reported (multi-PodSet Workloads)

`FlavorAssigner.AssignTopology` takes one failure from the TAS result (`TASAssignmentsResult.Failure()`) and writes it into the assignment. Two fixes changed which failure is reported and how. Both are backported to 0.20 and 0.19, and shipped in v0.20.4 / v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8].

- **Deterministic choice**[^pr-17579] (backports [PR #17624](https://github.com/kubernetes-sigs/kueue/pull/17624)/0.20, [PR #17623](https://github.com/kubernetes-sigs/kueue/pull/17623)/0.19). `TASAssignmentsResult` is a map keyed by PodSet name, and `Failure()` returned the first failed PodSet it visited. When several PodSets failed together (a leader and its workers, or PodSets on different TAS flavors), the PodSet named in the `QuotaReserved` condition and event could change from one scheduling cycle to the next. Each change cost an extra status patch. `Failure()` now walks `slices.Sorted(maps.Keys(r))`, so it reports the **alphabetically first** failed PodSet. This matches how `FindTopologyAssignmentsForWorkload` already orders flavors. `Failures()` (plural) still iterates in map order, but production code does not call it at this snapshot[^pkg-cache-scheduler-tas_flavor_snapshot.go].
- **`TopologyPlacementFailed` when another PodSet needs preemption**[^pr-17398] (fixes [issue #17344](https://github.com/kubernetes-sigs/kueue/issues/17344); backports [PR #17617](https://github.com/kubernetes-sigs/kueue/pull/17617)/0.20, [PR #17620](https://github.com/kubernetes-sigs/kueue/pull/17620)/0.19). Example: PodSet "one" needs preemption for quota, and PodSet "two" fits quota but fails placement even on an empty cluster (the `Preempt` branch runs `FindTopologyAssignments` with `WithSimulateEmpty(true)`). Before the fix, that branch only marked the flavor attempt (`MarkFlavorAttempt(..., NoFit, TopologyPlacementFailed)` under `UnadmittedWorkloadsObservability`) and demoted the modes. The PodSet's `Status` stayed empty, which reads as Fit. So `ResolveNoFitReason` skipped it, and the Workload showed an empty (`Pending`) `QuotaReserved` reason whose message covered only PodSet "one"'s quota problem. Now the branch calls `assignment.ResolvePodSetFailure(psName, NoFit, NewStatus(reason).WithNoFitReason(TopologyPlacementFailed))`. This is the same pattern the WAS planner uses for `SchedulingSimulationFailed`. Invariant: a PodSet that fails TAS placement must carry a non-empty `Status`, not just a flavor-attempt record.

## `TryNextFlavor` with "ghost quota" on the next flavor

Issue-10824: with two TAS flavors and `flavorFungibility.whenCanPreempt: TryNextFlavor`, a Workload that needs preemption on flavor A moves to flavor B. If B has free `nominalQuota` but no reachable TAS capacity (e.g. its node is cordoned), placement on B fails. The scheduler never went back to A with preemption, so the Workload stayed Pending (`topology ... doesn't allow to fit any of N pod(s). Total nodes: M; excluded: resource ...`) while lower-priority Workloads kept running on A. The behaviour fix is the tried-flavor **set** of pr-16766 under `FlavorFungibilityPreserveScanProgress` (v0.20.2 #17070 / v0.19.9 #17072; see [scheduler-internals](scheduler-internals.md)): B is recorded as tried, so the next cycle skips it and falls back to preempting on A. pr-17081 (backports pr-17394/0.20, pr-17403/0.19; release note NONE) only adds flavor-assigner unit tests and an integration test (`tas_preserve_flavor_scan_progress_test.go`) that cordons B's node and checks that the lower-priority Workload on A is preempted[^issue-10824][^pr-17081][^CHANGELOG-CHANGELOG-0.20.md]. See [preemption](preemption.md).

## Requests for resources no node publishes

TAS counts every resource of a Pod's request against each node's allocatable. A resource that no node publishes has capacity 0, so every node is excluded: `topology "topology-hostname" doesn't allow to fit any of 1 pod(s). Total nodes: 1; excluded: resource "nvidia.com/gpumem": 1`. This was reported for HAMi, a scheduler extender whose device plugin publishes `nvidia.com/gpu` but not `nvidia.com/gpumem`. The same Pod works without TAS. The issue was closed without a code change at this snapshot; a maintainer suggested DRA consumable capacity as the supported model[^issue-17164][^pkg-resources-requests.go]. So at this snapshot, a resource that only a scheduler extender understands cannot be requested by Pods placed through a TAS flavor.

## Slice-size and subGroupCount validation

Job webhooks already rejected a `kueue.x-k8s.io/podset-slice-size` annotation below 1 (`must be greater than or equal to 1`). A hand-built Workload with `spec.podSets[].topologyRequest.podSetSliceSize: 0` was still accepted, and it could reach `count % 0` in the TAS snapshot. The scheduler has no `recover()`, so that would have crashed `kueue-controller-manager`[^pr-12728]. Maintainers decided not to support `PodSetSliceSize = 0`: allowing `replicas: 0` (scale to zero) is not an argument for a zero slice size, and validation can be relaxed later while tightening it is hard. The fix has three layers (shipped v0.20.0, **ACTION REQUIRED**):

- **CRD**: `podSetSliceSize` has `+kubebuilder:validation:Minimum=1` in v1beta1/v1beta2 (added by #13634 for v0.20). Schema changes are not cherry-picked, because patch upgrades often roll only the image.
- **Workload webhook** behind `TASValidateWorkloadSliceSize` (Beta, on): `validateTASSliceSize` requires `podSetSliceSize` when `podSetSliceRequiredTopology` is set (`must be set when ...`), forbids it otherwise (`may not be set when podSetSliceRequiredTopology is not specified`), and rejects any `podsetSliceRequiredTopologyConstraints[i].size <= 0`. Disabling the gate turns off only the webhook checks; the CRD minimum still applies. On main (for 0.21) the gate is **GA and locked to on**, so the webhook checks always run[^pr-17167][^pkg-features-kube_features.go]. Its release note says "WorkloadSlice topology fields"; the fields are the Workload's `spec.podSets[].topologyRequest` slice fields, not anything specific to workload slices.
- **Scheduler**: `getSliceSizeWithSinglePodAsDefault` returns 1 when no slice constraint exists, and the reason `slice topology requested, but slice size not provided` for a non-positive size. This also guards the node-replacement callers (`findReplacementAssignment`, `requiredReplacementDomain`) that review found would otherwise divide by zero[^pr-12728][^pkg-cache-scheduler-tas_flavor_snapshot.go][^pkg-webhooks-workload_webhook.go].

**Negative `subGroupCount`**[^pr-13108] (shipped v0.20.0): the Workload API again rejects a negative `spec.podSets[].topologyRequest.subGroupCount` through the schema (`Minimum=0`). The 0.19 line (#13101) had downgraded it to a deprecation warning (`warningsForWorkload`). Zero is accepted without a warning.

## PodSet slicing alongside grouping (`TASGroupedPodSetSlicing`, Beta/on in v0.20)

`ValidateTASPodSetRequest` (now `pkg/controller/jobframework/tas/tas_validation.go`; the `jobframework/tas` package was split out by #18972) used to reject combining `kueue.x-k8s.io/podset-group-name` with `podset-slice-size` / `podset-slice-required-topology` (#6242). The placement algorithm already supported it. A typical case is a [integration-leaderworkerset](integration-leaderworkerset.md) whose leader and workers share a required or preferred group domain (e.g. `cloud.com/block`) while the workers are also sliced at an inner level (e.g. `kubernetes.io/hostname`). The change only relaxes validation behind the gate, and the tests show the existing algorithm behaves correctly. Covered cases: hostname slicing with a leader that needs less; node-failure replacement that keeps co-location with the intact leader; best-fit block choice (1 leader + 19 workers, slice size 5); a GPU-less leader next to GPU-sliced workers; rejection when leader plus sliced workers fit no single required block; and preferred-block fallback that still honours required hostname slicing. With the gate off, the combination is still rejected[^pr-15111] (cherry-picks prepared because the limitation affected users).

## Non-adjacent PodSet groups: remaining positional pairings

When the members of a PodSet group are not adjacent in `spec.podSets` (e.g. spec order `leader, other, worker`), the flavor-assignment/admission order (group order) differs from spec order. Fixes in this batch, after [PR #16273](https://github.com/kubernetes-sigs/kueue/pull/16273):

- **Flavor scan resume and TAS second pass**[^pr-16658] (fixes [issue #16661](https://github.com/kubernetes-sigs/kueue/issues/16661), part of [issue #16266](https://github.com/kubernetes-sigs/kueue/issues/16266); backports [PR #16757](https://github.com/kubernetes-sigs/kueue/pull/16757)/0.20, [PR #16760](https://github.com/kubernetes-sigs/kueue/pull/16760)/0.19; shipped v0.20.1 / v0.19.8). Two paths still paired PodSets by position. Flavor-scan resume could restore the wrong PodSet's scan state, leaving a Workload pending although an assignment fits. The TAS second pass could use another PodSet's data and **reorder the admission**, which the webhook then rejected on every retry. Reordered PodSets are now mapped back to spec indexes with the new `podset.SpecIndexes` helper (`pkg/util/podset`, next to `FindPodSetByName`). Grouping uses `tas.GroupKeyForPodSet`, whose keys are namespaced `podsetgroup/<group>` or `podset/<name>`. Before, decimal PodSet indexes and group names shared one key space, so a group named `"1"` could collide with the ungrouped PodSet at index 1 and `orderedgroups.Insert` merged unrelated requests and seeded flavors (issue-16661). The flavor-assigner side is documented on [scheduler-internals](scheduler-internals.md).
- **Starting the job**[^pr-17052] (fixes [issue #16266](https://github.com/kubernetes-sigs/kueue/issues/16266); backport [PR #17092](https://github.com/kubernetes-sigs/kueue/pull/17092)/0.19; listed under v0.19.9 / v0.20.2 in the CHANGELOG at kueue@3bbb8cce4, releases cut after this snapshot). The job reconciler applied admission info by position, so with JobSet it could swap labels, node selectors and topology annotations between ReplicatedJobs and leave Pods `SchedulingGated` after admission. Assignments are now matched **by PodSet name** and the infos are built in spec order. A missing assignment follows the existing invalid-PodSet-info path and finishes the Workload with `FailedToStart`.
- Inferring leader/worker roles by count remains a general hazard (issue-16265).

## DRA-backed extended resources counted between PodSets

With `KueueDRADeviceFeasibility` (Alpha, v0.20), a DRA-backed extended resource is counted against a node that publishes it through a device plugin (`forLeaf`). But the usage TAS **records between the PodSets of one Workload** came from `SinglePodRequests`, where that resource is zeroed for the device check. A later PodSet therefore saw the device as still free: two PodSets needing one device each could both land on a node that publishes one, and a Pod stayed Pending. An elastic scale-up hit the same miscount and stayed pending, because placement kept picking the retained Pod's node and the final fit check kept rejecting it. The rule the flavor assigner applies to an assignment's TAS usage moved to `TASFlavorSnapshot.RequestsForDomain`, and `forLeaf` uses the same helper. All recording paths (regular placement, node replacement, elastic scale up/down) now go through it. Nothing changes with the gate off. Not backported to 0.19, which has neither the gate nor `tas_dra.go`[^pr-16625] (backport [PR #16809](https://github.com/kubernetes-sigs/kueue/pull/16809)/0.20, shipped v0.20.1). Documented remaining gaps:

- When the lowest topology level is above the node (e.g. rack), usage of admitted Workloads, or of Pods an elastic scale-up keeps, is recorded per rack, not per node. Placement does not see devices those Pods hold, so a Pod can still be placed in a rack whose device plugins are exhausted.
- `RequestsForDomain` counts delegated resources on a node only when the node publishes **every** one of them, whereas kube-scheduler decides per resource.

See [dra](dra.md).

## Workload-aware scheduling simulator

**Stage: alpha.** The gates `SchedulerLibraryIntegration` and `SchedulerLibraryDeepIntegration` are off by default.
[workload-aware-scheduling](workload-aware-scheduling.md) is the main page for the simulator, the planners and the deep integration. This section gives a short summary and the history of the fixes that changed TAS results.

Summary at commit `272f3f31d`:

- With `SchedulerLibraryIntegration`, the TAS code asks a simulator backed by `sigs.k8s.io/scheduler-library` (`pkg/cache/scheduler/was`) which nodes are feasible. The Kueue TAS algorithm still calculates the assignment.
- `simulator.Factory` has one method, `NewSimulator`. `SchedulerSimulator` has `FindFeasibleNodes`, `Simulate`, `PreemptWorkload`, `PreemptPods`, `ScheduleWorkload`, and the methods that add and remove PodGroups and CompositePodGroups.
- The simulator has two kube-scheduler profiles: one for feasibility and one for placement. Thus `FindFeasibleNodes` and `ScheduleWorkload` work in the same scheduling cycle. Before PR #19152, the simulator had one `default-scheduler` profile, and the deep gate made the two methods exclusive.[^pr-19152]
- Each ClusterQueue gets one of three assignment planners: `KueueNative`, `KubeSchedulerShallowIntegration` or `KubeSchedulerDeepIntegration`. When the deep gate is on, the ClusterQueue annotation `kueue.x-k8s.io/scheduling-assignment-planner` selects the planner. This replaced the old cluster-wide mode table of PR #16347.[^pr-19877][^pr-16347]
- The deep planner (`wasPlanner`) gives placement to the library `ScheduleWorkload()`. It can preempt: it tries the Kueue preemption strategies as candidate victims, for missing topology capacity and for missing quota.[^pr-17679][^pr-17680][^pr-17681] The first draft (PR #16483) rejected all preemption.[^pr-16483]
- The deep planner builds a tree of virtual PodGroups and CompositePodGroups only in the simulator (PR #17605).[^pr-17605] It returns `PreferredTopologyNotSupported` for a preferred topology request. The Workload webhook does not reject a preferred topology. PR #17419 added that webhook check, and PR #19154 removed it, because the planner is now selected per ClusterQueue.[^pr-17419][^pr-19154]

History of the fixes that changed TAS results:

- **Merged constraints reach the simulator** ([PR #15456](https://github.com/kubernetes-sigs/kueue/pull/15456), fixes [issue #15455](https://github.com/kubernetes-sigs/kueue/issues/15455) and [issue #15629](https://github.com/kubernetes-sigs/kueue/issues/15629)). The TAS snapshot merged the ResourceFlavor tolerations and the AdmissionCheck `PodSetUpdates` only into the `Tolerations` and `Selector` fields. The simulator read the PodSet template, so it ignored them. Now Kueue writes the merged values into the template copy. Worker clusters still have the problem ([issue #15450](https://github.com/kubernetes-sigs/kueue/issues/15450)).
- **Scheduler name ignored** ([PR #15635](https://github.com/kubernetes-sigs/kueue/pull/15635), fixes [issue #15630](https://github.com/kubernetes-sigs/kueue/issues/15630)). A PodSet with a custom `spec.schedulerName` failed with `profile not found`. Now the simulator sets the profile name on each simulated Pod.
- **hostPort feasibility**[^pr-13555] (v0.20.0). The simulator enables the `NodePorts` plugin, so a node with a used `hostPort` is not feasible.
- **Preemption-aware feasibility** ([PR #15436](https://github.com/kubernetes-sigs/kueue/pull/15436)). The question "does it fit if Kueue preempts all Workloads?" used the current cluster. A `hostPort` that a victim held made the node look unusable, so Kueue never tried preemption. Now the simulator uses an "empty" cluster that keeps only the Pods of no Workload. [PR #15651](https://github.com/kubernetes-sigs/kueue/pull/15651) also removes the Pods of the selected victims during the TAS recalculation after preemption.
- **Virtual Pods** ([PR #15720](https://github.com/kubernetes-sigs/kueue/pull/15720)). For a Workload that holds quota but has no running Pods, the simulator makes Pods from its `TopologyAssignment`. Thus feasibility counts the capacity of that Workload.
- **Waiting Workloads stuck after Pods terminated**[^pr-17581] (v0.20.3). After an eviction, a waiting Workload could go to inadmissible while the old Pods were still terminating. Nothing requeued it later. Now `UntrackPod` returns the freed node, and a batch drainer requeues the inadmissible Workloads of the matching TAS ClusterQueues.
- **Pod tracker extracted** (PR #17809). The Pod store moved to `pkg/cache/scheduler/podtracker`.[^pr-17809]

## Domain tie-breaking by ancestor free capacity (`TASAncestorCapacityTieBreak`)

When TAS ranks candidate domains below the root level (`required`, single-domain `preferred`, or `unconstrained`), ties on `affinityScore`, `sliceCount` and `podCount` used to fall straight to the lexicographic `levelValues` comparison (`compareDomainLevelValues`), so `block-1` always beat `block-2` even if `block-2` was smaller or already fragmented[^pr-18516].

`sortedDomains` calls `sortedDomainsWithAncestorTieBreak`, which calls `compareAncestorCapacity` before the lexicographic fallback. One function handles all obligations: there is no separate `sortedDomainsWithLeader` on main[^pkg-cache-scheduler-tas_flavor_snapshot.go-sorted-a3b8]. It walks bottom-up from the immediate parent to the root (stopping early when the candidates share an ancestor) and prefers the candidate whose enclosing ancestor has the smaller `sliceCount`, then smaller `podCount` (leader-adjusted capacity when the candidates are leader-capable). The effect is to pack already-fragmented intermediate domains first and keep large domains intact for later `required: block` workloads. Ancestor tie-breaking is skipped in Phase 2b multi-parent descent (`currentLevelIdx < sliceLevelIdx`) because `updateCountsToMinimumGeneric` has already overwritten parent `domainState` with assigned counts and BestFit multi-block placement must stay co-located in the primary block. Gated by `TASAncestorCapacityTieBreak` (Beta, on by default in 0.21)[^pr-18516].

## Preferred node-affinity scores (`TASRespectNodeAffinityPreferred`)

Three fixes keep the aggregated per-domain score honest:

- **Cache hits keep the score.** A leaf's preferred-affinity score lives in domain state, which every `fillInCounts` pass clears. With `TASCacheNodeMatchResults` a cache hit skipped the simulator so the score stayed zero and the same Workload could land on a different domain than on an uncached evaluation. The cache entry now stores the scores and a hit restores them. `fillInCounts` also added the score to the field the simulator had just written, counting it twice; it is now counted once (leader/worker feasibility test now expects 7, not 14)[^pr-18215] (fixes [issue #14438](https://github.com/kubernetes-sigs/kueue/issues/14438)).
- **Nodes that cannot run the Pod do not contribute.** A node rejected for the Pod (no capacity, or rejected by DRA device feasibility) used to still add its preferred score to its rack, so TAS could pick a less preferred usable node[^pr-18454][^issue-18438][^issue-18453].

## Flavor `nodeLabels` match only when the node has the label

`NodeMatchesFlavor` compared `nodeLabels[k] != v`, so a flavor entry `key: ""` also matched nodes *without* the label. A node now matches only if the label is present and equal; `""` is a normal value, as in Kubernetes `nodeSelector`. The helper is shared by the TAS nodes cache, the TAS pod-usage and ResourceFlavor controllers, and the local-capacity CapacityProvider. Behaviour change for flavors that relied on "optional" empty labels[^pr-18500] (fixes [issue #18443](https://github.com/kubernetes-sigs/kueue/issues/18443)). The local-capacity controller additionally enqueues only providers owning a flavor the changed Node matches (old or new state); on a non-NotFound ResourceFlavor/Topology lookup error it enqueues all providers[^pr-18501]. Draining freed nodes scans ClusterQueues at most once per matched flavor per batch[^pr-18543].

## Node replacement fixes (v0.21 main)

- **Cordoned or NotReady-but-running nodes.** A cordoned node of the same assignment (Pods still running) is absent from the TAS snapshot, so the assignment looked stale; replacement failed, or with `TASFailedNodeReplacementFailFast` the Workload was evicted. Nodes missing from the snapshot are now ignored during replacement, with or without `TASReplaceMultipleFailedNodes`. Not covered: required topology with all remaining nodes cordoned, and slices with a cordoned node[^pr-18123] (fixes [issue #17783](https://github.com/kubernetes-sigs/kueue/issues/17783)).
- **`status.unhealthyNodes` cleanup.** With `TASReplaceMultipleFailedNodes` a PodSet group is re-placed as a whole, so one admission can leave more than the head of `unhealthyNodes`. `updateUnhealthyNodesAfterTASReplacement` removed only the head; it now drops every unhealthy node that no hostname-scoped `PodSetAssignment` (domains with `Count == 0` ignored) in the new admission uses. A node still assigned is kept for a later pass; with no hostname-scoped assignment only the head is dropped. A stale entry used to hold one of the 8 slots and kept `HasUnhealthyNodes` true, causing earlier eviction[^pr-18118] (fixes [issue #18114](https://github.com/kubernetes-sigs/kueue/issues/18114)).
- **Second-pass preemptor not double-counted.** A Workload in its second pass (delayed topology assignment after a ProvisioningRequest, or node replacement) already holds quota that the snapshot counts, yet `buildContext` sized it at full request; in a full queue it found no targets and requeued as `PreemptionNoCandidates`. A preemptor with `NeedsSecondPass` now adds zero quota (flavor-resources stay in `workloadUsage` with zero amount so borrowing checks still run; `requestedQuota` keeps the real request for Fair Sharing). The guard is `NeedsSecondPass`, not `HasQuotaReservation`[^pr-18598] (fixes [issue #18597](https://github.com/kubernetes-sigs/kueue/issues/18597); release-0.20 pick [PR #20190](https://github.com/kubernetes-sigs/kueue/pull/20190), shipped v0.20.10[^CHANGELOG-CHANGELOG-0.20.md-a3b8]).
- **Fail-fast eviction is deferred while in-flight evictions can free a placement** (gate `TASNodeReplacementDeferFailFastWhenUsefulInflightEvictions`, Beta, on by default in 0.21; fixes [issue #14187](https://github.com/kubernetes-sigs/kueue/issues/14187))[^pr-15263]. A failed-node replacement has no preemption targets, so the overlap recompute and its `DeferredFit` path never ran for it. With `TASFailedNodeReplacementFailFast`, the scheduler evicted the Workload when the mode was not `Fit`, also when a victim of an earlier preemption was about to free the node that the replacement needs. Now, before `handleFailedTASReplacement`, the scheduler calls [`tryDeferFailedTASReplacement`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/scheduler/scheduler.go#L748-L819). The steps:
  1. It returns `false` (fail-fast as before) if the gate is off, or if the recovery timeout is not positive.
  2. `inFlightEvictionVictims` collects each Workload in the snapshot that has the `Evicted` condition and still holds quota or TAS usage. An evicted Workload keeps its usage until it is gone, so this set is the in-flight evictions. The set comes from the snapshot, not from `preemptionExpectations`, so it survives a leader change. It also contains evictions that are not preemptions, for example by an admin; the fit check limits the effect.
  3. `Snapshot.SimulateRemovals` ([snapshot.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/snapshot.go#L672-L683)) removes their quota usage (`SimulateWorkloadRemoval`) and their Pods (`SimulatePodRemoval`). The scheduler clears `FlavorScanState`, pins the current flavors through `NominationMapping`, calls `getAssignments`, and then reverts the simulation.
  4. If the result is not `Fit`, the Workload is evicted as before. If it is `Fit`, the scheduler records the assignment with mode `DeferredFit`, quota-reserved reason `WaitingForPreemptedWorkloads`, requeue reason `PendingPreemption`, and the message "Workload has an unhealthy node, but will fit after in-flight evictions complete".
  - Unlike the normal `DeferredFit` branch, the deferral does **not** book the recomputed usage in the cycle snapshot. The freed capacity can already belong to the preemptor that the victims were evicted for; a booking would make that preemptor pick more targets in the same cycle.
  - The recovery timeout comes from `waitforpodsready.RecoveryTimeout(cfg.WaitForPodsReady)` ([waitforpodsready.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/util/waitforpodsready/waitforpodsready.go#L44-L52)). It is set only when `waitForPodsReady` is enabled and `recoveryTimeout` is positive. `cmd/kueue/app/server.go` passes it with `scheduler.WithFailedTASReplacementRecoveryTimeout`[^pkg-util-waitforpodsready-waitforpodsready.go]. Without it, the deferral does not run, so new victims cannot extend the wait without a limit ([review comment](https://github.com/kubernetes-sigs/kueue/pull/15263#issuecomment-6308210208)).
  - While the Workload waits, it keeps its admission. Its Pods stay on the unhealthy node until the replacement happens. The check runs again in later cycles through the second-pass queue, and falls back to the eviction when the simulation stops giving a fit.
  - The gate has no entries in `defaultFeatureGateDependencies` on purpose: its path is reachable only through `TASFailedNodeReplacementFailFast`. The release-0.20 port adds the gate as Alpha, off by default[^pr-20870].
- Docs: `TASFailedNodeReplacementFailFast` is on by default since v0.14; with `TASReplaceNodeOnPodTermination` off a node was failed after 30 s `NotReady` regardless of Pod state[^pr-18746] — **superseded by pr-19818**: it is now failed immediately, see *Node-failure delay* below.

## Validation and equivalence with TAS toggled

- **Rollback safety.** The Job/Workload topology-request equivalence check (pr-14585) is skipped for Workloads admitted while `TopologyAwareScheduling` was off, so re-enabling the gate no longer stops and requeues them[^pr-18503].
- **Implicit TAS + AppWrapper.** `FromAssignment` adds `kueue.x-k8s.io/podset-unconstrained-topology: "true"` to the PodSetInfo for implicit TAS; AppWrapper keeps PodSetInfos in `spec.components[].podSetInfos`, so `PodSets` mismatched `expectedRunningPodSets` and the AppWrapper was suspended repeatedly (prebuilt Workload: finished `OutOfSync`). `AppWrapper.PodSets` now sets `Unconstrained` from the PodSetInfo annotation; both sides use `IsUnconstrainedByDefault` from `pkg/util/tas`[^pr-18600].
- **Elastic jobs.** With `ElasticJobsViaWorkloadSlicesWithTAS` only *unconstrained* topology is supported. Create-time webhooks reject required/preferred topology for Job, RayCluster, RayJob (including the submitter Pod in `K8sJobMode`), RayService (shared helper `jobframework.ValidateElasticJobTopologyRequest`, create only) and SparkApplication (driver/executor) instead of leaving the Workload pending with `required topology is not supported with ElasticJobsViaWorkloadSlices`[^pr-18568][^pr-18613][^pr-18569].
- **StatefulSet.** For a pending Workload (positive replicas, no quota reservation) the topology request is re-synced from the current Pod template annotation, including on scale-up from zero (the update is persisted before clearing OnHold; same Workload UID kept)[^pr-18868] (fixes [issue #18867](https://github.com/kubernetes-sigs/kueue/issues/18867)).

## Gate graduations on main (0.21)

`TASProfileMixed` and `TASHandleOverlappingFlavors` are GA with `LockToDefault: true`; since a locked GA gate cannot depend on a Beta gate, both were removed from `defaultFeatureGateDependencies` (their code stays inactive when `TopologyAwareScheduling` is off)[^pr-18193].

## Node-failure eviction with custom metric labels (pr-19187)

`tas_node_controller` evicted a Workload after several of its nodes failed but reported `kueue_evicted_workloads_total{reason="NodeFailures"}` without the configured `metrics.customLabels` values. The metric vec panicked (`inconsistent label cardinality`); controller-runtime recovered, so the process stayed up. Because the eviction status was written to the Workload **before** the panic, retries saw an already-evicted Workload and skipped it, so the metric and the Event were lost permanently. The eviction path now passes the custom label values. Backports: pr-19578 (release-0.20), pr-19579 (release-0.19). Invariant: any new metric call in a controller must pass the custom-label values, and metric/Event emission should not come after the irreversible status write[^pr-19187].

## Node-failure delay: fixed-time gate removed, NotReady is immediate without pod-termination mode (pr-19806, pr-19818, pr-19817)

- **`TASReplaceNodeDueToNotReadyOverFixedTime` is removed (pr-19806, v0.21).** The gate was Beta/on in v0.17 and disabled by default (Deprecated) since v0.19. Kueue no longer recognises it, and a config that sets it must drop it before upgrading (**ACTION REQUIRED**). Node-failure handling for Pods now depends only on `TASReplaceNodeOnPodTermination`. Nodes that are deleted or lack a `Ready` condition were already marked failed immediately.
- **`NotReady` without `TASReplaceNodeOnPodTermination` (pr-19818).** `nodeReconciler.Reconcile` (`pkg/controller/tas/node_controller.go`) no longer returns a timed requeue for a node whose Ready condition is not true. The exported `NodeFailureDelay` constant (30 s, `pkg/controller/tas/constants.go`) is gone. **This supersedes the earlier statement** (pr-18746) that, with the gate off, a node is failed after 30 s `NotReady`: Kueue now marks it failed as soon as it observes the condition. The old delay block was meaningless because the next reconcile behaved the same way.
- **With `TASReplaceNodeOnPodTermination` on**, the KEP README (pr-19817) says that a 30 s heuristic is measured from the Ready condition's `lastTransitionTime`, and that a change from `False` to `Unknown` restarts the count. KEP design, not implemented: the node controller has no timer. For a NotReady node with the gate on, `getWorkloadStatus` calls `checkPodsOnNode`, which marks the Workload unhealthy only when it has no progressing Pods on the node[^pkg-controller-tas-node_controller.go-health-a3b8].

## Elastic PodSet group: leader scaling up from zero no longer panics (pr-20392)

If the leader PodSet of an elastic group had no Pods in the old slice it has no `TopologyAssignment`. When the replacement slice gave the leader Pods while the workers kept or reduced their count (same-count and scale-down paths only; scale-up already placed a from-zero leader with the new workers), the scheduler reused the missing assignment and hit a nil-pointer panic. Now the workers keep their previous (or truncated) placement and the leader is placed with the existing group-placement helper in the capacity the workers leave. If the leader does not fit, the Workload fails with the reason on **both** PodSets. Only the `ElasticJobsViaWorkloadSlicesWithTAS` path is affected. Picks: pr-20547 (0.21); the 0.20 pick pr-20548 was closed unmerged. Closes the panic reported in issue-20266[^pr-20392][^pr-20547]. See also [elastic-jobs](elastic-jobs.md).

## Requeue when a replacement non-TAS Pod drops a resource request (pr-19155)

Replacing a non-TAS Pod with one that omits a previously requested resource could free capacity on its node without notifying pending workloads, which then stayed inadmissible. The freed-capacity notification now also fires in this case. Picks: pr-20541 (0.21), pr-20539 (0.20)[^pr-20539][^pr-20541].

## Allocation: shallow copy of the PodSet template (pr-20405)

`buildPodRequirements` (`pkg/cache/scheduler/tas_flavor_snapshot.go`) deep-copied `podSet.Template` on every topology search although only a few top-level fields are read; it now makes a shallow value copy and then sets tolerations, node selector and namespace on the copy. Nested slices (containers) stay shared with the original, so **callers must not mutate them**. A heap profile of a v0.19.13 controller under TAS preemption load showed this deep copy as about 9% of allocated bytes. Picks: pr-20437 (0.21), pr-20438 (0.20)[^pr-20405].

## Bound Pods on recovered nodes stay charged (`TASResidualPodAccounting`; pr-19834 picks pr-20580 / pr-20589)

Failed-node replacement can move the reservation of a Workload to another node. Then the original node can recover while its old Pods are still bound. TAS continues to charge that node for the bound Pods until they terminate or are deleted. This is true also when the reservation of the Workload names another node. On the release-0.21 branch, the gate is Beta and enabled by default (pr-20580). The `feature-gates.md` document records only the earlier Alpha (off) stage for release-0.20 and release-0.19. Thus, the two sources differ by branch[^pr-20580][^pr-20589].

## The residual-Pod reservation index stays across snapshots (pr-20699)

With `TASResidualPodAccounting` on, each `Cache.Snapshot` scanned each `TASFlavorCache.wlUsage` again. It built `activeReservations` again (owner maps, hostnames for each PodSet, aliases) for all admitted TAS Workloads. It used that index only to check the coverage of bound Pods, and then dropped it. After this fix, the precomputed `tasReservations` index was in `tasCache` (`t.reservations`). PR #20740 later moved it to `nonTasUsageCache` (see *The residual usage is updated on events*). `tasCache.updateWorkloadUsage` and `tasCache.deleteFlavorCache` update the index together with `wlUsage` under `tasCache.Lock()`. `Cache.Snapshot` no longer builds the index again, and the fix removes `reservedTASWorkloads`. `BenchmarkSchedulerTASWithBoundPods` for each cycle:

- Gate off: 1.09 ms.
- Gate on, before: 48.39 ms, 5.87 MB, 36,290 allocs.
- Gate on, after: 37.58 ms, 1.05 MB, 14,235 allocs.

The gain is in the snapshot step. A new writer of `wlUsage` must keep the index in step[^pr-20699]. The fix is backported to release-0.21 (pr-20708) and release-0.20 (pr-20717). The first release-0.20 pick, [PR #20707](https://github.com/kubernetes-sigs/kueue/pull/20707), was closed without a merge[^pr-20708][^pr-20717].

## Bound TAS Pods are indexed directly by Workload (pr-20716, main; part of issue-20705)

After pr-20699, the snapshot still compared each bound TAS Pod with the active reservations (`tasPodsForWorkload`, then `covers`). Thus, the cycle time grew with the number of bound Pods. [Issue #20705](https://github.com/kubernetes-sigs/kueue/issues/20705) measured about 96% of the cycle in `unreservedTASUsageAndPods`. Now `nonTasUsageCache` no longer keeps its own `podtracker.Tracker` (`tasPods`), which needed a full `DeepCopy` of each `*corev1.Pod`. It keeps `*tasPodUsageValue` pointers directly in `tasPodsByWorkload`, plus an index for Workload slices. Kueue indexes Pods without a Workload annotation under the empty reference, and never looks up a reservation under that key. `SimulateResidualTASPodRelease` goes through the residual Pods with the index. The `covers` and assignment checks of `tasReservation` and `tasReservations` take pointers. The benchmark for each cycle with the gate on gives 42.14 ms, 1.06 MB and 14,248 allocs before, and 23.74 ms, 555 kB and 4,204 allocs after[^pr-20716].

pr-20716 alone did not remove the scan over all bound Pods. [PR #20740](https://github.com/kubernetes-sigs/kueue/pull/20740) removes it and closes issue #20705. See the next section[^issue-20705].

## Elastic replacement Pods no longer stay gated when two ungaters disagree (pr-18981 picks pr-20591 / pr-20592)

With `ElasticJobsViaWorkloadSlicesWithTAS` enabled, the replacement Pods of an elastic Workload could stay gated forever. This occurred when `ElasticJobUngater` and `TopologyUngater` selected different Pods to ungate. The fix is on release-0.21 and release-0.20[^pr-20591][^pr-20592]. For how the elastic ungater selects Pods, see the `pod-index-offset` paragraph in [Rank-based ungating](#rank-based-ungating-topology-ungater).

## Residual Pod accounting on main (`TASResidualPodAccounting`, Beta/on in 0.21)

The gate `TASResidualPodAccounting` is Beta and on by default since 0.21. It requires `TopologyAwareScheduling`[^pkg-features-kube_features.go-a3b8]. [PR #16339](https://github.com/kubernetes-sigs/kueue/pull/16339) added it (fixes issue #16337)[^pr-16339].

- **What counts.** A bound, non-terminal TAS Pod can still use node resources after its Workload releases the reservation. Before the fix, the non-TAS usage cache did not count such Pods. Thus, the next snapshot saw the used capacity as free. Now the cache counts the usage of each bound TAS Pod that no active reservation covers. An active reservation covers its own Pods, also through replacement-slice and Concurrent Admission aliases. Thus, Kueue does not count a Pod two times[^pr-16339].
- **No extra preemption.** `Snapshot.SimulateResidualTASPodRelease` removes, in the simulation only, the residual Pods that will leave: Pods with a `deletionTimestamp`, Pods of a Workload that releases its quota, and Pods that the Workload itself owns. The scheduler library and the DRA checker also release these Pods in the simulation. A fit in this simulation never admits the Workload while the Pods stay bound. It gives only `DeferredFit`[^pkg-cache-scheduler-snapshot.go-residual-a3b8].
- **The wait.** For `DeferredFit` with `WaitingForResidualTASPods`, the scheduler sets the message "Workload will fit after bound Pods from released TAS reservations terminate or are deleted". The quota-reserved reason is `WaitingForPreemptedWorkloads` and the requeue reason is `PendingPreemption`. Unlike the other `DeferredFit` cases, the residual wait keeps the `FlavorScanState`, so that later attempts can try other flavors[^pkg-scheduler-scheduler.go-deferredfit-a3b8].

### The residual usage is updated on events (pr-20740, fixes issue-20705)

Before [PR #20740](https://github.com/kubernetes-sigs/kueue/pull/20740), each `Cache.Snapshot` called `unreservedTASUsageAndPods`, and that function compared each bound TAS Pod with the active reservations. Now `nonTasUsageCache` keeps the residual Pods (`residualTASPods`) and their usage for each node (`residualTASNodeUsage`). It updates them on events[^pr-20740][^pkg-cache-scheduler-tas_residual_pods.go-a3b8]:

- A Pod event checks only that Pod (`markResidualTASPod`, `unmarkResidualTASPod`). The usage of a residual Pod includes one Pod slot (`resources.OnePodRequest`).
- A reservation change checks only the Pods of that Workload and of its aliases (`refreshResidualTASPods`). It uses the `tasPodsByWorkload` and `tasPodsBySliceWorkload` indexes.
- A Workload update removes its reservation and adds it again. `removeTASReservation` puts the reservation in `pendingRemovals`. `addTASReservation` takes it back from there. If the owners, aliases and hostnames stay the same, Kueue checks no Pod. A removal that is not added back is applied at the next snapshot (`applyPendingTASRemovals`)[^pkg-cache-scheduler-tas_non_tas_pod_cache.go-a3b8].
- The snapshot copies only the residual Pods and their usage for each node (`applyResidualTASUsage`).

The TAS reservations moved from `tasCache` to `nonTasUsageCache`. Thus, one lock guards the bound Pods and the reservations that cover them. A randomized unit test (`TestResidualTASPodsMatchFullScan`) compares the cached state with a full scan. The PR reports `BenchmarkSchedulerTASWithBoundPods` (2000 Workloads × 16 bound Pods) at 5.17 ms for each cycle before and 0.33 ms after[^pr-20740]. Backports: PR #21027 (release-0.21) and PR #21029 (release-0.20)[^pr-21027][^pr-21029].

A new input of `covers` must also start a refresh. If it does not, the cached residual state becomes stale. This is the design constraint that issue #20705 gives[^issue-20705].

### Known limitation: a residual-Pod wait blocks a BestEffortFIFO ClusterQueue (issue-20299)

The residual wait uses the requeue reason `PendingPreemption`. `requeueIfNotPresent` then records the Workload as the preemptor of the ClusterQueue. In a `BestEffortFIFO` ClusterQueue, the preemptor stays at the head[^pkg-scheduler-scheduler.go-deferredfit-a3b8][^pkg-cache-queue-cluster_queue.go-preemptor-a3b8]. Thus, no other Workload of the ClusterQueue is tried until the residual Pods leave. This is true also for Workloads that fit on other nodes[^issue-20299].

The wait has no time limit. A Pod with a `deletionTimestamp` counts as "about to leave" also after its deletion deadline (the `deleting` field of the cached Pod comes only from `DeletionTimestamp != nil`)[^pkg-cache-scheduler-tas_non_tas_pod_cache.go-a3b8]. A Pod stuck in `Terminating` can thus stop admission in the ClusterQueue until somebody removes the Pod or cordons its node. No preemption is necessary to get there: a deleted Workload whose Pods drain, or a deactivated Workload whose Pods are still initializing, is sufficient. The reporter saw a waiting Workload evaluated 5,338 times in 61 s on kind, while a 1-Pod Workload that fit on a free node was not evaluated[^issue-20299]. [PR #20300](https://github.com/kubernetes-sigs/kueue/pull/20300) proposes a fix.

### Known limitation: annotated Pods outside Kueue block admission (issue-20964)

`utiltas.IsTAS` treats each Pod with a TAS annotation as a TAS Pod, also `kueue.x-k8s.io/podset-unconstrained-topology`. It does not check that the Pod belongs to a Workload[^pkg-util-tas-tas.go-istas-a3b8]. With `TASResidualPodAccounting` on, the cache counts a bound TAS Pod without a Workload annotation as residual usage, because no reservation covers it. A Pod outside Kueue never gets a Workload annotation, so it stays charged until it ends[^issue-20964].

Some users put this annotation on low-priority Pods outside Kueue, as a work-around from [issue #9992](https://github.com/kubernetes-sigs/kueue/issues/9992). On v0.20, TAS did not count these Pods, admitted the high-priority Workload, and kube-scheduler preempted the Pods. On v0.21 with the default gates, the Workload gets `TopologyPlacementFailed` until the Pod ends. A maintainer reproduced this on v0.21.0 and v0.21.1. Without the annotation, the Pod also blocks admission, because Kueue counts it as non-TAS usage. To turn off `TASResidualPodAccounting` restores the old behavior, but it also turns off the fix for issue #16337. The maintainer advises to use the gate only to diagnose. No supported configuration lets TAS admit in anticipation of kube-scheduler preemption of Pods outside Kueue[^issue-20964-gola].

## Node failures are keyed by the `kubernetes.io/hostname` label (pr-15575, fixes issue-14304)

A hostname-level `TopologyAssignment` stores the value of the `kubernetes.io/hostname` label. Kubernetes lets this value differ from `Node.metadata.name`. Before [PR #15575](https://github.com/kubernetes-sigs/kueue/pull/15575), the node failure controller used the Node name. A Ready Node was then not found, and Kueue wrote it into `status.unhealthyNodes`. A NotReady Node did not match the `AdmittedWorkloadNodesKey` index, so Kueue did not evict its Workloads[^issue-14304][^pr-15575].

Now all node-failure paths use the hostname value:

- `utiltas.NodeHostname(node)` returns the `kubernetes.io/hostname` label. If the label is missing or empty, it returns the Node name. Thus, clusters where the two values are equal work as before[^pkg-util-tas-node.go-a3b8].
- Node events enqueue `NodeHostname(node)`. `nodeReconciler.Reconcile` reads the Node through the `NodeHostnameKey` field index (`metadata.hostname`)[^pkg-controller-tas-indexer-indexer.go-a3b8][^pkg-controller-tas-node_controller.go-a3b8].
- The label is not unique. If the index returns more than one Node, the reconcile logs the Node names at error level and returns without a change. A later Node event starts the reconcile again[^pkg-controller-tas-node_controller.go-a3b8].
- `nodeFailurePodHandler` enqueues the hostname from the Pod `nodeSelector` for pending Pods and also for terminated or deleting Pods. Only when a bound Pod has no hostname selector does it use `pod.Spec.NodeName`[^pkg-controller-tas-node_controller.go-podhandler-a3b8].
- `status.unhealthyNodes[].name` keeps the hostname value. The replacement, the topology ungater and the flavor assigner compare it with `TopologyAssignment` values. Thus, no API change was necessary[^pr-15575].

## Elastic shrink releases whole unused slices (pr-19237, fixes issue-18371)

With `ElasticJobsViaWorkloadSlicesWithTAS` (Alpha, off), the topology ungater trims the topology assignment after a scale-down (`reconcileElasticShrink`). Before [PR #19237](https://github.com/kubernetes-sigs/kueue/pull/19237), a PodSet with a slice topology request kept its full assignment. Now `trimPodSetTopologyAssignment` does these steps[^pr-19237][^pkg-controller-tas-topology_ungater.go-shrink-a3b8]:

1. It skips the Workload while `status.unhealthyNodes` is not empty, because node recovery needs the full assignment.
2. It rounds the remaining count up to a multiple of the outermost slice size (`OutermostSliceSize`). If this count is not less than the assigned total, nothing changes.
3. It lists the non-terminated Pods of the PodSet. If their number is not equal to the remaining count, it waits. Terminating Pods count until they leave.
4. For a sliced PodSet, each Pod must have a rank below the kept count. Without `PodIndexLabel`, or with a missing, duplicate or too high rank, nothing is released. The reason is logged at V(3).
5. It counts the Pods in each domain. An unbound Pod, a Node without a topology label, or a Pod outside the assignment stops the release. A missing Node makes the PodSet stay whole, and the reconcile retries.
6. `releaseUnusedSlices` walks the slots in assignment order in chunks of the slice size. It keeps each slice that holds a used slot, and releases the other slices. A partly used slice stays reserved. Domains with count 0 are removed.

If one sliced PodSet cannot be trimmed, the other PodSets still shrink. Kueue patches `status.admission` only when an assignment changes[^pkg-controller-tas-topology_ungater.go-shrink-a3b8]. Backport: PR #20976 (release-0.21)[^pr-20976].

## A PodSet group with more than two PodSets fails placement (pr-21157, fixes issue-21120)

A `podSetGroupName` group is a leader and workers, so it must have two PodSets. `findLeaderAndWorkers` reads only `trs[0]` and `trs[1]`.[^pkg-cache-scheduler-tas_flavor_snapshot.go-findleader]

History: before [PR #21157](https://github.com/kubernetes-sigs/kueue/pull/21157), a Workload with three or more PodSets with the same group name on a flavor with `topologyName` panicked the scheduler. The assignment of the third PodSet was nil. `assignPodSetGroup` then called `addAssumedUsageForCycle` for each member, and `ComputeUsagePerDomain(nil)` panicked. The `kueue-controller-manager` process exited.[^issue-21120]

Now `findGroupAssignments` checks the group size before all placement paths (node replacement, elastic and normal placement). If the group has more than two PodSets, each PodSet of the group gets the failure reason `PodSet group has <n> PodSets, exceeding the TAS limit of 2`. Kueue does not place the group on that flavor.[^pkg-cache-scheduler-tas_flavor_snapshot.go-groupsize][^pr-21157]

`ValidatePodSetGroupingTopology` rejects groups that do not have exactly two PodSets.[^pkg-controller-jobframework-tas-tas_validation.go-grouping] The issue reports that only the JobSet, MPIJob, LeaderWorkerSet, DisaggregatedSet and Ray webhooks call it. The Pod, TrainJob, Kubeflow job and AppWrapper paths, the Workload webhook and the CRD do not check the group size. PR #21157 adds no webhook check. Thus such a Workload is accepted and stays pending with the placement failure.[^issue-21120][^pr-21157]

PodSet groups are built with `orderedgroups.OrderedGroups` in `groupByPodSetGroup`. The order of the groups is the order in which their first PodSet appears. The order of the requests in a group is the request order. `OrderedGroups.Len()` gives the number of groups, so placement knows if more groups follow on the same flavor (`laterGroups`). PR #20675 made this change as a cleanup. The behavior did not change[^pr-20675].

## `TopologyPlacementFailed` when quota fits and no preemption target exists (pr-20416, fixes issue-20415)

A Workload can have enough unused quota and still have no TAS placement on the current nodes. Before [PR #20416](https://github.com/kubernetes-sigs/kueue/pull/20416), if the preemption search then found no target, the `QuotaReserved=False` reason was `WaitingForQuota`. The condition message described a topology failure. Thus a status reader could not tell "needs more quota" from "needs other placement"[^issue-20415].

The code on main works like this:

1. The planner records a cause on the `Assignment` with `RecordPreemptionReason`. It keeps the most severe cause. The native flavor assigner (`AssignTopology`) records `TopologyPlacementFailed` when the assignment mode is `Fit` and the TAS placement fails. Then it moves the failed PodSet to `Preempt`. The WAS planner does the same in `simulateWorkloadPlacement`, but not for a Workload with unhealthy nodes[^pkg-scheduler-flavorassigner-flavorassigner.go-assigntopology-354e][^pkg-scheduler-assignment-was-was_planner.go-354e].
2. In `blockPreempt`, if the entry has no preemption targets, the requeue reason is `PreemptionNoCandidates`. The quota-reserved reason comes from `Assignment.BlockedPreemptionReason`[^pkg-scheduler-scheduler.go-blockpreempt-2e8a].
3. `BlockedPreemptionReason` returns `WaitingForQuota` if no cause was recorded. It also returns `WaitingForQuota` if the Workload has no quota reservation and `cq.Fits` on the quota usage only gives `FitsCheckNoQuota`. This covers quota that earlier entries of the same cycle took, and quota that victims still hold. In the other cases, it returns the recorded cause, for example `TopologyPlacementFailed`[^pkg-scheduler-flavorassigner-assignment.go-blockedreason-354e].

History: at kueue@354e0027e, `blockPreempt` also set `WaitingForQuota` with `KueueDRADeviceFeasibility` on, when the quota fit and only the device check failed[^pkg-scheduler-scheduler.go-blockpreempt-354e]. At kueue@2e8a48c0e, `blockPreempt` has no such branch. It always uses `BlockedPreemptionReason`[^pkg-scheduler-scheduler.go-blockpreempt-2e8a].

A Workload that waits for eligible victims still reports `WaitingForPreemptedWorkloads`. With `UnadmittedWorkloadsObservability` off, the reason stays the generic `Pending`, with the topology message[^pr-20416]. Backports: [PR #21412](https://github.com/kubernetes-sigs/kueue/pull/21412) (release-0.21) and [PR #21413](https://github.com/kubernetes-sigs/kueue/pull/21413) (release-0.20)[^pr-21412][^pr-21413].

Note: the PR text names a helper `Assignment.HasTopologyPlacementFailure()`. The code at kueue@2e8a48c0e has no such function. It uses `RecordPreemptionReason` and `BlockedPreemptionReason`[^pr-20416][^pkg-scheduler-flavorassigner-assignment.go-blockedreason-354e].

## A fully reclaimable PodSet releases its topology domains (pr-15219)

In a multi-PodSet Workload, for example a JobSet, one PodSet can finish while the others still run. Kueue already released the quota of the finished PodSet through `status.reclaimablePods`. Before [PR #15219](https://github.com/kubernetes-sigs/kueue/pull/15219), TAS still counted its topology domains as used[^pr-15219].

Now `workload.Info.TASUsage` skips a PodSet whose count is 0 after the reclaimable Pods are removed. This applies only when the `ReclaimablePods` gate is on (Beta, on by default since 0.15). With the gate off, each PodSet with a topology request counts as before[^pkg-workload-workload.go-tasusage-354e][^pr-15219].

## Node replacement keeps a PodSet group in one domain (pr-17515, fixes issue-6957)

The failed-node second pass looks for a replacement for each PodSet separately. Before [PR #17515](https://github.com/kubernetes-sigs/kueue/pull/17515), a PodSet group lost its required domain. Example: the leader of a LeaderWorkerSet ran only on the failed node. Its remaining assignment was empty, so no domain was required. The leader could then move to another rack, away from its workers. The Workload stayed `Admitted`[^pr-17515].

Now the replacement reads a group anchor:

- `groupDomainsOnHealthyNodes` returns the domains that the other PodSets of the same group keep after Kueue removes all `status.unhealthyNodes`. It reads the PodSets from the Workload, because a PodSet with no Pod on the failed node is not a request of the second pass[^pkg-cache-scheduler-tas_flavor_snapshot.go-groupanchor-354e].
- `requiredReplacementDomain` uses the anchor when the PodSet itself has no domain left. It returns no required domain only when the PodSet and the rest of the group both have no domain left[^pkg-cache-scheduler-tas_flavor_snapshot.go-requiredreplacement-354e].
- `findReplacementAssignment` fails with "cannot replace the node: required topology domain of the remaining assignment cannot be determined" when the request is required, the PodSet or its group still has domains, and no domain can be found[^pkg-cache-scheduler-tas_flavor_snapshot.go-findreplacement-354e].

The PR says that, when the group domain has no room for the replacement, the Workload is now evicted with `NodeFailures` (with `TASFailedNodeReplacementFailFast`) and not moved to another domain. It also says that a group whose Pods all ran on the failed node is placed again together, also for preferred requests. PodSets without a group do not change[^pr-17515].

## Balanced placement rounds the inner slice layers (pr-21178)

With `TASBalancedPlacement`, a PodSet with a preferred topology and multi-layer slice constraints could get an assignment with fewer Pods than its count, and no failure reason. `pruneDomainsBelowThreshold` computed the counts again through `fillInCountsHelper` with a nil `sliceSizeAtLevel`. Thus a rack seemed large enough for the full PodSet, but the descent, which respects the inner layers, could not place all Pods[^pr-21178].

Now `pruneDomainsBelowThreshold` passes `sliceSizeAtLevel`, as `fillInCounts` does. The children are rounded down to the inner slice sizes[^pkg-cache-scheduler-tas_balanced_placement.go-prune-354e]. The PR example: rack r1 with two 3-CPU nodes, rack r2 with one 2-CPU node, and 6 one-CPU Pods with slice layers rack/2 and hostname/2. Before, the result was an empty assignment. After, it is n1=2, n2=2, n3=2. The fix is in v0.21.2 (#21266) and v0.20.11 (#21267)[^CHANGELOG-CHANGELOG-0.21.md-354e][^CHANGELOG-CHANGELOG-0.20.md-354e].

## TAS waits for CapacityBuffer checks before it assigns the topology (pr-19570)

TAS delays the topology assignment on a flavor that an AdmissionCheck covers when that check provisions capacity. The scheduler reserves quota with `DelayedTopologyRequest=Pending` and assigns the topology in the second pass, after the check is `Ready`. Before [PR #19570](https://github.com/kubernetes-sigs/kueue/pull/19570), only ProvisioningRequest checks caused this delay. With a CapacityBuffer check, TAS tried to place the Pods on the existing nodes at quota reservation. On a flavor with no nodes, the Workload failed with "no topology domains" and the check never ran[^pr-19570].

Now `flavorsWithProvReqAdmissionCheck` also adds the flavors of CapacityBuffer checks when both `CapacityBufferACC` (Alpha, off, since 0.21) and `TopologyAwareScheduling` are on. The ClusterQueue keeps CapacityBuffer checks in a separate list (`capacityBufferAdmissionChecks`). Thus the rule that makes a ClusterQueue inactive with MultiKueue plus ProvisioningRequest does not apply to CapacityBuffer[^pkg-cache-scheduler-clusterqueue.go-capacitybuffer-354e][^pkg-cache-scheduler-clusterqueue.go-delayflavors-354e]. The CapacityBuffer controller uses `timeoutSeconds` also for the wait for the topology after the check is `Ready`. See [admission-check](admission-check.md).

## MultiKueue ClusterQueues need the Topology on the manager (pr-21153, fixes issue-21152)

A ClusterQueue with a MultiKueue AdmissionCheck and a TAS flavor whose Topology is missing on the manager reported `Active=True` with reason `Ready`. But the scheduler skipped the ClusterQueue in each snapshot (`TASUsageNotSynced`), so its Workloads stayed pending[^pr-21153].

Now `isTASViolated` has no MultiKueue exception. It returns true when TAS is on, the ClusterQueue has TAS flavors, and the TAS cache is not initialized. Thus such a ClusterQueue reports `TopologyNotFound` and becomes active when the Topology exists[^pkg-cache-scheduler-clusterqueue.go-istasviolated-354e]. The fix is in v0.21.2 (#21165) and v0.20.11 (#21166)[^CHANGELOG-CHANGELOG-0.21.md-354e][^CHANGELOG-CHANGELOG-0.20.md-354e].

## Known limitation: Pods created while TAS was off never start (issue-20340)

The Pod webhook adds the `kueue.x-k8s.io/topology` scheduling gate only when the `TopologyAwareScheduling` gate is on. When TAS admits the Workload later, `podset.FromAssignment` adds the topology gate to the `PodSetInfo` for each PodSet with a `TopologyAssignment`[^pkg-podset-podset.go-fromassignment-354e]. The Pod integration then merges this info into the existing Pod (`prepare`). `prepare` removes only the CapacityBuffer gate, because Kubernetes forbids a new scheduling gate on an existing Pod[^pkg-controller-jobs-pod-pod_controller.go-prepare-354e]. The API server rejects the update with `only deletion is allowed, but found new scheduling gate 'kueue.x-k8s.io/topology'`[^issue-20340].

The Pod stays `SchedulingGated` and the Workload keeps its quota. With `waitForPodsReady`, Kueue evicts it with `PodsReadyTimeout`, admits it again, and the patch fails again. The reporter saw this in production when Pods were created during a rolling restart, while an old replica with TAS off served the webhook. Jobs are not affected, because their Pods come from the updated template. Work-around: delete such Pods, so that their owner creates them again with both gates[^issue-20340]. [PR #20756](https://github.com/kubernetes-sigs/kueue/pull/20756) proposes a fix.

## Known limitation: elastic jobs that start at zero replicas ignore the topology (issue-20396)

With `ElasticJobsViaWorkloadSlicesWithTAS`, TAS skips a PodSet with count 0. Thus the first slice of such a job has no `TopologyAssignment`. `podset.FromAssignment` then adds no topology gate to the template[^pkg-podset-podset.go-fromassignment-354e]. On a scale-up, Kueue admits a replacement slice with a real assignment, but it does not inject PodSet info into a running job again. The new Pods have no topology gate, so the topology ungater does not place them. kube-scheduler puts them anywhere in the flavor[^issue-20396].

The TAS accounting follows the assignment while the Pods run elsewhere. Another TAS Workload can then be pinned to a node that is really full, and stay `Pending`. A job that starts at count 1 works. Typical cases are RayJob or RayCluster worker groups with `minReplicas: 0`[^issue-20396]. [PR #20397](https://github.com/kubernetes-sigs/kueue/pull/20397) proposes a fix.

## Related pages

- [dra](dra.md) — per-node device feasibility runs inside TAS.
- [scheduler-internals](scheduler-internals.md)
- [resource-flavor](resource-flavor.md) — opts a flavor into TAS.
- [workload](workload.md) — where topology annotations live per PodSet.
- [admission](admission.md) — where topology assignments are computed.
- [preemption](preemption.md) — TAS-aware preemption.
- [elastic-jobs](elastic-jobs.md) — interaction with dynamic resizing.
- [configurable-preemptions](configurable-preemptions.md) — `QuotaFeasibleAndInsufficientTopology` trigger and overlapping-flavor candidates.
- [integration-leaderworkerset](integration-leaderworkerset.md) — grouped and sliced PodSets.
- [gang-scheduling](gang-scheduling.md) — virtual gang PodGroups for the WAS deep integration.

[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^pkg-controller-tas-topology_ungater.go]: [`pkg/controller/tas/topology_ungater.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/tas/topology_ungater.go)
[^pr-13622]: [PR #13622](https://github.com/kubernetes-sigs/kueue/pull/13622)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-16630]: [PR #16630](https://github.com/kubernetes-sigs/kueue/pull/16630)
[^pr-17455]: [PR #17455](https://github.com/kubernetes-sigs/kueue/pull/17455)
[^issue-16624]: [issue #16624](https://github.com/kubernetes-sigs/kueue/issues/16624)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-cache-scheduler-tas_flavor_snapshot.go]: [`pkg/cache/scheduler/tas_flavor_snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_flavor_snapshot.go)
[^pkg-cache-scheduler-snapshot.go]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/snapshot.go)
[^pkg-cache-scheduler-tas_flavor.go]: [`pkg/cache/scheduler/tas_flavor.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_flavor.go)
[^pkg-cache-scheduler-clusterqueue_snapshot.go]: [`pkg/cache/scheduler/clusterqueue_snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue_snapshot.go)
[^pr-11210]: [PR #11210](https://github.com/kubernetes-sigs/kueue/pull/11210)
[^pr-16695]: [PR #16695](https://github.com/kubernetes-sigs/kueue/pull/16695)
[^pkg-scheduler-preemption-config-evaluator.go]: [`pkg/scheduler/preemption/config/evaluator.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/evaluator.go)
[^pr-16776]: [PR #16776](https://github.com/kubernetes-sigs/kueue/pull/16776)
[^pr-16740]: [PR #16740](https://github.com/kubernetes-sigs/kueue/pull/16740)
[^pr-14446]: [PR #14446](https://github.com/kubernetes-sigs/kueue/pull/14446)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-17167]: [PR #17167](https://github.com/kubernetes-sigs/kueue/pull/17167)
[^pr-16362]: [PR #16362](https://github.com/kubernetes-sigs/kueue/pull/16362)
[^pr-16347]: [PR #16347](https://github.com/kubernetes-sigs/kueue/pull/16347)
[^apis-kueue-v1beta2-topology_types.go]: [`apis/kueue/v1beta2/topology_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/topology_types.go)
[^pkg-util-tas-spreading.go]: [`pkg/util/tas/spreading.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/tas/spreading.go)
[^pkg-util-tas-spreading_validation.go]: [`pkg/util/tas/spreading_validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/tas/spreading_validation.go)
[^pkg-controller-jobframework-tas-tas_validation.go]: [`pkg/controller/jobframework/tas/tas_validation.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas_validation.go)
[^pkg-cache-scheduler-tas_spreading.go]: [`pkg/cache/scheduler/tas_spreading.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/tas_spreading.go)
[^pr-16578]: [PR #16578](https://github.com/kubernetes-sigs/kueue/pull/16578)
[^keps-13746-tas-topology-spreading-README.md]: [`keps/13746-tas-topology-spreading/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/13746-tas-topology-spreading/README.md)
[^pr-19963]: [PR #19963](https://github.com/kubernetes-sigs/kueue/pull/19963)
[^issue-19962]: [issue #19962](https://github.com/kubernetes-sigs/kueue/issues/19962)
[^pr-16421]: [PR #16421](https://github.com/kubernetes-sigs/kueue/pull/16421)
[^pr-16350]: [PR #16350](https://github.com/kubernetes-sigs/kueue/pull/16350)
[^pr-15640]: [PR #15640](https://github.com/kubernetes-sigs/kueue/pull/15640)
[^pr-16658]: [PR #16658](https://github.com/kubernetes-sigs/kueue/pull/16658)
[^pr-17052]: [PR #17052](https://github.com/kubernetes-sigs/kueue/pull/17052)
[^pr-16125]: [PR #16125](https://github.com/kubernetes-sigs/kueue/pull/16125)
[^pr-16601]: [PR #16601](https://github.com/kubernetes-sigs/kueue/pull/16601)
[^pr-17460]: [PR #17460](https://github.com/kubernetes-sigs/kueue/pull/17460)
[^pr-17797]: [PR #17797](https://github.com/kubernetes-sigs/kueue/pull/17797)
[^pr-16462]: [PR #16462](https://github.com/kubernetes-sigs/kueue/pull/16462)
[^pr-16468]: [PR #16468](https://github.com/kubernetes-sigs/kueue/pull/16468)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cache.go)
[^pr-15365]: [PR #15365](https://github.com/kubernetes-sigs/kueue/pull/15365)
[^pr-16788]: [PR #16788](https://github.com/kubernetes-sigs/kueue/pull/16788)
[^pr-17375]: [PR #17375](https://github.com/kubernetes-sigs/kueue/pull/17375)
[^pkg-scheduler-flavorassigner-assignment.go]: [`pkg/scheduler/flavorassigner/assignment.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/assignment.go)
[^pr-16771]: [PR #16771](https://github.com/kubernetes-sigs/kueue/pull/16771)
[^pr-17289]: [PR #17289](https://github.com/kubernetes-sigs/kueue/pull/17289)
[^pkg-controller-jobframework-tas-tas.go]: [`pkg/controller/jobframework/tas/tas.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/tas/tas.go)
[^pr-17689]: [PR #17689](https://github.com/kubernetes-sigs/kueue/pull/17689)
[^pr-17862]: [PR #17862](https://github.com/kubernetes-sigs/kueue/pull/17862)
[^pkg-controller-jobs-trainjob-trainjob_controller.go]: [`pkg/controller/jobs/trainjob/trainjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/trainjob/trainjob_controller.go)
[^pr-18982]: [PR #18982](https://github.com/kubernetes-sigs/kueue/pull/18982)
[^pr-17640]: [PR #17640](https://github.com/kubernetes-sigs/kueue/pull/17640)
[^pr-14443]: [PR #14443](https://github.com/kubernetes-sigs/kueue/pull/14443)
[^pr-17335]: [PR #17335](https://github.com/kubernetes-sigs/kueue/pull/17335)
[^pr-17048]: [PR #17048](https://github.com/kubernetes-sigs/kueue/pull/17048)
[^pr-17579]: [PR #17579](https://github.com/kubernetes-sigs/kueue/pull/17579)
[^pr-17398]: [PR #17398](https://github.com/kubernetes-sigs/kueue/pull/17398)
[^issue-10824]: [issue #10824](https://github.com/kubernetes-sigs/kueue/issues/10824)
[^pr-17081]: [PR #17081](https://github.com/kubernetes-sigs/kueue/pull/17081)
[^issue-17164]: [issue #17164](https://github.com/kubernetes-sigs/kueue/issues/17164)
[^pkg-resources-requests.go]: [`pkg/resources/requests.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/resources/requests.go)
[^pr-12728]: [PR #12728](https://github.com/kubernetes-sigs/kueue/pull/12728)
[^pkg-webhooks-workload_webhook.go]: [`pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/webhooks/workload_webhook.go)
[^pr-13108]: [PR #13108](https://github.com/kubernetes-sigs/kueue/pull/13108)
[^pr-15111]: [PR #15111](https://github.com/kubernetes-sigs/kueue/pull/15111)
[^pr-16625]: [PR #16625](https://github.com/kubernetes-sigs/kueue/pull/16625)
[^pr-16839]: [PR #16839](https://github.com/kubernetes-sigs/kueue/pull/16839)
[^pr-13555]: [PR #13555](https://github.com/kubernetes-sigs/kueue/pull/13555)
[^pr-17581]: [PR #17581](https://github.com/kubernetes-sigs/kueue/pull/17581)
[^pkg-controller-tas-pod_usage_controller.go]: [`pkg/controller/tas/pod_usage_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/tas/pod_usage_controller.go)
[^pkg-cache-scheduler-simulator-interface.go]: [`pkg/cache/scheduler/simulator/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/simulator/interface.go)
[^pr-17527]: [PR #17527](https://github.com/kubernetes-sigs/kueue/pull/17527)
[^pr-16483]: [PR #16483](https://github.com/kubernetes-sigs/kueue/pull/16483)
[^pr-17397]: [PR #17397](https://github.com/kubernetes-sigs/kueue/pull/17397)
[^pkg-scheduler-assignment-was-was_planner.go]: [`pkg/scheduler/assignment/was/was_planner.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/assignment/was/was_planner.go)
[^pr-17183]: [PR #17183](https://github.com/kubernetes-sigs/kueue/pull/17183)
[^pkg-cache-scheduler-was-simulator_factory.go]: [`pkg/cache/scheduler/was/simulator_factory.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/was/simulator_factory.go)
[^pr-17419]: [PR #17419](https://github.com/kubernetes-sigs/kueue/pull/17419)
[^pr-17678]: [PR #17678](https://github.com/kubernetes-sigs/kueue/pull/17678)
[^pkg-cache-scheduler-was-virtual_podgroups.go]: [`pkg/cache/scheduler/was/virtual_podgroups.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/was/virtual_podgroups.go)
[^pr-16801]: [PR #16801](https://github.com/kubernetes-sigs/kueue/pull/16801)
[^pr-16688]: [PR #16688](https://github.com/kubernetes-sigs/kueue/pull/16688)
[^pr-16847]: [PR #16847](https://github.com/kubernetes-sigs/kueue/pull/16847)
[^pr-16904]: [PR #16904](https://github.com/kubernetes-sigs/kueue/pull/16904)
[^pr-17605]: [PR #17605](https://github.com/kubernetes-sigs/kueue/pull/17605)
[^pr-16753]: [PR #16753](https://github.com/kubernetes-sigs/kueue/pull/16753)
[^pr-18516]: [PR #18516](https://github.com/kubernetes-sigs/kueue/pull/18516)
[^pr-18215]: [PR #18215](https://github.com/kubernetes-sigs/kueue/pull/18215)
[^pr-18454]: [PR #18454](https://github.com/kubernetes-sigs/kueue/pull/18454)
[^issue-18438]: [issue #18438](https://github.com/kubernetes-sigs/kueue/issues/18438)
[^issue-18453]: [issue #18453](https://github.com/kubernetes-sigs/kueue/issues/18453)
[^pr-18500]: [PR #18500](https://github.com/kubernetes-sigs/kueue/pull/18500)
[^pr-18501]: [PR #18501](https://github.com/kubernetes-sigs/kueue/pull/18501)
[^pr-18543]: [PR #18543](https://github.com/kubernetes-sigs/kueue/pull/18543)
[^pr-18123]: [PR #18123](https://github.com/kubernetes-sigs/kueue/pull/18123)
[^pr-18118]: [PR #18118](https://github.com/kubernetes-sigs/kueue/pull/18118)
[^pr-18598]: [PR #18598](https://github.com/kubernetes-sigs/kueue/pull/18598)
[^pr-18746]: [PR #18746](https://github.com/kubernetes-sigs/kueue/pull/18746)
[^pr-18503]: [PR #18503](https://github.com/kubernetes-sigs/kueue/pull/18503)
[^pr-18600]: [PR #18600](https://github.com/kubernetes-sigs/kueue/pull/18600)
[^pr-18568]: [PR #18568](https://github.com/kubernetes-sigs/kueue/pull/18568)
[^pr-18613]: [PR #18613](https://github.com/kubernetes-sigs/kueue/pull/18613)
[^pr-18569]: [PR #18569](https://github.com/kubernetes-sigs/kueue/pull/18569)
[^pr-18868]: [PR #18868](https://github.com/kubernetes-sigs/kueue/pull/18868)
[^pr-18193]: [PR #18193](https://github.com/kubernetes-sigs/kueue/pull/18193)
[^pr-19187]: [PR #19187](https://github.com/kubernetes-sigs/kueue/pull/19187)
[^pr-20392]: [PR #20392](https://github.com/kubernetes-sigs/kueue/pull/20392)
[^pr-20547]: [PR #20547](https://github.com/kubernetes-sigs/kueue/pull/20547)
[^pr-20539]: [PR #20539](https://github.com/kubernetes-sigs/kueue/pull/20539)
[^pr-20541]: [PR #20541](https://github.com/kubernetes-sigs/kueue/pull/20541)
[^pr-20405]: [PR #20405](https://github.com/kubernetes-sigs/kueue/pull/20405)
[^pr-20580]: [PR #20580](https://github.com/kubernetes-sigs/kueue/pull/20580)
[^pr-20589]: [PR #20589](https://github.com/kubernetes-sigs/kueue/pull/20589)
[^pr-20699]: [PR #20699](https://github.com/kubernetes-sigs/kueue/pull/20699)
[^pr-20708]: [PR #20708](https://github.com/kubernetes-sigs/kueue/pull/20708)
[^pr-20717]: [PR #20717](https://github.com/kubernetes-sigs/kueue/pull/20717)
[^pr-20716]: [PR #20716](https://github.com/kubernetes-sigs/kueue/pull/20716)
[^issue-20705]: [issue #20705](https://github.com/kubernetes-sigs/kueue/issues/20705)
[^pr-20591]: [PR #20591](https://github.com/kubernetes-sigs/kueue/pull/20591)
[^pr-20592]: [PR #20592](https://github.com/kubernetes-sigs/kueue/pull/20592)
[^apis-kueue-v1beta2-topology_types.go-272f]: [`apis/kueue/v1beta2/topology_types.go` at 272f3f31d](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/topology_types.go#L122)
[^pkg-features-kube_features.go-272f]: [`pkg/features/kube_features.go` at 272f3f31d](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-cache-scheduler-native_node_evaluator.go]: [`pkg/cache/scheduler/native_node_evaluator.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/native_node_evaluator.go#L56)
[^pkg-cache-scheduler-tas_nodes_cache.go]: [`pkg/cache/scheduler/tas_nodes_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_nodes_cache.go#L62)
[^pr-19152]: [PR #19152](https://github.com/kubernetes-sigs/kueue/pull/19152)
[^pr-19877]: [PR #19877](https://github.com/kubernetes-sigs/kueue/pull/19877)
[^pr-19154]: [PR #19154](https://github.com/kubernetes-sigs/kueue/pull/19154)
[^pr-17679]: [PR #17679](https://github.com/kubernetes-sigs/kueue/pull/17679)
[^pr-17680]: [PR #17680](https://github.com/kubernetes-sigs/kueue/pull/17680)
[^pr-17681]: [PR #17681](https://github.com/kubernetes-sigs/kueue/pull/17681)
[^pr-17809]: [PR #17809](https://github.com/kubernetes-sigs/kueue/pull/17809)
[^pr-15263]: [PR #15263](https://github.com/kubernetes-sigs/kueue/pull/15263)
[^pr-20870]: [PR #20870](https://github.com/kubernetes-sigs/kueue/pull/20870)
[^pkg-util-waitforpodsready-waitforpodsready.go]: [`pkg/util/waitforpodsready/waitforpodsready.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/util/waitforpodsready/waitforpodsready.go)
[^pr-20355]: [PR #20355](https://github.com/kubernetes-sigs/kueue/pull/20355)
[^pr-20656]: [PR #20656](https://github.com/kubernetes-sigs/kueue/pull/20656)
[^pr-20878]: [PR #20878](https://github.com/kubernetes-sigs/kueue/pull/20878)
[^pr-20890]: [PR #20890](https://github.com/kubernetes-sigs/kueue/pull/20890)
[^issue-20886]: [Issue #20886](https://github.com/kubernetes-sigs/kueue/issues/20886)
[^issue-20887]: [Issue #20887](https://github.com/kubernetes-sigs/kueue/issues/20887)
[^pkg-cache-scheduler-snapshot.go-68f4]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/snapshot.go#L465-L480)
[^pkg-cache-scheduler-tas_nodes_cache.go-68f4]: [`pkg/cache/scheduler/tas_nodes_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_nodes_cache.go#L31-L171)
[^pkg-cache-scheduler-tas_flavor.go-68f4]: [`pkg/cache/scheduler/tas_flavor.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_flavor.go#L218-L263)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-68f4]: [`pkg/cache/scheduler/tas_flavor_snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/tas_flavor_snapshot.go#L2445-L2684)
[^issue-21120]: [Issue #21120](https://github.com/kubernetes-sigs/kueue/issues/21120)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-findleader]: [`pkg/cache/scheduler/tas_flavor_snapshot.go#L1370`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_flavor_snapshot.go#L1370)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-groupsize]: [`pkg/cache/scheduler/tas_flavor_snapshot.go#L1031-L1045`](https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/cache/scheduler/tas_flavor_snapshot.go#L1031-L1045)
[^pr-21157]: [PR #21157](https://github.com/kubernetes-sigs/kueue/pull/21157)
[^pkg-controller-jobframework-tas-tas_validation.go-grouping]: [`pkg/controller/jobframework/tas/tas_validation.go#L260`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/tas/tas_validation.go#L260)
[^pr-15575]: [PR #15575](https://github.com/kubernetes-sigs/kueue/pull/15575)
[^issue-14304]: [Issue #14304](https://github.com/kubernetes-sigs/kueue/issues/14304)
[^pr-16339]: [PR #16339](https://github.com/kubernetes-sigs/kueue/pull/16339)
[^pr-20740]: [PR #20740](https://github.com/kubernetes-sigs/kueue/pull/20740)
[^issue-20299]: [Issue #20299](https://github.com/kubernetes-sigs/kueue/issues/20299)
[^pr-19237]: [PR #19237](https://github.com/kubernetes-sigs/kueue/pull/19237)
[^pkg-util-tas-node.go-a3b8]: [`pkg/util/tas/node.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/tas/node.go#L23-L38)
[^pkg-controller-tas-node_controller.go-a3b8]: [`pkg/controller/tas/node_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/node_controller.go#L150-L170)
[^pkg-controller-tas-node_controller.go-podhandler-a3b8]: [`pkg/controller/tas/node_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/node_controller.go#L808-L828)
[^pkg-controller-tas-indexer-indexer.go-a3b8]: [`pkg/controller/tas/indexer/indexer.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/indexer/indexer.go#L81-L87)
[^pkg-cache-scheduler-tas_residual_pods.go-a3b8]: [`pkg/cache/scheduler/tas_residual_pods.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_residual_pods.go)
[^pkg-cache-scheduler-tas_non_tas_pod_cache.go-a3b8]: [`pkg/cache/scheduler/tas_non_tas_pod_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_non_tas_pod_cache.go#L338-L392)
[^pkg-cache-scheduler-snapshot.go-residual-a3b8]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L735-L770)
[^pkg-scheduler-scheduler.go-deferredfit-a3b8]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L677-L712)
[^pkg-cache-queue-cluster_queue.go-preemptor-a3b8]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/cluster_queue.go#L552-L568)
[^pkg-controller-tas-topology_ungater.go-shrink-a3b8]: [`pkg/controller/tas/topology_ungater.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/topology_ungater.go#L343-L524)
[^pkg-features-kube_features.go-a3b8]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1452-L1454)
[^pkg-util-tas-tas.go-istas-a3b8]: [`pkg/util/tas/tas.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/util/tas/tas.go#L98-L106)
[^issue-20964]: [Issue #20964](https://github.com/kubernetes-sigs/kueue/issues/20964)
[^issue-20964-gola]: [Issue #20964, maintainer comment](https://github.com/kubernetes-sigs/kueue/issues/20964#issuecomment-7650822824)
[^pr-21027]: [PR #21027](https://github.com/kubernetes-sigs/kueue/pull/21027)
[^pr-21029]: [PR #21029](https://github.com/kubernetes-sigs/kueue/pull/21029)
[^pr-20976]: [PR #20976](https://github.com/kubernetes-sigs/kueue/pull/20976)
[^pkg-cache-scheduler-tas_nodes_cache.go-a3b8]: [`pkg/cache/scheduler/tas_nodes_cache.go` (`sync`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_nodes_cache.go#L92-L115)
[^pkg-cache-scheduler-snapshot.go-setuptas-a3b8]: [`pkg/cache/scheduler/snapshot.go` (`setupTAS`, `needsSimulator`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L479-L550)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-sorted-a3b8]: [`pkg/cache/scheduler/tas_flavor_snapshot.go` (`sortedDomains`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_flavor_snapshot.go#L3016-L3070)
[^pkg-controller-tas-node_controller.go-health-a3b8]: [`pkg/controller/tas/node_controller.go` (`getWorkloadStatus`, `checkPodsOnNode`)](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/node_controller.go#L385-L483)
[^CHANGELOG-CHANGELOG-0.20.md-a3b8]: [`CHANGELOG/CHANGELOG-0.20.md` at a3b839e52](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md-a3b8]: [`CHANGELOG/CHANGELOG-0.19.md` at a3b839e52](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md)
[^pr-20675]: [PR #20675](https://github.com/kubernetes-sigs/kueue/pull/20675)
[^pr-20416]: [PR #20416](https://github.com/kubernetes-sigs/kueue/pull/20416)
[^issue-20415]: [Issue #20415](https://github.com/kubernetes-sigs/kueue/issues/20415)
[^pr-21412]: [PR #21412](https://github.com/kubernetes-sigs/kueue/pull/21412)
[^pr-21413]: [PR #21413](https://github.com/kubernetes-sigs/kueue/pull/21413)
[^pkg-scheduler-flavorassigner-flavorassigner.go-assigntopology-354e]: [`pkg/scheduler/flavorassigner/flavorassigner.go` (`AssignTopology`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/flavorassigner/flavorassigner.go#L606-L663)
[^pkg-scheduler-assignment-was-was_planner.go-354e]: [`pkg/scheduler/assignment/was/was_planner.go` (`simulateWorkloadPlacement`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/assignment/was/was_planner.go#L121-L148)
[^pkg-scheduler-scheduler.go-blockpreempt-354e]: [`pkg/scheduler/scheduler.go` (`blockPreempt`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L668-L693)
[^pkg-scheduler-scheduler.go-blockpreempt-2e8a]: [`pkg/scheduler/scheduler.go` (`blockPreempt`)](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/pkg/scheduler/scheduler.go#L668-L683)
[^pkg-scheduler-flavorassigner-assignment.go-blockedreason-354e]: [`pkg/scheduler/flavorassigner/assignment.go` (`RecordPreemptionReason`, `BlockedPreemptionReason`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/flavorassigner/assignment.go#L446-L463)
[^pr-15219]: [PR #15219](https://github.com/kubernetes-sigs/kueue/pull/15219)
[^pkg-workload-workload.go-tasusage-354e]: [`pkg/workload/workload.go` (`TASUsage`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/workload.go#L649-L670)
[^pr-17515]: [PR #17515](https://github.com/kubernetes-sigs/kueue/pull/17515)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-groupanchor-354e]: [`pkg/cache/scheduler/tas_flavor_snapshot.go` (`groupDomainsOnHealthyNodes`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_flavor_snapshot.go#L1271-L1300)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-requiredreplacement-354e]: [`pkg/cache/scheduler/tas_flavor_snapshot.go` (`requiredReplacementDomain`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_flavor_snapshot.go#L1616-L1671)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-findreplacement-354e]: [`pkg/cache/scheduler/tas_flavor_snapshot.go` (`findReplacementAssignment`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_flavor_snapshot.go#L1404-L1423)
[^pr-21178]: [PR #21178](https://github.com/kubernetes-sigs/kueue/pull/21178)
[^pkg-cache-scheduler-tas_balanced_placement.go-prune-354e]: [`pkg/cache/scheduler/tas_balanced_placement.go` (`pruneDomainsBelowThreshold`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/tas_balanced_placement.go#L401-L422)
[^CHANGELOG-CHANGELOG-0.21.md-354e]: [`CHANGELOG/CHANGELOG-0.21.md` (v0.21.2)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.21.md)
[^CHANGELOG-CHANGELOG-0.20.md-354e]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.11)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/CHANGELOG/CHANGELOG-0.20.md)
[^pr-19570]: [PR #19570](https://github.com/kubernetes-sigs/kueue/pull/19570)
[^pkg-cache-scheduler-clusterqueue.go-capacitybuffer-354e]: [`pkg/cache/scheduler/clusterqueue.go` (`capacityBufferAdmissionChecks`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L505-L521)
[^pkg-cache-scheduler-clusterqueue.go-delayflavors-354e]: [`pkg/cache/scheduler/clusterqueue.go` (`flavorsWithProvReqAdmissionCheck`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L966-L984)
[^pr-21153]: [PR #21153](https://github.com/kubernetes-sigs/kueue/pull/21153)
[^pkg-cache-scheduler-clusterqueue.go-istasviolated-354e]: [`pkg/cache/scheduler/clusterqueue.go` (`isTASViolated`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L452-L460)
[^issue-20340]: [Issue #20340](https://github.com/kubernetes-sigs/kueue/issues/20340)
[^pkg-podset-podset.go-fromassignment-354e]: [`pkg/podset/podset.go` (`FromAssignment`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/podset/podset.go#L74-L82)
[^pkg-controller-jobs-pod-pod_controller.go-prepare-354e]: [`pkg/controller/jobs/pod/pod_controller.go` (`prepare`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/pod/pod_controller.go#L1988-L1995)
[^issue-20396]: [Issue #20396](https://github.com/kubernetes-sigs/kueue/issues/20396)
