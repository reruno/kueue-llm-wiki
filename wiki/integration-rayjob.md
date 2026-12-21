---
type: Integration
title: "Integration: RayJob and RayCluster"
description: "KubeRay's RayJob and RayCluster each have their own Kueue integration. RayCluster is a long-lived cluster you submit Ray jobs into; RayJob bundles a cluster with a job entrypoint. Kueue accounts for the head pod, the worker groups, and (for RayJob) a short-lived submitter Pod."
tags: [integrations]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16870
    resource: https://github.com/kubernetes-sigs/kueue/pull/16870
  - id: pr-16882
    resource: https://github.com/kubernetes-sigs/kueue/pull/16882
  - id: pr-16897
    resource: https://github.com/kubernetes-sigs/kueue/pull/16897
  - id: pr-16908
    resource: https://github.com/kubernetes-sigs/kueue/pull/16908
  - id: pr-16915
    resource: https://github.com/kubernetes-sigs/kueue/pull/16915
  - id: pr-17060
    resource: https://github.com/kubernetes-sigs/kueue/pull/17060
  - id: pr-17097
    resource: https://github.com/kubernetes-sigs/kueue/pull/17097
  - id: pr-13244
    resource: https://github.com/kubernetes-sigs/kueue/pull/13244
  - id: pr-13996
    resource: https://github.com/kubernetes-sigs/kueue/pull/13996
  - id: pr-14036
    resource: https://github.com/kubernetes-sigs/kueue/pull/14036
  - id: pr-16853
    resource: https://github.com/kubernetes-sigs/kueue/pull/16853
  - id: pr-16854
    resource: https://github.com/kubernetes-sigs/kueue/pull/16854
  - id: pr-16884
    resource: https://github.com/kubernetes-sigs/kueue/pull/16884
  - id: pr-17366
    resource: https://github.com/kubernetes-sigs/kueue/pull/17366
  - id: pr-17367
    resource: https://github.com/kubernetes-sigs/kueue/pull/17367
  - id: pr-17205
    resource: https://github.com/kubernetes-sigs/kueue/pull/17205
  - id: pr-16259
    resource: https://github.com/kubernetes-sigs/kueue/pull/16259
  - id: pr-17466
    resource: https://github.com/kubernetes-sigs/kueue/pull/17466
  - id: pr-17464
    resource: https://github.com/kubernetes-sigs/kueue/pull/17464
  - id: pr-17513
    resource: https://github.com/kubernetes-sigs/kueue/pull/17513
  - id: pkg-controller-jobs-raycluster-common.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/common.go
  - id: pkg-controller-jobs-rayservice-rayservice_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayservice/rayservice_multikueue_adapter.go
  - id: pkg-controller-jobs-ray-ray_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/ray/ray_multikueue_adapter.go
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-controller-jobs-rayservice-rayservice_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayservice/rayservice_controller.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-17591
    resource: https://github.com/kubernetes-sigs/kueue/pull/17591
  - id: pr-17603
    resource: https://github.com/kubernetes-sigs/kueue/pull/17603
  - id: pr-17604
    resource: https://github.com/kubernetes-sigs/kueue/pull/17604
  - id: pr-17643
    resource: https://github.com/kubernetes-sigs/kueue/pull/17643
  - id: pkg-controller-jobs-raycluster-raycluster_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/raycluster_controller.go
  - id: pkg-controller-jobs-rayjob-rayjob_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-18568
    resource: https://github.com/kubernetes-sigs/kueue/pull/18568
  - id: pr-18613
    resource: https://github.com/kubernetes-sigs/kueue/pull/18613
  - id: issue-18566
    resource: https://github.com/kubernetes-sigs/kueue/issues/18566
  - id: pr-18038
    resource: https://github.com/kubernetes-sigs/kueue/pull/18038
  - id: pr-11260
    resource: https://github.com/kubernetes-sigs/kueue/pull/11260
  - id: pr-16055
    resource: https://github.com/kubernetes-sigs/kueue/pull/16055
  - id: pr-16067
    resource: https://github.com/kubernetes-sigs/kueue/pull/16067
  - id: pr-16089
    resource: https://github.com/kubernetes-sigs/kueue/pull/16089
  - id: pr-16071
    resource: https://github.com/kubernetes-sigs/kueue/pull/16071
  - id: pr-13114
    resource: https://github.com/kubernetes-sigs/kueue/pull/13114
  - id: pr-16209
    resource: https://github.com/kubernetes-sigs/kueue/pull/16209
  - id: pr-16242
    resource: https://github.com/kubernetes-sigs/kueue/pull/16242
  - id: pr-16289
    resource: https://github.com/kubernetes-sigs/kueue/pull/16289
  - id: pr-15840
    resource: https://github.com/kubernetes-sigs/kueue/pull/15840
  - id: pr-16315
    resource: https://github.com/kubernetes-sigs/kueue/pull/16315
  - id: pr-16042
    resource: https://github.com/kubernetes-sigs/kueue/pull/16042
  - id: pkg-controller-jobs-rayservice-rayservice_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayservice/rayservice_webhook.go
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/go.mod
  - id: issue-18504
    resource: https://github.com/kubernetes-sigs/kueue/issues/18504
  - id: pr-20895
    resource: https://github.com/kubernetes-sigs/kueue/pull/20895
  - id: pkg-controller-jobs-rayjob-rayjob_webhook.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/rayjob/rayjob_webhook.go
  - id: pr-12405
    resource: https://github.com/kubernetes-sigs/kueue/pull/12405
  - id: pr-16094
    resource: https://github.com/kubernetes-sigs/kueue/pull/16094
  - id: issue-20995
    resource: https://github.com/kubernetes-sigs/kueue/issues/20995
  - id: pkg-controller-jobs-raycluster-common.go-autoscaler
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/raycluster/common.go#L129
  - id: pkg-controller-jobs-rayservice-rayservice_webhook.go-upgrade
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayservice/rayservice_webhook.go#L181
  - id: pkg-controller-jobs-raycluster-common.go-restore
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/raycluster/common.go#L400
  - id: pr-12454
    resource: https://github.com/kubernetes-sigs/kueue/pull/12454
  - id: pr-12778
    resource: https://github.com/kubernetes-sigs/kueue/pull/12778
  - id: pr-13415
    resource: https://github.com/kubernetes-sigs/kueue/pull/13415
  - id: pkg-controller-jobs-rayjob-rayjob_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayjob/rayjob_controller.go#L231
  - id: pkg-controller-jobs-rayservice-rayservice_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayservice/rayservice_controller.go#L130
  - id: pkg-features-kube_features.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1474
  - id: pr-19099
    resource: https://github.com/kubernetes-sigs/kueue/pull/19099
  - id: site-content-en-docs-tasks-run-rayclusters.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/site/content/en/docs/tasks/run/rayclusters.md#L89-L123
  - id: issue-21092
    resource: https://github.com/kubernetes-sigs/kueue/issues/21092
  - id: pkg-controller-jobs-raycluster-common.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/raycluster/common.go
  - id: pkg-features-kube_features.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1582-L1585
  - id: pkg-controller-jobframework-tas-tas_validation.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/tas/tas_validation.go#L502
  - id: pkg-controller-jobs-rayjob-rayjob_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/rayjob/rayjob_controller.go#L63
  - id: pr-21198
    resource: https://github.com/kubernetes-sigs/kueue/pull/21198
  - id: pr-20212
    resource: https://github.com/kubernetes-sigs/kueue/pull/20212
  - id: pkg-controller-jobs-rayservice-rayservice_controller.go-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobs/rayservice/rayservice_controller.go#L90-L95
  - id: pkg-features-kube_features.go-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1153
  - id: pr-21041
    resource: https://github.com/kubernetes-sigs/kueue/pull/21041
  - id: apis-kueue-v1beta2-workload_types.go-podsetref-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go#L326-L328
  - id: pkg-controller-jobs-raycluster-common.go-names-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/raycluster/common.go#L459-L468
  - id: pr-20946
    resource: https://github.com/kubernetes-sigs/kueue/pull/20946
  - id: pr-20946-c7741121965
    resource: https://github.com/kubernetes-sigs/kueue/pull/20946#issuecomment-7741121965
  - id: pr-21097
    resource: https://github.com/kubernetes-sigs/kueue/pull/21097
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "2d1f9f681f8c8a7885b485c7655e7d7224f7beca"
---

