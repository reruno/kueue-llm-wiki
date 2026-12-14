---
type: Reference
title: Labels and annotations
description: "One table of the Kueue-owned labels, annotations, finalizers, scheduling and preemption gates, controller names and condition types, with what sets and reads each one and its code constant."
tags: [operator-tooling]
sources:
  - id: pkg-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go
  - id: pkg-controller-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go
  - id: pkg-controller-jobs-pod-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go
  - id: apis-kueue-v1beta2-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/constants.go
  - id: apis-kueue-v1beta2-topology_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go
  - id: apis-kueue-v1beta2-multikueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go
  - id: site-data-labels_and_annotations.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/data/labels_and_annotations.yaml
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-19177
    resource: https://github.com/kubernetes-sigs/kueue/pull/19177
  - id: pr-15867
    resource: https://github.com/kubernetes-sigs/kueue/pull/15867
  - id: pr-18863
    resource: https://github.com/kubernetes-sigs/kueue/pull/18863
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:16:47Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Labels and annotations

Kueue uses the `kueue.x-k8s.io` domain for its labels, annotations, finalizers and gates. Most constants are in four files:[^pkg-constants-constants.go][^pkg-controller-constants-constants.go][^pkg-controller-jobs-pod-constants-constants.go][^apis-kueue-v1beta2-constants.go]

- `pkg/constants/constants.go`: keys that many packages share.
- `pkg/controller/constants/constants.go`: keys of the job framework.
- `pkg/controller/jobs/pod/constants/constants.go`: keys of the Pod integration and Pod groups.
- `apis/kueue/v1beta2/constants.go`, `topology_types.go` and `multikueue_types.go`: keys that are part of the API.

Some integrations keep private keys in their own package (Job, Ray, Spark, TrainJob, CapacityBuffer). The user docs list the user-facing keys in `site/data/labels_and_annotations.yaml`.[^site-data-labels_and_annotations.yaml] The tables below come from a `grep` of `"kueue.x-k8s.io/` in `apis/`, `pkg/` and `cmd/kueue` at kueue@0d9e8990.

**Reserved domain.** `ReservedAnnotationDomain` (`kueue.x-k8s.io`, `pkg/controller/constants/constants.go:59`) marks the annotations that Kueue reads from a Workload. Configuration validation rejects `integrations.annotationKeysToCopy` keys in this domain or its subdomains. `labelKeysToCopy` never copies `multikueue-origin`, `concurrent-admission-parent` and `job-uid` from the job.[^pkg-controller-constants-constants.go][^pkg-controller-jobframework-reconciler.go]

**Removed key.** Since v0.21, Kueue does not read `kueue.x-k8s.io/priority-boost`. The boost is the `spec.priorityBoost` field of the Workload (pr-19177).[^pr-19177]

## How the keys flow

The job reconciler builds the Workload from the job, and at start it writes keys back to the Pod templates (`getPodSetsInfoFromStatus`, `pkg/controller/jobframework/reconciler.go:2573`).[^pkg-controller-jobframework-reconciler.go]

1. The user (or a defaulting webhook) puts `queue-name`, `priority-class` and feature annotations on the job.
2. The job reconciler creates the Workload with `job-uid`, `job-owner-gvk`, `job-owner-name`, and the PodSets from the Pod templates. It reads the TAS and partial-preemption annotations from the Pod templates.
3. After admission, the reconciler starts the job. For each PodSet it adds `kueue.x-k8s.io/workload`, `kueue.x-k8s.io/podset`, the queue labels (`assignQueueLabels`), `workload-slice-name` for an elastic Workload, and `multikueue-worker-workload-pod` on a worker cluster.
4. When the job stops, the reconciler removes these Pod template keys again.