# Integration: RayJob and RayCluster

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-rayjob-rayjob_controller.go][^pkg-controller-jobs-raycluster-raycluster_controller.go][^pkg-controller-jobs-raycluster-common.go][^pkg-controller-jobs-rayservice-rayservice_controller.go]

All links are at commit `272f3f31`.

| Item | Code |
| :--- | :--- |
| Packages | `pkg/controller/jobs/rayjob`, `pkg/controller/jobs/raycluster` (with the shared `common.go`), `pkg/controller/jobs/rayservice`, and `pkg/controller/jobs/ray` (shared MultiKueue adapter) |
| Framework names | `ray.io/rayjob`, `ray.io/raycluster`, `ray.io/rayservice` |
| Feature gate | None for the integrations. RayService suspend uses `KubeRayServiceUsingTopLevelSuspend` (Beta, on). RayCluster PodsReady uses `RayClusterHeadPodReady` (Beta, on). |
| Interfaces | RayJob: `GenericJob`, `JobWithManagedBy`, `JobWithSkip`, `JobWithCustomAnnotations`, `ElasticWorkloadNameProvider`, `JobWithCustomEquivalenceOptions`, `JobWithPartialPreemption` ([`rayjob_controller.go:95`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L95)). RayCluster and RayService have similar lists ([`raycluster_controller.go:82`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/raycluster_controller.go#L82), [`rayservice_controller.go:90`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayservice/rayservice_controller.go#L90)). |
| PodSets | [`BuildPodSets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/common.go#L103): PodSet `head` (count 1), then one PodSet for each worker group, named after `groupName`, with count [`effectiveWorkerCount`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/common.go#L86). The head PodSet also counts the autoscaler sidecar (in-tree autoscaling), the history-server collector, and the Redis cleanup Job (GCS fault tolerance). |
| RayJob extras | In `K8sJobMode`, a last PodSet `submitter` (count 1). In `SidecarMode`, a submitter container is added to the head PodSet ([`addSubmitterPodSet`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L302)). A RayJob with `clusterSelector` is skipped ([`rayjob_controller.go:128`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L128)). |
| Suspend | RayJob and RayCluster: `spec.suspend` ([`rayjob_controller.go:115`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L115), [`raycluster_controller.go:95`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/raycluster_controller.go#L95)). RayService: `spec.suspend`, or `spec.rayClusterConfig.suspend` with the gate off ([`rayservice_controller.go:106`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayservice/rayservice_controller.go#L106)). |
| Resume | `RunWithPodSetsInfo` sets suspend to false and merges the PodSetInfos into the head and worker templates ([`RayJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L178), [`RayCluster`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/raycluster_controller.go#L131), [`RayService`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayservice/rayservice_controller.go#L163)). |
| Finished | RayJob: `jobDeploymentStatus` is terminal; success is `jobStatus: SUCCEEDED` ([`rayjob_controller.go:235`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L235)). RayCluster and RayService never finish by themselves. |
| On hold | RayJob `jobDeploymentStatus: ValidationFailed` ([`rayjob_controller.go:231`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go#L231)). |
| MultiKueue | One generic adapter for the three kinds ([`adapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/ray/ray_multikueue_adapter.go#L214)). |
| Elastic | RayCluster, RayJob and RayService support WorkloadSlices with `ElasticJobsViaWorkloadSlices` and the `kueue.x-k8s.io/elastic-job: "true"` annotation. Partial preemption (`PartialPreemption`, Alpha) is for worker groups only. |
| Dependency | `github.com/ray-project/kuberay/ray-operator` v1.8.0 in `go.mod`. |

## Shape

A RayCluster has `spec.headGroupSpec` and `spec.workerGroupSpecs[]`. A RayJob additionally has `spec.submitterPodTemplate`.

Kueue's RayCluster integration produces:

- One PodSet for the head.
- One PodSet per worker group. Its `count` is `effectiveWorkerCount`: `replicas` **clamped to `[minReplicas, maxReplicas]`**, multiplied by `numOfHosts` when `numOfHosts > 1` (see [Worker counts respect `minReplicas` and `maxReplicas`](#worker-counts-respect-minreplicas-and-maxreplicas)). **An absent `replicas` counts as `minReplicas`** (0 when that is unset too), matching the KubeRay CRD default (`+kubebuilder:default:=0`; KubeRay itself falls back to `minReplicas`, which defaults to 0). The helper is shared by `BuildPodSets`, `UpdatePodSets` and the MultiKueue elastic replica sync[^pkg-controller-jobs-raycluster-common.go]. **Correction (2026-10-21)**: this page said `count = replicas × minReplicas`. Before [PR #16897](https://github.com/kubernetes-sigs/kueue/pull/16897) an absent `replicas` counted as **1**, so an object built before API defaulting could yield a different PodSet count from the stored object. The fallback changed in v0.20.1 ([PR #16908](https://github.com/kubernetes-sigs/kueue/pull/16908)) and v0.19.8 ([PR #16915](https://github.com/kubernetes-sigs/kueue/pull/16915))[^pr-16897][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. Applying `minReplicas`/`maxReplicas` bounds to the count is now done by [PR #16884](https://github.com/kubernetes-sigs/kueue/pull/16884) (next section). **Correction (2026-10-21)**: this page listed it as open work.

The RayJob integration further accounts for the **submitter Pod** — a transient Pod that drives the job via the Ray client. "PodSets for RayJobs should account for submitter Job Pod" ([issue #1434](https://github.com/kubernetes-sigs/kueue/issues/1434)) tracked making that accounting explicit so the cluster's quota picture doesn't omit it.

**Worker-group cap.** Because each worker group becomes its own PodSet and the head reserves one PodSet, the number of worker groups is bounded by the [workload](workload.md) `spec.podSets` length limit. [PR #11388](https://github.com/kubernetes-sigs/kueue/pull/11388) raised that limit from 8 to **10**, so a RayCluster/RayJob/RayService can now declare up to **9 worker groups** (was 7). #12819 (v0.19.0) raised it again to **18**, so up to **17 worker groups** on main.

## RayJob must set `shutdownAfterJobFinishes`

The RayJob webhook validates a RayJob that has `rayClusterSpec` and no `clusterSelector`. If `spec.shutdownAfterJobFinishes` is `false`, it rejects the RayJob with `a kueue managed job should delete the cluster after finishing`. Kueue releases the quota when the RayJob finishes, so a RayCluster that stays would use resources that Kueue does not count. A RayJob with `clusterSelector` and no `rayClusterSpec` uses an existing cluster, and the webhook skips this check ([`rayjob_webhook.go:156`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/rayjob/rayjob_webhook.go#L142-L158))[^pkg-controller-jobs-rayjob-rayjob_webhook.go-68f4].

Because of this rule, a Kueue-managed RayJob cannot use KubeRay `spec.deletionStrategy.deletionRules`. KubeRay does not allow `deletionRules` together with `shutdownAfterJobFinishes: true`. KubeRay also requires `shutdownAfterJobFinishes: true` for a RayJob with `suspend: true`, and Kueue creates RayJobs suspended. Only the deprecated `onSuccess`/`onFailure` strategy is left. These KubeRay rules are from issue #18504 (KubeRay v1.7.1), not from the Kueue code[^issue-18504]. PR #20895 proposes to accept deletion rules in place of `shutdownAfterJobFinishes`[^pr-20895].

## Adding RayCluster support

RayCluster came later than RayJob ("Add support for RayCluster" — [issue #1272](https://github.com/kubernetes-sigs/kueue/issues/1272)). The integration posed questions about longer-lived Workloads whose underlying object doesn't naturally have a "finished" state.

## Suspend vs scheduling gates

RayCluster's native `spec.suspend` flag controls whether the Ray head and workers are created. Kueue toggles it. Dynamic scaling (adding worker replicas after admission) uses Pod scheduling gates per [elastic-jobs](elastic-jobs.md); "Kueue sometimes does not inject scheduling gates for elastic jobs" ([issue #10167](https://github.com/kubernetes-sigs/kueue/issues/10167)) and "RayCluster with elastic jobs via workload-slices support should support scheduling pending workload after freeing capacity on scale-down" ([issue #10170](https://github.com/kubernetes-sigs/kueue/issues/10170)) are the canonical elastic+Ray issues.

## Operational quirks

- **Status timeliness.** RayJob status updates lagged ([issue #1164](https://github.com/kubernetes-sigs/kueue/issues/1164)). Admitted RayJobs sometimes stayed pending when `manageJobsWithoutQueueName: true` was enabled ([issue #1568](https://github.com/kubernetes-sigs/kueue/issues/1568)).
- **Preempted RayJob resume.** "Preempted RayJob will not resume when resource reclaimed" ([issue #1146](https://github.com/kubernetes-sigs/kueue/issues/1146)) was an earlier bug; resuming Ray state after preemption is not trivial.
- **In-tree autoscaling.** "Flaky E2E: Kuberay Should run a rayjob with InTreeAutoscaling" ([issue #10438](https://github.com/kubernetes-sigs/kueue/issues/10438), [issue #10642](https://github.com/kubernetes-sigs/kueue/issues/10642)) — interaction with Ray's internal autoscaler is complex because it changes replica counts outside Kueue's direct control.
- **redis-cleanup Pods.** "Kueue does not remove the scheduling gate from Ray's redis-cleanup jobs" ([issue #8443](https://github.com/kubernetes-sigs/kueue/issues/8443)) — a post-termination Pod got left gated.

## Ray version pin (v0.18.0)

Kueue's e2e fixtures and the RayJob submitter image were bumped from **Ray 2.41.0 → 2.53.0** in [PR #10707](https://github.com/kubernetes-sigs/kueue/pull/10707) (cherry-picks [PR #10958](https://github.com/kubernetes-sigs/kueue/pull/10958) and [PR #10959](https://github.com/kubernetes-sigs/kueue/pull/10959)). The 2.41.0 line had a SIGABRT in the opencensus dependency (`ray-project/kuberay#4760`) that destabilized the Ray submitter Pod. 2.53.0 also requires that Kueue's TAS RayJob e2e bumps the head CPU and CQ quota — see the test bump in PR #10970. Operators upgrading to v0.18 should plan for this Ray version's resource baseline.

## RayJob `SidecarMode` submitter in the head PodSet (PR #12454)

In `SidecarMode`, KubeRay adds the submitter as a container of the head Pod, not as a separate Job. Before [PR #12454](https://github.com/kubernetes-sigs/kueue/pull/12454), Kueue added nothing for this container, so the head PodSet was smaller than the real head Pod[^pr-12454]. Now `addSidecarSubmitterToHeadPodSet` appends a container `ray-job-submitter` with `defaultSubmitterResources()` to the `head` PodSet. These values copy the KubeRay defaults: requests of 500m CPU and 200Mi memory, limits of 1 CPU and 1Gi memory. KubeRay ignores `submitterPodTemplate` in `SidecarMode`, so Kueue does not read it. `K8sJobMode` uses the same defaults for its separate `submitter` PodSet[^pkg-controller-jobs-rayjob-rayjob_controller.go-a3b8]. After an upgrade, a ClusterQueue without headroom for these resources can stop admitting such RayJobs (ACTION REQUIRED in the release note)[^pr-12454].

## RayService deletion with a Redis cleanup Job (`DeferRayServiceFinalizationForRedisCleanup`)

With KubeRay v1.6.2 or later, a deleted RayService stays with a `deletionTimestamp` under the KubeRay finalizer. With GCS fault tolerance, KubeRay then runs the Redis cleanup Job, a Kueue-managed child of the RayService. Before [PR #12778](https://github.com/kubernetes-sigs/kueue/pull/12778), the generic reconciler finalized the RayService Workload at once (`OwnerNotFound`). `shouldSuspendChildJob` then found no unfinished ancestor Workload and suspended the cleanup Job forever[^pr-12778].

History: PR #12778 made `RayService` implement `JobWithSkip`. `Skip` returned true when the gate `DeferRayServiceFinalizationForRedisCleanup` was on, the RayService had a `deletionTimestamp`, and GCS fault tolerance was on. While it was true, the reconciler did nothing, so the Workload stayed admitted and the cleanup Job ran in its quota[^pkg-controller-jobs-rayservice-rayservice_controller.go-a3b8]. The gate was Beta and on in 0.19, and Deprecated and off in 0.20 and 0.21. A code comment named [issue #12820](https://github.com/kubernetes-sigs/kueue/issues/12820) (a generic owner-deletion check in `FinishOrphanedWorkloads`) as the planned replacement[^pkg-features-kube_features.go-a3b8][^pkg-controller-jobs-rayservice-rayservice_controller.go-a3b8].

[PR #21198](https://github.com/kubernetes-sigs/kueue/pull/21198) removed the gate and the `Skip` method. On main, `RayService` does not implement `JobWithSkip`, and this workaround does not exist[^pkg-controller-jobs-rayservice-rayservice_controller.go-2d1f][^pr-21198].

## Redis cleanup Job accounting (GCS fault tolerance, v0.19)

When KubeRay **GCS fault tolerance** is enabled, KubeRay spawns a short-lived **Redis cleanup Job** during RayCluster teardown (to clear the cluster's data from the external Redis). Kueue built PodSets only from the head + worker groups, so the cleanup Job's requests were never reserved → quota **under**-accounting ([PR #11260](https://github.com/kubernetes-sigs/kueue/pull/11260), fixes [issue #10946](https://github.com/kubernetes-sigs/kueue/issues/10946)).

The fix **folds** the cleanup Job's requests into the **Ray head PodSet** using max-accounting, rather than adding a separate PodSet (which would have eaten one of the limited `MaxPodSets` slots (18 on main)). Details:

- The cleanup Job's requests are **hardcoded in KubeRay** at **200m CPU / 256Mi memory**; `accountForRedisCleanupInHeadPodSet` merges them into the head container via `MergeResourceListKeepMax` (so the head's reservation is `max(head, cleanup)`, not a sum).
- Not feature-gated. A Beta `KubeRayAccountForRedisCleanup` bailout gate was proposed in review but dropped before merge once the requests were folded into the head PodSet[^pr-11260][^pkg-controller-jobs-raycluster-common.go]. The accounting only applies when GCS fault tolerance is actually detected (`GcsFaultToleranceOptions != nil` or the annotation).
- `ExpectedPodSetsCount = len(workerGroupSpecs) + 1`; the PodSet count is **unchanged** because the cleanup is folded into the head. Applies to all three controllers — **RayCluster, RayJob, and RayService**.

## MultiKueue

RayJob, RayCluster and RayService each register a MultiKueue adapter from the shared `ray.NewMKAdapter`[^pkg-controller-jobs-rayjob-rayjob_controller.go-0d9e]; cross-cluster status mirroring is nontrivial because Ray's state space is large.

**RayService worker RBAC.** RayService has been MultiKueue-managed since v0.17.0, but the worker-cluster ClusterRole generated by `create-multikueue-kubeconfig.sh` originally omitted `rayservices` / `rayservices/status`, so a dispatched RayService failed at the API level on the worker. [PR #11400](https://github.com/kubernetes-sigs/kueue/pull/11400) adds those rules; hand-written worker ClusterRoles must include them. See [multikueue: RBAC: RayService on worker clusters](multikueue.md#rbac-rayservice-on-worker-clusters).

## TAS

Rank-based ordering within TAS for Ray worker groups is tracked ([issue #3716](https://github.com/kubernetes-sigs/kueue/issues/3716) — TAS: Implement e2e tests for RayJob with TAS).

## Removing the `queue-name` label is rejected

Removing `kueue.x-k8s.io/queue-name` from an **unsuspended** RayJob / RayCluster / RayService / SparkApplication used to be accepted. The job then stopped being managed by Kueue while its Pods kept running, and its resources stopped counting against quota — a straightforward quota leak that any job owner could trigger.

[PR #13293](https://github.com/kubernetes-sigs/kueue/pull/13293) (cherry-picks [PR #14666](https://github.com/kubernetes-sigs/kueue/pull/14666), [PR #14676](https://github.com/kubernetes-sigs/kueue/pull/14676)) rejects the removal in the validating webhook:

- from an **unsuspended** job, always;
- from a **suspended** job in a namespace that has a default LocalQueue (where the label would otherwise be re-defaulted inconsistently).

The `ValidateRayAndSparkJobUpdates` feature gate controls the check. It was Beta and on by default from v0.18. On main it is GA and locked to `true` since 0.21[^pkg-features-kube_features.go-0d9e]. Also covers [integration-spark](integration-spark.md).

## KubeRay v1.7.0

The bundled `github.com/ray-project/kuberay/ray-operator` dependency moved **v1.6.2 → v1.7.0** ([PR #14669](https://github.com/kubernetes-sigs/kueue/pull/14669)). `hack/make/deps.mk` derives both the e2e `KUBERAY_VERSION` and the generated `dep-crds/ray-operator` from this module version, so the operator and CRDs used by the KubeRay e2e suite move with it — no separate bump. No Kueue source changes were needed. `go mod tidy` dropped `github.com/hashicorp/golang-lru/v2` and `github.com/smallnest/chanx` from the indirect set.

v1.7.0 is the first KubeRay release shipping the top-level `RayService.Spec.Suspend` field and its `Suspending`/`Suspended` lifecycle (kuberay#4841), which the RayService upgrade-gating work depends on. At commit `272f3f31`, `go.mod` has **v1.8.0**[^go.mod].

## Elastic RayCluster specifics

- **MultiKueue + in-tree autoscaling is rejected at admission** ([PR #14061](https://github.com/kubernetes-sigs/kueue/pull/14061), [PR #13244](https://github.com/kubernetes-sigs/kueue/pull/13244)). The reason was a mismatch in autoscaler-sidecar accounting between manager and worker, which finished the Workload right after admission. Opt-in through `MultiKueueRayInTreeAutoscaling` (Alpha, off). On main, the gate depends on `MultiKueue` and `ElasticJobsViaWorkloadSlices` only[^pkg-features-kube_features.go-2d1f]. History: [PR #16470](https://github.com/kubernetes-sigs/kueue/pull/16470) added a dependency on `SkipChildJobSuspension`. [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212) removed it[^pr-20212]. See [multikueue: Elastic RayCluster with in-tree autoscaling](multikueue.md#elastic-raycluster-with-in-tree-autoscaling) and [elastic-jobs: MultiKueue rejects an autoscaling elastic RayCluster](elastic-jobs.md#multikueue-rejects-an-autoscaling-elastic-raycluster).
- **Non-elastic autoscaling error message** ([PR #13996](https://github.com/kubernetes-sigs/kueue/pull/13996)) now names the fix: enable `ElasticJobsViaWorkloadSlices` and set `kueue.x-k8s.io/elastic-job: "true"`. The text is built from the constants[^pr-13996].
- **Partial scale-up (Alpha)** — with `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` on and the `kueue.x-k8s.io/elastic-job-scale-up-strategy: partial` annotation set, `BuildPodSets` sets the `MinCount` of each worker PodSet to `effectiveWorkerCount` of the group. It does not need `minReplicas`. No effect with the gate off[^pkg-controller-jobs-raycluster-common.go-0d9e]. History: [PR #14909](https://github.com/kubernetes-sigs/kueue/pull/14909) added the feature with `MinCount` set from `minReplicas`. Later PRs changed it (see [Elastic partial scale-up and MultiKueue autoscaling](#elastic-partial-scale-up-and-multikueue-autoscaling)).

## Worker counts respect `minReplicas` and `maxReplicas`

KubeRay always runs at least `minReplicas` and at most `maxReplicas` Pods per worker group, whatever `replicas` says. Kueue used the raw `replicas`. When `replicas < minReplicas`, the worker PodSet was smaller than the real number of worker Pods, and the extra Pods stayed scheduling-gated until `replicas` was raised[^pr-16884].

Production trigger: on Ray 2.55.1 (autoscaler v2) with `minReplicas = maxReplicas = 2`, an allocation timeout (`RAY_AUTOSCALER_RECONCILE_ALLOCATE_STATUS_TIMEOUT_S`) makes the autoscaler terminate one Pod and set `replicas` to 1. KubeRay keeps 2 Pods because of the minimum, but Kueue shrank the PodSet to 1. A bug in that Ray version keeps the autoscaler from raising `replicas` back, so one Pod stayed gated forever, even after capacity freed up. Ray 2.46.0 (autoscaler v1) and 2.58.0 restore `replicas` and do not hit it[^pr-16884].

[PR #16884](https://github.com/kubernetes-sigs/kueue/pull/16884) makes `effectiveWorkerCount` clamp the count[^pkg-controller-jobs-raycluster-common.go]:

| `replicas` | Count used |
|---|---|
| nil, or below `minReplicas` (default 0) | `minReplicas` |
| above `maxReplicas` (default `MaxInt32`) | `maxReplicas` |
| otherwise | `replicas` |

The result is multiplied by `max(numOfHosts, 1)`. `BuildPodSets` (PodSet `count`, and `MinCount` for partial scale-up), `UpdatePodSets` (runtime counts read from a RayJob's or RayService's child RayCluster; a group with nil `replicas` is skipped there) and `WorkerGroupPodCounts` (MultiKueue runtime state) all use it. This makes Kueue independent of the Ray autoscaler version.

Releases: `main` (merged 2026-10-16), release-0.20 ([PR #17366](https://github.com/kubernetes-sigs/kueue/pull/17366)) and release-0.19 ([PR #17367](https://github.com/kubernetes-sigs/kueue/pull/17367)). Shipped in **v0.20.3** (#17366) and **v0.19.10** (#17367)[^pr-17366][^pr-17367][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Head-container validation

A Ray head Pod template with an empty `containers` list is allowed by the CRD schema but breaks Kueue: with `submissionMode: K8sJobMode` and no `submitterPodTemplate`, the default submitter template is built from the head Ray container image, indexing the head containers unchecked (webhook and reconciler panic). A controller-side guard (pr-16055) was **reverted** (pr-16089) in favour of admission validation: the shared `raycluster.ValidateCreate` helper now rejects RayCluster specs whose head Pod has no containers, and RayJob and RayService return those errors before topology validation can consume the spec[^pr-16055][^pr-16067][^pr-16089] (backports [PR #16084](https://github.com/kubernetes-sigs/kueue/pull/16084), [PR #16085](https://github.com/kubernetes-sigs/kueue/pull/16085), and reverts [PR #16106](https://github.com/kubernetes-sigs/kueue/pull/16106), [PR #16107](https://github.com/kubernetes-sigs/kueue/pull/16107)). Consequence: RayJobs created before the webhook validation existed are not protected by a controller fallback.

The RayCluster webhook now reuses the same shared `raycluster.ValidateCreate` used for the embedded `RayClusterSpec` in RayJob and RayService, so autoscaling validation, the maximum PodSet count and the reserved head group name are checked in one place; the actionable autoscaling error (which feature gate and annotation enable the supported configuration) is the same for all three. RayCluster-specific elastic-job validation stays in the RayCluster webhook as an additive check[^pr-16071]. `RestorePodSetsInfo` skips restoring (and logs at V(1) with the expected and actual counts)[^pkg-controller-jobs-raycluster-common.go-0d9e] when the job's pod set count differs from the Workload's, e.g. after a worker group is added to a running RayCluster[^pr-13114] (see [job-framework-interface: `RestorePodSetsInfo` takes a context](job-framework-interface.md#restorepodsetsinfo-takes-a-context)).

## Elastic partial scale-up and MultiKueue autoscaling

- With the partial scale-up annotation, `BuildPodSets` sets each worker PodSet's `MinCount` to its own effective count (`effectiveWorkerCount`: `Replicas` clamped to the replica bounds since pr-16884); `MinReplicas` is no longer *required*, and PodSets are matched by name across slices. Details in [elastic-jobs: Partial scale-up: the baseline/target model](elastic-jobs.md#partial-scale-up-the-baselinetarget-model)[^pr-16209][^pr-16242][^pr-16289].
- RayJob is the top-level Kueue-managed object for in-tree autoscaling, so enabling autoscaling must not change `spec.suspend`; the test helper `EnableInTreeAutoscaling` no longer forces `Suspend=false`[^pr-15840] (backports [PR #15841](https://github.com/kubernetes-sigs/kueue/pull/15841), [PR #15842](https://github.com/kubernetes-sigs/kueue/pull/15842)).
- MultiKueue reverse sync for an autoscaling RayJob is triggered from the child RayCluster on the worker cluster, see [elastic-jobs: MultiKueue and elastic slices](elastic-jobs.md#multikueue-and-elastic-slices)[^pr-16315].
- `RayService.PodSets` uses the `client.Client` passed in (no package-level reconciler state)[^pr-16042].

## Recommended Ray autoscaler settings for elastic Ray workloads (pr-19099)

Two Ray autoscaler defaults work badly with elastic Ray workloads (`kueue.x-k8s.io/elastic-job: "true"` and `enableInTreeAutoscaling: true`) under Kueue quota. The RayCluster task page recommends Ray 2.60.0 or later and these `autoscalerOptions.env` values[^site-content-en-docs-tasks-run-rayclusters.md-a3b8]:

- `AUTOSCALER_MAX_CONCURRENT_LAUNCHES` (Ray default `10`): set it to at least the largest number of worker Pods that one scale-up adds. With the default, the autoscaler splits a large scale-up into steps. Each step makes a Workload slice. Kueue can admit the first slices while the later slices wait for quota. Then the Ray application runs with only part of the capacity.
- `RAY_AUTOSCALER_PENDING_NODE_IDLE_TIMEOUT_S` (Ray default: off; the docs use `60`): removes gated pending workers that no resource demand needs. It needs Ray 2.60.0 and autoscaler v2. Without it, such workers stay until the one-hour allocate timeout, and their Workload slice continues to wait for quota. For a RayJob, the autoscaler can remove pending workers before the job is submitted, because there is no demand yet.

The RayJob and RayService pages link to this section. These are recommendations in the docs. Kueue does not set these values[^pr-19099].

## RayService suspend uses the top-level `spec.suspend` (KubeRay ≥ 1.7)

Kueue used to read and write `spec.rayClusterConfig.suspend` on a RayService. That field is the suspend setting of the RayCluster **template**. Setting it to true makes KubeRay start a zero-downtime upgrade: it creates a **new** suspended RayCluster while the old one keeps running, and the new one stays suspended forever. KubeRay v1.7.0 added a real top-level `RayService.spec.suspend`[^pr-16870].

- [PR #16870](https://github.com/kubernetes-sigs/kueue/pull/16870) switches `IsSuspended`, `Suspend` and `RunWithPodSetsInfo` to `spec.suspend` behind **`KubeRayServiceUsingTopLevelSuspend`**: **Beta, on by default on `main`** (versioned 0.21, planned GA in 0.23). With the gate off, the legacy nested field is used[^pkg-controller-jobs-rayservice-rayservice_controller.go][^pkg-features-kube_features.go]. RayJob already used its top-level field correctly; the RayService code was a copy-paste leftover from RayCluster.
- **ACTION REQUIRED**: if you use the RayService integration, upgrade KubeRay to **v1.7.0+** before upgrading Kueue to a release that has the gate on. Otherwise disable the gate.
- Backports: release-0.20 ships the gate **Alpha, off by default**, in v0.20.1 ([PR #16882](https://github.com/kubernetes-sigs/kueue/pull/16882)). The release-0.19 backport (pr-16883) was closed, because release-0.19 vendors KubeRay v1.6.2, which has no top-level field[^pr-16870][^CHANGELOG-CHANGELOG-0.20.md].
- Related: with KubeRay ≥ 1.7, suspending a RayService deletes its child RayCluster. This is why disabling Kueue's own child suspension (`SkipChildJobSuspension`) is considered safe for RayService; see [job-framework-interface: Child jobs: `SkipChildJobSuspension`](job-framework-interface.md#child-jobs-skipchildjobsuspension).

## RayService validation errors use `spec.rayClusterConfig`

RayService webhook errors reported paths under `spec.rayClusterSpec` (the Go field name). The serialized field is `spec.rayClusterConfig`. For example, the autoscaling error appeared at `spec.rayClusterSpec.enableInTreeAutoscaling`. [PR #17060](https://github.com/kubernetes-sigs/kueue/pull/17060) fixes the head-group, worker-group and cluster-spec paths (`field.NewPath("spec", "rayClusterConfig", ...)`). Shipped in **v0.20.2** ([PR #17097](https://github.com/kubernetes-sigs/kueue/pull/17097)) and **v0.19.9** ([PR #17205](https://github.com/kubernetes-sigs/kueue/pull/17205))[^pr-17060][^pr-17205][^pkg-controller-jobs-rayservice-rayservice_webhook.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## MultiKueue: RayService `serveConfigV2` edits are forwarded

With `MultiKueueRemoteSpecSync` (Beta/on in v0.20.0; also in v0.19.1 / v0.18.5), editing `serveConfigV2` on the manager RayService is applied in place to the worker copy within about a second. `rayClusterConfig` and `upgradeStrategy` changes are still **not** forwarded. See [multikueue: Manager-side gate `MultiKueueRemoteSpecSync`](multikueue.md#manager-side-gate-multikueueremotespecsync) ([PR #14036](https://github.com/kubernetes-sigs/kueue/pull/14036)).

## MultiKueue: RayService worker autoscaling

A MultiKueue-managed RayService with `enableInTreeAutoscaling` used to be rejected always, even with `MultiKueueRayInTreeAutoscaling` on. [PR #16259](https://github.com/kubernetes-sigs/kueue/pull/16259) adds RayService to worker-side autoscaling, next to RayCluster and RayJob. It needs `MultiKueueRayInTreeAutoscaling` (**Alpha, off**) and an elastic RayService (`kueue.x-k8s.io/elastic-job: "true"`, `ElasticJobsViaWorkloadSlices`). The manager reads worker counts from the worker RayService's **active** child RayCluster (`status.activeServiceStatus.rayClusterName`), writes them onto the manager copy as runtime annotations, creates or updates the workload slice, and repoints the worker RayService once the replacement slice is admitted. The lookup ignores a RayCluster that the RayService does not control or that has worker groups the service does not declare. In-place `serveConfigV2` updates during autoscaling were dropped at first and are fixed by [PR #17464](https://github.com/kubernetes-sigs/kueue/pull/17464). Details: [multikueue: RayService worker autoscaling](multikueue.md#rayservice-worker-autoscaling).

Releases: `main` and **release-0.20 only** ([PR #17466](https://github.com/kubernetes-sigs/kueue/pull/17466), [PR #17513](https://github.com/kubernetes-sigs/kueue/pull/17513)), merged 2026-10-20. Maintainers backported the feature to complete KubeRay autoscaling support in 0.20. Both shipped in **v0.20.3** (#17466 under Feature, #17513 under Bug or Regression). There is no release-0.19 backport[^pr-16259][^pr-17466][^pr-17513][^CHANGELOG-CHANGELOG-0.20.md].

## RayCluster PodsReady uses the head Pod (`RayClusterHeadPodReady`)

Source: pr-17591.md; backports pr-17603 (0.20) and pr-17604 (0.19), merged 2026-10-22. Not in the v0.20.3 / v0.19.10 CHANGELOGs, so pending the next patch releases.

`RayCluster.PodsReady()` used the legacy `status.state == ready`. That state can stay unready while workers are starting or waiting for scale-up quota, even when the head is ready. It can also keep an earlier `ready` value after the head becomes unready. Example from the PR: an elastic RayCluster is admitted with one head and one worker. The head becomes ready and the user starts using it as a devbox. A submitted Ray job autoscales to 16 workers before the first worker is ready, and the 15 new workers stay scheduling-gated while the scale-up slice waits for quota. `status.state` therefore never makes its first transition to `ready`. The admitted slice stays `PodsReady=False` and gets a `PodsReadyTimeout` eviction, which suspends the RayCluster and deletes the head.

With the gate on, `PodsReady()` returns whether the RayCluster's `HeadPodReady` condition is `True`, for **every** RayCluster, with or without elastic-job annotations. A missing, `False` or `Unknown` condition counts as not ready, even if `status.state` is `ready`. With the gate off, readiness is `status.state == ready`[^pkg-controller-jobs-raycluster-raycluster_controller.go].

| Branch | `RayClusterHeadPodReady` |
|---|---|
| main | Beta, on (versioned 0.21) |
| release-0.20 | Alpha, off (versioned 0.20) |
| release-0.19 | Alpha, off (versioned 0.19) |

[^pkg-features-kube_features.go][^pr-17603][^pr-17604]

- **ACTION REQUIRED** (main release note): the `HeadPodReady` condition needs **KubeRay v1.3.0 or later**. With an older KubeRay, set `RayClusterHeadPodReady=false`.
- **Scope**: RayCluster only. `RayJob.PodsReady` still uses `status.rayClusterStatus.state == Ready`, and `RayService.PodsReady` uses the `RayServiceReady` condition[^pkg-controller-jobs-rayjob-rayjob_controller.go][^pkg-controller-jobs-rayservice-rayservice_controller.go].
- **Limitation of this PR alone**: when the pending replacement slice is the reconciler's target, the admitted slice still missed readiness updates. pr-17643 fixed that by writing `PodsReady` on the admitted slice; see [wait-for-pods-ready: Elastic jobs: PodsReady stays on the admitted slice](wait-for-pods-ready.md#elastic-jobs-podsready-stays-on-the-admitted-slice)[^pr-17591][^pr-17643].

## RayJob `ValidationFailed` puts the Workload on hold

`RayJob` implements `JobWithOnHold`: `IsOnHold()` is true when `status.jobDeploymentStatus == ValidationFailed`. [PR #13415](https://github.com/kubernetes-sigs/kueue/pull/13415) (v0.20, fixes [issue #13413](https://github.com/kubernetes-sigs/kueue/issues/13413)) added `JobWithOnHold` and this method. Note: the PR title and description say that a `ValidationFailed` RayJob without `status.rayClusterName` finishes its Workload. The merged commit does not do that: it puts the Workload on hold for each `ValidationFailed` RayJob[^pr-13415][^pkg-controller-jobs-rayjob-rayjob_controller.go-a3b8]. The generic reconciler then releases the Workload's quota with `QuotaReserved=False`, reason `OnHold`, and does not requeue it[^pkg-controller-jobs-rayjob-rayjob_controller.go]. See [job-framework-interface: `JobWithOnHold`](job-framework-interface.md#jobwithonhold).

## Multi-host worker groups: topology subgroups

For worker groups with `replicas` and `numOfHosts`, the worker PodSet's TopologyRequest now carries `SubGroupCount = replicas`, `PodIndexLabel = ray.io/replica-host-index` and `SubGroupIndexLabel = ray.io/worker-group-replica-index`. TAS (and the GKE slice controller) can then place each replica's `numOfHosts` Pods as one group. Before this, such Workloads were never admitted, because the slice size was computed wrongly. Gate `KubeRayEvictOnInconsistentTopologyRequest` (Alpha, **off**) decides whether an already-admitted Workload without these fields is treated as inconsistent and replaced. With the default off, it keeps running (#15677; v0.20.1 pr-16853, v0.19.8 pr-16854; the 0.19 backport omits the MultiKueue runtime-count topology updates)[^pr-16854][^CHANGELOG-CHANGELOG-0.20.md]. See [topology-aware-scheduling](topology-aware-scheduling.md).

KubeRay version support: maintainers intend to document support for only the last few KubeRay releases (N-2/N-3); issue-16906 is open[^pr-16897].

MultiKueue: a RayJob that completes on the worker while a replaced elastic slice is still referenced is finished on the manager via terminal-status sync; see [multikueue: Terminal RayJob status through a replaced slice (pr-18555; release-0.20 pick pr-20187)](multikueue.md#terminal-rayjob-status-through-a-replaced-slice-pr-18555-release-020-pick-pr-20187).

## Elastic RayCluster/RayJob/RayService reject required or preferred topology (pr-18568, pr-18613)

With `ElasticJobsViaWorkloadSlicesWithTAS`, only unconstrained topology is supported for elastic jobs. The `batch/v1` Job webhook already rejected others, but the RayCluster, RayJob and RayService webhooks accepted them, leaving the Workload pending with `required topology is not supported with ElasticJobsViaWorkloadSlices` and the job suspended. Now[^pr-18568][^pr-18613][^issue-18566]. Release-0.20 picks merged 2026-12-01: pr-20197 (RayCluster/RayJob/RayService) and pr-20203 (RayJob submitter topology):

- The check is shared (`raycluster.ValidateElasticJobTopologyRequest`, which calls `jobframeworktas.ValidateElasticJobTopologyRequest` in `pkg/controller/jobframework/tas`)[^pkg-controller-jobframework-tas-tas_validation.go-0d9e] and runs on **create only**, like the RayService upgrade-strategy check, so elastic jobs created earlier stay updatable (KubeRay autoscaler, Kueue unsuspend). Child RayClusters that KubeRay creates from a RayJob/RayService are still validated at their creation.
- RayJob in `K8sJobMode`: the submitter Pod topology is validated too (pr-18613); previously the scheduler rejected the unsupported request on the `submitter` PodSet and the whole Workload stayed pending with no error at creation.

## `ValidateRayAndSparkJobUpdates` is GA (pr-18038)

Locked to `true`; it was Beta and default-on since v0.18. See [integration-spark](integration-spark.md)[^pr-18038].

## The head PodSet counts the autoscaler sidecar (pr-12405, action required)

With `enableInTreeAutoscaling: true`, KubeRay adds an `autoscaler` container to the head Pod when it builds the Pod. The container is not in `headGroupSpec.template`. Before pr-12405, Kueue did not count it, so a ClusterQueue could admit a head Pod with too little quota.[^pr-12405]

Now `BuildPodSets` adds a container named `autoscaler` to the head PodSet when in-tree autoscaling is on. It uses `spec.autoscalerOptions.resources` when set. Else it uses the KubeRay defaults: `500m` CPU and `512Mi` memory, as request and limit. RayCluster and RayJob both use `BuildPodSets`, so both get the change.[^pkg-controller-jobs-raycluster-common.go-autoscaler] After the upgrade, a ClusterQueue can need 500m more CPU and 512Mi more memory for each autoscaling head Pod. In-tree autoscaling is allowed only for elastic jobs (`ElasticJobsViaWorkloadSlices`).[^pr-12405]

## RayService: zero-downtime upgrades need workload slicing (`RayServiceValidateUpgradeStrategy`, Beta)

A zero-downtime upgrade starts a second RayCluster. Without a workload-slice replacement, the quota of Kueue does not count both clusters. `validateUpgradeStrategy` in the RayService webhook rejects a Kueue-managed RayService with `Forbidden` on `spec.upgradeStrategy.type`, unless one of these is true:[^pkg-controller-jobs-rayservice-rayservice_webhook.go-upgrade][^pr-16094]

- `spec.upgradeStrategy.type` is `None`. An unset strategy or type follows the KubeRay default, which is zero-downtime, so it is rejected.
- The RayService is an elastic job: the `ElasticJobsViaWorkloadSlices` gate is on and the annotation `kueue.x-k8s.io/elastic-job: "true"` is set.

The `RayServiceValidateUpgradeStrategy` gate (Beta, on since v0.20) controls the check. Set it to `false` to turn the check off. The v0.20 release note marks this change as action required.[^pr-16094][^pkg-features-kube_features.go]

## Known limitation: `RestorePodSetsInfo` matches worker groups by position (issue-20995)

`raycluster.RestorePodSetsInfo` restores the head from `podSetsInfo[0]` and worker group `i` from `podSetsInfo[i+1]`. It checks only that the count of PodSets is the same. It does not compare the group names. RayCluster, RayJob and RayService all use it.[^pkg-controller-jobs-raycluster-common.go-restore]

`podset.RestorePodSpec` replaces the template annotations, labels, node selector, tolerations and scheduling gates with the stored copy. Thus, if a user reorders `workerGroupSpecs` after admission and Kueue then stops the object, each worker group gets the metadata of the group that was at its position before. The webhook accepts the reorder, and Kueue keeps the same Workload. The reporter reproduced it with an elastic RayCluster and the `partial` scale-up strategy. The expected fix matches each group to its stored `PodSetInfo` by `Name`.[^issue-20995] PR #21041 proposes this fix. Its review noted that `RayJob.RestorePodSetsInfo` also uses list positions: in K8sJobMode it expects the `submitter` entry last[^pr-21041].

## Known limitation: worker group names that collide after lowercasing

Kueue makes the PodSet name of a worker group with `kueue.NewPodSetReference(groupName)`, which lowercases the name. The head PodSet is `head`[^apis-kueue-v1beta2-workload_types.go-podsetref-354e][^pkg-controller-jobs-raycluster-common.go-names-354e]. The shared RayCluster validation rejects only a worker group with the exact name `head`. Thus the webhook accepts these specs[^pkg-controller-jobs-raycluster-common.go-names-354e]:

- A worker group named `Head`. Its PodSet name is `head`, the same as the head PodSet.
- Two worker groups named `GPU` and `gpu`. Both get the PodSet name `gpu`.

The PodSet names of a Workload must be unique, so Kueue cannot create the Workload, and the job stays suspended. RayCluster, RayJob and RayService use the same validation. PR #20946 proposes to compare the lowercased names in the webhook. Its release note marks the change as action required, because existing specs with such names would be rejected. A review comment noted that a lowercased name can also be an invalid PodSet name, for example `gpu_group` or a name longer than 63 characters[^pr-20946][^pr-20946-c7741121965].

## Known limitation: the elastic scheduling gate on RayJob and RayService (issue-21092)

With `ElasticJobsViaWorkloadSlices`, only the RayCluster webhook both adds `kueue.ElasticJobSchedulingGate` to the templates and rejects an elastic spec without it. The RayService webhook adds the gate but does not validate it. The RayJob webhook does neither[^issue-21092]. PR #21097 proposes to add and validate the gate in the RayJob and RayService webhooks[^pr-21097]. See [elastic-jobs](elastic-jobs.md#known-limitation-the-rayjob-webhook-does-not-gate-elastic-templates-issue-21092).

## Related pages

- [integrations](integrations.md) — integration mechanics.
- [workload](workload.md) — head + workers + submitter decomposition.
- [elastic-jobs](elastic-jobs.md) — Ray is the biggest consumer.
- [multikueue](multikueue.md) — Ray + multi-cluster.
- [topology-aware-scheduling](topology-aware-scheduling.md) — Ray + topology.
- [job-framework-interface](job-framework-interface.md)
- [wait-for-pods-ready](wait-for-pods-ready.md) — RayCluster readiness and elastic slices.

[^pkg-controller-jobs-raycluster-common.go]: [`pkg/controller/jobs/raycluster/common.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/common.go)
[^pr-16897]: [PR #16897](https://github.com/kubernetes-sigs/kueue/pull/16897)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-11260]: [PR #11260](https://github.com/kubernetes-sigs/kueue/pull/11260)
[^pr-13996]: [PR #13996](https://github.com/kubernetes-sigs/kueue/pull/13996)
[^pr-16884]: [PR #16884](https://github.com/kubernetes-sigs/kueue/pull/16884)
[^pr-17366]: [PR #17366](https://github.com/kubernetes-sigs/kueue/pull/17366)
[^pr-17367]: [PR #17367](https://github.com/kubernetes-sigs/kueue/pull/17367)
[^pr-16055]: [PR #16055](https://github.com/kubernetes-sigs/kueue/pull/16055)
[^pr-16067]: [PR #16067](https://github.com/kubernetes-sigs/kueue/pull/16067)
[^pr-16089]: [PR #16089](https://github.com/kubernetes-sigs/kueue/pull/16089)
[^pr-16071]: [PR #16071](https://github.com/kubernetes-sigs/kueue/pull/16071)
[^pr-13114]: [PR #13114](https://github.com/kubernetes-sigs/kueue/pull/13114)
[^pr-16209]: [PR #16209](https://github.com/kubernetes-sigs/kueue/pull/16209)
[^pr-16242]: [PR #16242](https://github.com/kubernetes-sigs/kueue/pull/16242)
[^pr-16289]: [PR #16289](https://github.com/kubernetes-sigs/kueue/pull/16289)
[^pr-15840]: [PR #15840](https://github.com/kubernetes-sigs/kueue/pull/15840)
[^pr-16315]: [PR #16315](https://github.com/kubernetes-sigs/kueue/pull/16315)
[^pr-16042]: [PR #16042](https://github.com/kubernetes-sigs/kueue/pull/16042)
[^pr-16870]: [PR #16870](https://github.com/kubernetes-sigs/kueue/pull/16870)
[^pkg-controller-jobs-rayservice-rayservice_controller.go]: [`pkg/controller/jobs/rayservice/rayservice_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayservice/rayservice_controller.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-17060]: [PR #17060](https://github.com/kubernetes-sigs/kueue/pull/17060)
[^pr-17205]: [PR #17205](https://github.com/kubernetes-sigs/kueue/pull/17205)
[^pkg-controller-jobs-rayservice-rayservice_webhook.go]: [`pkg/controller/jobs/rayservice/rayservice_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/rayservice/rayservice_webhook.go)
[^pr-16259]: [PR #16259](https://github.com/kubernetes-sigs/kueue/pull/16259)
[^pr-17466]: [PR #17466](https://github.com/kubernetes-sigs/kueue/pull/17466)
[^pr-17513]: [PR #17513](https://github.com/kubernetes-sigs/kueue/pull/17513)
[^pkg-controller-jobs-raycluster-raycluster_controller.go]: [`pkg/controller/jobs/raycluster/raycluster_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/raycluster/raycluster_controller.go)
[^pr-17603]: [PR #17603](https://github.com/kubernetes-sigs/kueue/pull/17603)
[^pr-17604]: [PR #17604](https://github.com/kubernetes-sigs/kueue/pull/17604)
[^pkg-controller-jobs-rayjob-rayjob_controller.go]: [`pkg/controller/jobs/rayjob/rayjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/rayjob/rayjob_controller.go)
[^pr-17591]: [PR #17591](https://github.com/kubernetes-sigs/kueue/pull/17591)
[^pr-17643]: [PR #17643](https://github.com/kubernetes-sigs/kueue/pull/17643)
[^pr-16854]: [PR #16854](https://github.com/kubernetes-sigs/kueue/pull/16854)
[^pr-18568]: [PR #18568](https://github.com/kubernetes-sigs/kueue/pull/18568)
[^pr-18613]: [PR #18613](https://github.com/kubernetes-sigs/kueue/pull/18613)
[^issue-18566]: [issue #18566](https://github.com/kubernetes-sigs/kueue/issues/18566)
[^pr-18038]: [PR #18038](https://github.com/kubernetes-sigs/kueue/pull/18038)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/go.mod)
[^issue-18504]: [Issue #18504](https://github.com/kubernetes-sigs/kueue/issues/18504)
[^pr-20895]: [PR #20895](https://github.com/kubernetes-sigs/kueue/pull/20895)
[^pkg-controller-jobs-rayjob-rayjob_webhook.go-68f4]: [`pkg/controller/jobs/rayjob/rayjob_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/jobs/rayjob/rayjob_webhook.go#L142-L158)
[^pr-12405]: [PR #12405](https://github.com/kubernetes-sigs/kueue/pull/12405)
[^pr-16094]: [PR #16094](https://github.com/kubernetes-sigs/kueue/pull/16094)
[^issue-20995]: [Issue #20995](https://github.com/kubernetes-sigs/kueue/issues/20995)
[^pr-21041]: [PR #21041](https://github.com/kubernetes-sigs/kueue/pull/21041)
[^apis-kueue-v1beta2-workload_types.go-podsetref-354e]: [`apis/kueue/v1beta2/workload_types.go#L326-L328`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go#L326-L328)
[^pkg-controller-jobs-raycluster-common.go-names-354e]: [`pkg/controller/jobs/raycluster/common.go#L459-L468`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/raycluster/common.go#L459-L468)
[^pr-20946]: [PR #20946](https://github.com/kubernetes-sigs/kueue/pull/20946)
[^pr-20946-c7741121965]: [PR #20946 review comment](https://github.com/kubernetes-sigs/kueue/pull/20946#issuecomment-7741121965)
[^pr-21097]: [PR #21097](https://github.com/kubernetes-sigs/kueue/pull/21097)
[^pkg-controller-jobs-raycluster-common.go-autoscaler]: [`pkg/controller/jobs/raycluster/common.go#L129`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/raycluster/common.go#L129)
[^pkg-controller-jobs-rayservice-rayservice_webhook.go-upgrade]: [`pkg/controller/jobs/rayservice/rayservice_webhook.go#L181`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayservice/rayservice_webhook.go#L181)
[^pkg-controller-jobs-raycluster-common.go-restore]: [`pkg/controller/jobs/raycluster/common.go#L400`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/raycluster/common.go#L400)
[^pr-12454]: [PR #12454](https://github.com/kubernetes-sigs/kueue/pull/12454)
[^pr-12778]: [PR #12778](https://github.com/kubernetes-sigs/kueue/pull/12778)
[^pr-13415]: [PR #13415](https://github.com/kubernetes-sigs/kueue/pull/13415)
[^pkg-controller-jobs-rayjob-rayjob_controller.go-a3b8]: [`pkg/controller/jobs/rayjob/rayjob_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayjob/rayjob_controller.go#L231)
[^pkg-controller-jobs-rayservice-rayservice_controller.go-a3b8]: [`pkg/controller/jobs/rayservice/rayservice_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/rayservice/rayservice_controller.go#L130)
[^pkg-features-kube_features.go-a3b8]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1474)
[^pr-19099]: [PR #19099](https://github.com/kubernetes-sigs/kueue/pull/19099)
[^site-content-en-docs-tasks-run-rayclusters.md-a3b8]: [`site/content/en/docs/tasks/run/rayclusters.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/site/content/en/docs/tasks/run/rayclusters.md#L89-L123)
[^issue-21092]: [Issue #21092](https://github.com/kubernetes-sigs/kueue/issues/21092)
[^pkg-controller-jobs-raycluster-common.go-0d9e]: [`pkg/controller/jobs/raycluster/common.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/raycluster/common.go#L161-L164) (partial scale-up `MinCount`, [L161-L164](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/raycluster/common.go#L161-L164); restore log level, [L400-L408](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/raycluster/common.go#L400-L408))
[^pkg-features-kube_features.go-0d9e]: [`pkg/features/kube_features.go#L1582-L1585`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1582-L1585)
[^pkg-controller-jobframework-tas-tas_validation.go-0d9e]: [`pkg/controller/jobframework/tas/tas_validation.go#L502`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/tas/tas_validation.go#L502)
[^pkg-controller-jobs-rayjob-rayjob_controller.go-0d9e]: [`pkg/controller/jobs/rayjob/rayjob_controller.go#L63`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/rayjob/rayjob_controller.go#L63)
[^pr-21198]: [PR #21198](https://github.com/kubernetes-sigs/kueue/pull/21198)
[^pr-20212]: [PR #20212](https://github.com/kubernetes-sigs/kueue/pull/20212)
[^pkg-controller-jobs-rayservice-rayservice_controller.go-2d1f]: [`pkg/controller/jobs/rayservice/rayservice_controller.go#L90-L95`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/jobs/rayservice/rayservice_controller.go#L90-L95)
[^pkg-features-kube_features.go-2d1f]: [`pkg/features/kube_features.go#L1153`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/features/kube_features.go#L1153)