## Queue and ownership

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/queue-name` | Label | Jobs, Workloads | `QueueLabel`, [`pkg/controller/constants/constants.go:23`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L23) | The user, or the default LocalQueue webhook (`ApplyDefaultLocalQueue`) | Job reconcilers and webhooks, queue manager |
| `kueue.x-k8s.io/priority-class` | Label | Jobs, Workloads | `WorkloadPriorityClassLabel`, [`pkg/controller/constants/constants.go:48`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L48) | The user, or `ApplyDefaultWorkloadPriorityClass` (name `default`, gate `WorkloadPriorityClassDefaulting` (Beta)) | Job reconcilers (Workload priority), WorkloadPriorityClass handlers. Always mutable. |
| `kueue.x-k8s.io/job-uid` | Label | Workloads | `JobUIDLabel`, [`pkg/controller/constants/constants.go:43`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L43) | Job reconciler when it creates the Workload | Job reconcilers, StatefulSet/LWS/Pod reconcilers, MultiKueue. Never copied by `labelKeysToCopy`. |
| `kueue.x-k8s.io/job-owner-gvk` | Annotation | Workloads | `JobOwnerGVKAnnotation`, [`pkg/controller/constants/constants.go:70`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L70) | Job reconciler | MultiKueue adapter lookup for Workloads with many owners (for example LWS) |
| `kueue.x-k8s.io/job-owner-name` | Annotation | Workloads | `JobOwnerNameAnnotation`, [`pkg/controller/constants/constants.go:73`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L73) | Job reconciler | MultiKueue, when garbage collection removed the owner reference |
| `kueue.x-k8s.io/component-workload-index` | Annotation | Workloads | `ComponentWorkloadIndexAnnotation`, [`pkg/controller/constants/constants.go:77`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L77) | LWS and DisaggregatedSet reconcilers (one Workload per replica) | MultiKueue: order of the component Workloads |
| `kueue.x-k8s.io/prebuilt-workload-name` | Label or annotation | Jobs | `PrebuiltWorkloadLabel` / `PrebuiltWorkloadAnnotation`, [`pkg/controller/constants/constants.go:33`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L33) | The user (the annotation needs `WorkloadIdentifierAnnotations` (Beta)) | Job reconciler: uses the named Workload instead of creating one |
| `kueue.x-k8s.io/managed` | Label | Pods, Deployment Pod templates, ProvisioningRequests, CapacityBuffers | `ManagedByKueueLabelKey`, [`pkg/constants/constants.go:52`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L52) | Pod webhook, Deployment webhook, StatefulSet, LWS and DisaggregatedSet reconcilers, ProvisioningRequest and CapacityBuffer controllers | Pod webhook and controller (a managed Pod must keep the value `true`) |

## Admission control

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/admission-gated-by` | Annotation | Jobs | `AdmissionGatedByAnnotation`, [`pkg/constants/constants.go:81`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L81) | An external controller, at Job creation; later it can only remove gates | Job reconciler: no quota reservation while set. Gate `AdmissionGatedBy` (Beta). See [admission-gated-by-annotation](admission-gated-by-annotation.md). |
| `kueue.x-k8s.io/max-exec-time-seconds` | Label | Jobs | `MaxExecTimeSecondsLabel`, [`pkg/controller/constants/constants.go:62`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L62) | The user | `jobframework` copies it to `spec.maximumExecutionTimeSeconds`. See [workload-max-execution-time](workload-max-execution-time.md). |
| `kueue.x-k8s.io/wait-for-pods-ready` | Annotation | Jobs | `WaitForPodsReadyAnnotation`, [`pkg/controller/constants/constants.go:101`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L101) | The user (JSON with `timeoutSeconds`, `recoveryTimeoutSeconds`) | Job webhooks (limit `maxTimeoutOnWorkload`), job reconciler. Gate `WorkloadLevelWaitForPodsReady` (Alpha). |
| `provreq.kueue.x-k8s.io/*` | Annotation prefix | Jobs, Workloads | `ProvReqAnnotationPrefix`, [`pkg/controller/constants/constants.go:56`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L56) | The user | ProvisioningRequest controller: copies the annotations as ProvisioningRequest parameters |
| `kueue.x-k8s.io/preemption-config-name` | Annotation | ClusterQueues | `PreemptionConfigNameAnnotation`, [`apis/kueue/v1alpha1/preemptionconfig_types.go:27`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/preemptionconfig_types.go#L27) | The admin | Scheduler cache. Gate `ConfigurablePreemptions` (Alpha). See [configurable-preemptions](configurable-preemptions.md). |
| `kueue.x-k8s.io/scheduling-assignment-planner` | Annotation | ClusterQueues | `PreferredAssignmentPlannerAnnotation`, [`apis/kueue/v1beta2/constants.go:41`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/constants.go#L41) | The admin (`KueueNative`, `KubeSchedulerShallowIntegration`, `KubeSchedulerDeepIntegration`) | Scheduler planner factory. Alpha; needs `SchedulerLibraryIntegration` / `SchedulerLibraryDeepIntegration`. |

## Pods of admitted Workloads

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/podset` | Label | Pod templates | `PodSetLabel`, [`pkg/constants/constants.go:58`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L58) | Job reconciler at start (`getPodSetsInfoFromStatus`); removed at stop | TAS ungater, CapacityBuffer controller, scheduler-library virtual Pods |
| `kueue.x-k8s.io/workload` | Annotation | Pod templates, Pods | `WorkloadAnnotation`, [`apis/kueue/v1beta2/topology_types.go:80`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L80) | Job reconciler at start | Scheduler cache, TAS, DRA, Pod tracker |
| `kueue.x-k8s.io/cluster-queue-name` | Label | Pods | `ClusterQueueLabel`, [`pkg/constants/constants.go:67`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L67) | Job reconciler at start (`assignQueueLabels`), only if the name is a valid label value | Users and dashboards. Gate `AssignQueueLabelsForPods` (GA in 0.21). |
| `kueue.x-k8s.io/local-queue-name` | Label | Pods | `LocalQueueLabel`, [`pkg/constants/constants.go:73`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L73) | Job reconciler at start (`assignQueueLabels`) | Users and dashboards |
| `kueue.x-k8s.io/multikueue-worker-workload-pod` | Label | Pods on a worker cluster | `MultiKueueWorkerWorkloadPodLabel`, [`apis/kueue/v1beta2/multikueue_types.go:41`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go#L41) | Job reconciler, when the Workload has the `multikueue-origin` label | Users |

## Plain Pod groups

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/pod-group-name` | Label or annotation | Pods | `GroupNameLabel` / `GroupNameAnnotation`, [`pkg/controller/jobs/pod/constants/constants.go:27`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L27) | The user, or StatefulSet/LWS/DisaggregatedSet reconcilers | Pod webhook and controller. See [integration-plain-pod](integration-plain-pod.md). |
| `kueue.x-k8s.io/pod-group-total-count` | Annotation | Pods | `GroupTotalCountAnnotation`, [`pkg/controller/jobs/pod/constants/constants.go:29`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L29) | The user, or the group reconcilers | Pod webhook (rejects values above `int32`, gate `PodGroupValidateTotalCountAnnotation` (Beta)), Pod controller |
| `kueue.x-k8s.io/pod-group-max-not-ready-count` | Annotation | Pods | `GroupMaxNotReadyCountAnnotation`, [`pkg/controller/jobs/pod/constants/constants.go:30`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L30) | The user | Pod controller (`PodsReady`). Gate `WaitForPodsReadyMaxNotReady` (Alpha). |
| `kueue.x-k8s.io/pod-group-fast-admission` | Annotation | Pods | `GroupFastAdmissionAnnotationKey`, [`pkg/controller/jobs/pod/constants/constants.go:31`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L31) | The user, StatefulSet reconciler | Pod controller: admit when the first Pod exists |
| `kueue.x-k8s.io/pod-group-serving` | Annotation | Pods | `GroupServingAnnotationKey`, [`pkg/controller/jobs/pod/constants/constants.go:33`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L33) | The user, LWS/StatefulSet/DisaggregatedSet | Pod controller: serving group semantics |
| `kueue.x-k8s.io/role-hash` | Annotation | Pods | `RoleHashAnnotation`, [`pkg/controller/jobs/pod/constants/constants.go:35`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L35) | Pod webhook, group reconcilers | Pod controller: the PodSet name. `PodIntegrationVerifyRoleRequests` (Beta) checks that a Pod fits its role. |
| `kueue.x-k8s.io/retriable-in-group` | Annotation | Pods | `RetriableInGroupAnnotationKey`, [`pkg/controller/jobs/pod/constants/constants.go:36`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L36) | The user (value `false`) | Pod controller: finishes the group |
| `kueue.x-k8s.io/pod-suspending-parent` | Annotation | Pods | `SuspendedByParentAnnotation`, [`pkg/controller/jobs/pod/constants/constants.go:26`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L26) | Deployment, StatefulSet, LWS and DisaggregatedSet webhooks (value: the framework name) | Pod webhook and controller |
| `kueue.x-k8s.io/is-group-workload` | Annotation | Workloads | `IsGroupWorkloadAnnotationKey`, [`pkg/controller/jobs/pod/constants/constants.go:38`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L38) | Pod controller | Pod event handlers, `pkg/workload` |
| `kueue.x-k8s.io/pod-group-pod-index` | Label | Pods | `PodGroupPodIndexLabel`, [`apis/kueue/v1beta2/topology_types.go:89`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L89) | The user or a group controller | Pod webhook and controller (TAS rank ordering) |
| `kueue.x-k8s.io/pod-group-pod-index-label` | Annotation | Pods | `PodGroupPodIndexLabelAnnotation`, [`apis/kueue/v1beta2/topology_types.go:94`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L94) | StatefulSet reconciler, the user | Pod webhook (gate `TASRejectInvalidPodIndexLabel` (Beta)) |

## Topology-Aware Scheduling

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/podset-required-topology` | Annotation | Pod templates | `PodSetRequiredTopologyAnnotation`, [`apis/kueue/v1beta2/topology_types.go:28`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L28) | The user | Job reconcilers, PodSet builder. See [topology-aware-scheduling](topology-aware-scheduling.md). |
| `kueue.x-k8s.io/podset-preferred-topology` | Annotation | Pod templates | `PodSetPreferredTopologyAnnotation`, [`apis/kueue/v1beta2/topology_types.go:39`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L39) | The user | Same |
| `kueue.x-k8s.io/podset-unconstrained-topology` | Annotation | Pod templates | `PodSetUnconstrainedTopologyAnnotation`, [`apis/kueue/v1beta2/topology_types.go:47`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L47) | The user | Same |
| `kueue.x-k8s.io/podset-slice-required-topology` | Annotation | Pod templates | `PodSetSliceRequiredTopologyAnnotation`, [`apis/kueue/v1beta2/topology_types.go:53`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L53) | The user | Same; needs `podset-slice-size` |
| `kueue.x-k8s.io/podset-slice-size` | Annotation | Pod templates | `PodSetSliceSizeAnnotation`, [`apis/kueue/v1beta2/topology_types.go:60`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L60) | The user | Same |
| `kueue.x-k8s.io/podset-slice-required-topology-constraints` | Annotation | Pod templates | `PodSetSliceRequiredTopologyConstraintsAnnotation`, [`apis/kueue/v1beta2/topology_types.go:69`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L69) | The user | Same. Gate `TASMultiLayerTopology` (Beta). |
| `kueue.x-k8s.io/podset-group-name` | Annotation | Pod templates | `PodSetGroupName`, [`apis/kueue/v1beta2/topology_types.go:98`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L98) | The user | TAS flavor snapshot: one group is one unit of placement. The LWS, MPIJob and DisaggregatedSet webhooks validate it; they do not set it. |
| `kueue.x-k8s.io/podset-topology-spreading` | Annotation | Pod templates | `PodSetTopologySpreadingAnnotation`, [`apis/kueue/v1beta2/topology_types.go:113`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L113) | The user | TAS validation and spreading. Gate `TASTopologySpreading` (Alpha). |
| `kueue.x-k8s.io/pod-index-offset` | Annotation | Pod templates | `PodIndexOffsetAnnotation`, [`apis/kueue/v1beta2/topology_types.go:85`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L85) | MPIJob, LWS, TrainJob, AppWrapper integrations | `jobframework/tas`: the first Pod index |

## Elastic jobs and partial preemption

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/elastic-job` | Annotation | Jobs | `ElasticJobAnnotation`, [`pkg/constants/constants.go:84`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L84) | The user (value `true`) | Job reconcilers. Gate `ElasticJobsViaWorkloadSlices` (Beta). See [elastic-jobs](elastic-jobs.md). |
| `kueue.x-k8s.io/elastic-job-scale-up-strategy` | Annotation | Jobs | `ElasticJobScaleUpStrategyAnnotationKey`, [`pkg/constants/constants.go:94`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L94) | The user (`atomic`, default, or `partial`) | `jobframework`. Gate `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` (Alpha). |
| `kueue.x-k8s.io/workload-slice-replacement-for` | Annotation | Workloads | `WorkloadSliceReplacementForAnnotation`, [`pkg/constants/constants.go:88`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L88) | Job reconciler on a new slice | `pkg/workloadslicing`, scheduler |
| `kueue.x-k8s.io/workload-slice-name` | Annotation | Workloads, Pods | `WorkloadSliceNameAnnotation`, [`apis/kueue/v1beta2/topology_types.go:119`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L119) | Job reconciler (the first slice name in the chain) | Scheduler cache, DRA ownership |
| `kueue.x-k8s.io/partial-preemption` | Annotation | Jobs, Workloads | `PartialPreemptionAnnotation`, [`pkg/constants/constants.go:113`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L113) | The user (`true`); copied to the Workload | `jobframework`. Gate `PartialPreemption` (Alpha). Needs `elastic-job: "true"`. |
| `kueue.x-k8s.io/podset-partial-preemption-min-retained-count` | Annotation | Pod templates | `PodSetPartialPreemptionMinRetainedCountAnnotation`, [`pkg/constants/constants.go:126`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go#L126) | The user | Job, Ray and Spark integrations: copied to `partialPreemption.minRetainedCount` |
| `kueue.x-k8s.io/raycluster-generation` | Annotation | RayCluster, RayJob, RayService | `RayClusterGenerationAnnotation`, [`pkg/controller/jobs/raycluster/common.go:66`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/raycluster/common.go#L66) | Ray integration | Ray integration: name of the next slice |
| `kueue.x-k8s.io/raycluster-podset-replica-sizes` | Annotation | RayCluster, RayJob, RayService | `RayClusterPodsetReplicaSizesAnnotation`, [`pkg/controller/jobs/raycluster/common.go:62`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/raycluster/common.go#L62) | Ray integration on the MultiKueue manager | Ray integration (in-tree autoscaling) |
| `kueue.x-k8s.io/spark-max-executor-id` | Annotation | SparkApplication | `maxExecutorIDAnnotation`, [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go:68`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L68) | Spark integration | Spark integration (slice names). Also `-submission` at line 71. |
| `kueue.x-k8s.io/spark-executors-started-submission` | Annotation | SparkApplication | `executorsStartedSubmissionAnnotation`, [`pkg/controller/jobs/sparkapplication/sparkapplication_controller.go:75`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/sparkapplication/sparkapplication_controller.go#L75) | Spark integration | Spark integration (dynamic allocation readiness) |

## MultiKueue and Concurrent Admission

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/multikueue-origin` | Label | Remote objects on workers | `MultiKueueOriginLabel`, [`apis/kueue/v1beta2/multikueue_types.go:29`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go#L29) | MultiKueue (value: `multiKueue.origin`) | MultiKueue garbage collector, job reconciler |
| `kueue.x-k8s.io/multikueue-origin-uid` | Annotation | Remote objects on workers | `MultiKueueOriginUIDAnnotation`, [`apis/kueue/v1beta2/multikueue_types.go:33`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go#L33) | MultiKueue adapters (LWS, StatefulSet) | LWS and StatefulSet controllers: Workload names |
| `kueue.x-k8s.io/concurrent-admission-parent` | Label | Workloads | `ConcurrentAdmissionParentLabelKey`, [`pkg/controller/constants/constants.go:95`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L95) | Concurrent Admission controller | Concurrent Admission, job reconciler. Gate `ConcurrentAdmission` (Alpha). |
| `kueue.x-k8s.io/workload-allowed-resource-flavors` | Annotation | Variant Workloads | `WorkloadAllowedResourceFlavorAnnotation`, [`pkg/controller/constants/constants.go:90`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L90) | Concurrent Admission controller | Flavor assigner |

## Other integration keys

| Key | Kind | On | Constant and code | Set by | Read by |
|---|---|---|---|---|---|
| `kueue.x-k8s.io/job-min-parallelism` | Annotation | batch/Job | `JobMinParallelismAnnotation`, [`pkg/controller/jobs/job/job_controller.go:64`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/job/job_controller.go#L64) | The user | Job integration: partial admission minimum |
| `kueue.x-k8s.io/job-completions-equal-parallelism` | Annotation | batch/Job | `JobCompletionsEqualParallelismAnnotation`, [`pkg/controller/jobs/job/job_controller.go:65`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/job/job_controller.go#L65) | Job webhook | Job integration: keeps `completions` equal to `parallelism` |
| `kueue.x-k8s.io/stopping` | Annotation | batch/Job | `StoppingAnnotation`, [`pkg/controller/jobs/job/job_controller.go:66`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/job/job_controller.go#L66) | Job integration while it stops a Job | Job integration |
| `kueue.x-k8s.io/safe-to-forcefully-delete` | Annotation | Pods | `SafeToForcefullyDeleteAnnotationKey`, [`pkg/controller/constants/constants.go:65`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L65) | The user (value `true`) | Pod termination controller. Gate `FailureRecoveryPolicy` (Alpha). See [failure-recovery](failure-recovery.md). |
| `kueue.x-k8s.io/capacity-buffer-gated` | Annotation | Pod templates | `CapacityBufferGatedAnnotation`, [`apis/kueue/v1alpha1/capacitybufferconfig_types.go:34`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/capacitybufferconfig_types.go#L34) | CapacityBuffer controller, as a `PodSetUpdate` of its AdmissionCheck ([`controller.go:382`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/capacitybuffer/controller.go#L382)) | Job reconciler: `addCapacityBufferGate` adds the `capacity-buffer` scheduling gate ([`reconciler.go:2621`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2621)). Gate `CapacityBufferACC` (Alpha). |
| `kueue.x-k8s.io/capacity-buffer-admission-check` | Label | CapacityBuffers | `admissionCheckLabelKey`, [`pkg/controller/admissionchecks/capacitybuffer/controller.go:65`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/capacitybuffer/controller.go#L65) | CapacityBuffer controller | CapacityBuffer controller (also `capacity-buffer-podset`, line 67) |

## Finalizers and gates

| Name | Kind | Constant and code | Set by | Released by |
|---|---|---|---|---|
| `kueue.x-k8s.io/resource-in-use` | Finalizer | `ResourceInUseFinalizerName`, [`apis/kueue/v1beta2/constants.go:20`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/constants.go#L20) | ClusterQueue, ResourceFlavor, AdmissionCheck and Topology controllers; Workloads that hold quota (`pkg/workload`) | The same controllers when nothing uses the object; the job reconciler and MultiKueue for Workloads |
| `kueue.x-k8s.io/managed` | Finalizer | `PodFinalizer`, [`pkg/controller/jobs/pod/constants/constants.go:22`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L22) (same string as the label) | Pod webhook | Pod controller (`pod_controller.go`), after the Pod is finished or the group is done |
| `kueue.x-k8s.io/admission` | Scheduling gate | `SchedulingGateName`, [`pkg/controller/jobs/pod/constants/constants.go:24`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go#L24) | Pod webhook, group reconcilers | Pod controller at admission |
| `kueue.x-k8s.io/topology` | Scheduling gate | `TopologySchedulingGate`, [`apis/kueue/v1beta2/topology_types.go:75`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go#L75) | Pod webhook / PodSet builder for TAS PodSets | TAS topology ungater |
| `kueue.x-k8s.io/elastic-job` | Scheduling gate | `ElasticJobSchedulingGate`, [`apis/kueue/v1beta2/constants.go:27`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/constants.go#L27) | Job, RayCluster, RayService and SparkApplication webhooks for elastic jobs | Elastic job ungater ([`elastic_job_ungater.go:186`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/elasticjobs/elastic_job_ungater.go#L186)), for the Pods of the active admitted slice |
| `kueue.x-k8s.io/capacity-buffer` | Scheduling gate | `CapacityBufferSchedulingGate`, [`apis/kueue/v1alpha1/capacitybufferconfig_types.go:30`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/capacitybufferconfig_types.go#L30) | Job reconciler (`addCapacityBufferGate`) | CapacityBuffer controller |
| `kueue.x-k8s.io/multikueue` | Preemption gate | `MultiKueuePreemptionGate`, [`pkg/controller/constants/constants.go:81`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L81) | MultiKueue on remote Workloads | MultiKueue. See [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md). |
| `kueue.x-k8s.io/concurrent-admission` | Preemption gate | `ConcurrentAdmissionPreemptionGate`, [`pkg/controller/constants/constants.go:85`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go#L85) | Concurrent Admission on each Variant | Concurrent Admission |

## Controller names and other reserved values

| Value | Used as | Constant and code |
|---|---|---|
| `kueue.x-k8s.io/multikueue` | `AdmissionCheck.spec.controllerName` | `MultiKueueControllerName`, [`apis/kueue/v1beta2/multikueue_types.go:37`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go#L37) |
| `kueue.x-k8s.io/provisioning-request` | `AdmissionCheck.spec.controllerName` | `ProvisioningRequestControllerName`, [`apis/kueue/v1beta2/provisioningrequestconfig_types.go:29`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/provisioningrequestconfig_types.go#L29) |
| `kueue.x-k8s.io/capacity-buffer` | `AdmissionCheck.spec.controllerName` | `CapacityBufferControllerName`, [`apis/kueue/v1alpha1/capacitybufferconfig_types.go:27`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/capacitybufferconfig_types.go#L27) |
| `kueue.x-k8s.io/local-capacity` | `CapacityProvider.spec.controllerName` | `ControllerName`, [`pkg/controller/core/localcapacity/reconciler.go:54`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localcapacity/reconciler.go#L54) |
| `kueue.x-k8s.io/multikueue-dispatcher-all-at-once`, `kueue.x-k8s.io/multikueue-dispatcher-incremental` | `multiKueue.dispatcherName` in the Configuration | [`apis/config/v1beta2/configuration_types.go:451`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go#L451) |
| `kueue.x-k8s.io/manager` | TrainJob `spec.runtimePatches[].manager` | `KueueManagerName`, [`pkg/controller/jobs/trainjob/runtimepatch/runtimepatch.go:24`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/trainjob/runtimepatch/runtimepatch.go#L24) |
| `kueue.x-k8s.io/_UNTRACKED_VALUE_` | Value of a custom metric label outside `trackedValues` | `UntrackedCustomLabelValue`, [`apis/config/v1beta2/configuration_types.go:238`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go#L238) |

## Condition types

The table lists the condition types, not the reasons. The reasons are next to each type in the same file.[^apis-kueue-v1beta2-workload_types.go]

| Object | Condition type | Constant and code | Meaning |
|---|---|---|---|
| Workload | `QuotaReserved` | `WorkloadQuotaReserved`, [`apis/kueue/v1beta2/workload_types.go:1040`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1040) | The scheduler reserved quota in a ClusterQueue. |
| Workload | `Admitted` | `WorkloadAdmitted`, [`apis/kueue/v1beta2/workload_types.go:1032`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1032) | Quota is reserved and all AdmissionChecks are `Ready`. |
| Workload | `Evicted` | `WorkloadEvicted`, [`apis/kueue/v1beta2/workload_types.go:1137`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1137) | Kueue evicted the Workload; the reason tells why (`Preempted`, `PodsReadyTimeout`, `Deactivated`, ...). |
| Workload | `Preempted` | `WorkloadPreempted`, [`apis/kueue/v1beta2/workload_types.go:1144`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1144) | Detail for a preemption (`InClusterQueue`, `InCohortReclamation`, ...). |
| Workload | `Requeued` | `WorkloadRequeued`, [`apis/kueue/v1beta2/workload_types.go:1147`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1147) | The Workload was put back in the queue after an eviction. |
| Workload | `PodsReady` | `WorkloadPodsReady`, [`apis/kueue/v1beta2/workload_types.go:1115`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1115) | Enough Pods are ready ([wait-for-pods-ready](wait-for-pods-ready.md)). |
| Workload | `PodsScheduled` | `WorkloadPodsScheduled`, [`apis/kueue/v1beta2/workload_types.go:1126`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1126) | All required Pods are scheduled (gate `WaitForPodsReadyUnscheduledTimeout` (Alpha)). |
| Workload | `Finished` | `WorkloadFinished`, [`apis/kueue/v1beta2/workload_types.go:1111`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1111) | The job finished (succeeded or failed). |
| Workload | `DeactivationTarget` | `WorkloadDeactivationTarget`, [`apis/kueue/v1beta2/workload_types.go:1151`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1151) | Temporary: Kueue will deactivate the Workload. |
| Workload | `WaitingForReplacementPods` | `WorkloadWaitingForReplacementPods`, [`apis/kueue/v1beta2/workload_types.go:1155`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1155) | A Pod group misses Pods. |
| Workload | `BlockedOnPreemptionGates` | `WorkloadBlockedOnPreemptionGates`, [`apis/kueue/v1beta2/workload_types.go:1037`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1037) | A preemption gate blocked the preemption. |
| Workload | `PartiallyPreempted` | `WorkloadPartiallyPreempted`, [`apis/kueue/v1beta2/workload_types.go:1164`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go#L1164) | Alpha, gate `PartialPreemption`. |
| ClusterQueue, LocalQueue, AdmissionCheck, MultiKueueCluster | `Active` | `ClusterQueueActive` [`apis/kueue/v1beta2/clusterqueue_types.go:29`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L29), `LocalQueueActive` [`apis/kueue/v1beta2/localqueue_types.go:156`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/localqueue_types.go#L156), `AdmissionCheckActive` [`apis/kueue/v1beta2/admissioncheck_types.go:101`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/admissioncheck_types.go#L101), `MultiKueueClusterActive` [`apis/kueue/v1beta2/multikueue_types.go:25`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go#L25) | The object can be used. |
| ClusterQueue, Cohort | `EffectiveQuotaActive` | `EffectiveQuotaActive`, [`apis/kueue/v1beta2/clusterqueue_types.go:35`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L35) | `status.effectiveQuotas` is in effect (gate `DynamicQuotaOrchestration` (Alpha)). |
| CapacityProvider | `CapacitySynchronized` | [`apis/kueue/v1alpha1/capacityprovider_types.go:139`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/capacityprovider_types.go#L139) | Alpha DQO. |
| DynamicQuotaOrchestrator | `EffectiveCapacityComputed`, `Distributed` | [`apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go:184`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go#L184) | Alpha DQO. |
| Pod | `TerminationTarget` | `ConditionTypeTerminationTarget`, [`pkg/controller/jobs/pod/pod_controller.go:78`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_controller.go#L78) | The Pod controller set it on a Pod that it stops. |

## Related pages

- [workload](workload.md) — the Workload object and its conditions.
- [integration-plain-pod](integration-plain-pod.md) — Pod group annotations.
- [topology-aware-scheduling](topology-aware-scheduling.md) — the TAS annotations.
- [elastic-jobs](elastic-jobs.md) — workload slices.
- [multikueue](multikueue.md) — origin labels and the MultiKueue gates.
- [feature-gates](feature-gates.md) — the gates that control many of these keys.
- [configuration-api](configuration-api.md) — `labelKeysToCopy`, `annotationKeysToCopy` and `multiKueue.origin`.

[^pkg-constants-constants.go]: [`pkg/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/constants/constants.go)
[^pkg-controller-constants-constants.go]: [`pkg/controller/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/constants/constants.go)
[^pkg-controller-jobs-pod-constants-constants.go]: [`pkg/controller/jobs/pod/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/constants/constants.go)
[^apis-kueue-v1beta2-constants.go]: [`apis/kueue/v1beta2/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/constants.go)
[^apis-kueue-v1beta2-topology_types.go]: [`apis/kueue/v1beta2/topology_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/topology_types.go)
[^apis-kueue-v1beta2-multikueue_types.go]: [`apis/kueue/v1beta2/multikueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/multikueue_types.go)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/workload_types.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go)
[^site-data-labels_and_annotations.yaml]: [`site/data/labels_and_annotations.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/data/labels_and_annotations.yaml)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^pr-19177]: [PR #19177](https://github.com/kubernetes-sigs/kueue/pull/19177)
