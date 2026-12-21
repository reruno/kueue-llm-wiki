---
type: Feature
title: Workload-Aware Scheduling (WAS) and the scheduling simulator
description: How Kueue uses the kube-scheduler code in sigs.k8s.io/scheduler-library to check node feasibility and to plan Pod placement and preemption, behind two alpha feature gates.
tags: [advanced-scheduling]
sources:
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go
  - id: apis-kueue-v1beta2-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/constants.go
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueue/app/server.go
  - id: pkg-cache-scheduler-simulator-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/interface.go
  - id: pkg-cache-scheduler-simulator-types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/types.go
  - id: pkg-cache-scheduler-was-simulator_factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/simulator_factory.go
  - id: pkg-cache-scheduler-was-scheduler_simulator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go
  - id: pkg-cache-scheduler-was-scheduler_simulator_stub.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator_stub.go
  - id: pkg-cache-scheduler-was-virtual_pods.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_pods.go
  - id: pkg-cache-scheduler-was-virtual_podgroups.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_podgroups.go
  - id: pkg-cache-scheduler-was-preemptions.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/preemptions.go
  - id: pkg-cache-scheduler-podtracker-pod_tracker.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/podtracker/pod_tracker.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/cache.go
  - id: pkg-cache-scheduler-snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go
  - id: pkg-cache-scheduler-clusterqueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go
  - id: pkg-cache-scheduler-native_node_evaluator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/native_node_evaluator.go
  - id: pkg-controller-tas-pod_usage_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/pod_usage_controller.go
  - id: pkg-controller-core-helpers.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/helpers.go
  - id: pkg-webhooks-clusterqueue_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/clusterqueue_webhook.go
  - id: pkg-scheduler-assignment-planner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/planner.go
  - id: pkg-scheduler-assignment-plannerfactory-planner_factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/plannerfactory/planner_factory.go
  - id: pkg-scheduler-assignment-native-native.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/native/native.go
  - id: pkg-scheduler-assignment-was-was_planner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/workload_types.go
  - id: go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/go.mod
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/make/test.mk
  - id: test-e2e-singlecluster-wasapi-job_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/singlecluster/wasapi/job_test.go
  - id: issue-8871
    resource: https://github.com/kubernetes-sigs/kueue/issues/8871
  - id: issue-13151
    resource: https://github.com/kubernetes-sigs/kueue/issues/13151
  - id: issue-17427
    resource: https://github.com/kubernetes-sigs/kueue/issues/17427
  - id: issue-18192
    resource: https://github.com/kubernetes-sigs/kueue/issues/18192
  - id: issue-18962
    resource: https://github.com/kubernetes-sigs/kueue/issues/18962
  - id: issue-20265
    resource: https://github.com/kubernetes-sigs/kueue/issues/20265
  - id: pr-12256
    resource: https://github.com/kubernetes-sigs/kueue/pull/12256
  - id: pr-13555
    resource: https://github.com/kubernetes-sigs/kueue/pull/13555
  - id: pr-14203
    resource: https://github.com/kubernetes-sigs/kueue/pull/14203
  - id: pr-14551
    resource: https://github.com/kubernetes-sigs/kueue/pull/14551
  - id: pr-15412
    resource: https://github.com/kubernetes-sigs/kueue/pull/15412
  - id: pr-15436
    resource: https://github.com/kubernetes-sigs/kueue/pull/15436
  - id: pr-15720
    resource: https://github.com/kubernetes-sigs/kueue/pull/15720
  - id: pr-16347
    resource: https://github.com/kubernetes-sigs/kueue/pull/16347
  - id: pr-16362
    resource: https://github.com/kubernetes-sigs/kueue/pull/16362
  - id: pr-16483
    resource: https://github.com/kubernetes-sigs/kueue/pull/16483
  - id: pr-17402
    resource: https://github.com/kubernetes-sigs/kueue/pull/17402
  - id: pr-17605
    resource: https://github.com/kubernetes-sigs/kueue/pull/17605
  - id: pr-17679
    resource: https://github.com/kubernetes-sigs/kueue/pull/17679
  - id: pr-17680
    resource: https://github.com/kubernetes-sigs/kueue/pull/17680
  - id: pr-17681
    resource: https://github.com/kubernetes-sigs/kueue/pull/17681
  - id: pr-17809
    resource: https://github.com/kubernetes-sigs/kueue/pull/17809
  - id: pr-18514
    resource: https://github.com/kubernetes-sigs/kueue/pull/18514
  - id: pr-19152
    resource: https://github.com/kubernetes-sigs/kueue/pull/19152
  - id: pr-19154
    resource: https://github.com/kubernetes-sigs/kueue/pull/19154
  - id: pr-19877
    resource: https://github.com/kubernetes-sigs/kueue/pull/19877
  - id: pr-20967
    resource: https://github.com/kubernetes-sigs/kueue/pull/20967
  - id: issue-21121
    resource: https://github.com/kubernetes-sigs/kueue/issues/21121
  - id: pr-17481
    resource: https://github.com/kubernetes-sigs/kueue/pull/17481
  - id: pkg-cache-scheduler-tas_flavor_snapshot.go-build-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/tas_flavor_snapshot.go#L1320-L1354
  - id: pkg-cache-scheduler-was-virtual_podgroups.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_podgroups.go#L84-L105
  - id: pkg-scheduler-assignment-was-was_planner.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go#L216-L222
  - id: pkg-scheduler-flavorassigner-assignment.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/assignment.go#L127-L148
  - id: pr-20692
    resource: https://github.com/kubernetes-sigs/kueue/pull/20692
  - id: pkg-cache-scheduler-snapshot.go-simulators-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L478-L550
  - id: pkg-cache-scheduler-snapshot.go-simulatorfor-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/snapshot.go#L670-L682
  - id: pr-17677
    resource: https://github.com/kubernetes-sigs/kueue/pull/17677
  - id: pkg-cache-scheduler-was-committed-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go#L212-L224
  - id: pkg-cache-scheduler-tas_nodes_cache.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_nodes_cache.go#L57-L77
  - id: pr-21134
    resource: https://github.com/kubernetes-sigs/kueue/pull/21134
  - id: pkg-cache-scheduler-was-virtual_podgroups.go-228b
    resource: https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/was/virtual_podgroups.go#L83-L126
  - id: issue-20725
    resource: https://github.com/kubernetes-sigs/kueue/issues/20725
  - id: pkg-scheduler-scheduler.go-L1108
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1108-L1117
  - id: pkg-cache-queue-cluster_queue.go-L881
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L881-L894
  - id: pkg-util-wait-backoff.go-L95
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/util/wait/backoff.go#L95-L98
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "228b26ad08dacbf52323bf1e0847acd7a78bf6e7"
---

# Workload-Aware Scheduling (WAS) and the scheduling simulator

**Stage: alpha.** All of this page is behind two alpha feature gates that are off by default.

Workload-Aware Scheduling (WAS) is a Kubernetes effort that makes kube-scheduler place a group of Pods as one unit, with gangs, topology and DRA.
In Kueue, "WAS" names the work that lets the Kueue scheduler use the kube-scheduler code to decide where the Pods of a Workload can go.
Kueue embeds the library `sigs.k8s.io/scheduler-library` for this.[^go.mod]
The library runs the kube-scheduler plugins on an in-memory copy of the cluster, so Kueue can simulate a placement without a change to the cluster.
The umbrella issue is [#8871](https://github.com/kubernetes-sigs/kueue/issues/8871).[^issue-8871]

WAS is not an AdmissionCheck.
The simulation runs inside the Kueue scheduler, during quota reservation, when the scheduler calculates the assignment of a Workload.
It is used only for TAS: `SchedulerLibraryIntegration` depends on `TopologyAwareScheduling`.[^pkg-features-kube_features.go]

## Feature gates

| Gate | Stage | Since | Depends on | Effect |
| :--- | :--- | :--- | :--- | :--- |
| `SchedulerLibraryIntegration` | Alpha, off | 0.19 | `TopologyAwareScheduling` | Builds the simulator factory. The scheduler-library checks node feasibility for TAS. Kueue logic still calculates the assignment. |
| `SchedulerLibraryDeepIntegration` | Alpha, off | 0.21 | `SchedulerLibraryIntegration` | Lets a ClusterQueue select the deep planner, which gives Pod placement and preemption to the scheduler-library `ScheduleWorkload()`. |

The gate declarations are in [`pkg/features/kube_features.go:635`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/features/kube_features.go#L635) and [`pkg/features/kube_features.go:889`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/features/kube_features.go#L889).
The dependencies are at [`pkg/features/kube_features.go:1168`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/features/kube_features.go#L1168), and the stages at [`pkg/features/kube_features.go:1493`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/features/kube_features.go#L1493) and [`pkg/features/kube_features.go:1618`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/features/kube_features.go#L1618).[^pkg-features-kube_features.go]
The TAS dependency came in [PR #16362](https://github.com/kubernetes-sigs/kueue/pull/16362).[^pr-16362]

## Assignment planners

The Kueue scheduler calculates an assignment with an `assignment.Planner`.
`Planner.Plan` takes the initial flavor assignment and returns a `Plan` with the final assignment, the preemption targets and an optional `Error`.[^pkg-scheduler-assignment-planner.go]
`Plan.CanFit()` is true for `Fit`, or for `Preempt` with at least one target ([`pkg/scheduler/assignment/planner.go:52`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/planner.go#L52)).
`Scheduler.getAssignments` calls `plannerfactory.NewPlanner` and then `Plan` ([`pkg/scheduler/scheduler.go:1936`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/scheduler/scheduler.go#L1936)).[^pkg-scheduler-scheduler.go]
For partial admission, the scheduler calls the same planner again with smaller counts.

There are three planner names, of type `AssignmentPlannerName` ([`apis/kueue/v1beta2/constants.go:52`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/constants.go#L52)):[^apis-kueue-v1beta2-constants.go]

| Name | Planner | Node feasibility | Placement and preemption |
| :--- | :--- | :--- | :--- |
| `KueueNative` | `native.NewPlanner` | `Snapshot.NativeNodeEvaluator` (Kueue code) | Kueue TAS algorithm and Kueue preemption |
| `KubeSchedulerShallowIntegration` | `native.NewPlanner` | `Snapshot.ShallowSimulator` (scheduler-library) | Kueue TAS algorithm and Kueue preemption |
| `KubeSchedulerDeepIntegration` | `was.NewPlanner` | `Snapshot.DeepSimulator` (scheduler-library) | scheduler-library `ScheduleWorkload()`, with Kueue preemption candidates |

`plannerfactory.NewPlanner` makes this choice ([`pkg/scheduler/assignment/plannerfactory/planner_factory.go:34`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/plannerfactory/planner_factory.go#L34)).[^pkg-scheduler-assignment-plannerfactory-planner_factory.go]
If a Workload uses DRA devices and its ClusterQueue selects `KubeSchedulerDeepIntegration`, `NewPlanner` returns an error and Kueue does not admit the Workload.

### How a ClusterQueue gets its planner

The ClusterQueue annotation `kueue.x-k8s.io/scheduling-assignment-planner` (`PreferredAssignmentPlannerAnnotation`) selects the planner ([`apis/kueue/v1beta2/constants.go:29`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/constants.go#L29)).[^apis-kueue-v1beta2-constants.go]
The annotation has an effect only when `SchedulerLibraryDeepIntegration` is on.
The cache resolves the planner in `determinePlanner` ([`pkg/cache/scheduler/clusterqueue.go:266`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go#L266)):[^pkg-cache-scheduler-clusterqueue.go]

```mermaid
flowchart TD
    A{"SchedulerLibraryDeepIntegration on?"} -- yes --> B{"ClusterQueue has the<br/>scheduling-assignment-planner annotation?"}
    B -- yes --> C["planner = annotation value"]
    B -- no --> D["KueueNative"]
    A -- no --> E{"SchedulerLibraryIntegration on?"}
    E -- yes --> F["KubeSchedulerShallowIntegration"]
    E -- no --> D
```

- The ClusterQueue webhook accepts only the three planner names. It allows an unchanged value on update, so an old object stays valid ([`pkg/webhooks/clusterqueue_webhook.go:405`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/clusterqueue_webhook.go#L405)).[^pkg-webhooks-clusterqueue_webhook.go]
- A change of the annotation counts as a spec change only when the deep gate is on ([`pkg/controller/core/helpers.go:36`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/helpers.go#L36)).[^pkg-controller-core-helpers.go]
- ClusterQueues with different planners can share one cluster and one scheduling cycle.[^pr-19877]

Before [PR #19877](https://github.com/kubernetes-sigs/kueue/pull/19877), the gates alone selected the mode for the whole cluster ([PR #16347](https://github.com/kubernetes-sigs/kueue/pull/16347)).[^pr-16347]
A first per-ClusterQueue version used the annotation `kueue.x-k8s.io/scheduling-simulation-strategy` with two values ([PR #19154](https://github.com/kubernetes-sigs/kueue/pull/19154)).[^pr-19154]
PR #19877 replaced it with the current annotation and three planners, so a ClusterQueue can stay on the native planner when the deep gate is on.[^pr-19877]

## The simulator

### Interfaces

The interfaces are in [`pkg/cache/scheduler/simulator/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/interface.go).[^pkg-cache-scheduler-simulator-interface.go]

| Interface | Line | Methods |
| :--- | :--- | :--- |
| `Factory` | [61](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/interface.go#L61) | `NewSimulator(ctx, nodes, pods *podtracker.Tracker, options...)` |
| `SchedulerSimulator` | [67](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/interface.go#L67) | `FindFeasibleNodes`, `Simulate`, `PreemptWorkload`, `PreemptPods`, `ScheduleWorkload`, `AddPodGroup`, `RemovePodGroup`, `AddCompositePodGroup`, `RemoveCompositePodGroup` |
| `NodeFeasibilityEvaluator` | [102](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/interface.go#L102) | `FindFeasibleNodes(ctx, candidates, requirements, stats)` |

Two types implement `NodeFeasibilityEvaluator`: `wasSimulator` and `nativeNodeEvaluator` ([`pkg/cache/scheduler/native_node_evaluator.go:36`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/native_node_evaluator.go#L36)).[^pkg-cache-scheduler-native_node_evaluator.go]
The native evaluator skips nodes that are not schedulable and ready. Then it checks taints, the node selector and node affinity in Kueue code.
The TAS code calls `FindFeasibleNodes` on the evaluator that the planner gives it.
See [topology-aware-scheduling](topology-aware-scheduling.md) for the TAS algorithm.

The integration code lives behind these interfaces in one package, `pkg/cache/scheduler/was`.
The 0.19 plan gave the reason: if the integration fails, the project can delete one package.[^issue-8871]

### Start-up and the build tag

When `SchedulerLibraryIntegration` is on, the manager calls `was.NewWASSimulatorFactory` and gives the factory to the scheduler cache ([`cmd/kueue/app/server.go:270`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueue/app/server.go#L270)).[^cmd-kueue-app-server.go]
If the factory fails, the manager does not start.

The files that import the scheduler-library have the build constraint `//go:build !exclude_scheduler_library`.[^pkg-cache-scheduler-was-simulator_factory.go]
With the tag `exclude_scheduler_library`, the stub `NewWASSimulatorFactory` returns an error that tells the operator to disable the gate.[^pkg-cache-scheduler-was-scheduler_simulator_stub.go]
The stub is not a fallback simulator: with the tag, the gate cannot be on.
No Makefile target at this commit sets the tag.
The WAS unit and integration test files have the constraint `!exclude_scheduler_library`, so a build with the tag skips them.[^pkg-cache-scheduler-was-simulator_factory.go]

### Scheduler profiles

`newWASSchedulerConfig` builds two kube-scheduler profiles on the same simulator ([`pkg/cache/scheduler/was/simulator_factory.go:102`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/simulator_factory.go#L102)):[^pkg-cache-scheduler-was-simulator_factory.go]

| Profile | Used by | Plugins |
| :--- | :--- | :--- |
| `feasibilityProfileScheduler` | `FindFeasibleNodes` | QueueSort, DefaultBinder, NodeUnschedulable, TaintToleration, NodeAffinity, NodePorts, GangScheduling |
| `placementProfileScheduler` | `ScheduleWorkload` | the same plugins, plus NodeResourcesFit (`LeastAllocated`), TopologyAware and DefaultPreemption |

The feasibility profile has no NodeResourcesFit. In the shallow mode, the Kueue TAS code counts the node capacity.
The simulator sets `spec.schedulerName` of each simulated Pod to the profile name, so a custom scheduler name on the Pod template does not matter.[^pkg-cache-scheduler-was-scheduler_simulator.go]
Before [PR #19152](https://github.com/kubernetes-sigs/kueue/pull/19152), the simulator had one profile, and the deep gate made `FindFeasibleNodes` and `ScheduleWorkload` exclusive.
Two profiles let the native and the deep planners work in the same cycle.[^pr-19152]
The `NodePorts` plugin came in [PR #13555](https://github.com/kubernetes-sigs/kueue/pull/13555), so a node with a used `hostPort` is not feasible.[^pr-13555]

The factory backs the scheduler-library informers with a fake clientset, so the library does not watch the cluster itself.
The plugins read the cluster only from the snapshot.[^pkg-cache-scheduler-was-simulator_factory.go]

### Cluster state: the Pod tracker and virtual Pods

The scheduler cache keeps the Pods in a `podtracker.Tracker`.
The tracker indexes Pods by namespace and name, and by the `kueue.x-k8s.io/workload` annotation ([`pkg/cache/scheduler/podtracker/pod_tracker.go:39`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/podtracker/pod_tracker.go#L39)).[^pkg-cache-scheduler-podtracker-pod_tracker.go]
The TAS `PodUsageReconciler` calls `Cache.TrackPod` for a Pod that has a node and is not terminated, and `Cache.UntrackPod` for other Pods ([`pkg/controller/tas/pod_usage_controller.go:143`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/pod_usage_controller.go#L143)).[^pkg-controller-tas-pod_usage_controller.go]
If `UntrackPod` frees a node, the reconciler records the node, and a batch drainer later requeues inadmissible Workloads.
`Cache.TrackPod` logs at V(3) when a Pod has no Workload annotation, because the simulation cannot map that Pod to a Workload for preemption ([`pkg/cache/scheduler/cache.go:283`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/cache.go#L283)).[^pkg-cache-scheduler-cache.go]
The tracker moved out of the `was` package in [PR #17809](https://github.com/kubernetes-sigs/kueue/pull/17809).[^pr-17809]

The Workload annotation makes the mapping from a Workload to its Pods possible.
[PR #14551](https://github.com/kubernetes-sigs/kueue/pull/14551) added it to the Pods when `SchedulerLibraryIntegration` is on.[^pr-14551]
Since [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412), Kueue adds it to the Pod template of every job.[^pr-15412]
See [job-framework-interface](job-framework-interface.md).

At each scheduling cycle, `Cache.setupTAS` makes the snapshot evaluators ([`pkg/cache/scheduler/snapshot.go:479`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L479)):[^pkg-cache-scheduler-snapshot.go]

1. It always sets `NativeNodeEvaluator`.
2. For each planner that an active, TAS-using ClusterQueue selects, it calls `Factory.NewSimulator` with all nodes, the Pod tracker and the assumed Workloads. See "One simulator for each integration" below.
3. If `KueueDRADeviceFeasibility` is on, it wraps the native evaluator and each simulator that exists with the DRA checker. See [dra](dra.md).

`wasSimulatorFactory.NewSimulator` clones the tracker ([`pkg/cache/scheduler/was/simulator_factory.go:144`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/was/simulator_factory.go#L144)).[^pkg-cache-scheduler-was-simulator_factory.go]
For each assumed Workload, it makes virtual Pods from the TAS `TopologyAssignment`.
If there are virtual Pods, they replace the real Pods of that Workload in the clone.
Thus the simulator sees the capacity of a Workload that holds quota but has no running Pods yet.
`VirtualPodsForWorkload` makes Pods only for PodSets whose lowest topology level is the hostname ([`pkg/cache/scheduler/was/virtual_pods.go:117`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_pods.go#L117)).[^pkg-cache-scheduler-was-virtual_pods.go]
Virtual Pods came in [PR #15720](https://github.com/kubernetes-sigs/kueue/pull/15720).[^pr-15720]
The factory keeps them per Workload UID and `resourceVersion`, so it does not make them again in each cycle ([PR #18514](https://github.com/kubernetes-sigs/kueue/pull/18514)).[^pr-18514]

The simulator also keeps an "empty" cluster: the same nodes with only the Pods that belong to no Workload.
It builds this cluster on the first request only.
A request with `SimulateEmpty` uses it to ask what fits if Kueue preempts all Workloads.[^pkg-cache-scheduler-was-scheduler_simulator.go][^pkg-cache-scheduler-simulator-types.go]
Before [PR #15436](https://github.com/kubernetes-sigs/kueue/pull/15436), that question used the current cluster, so a `hostPort` that a victim held made the node look unusable, and Kueue never tried preemption.[^pr-15436]

### Simulator methods

- `FindFeasibleNodes` makes a dummy Pod from `PodRequirements.PodTemplate` and calls the library `CanSchedulePod` on the candidate nodes. It writes the count of rejected nodes to `NodeExclusionStats.SchedulerLibraryNoFit` ([`pkg/cache/scheduler/was/scheduler_simulator.go:97`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go#L97)).
- `Simulate(fn)` runs `fn` in a library transaction and always reverts it ([line 186](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go#L186)).
- `PreemptWorkload` removes the tracked Pods of one Workload and returns a revert function ([line 154](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go#L154)). Pods without the Workload annotation stay, so the simulation can be stricter than the real cluster.
- `PreemptPods` removes single Pods by key and UID, for the TAS residual-Pod checks.
- `ScheduleWorkload` calls the library `ScheduleWorkload` with `DryRun: true` and returns a placement for each Pod ([line 193](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go#L193)). A Pod that the library does not report gets the reason `skipped`.[^pkg-cache-scheduler-was-scheduler_simulator.go]

`Snapshot.SimulatePodRemoval` calls `PreemptWorkload` for the preemption targets when the native planner recalculates TAS after preemption ([`pkg/cache/scheduler/snapshot.go:686`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/snapshot.go#L686)).[^pkg-cache-scheduler-snapshot.go]

### One simulator for each integration (pr-20692)

Since PR #20692, the snapshot holds two simulators: `ShallowSimulator` for `KubeSchedulerShallowIntegration` and `DeepSimulator` for `KubeSchedulerDeepIntegration`.[^pr-20692]
Before, one `SchedulingSimulator` served both planners. PR #19154 made it possible to use both planners in one cluster, on different ClusterQueues.
`Cache.setupTAS` calls `needsSimulator` for each planner. It makes a simulator only when an active, TAS-using ClusterQueue selects that planner. Thus a cluster with only one planner builds one simulator.[^pkg-cache-scheduler-snapshot.go-simulators-a3b8]
With `KueueDRADeviceFeasibility`, the DRA checker wraps each simulator that exists.
`Snapshot.SimulatorFor(cq)` returns the simulator for the planner of the ClusterQueue, or `nil` for the native planner. The WAS planner always uses `DeepSimulator`.[^pkg-cache-scheduler-snapshot.go-simulatorfor-a3b8]
The reason for the split is the handling of "committed victims" in the deep integration: the WAS API needs these victims removed from its `ClusterSnapshot` before `ScheduleWorkload`, but the shallow integration must see them as native Kueue does. [PR #17677](https://github.com/kubernetes-sigs/kueue/pull/17677) added the simulator option `WithCommittedPreemptionVictims`.[^pr-17677]
With this option, `ScheduleWorkload` gives the victims to the library as `CommittedVictims` and removes them from the potential victims.[^pkg-cache-scheduler-was-committed-a3b8]
At this commit, only tests use the option. The WAS planner does not give committed victims to the simulator.[^pkg-scheduler-assignment-was-was_planner.go]
PR #20666 and PR #18828 propose to use the option in the planner.[^pr-20692]

## Shallow integration

With `SchedulerLibraryIntegration` on and the deep gate off, every ClusterQueue uses `KubeSchedulerShallowIntegration`.
The native planner runs as usual, but the scheduler-library answers the question "can this Pod run on this node?".[^pkg-scheduler-assignment-native-native.go]
With `SchedulerLibraryIntegration` on, the TAS node cache keeps nodes that are not Ready or have `spec.unschedulable`.
The TAS snapshot still skips these nodes, unless the lowest topology level is the hostname. For a hostname level, the node evaluator of the planner does the check: the simulator plugins, such as `NodeUnschedulable`, or the native evaluator ([PR #14203](https://github.com/kubernetes-sigs/kueue/pull/14203)).[^pr-14203][^pkg-cache-scheduler-tas_nodes_cache.go-a3b8]
The first draft of this integration was [PR #12256](https://github.com/kubernetes-sigs/kueue/pull/12256). It was closed and replaced by smaller PRs.[^pr-12256]

## Deep integration

With the deep gate on and the planner `KubeSchedulerDeepIntegration`, `wasPlanner.Plan` gives the placement to the scheduler-library ([`pkg/scheduler/assignment/was/was_planner.go:59`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go#L59)):[^pkg-scheduler-assignment-was-was_planner.go]

1. If the initial assignment is `NoFit`, it returns the assignment without a change.
2. It builds the virtual PodGroup tree with `was.BuildVirtualPodGroups` ([`pkg/cache/scheduler/was/virtual_podgroups.go:167`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/was/virtual_podgroups.go#L167)). Leaves are `scheduling.k8s.io/v1beta1` PodGroups with a gang `minCount`. Inner nodes are `scheduling.k8s.io/v1alpha3` CompositePodGroups. The tree follows the TAS required and slice topology of the PodSets.[^pkg-cache-scheduler-was-virtual_podgroups.go]
3. It builds candidate virtual Pods for the assignment. Each Pod points to its leaf PodGroup.
4. It adds the groups to the simulator, and removes them when `Plan` returns.
5. If the mode is `Fit`, it calls `ScheduleWorkload`. If some Pods do not fit and the result has no errors, it lowers those PodSets to `Preempt`. It does not do this when the Workload has unhealthy nodes.
6. If the mode is `Preempt` and the Workload has no unhealthy nodes, it walks the Kueue preemption strategies. For each strategy, it calls `ScheduleWorkload` with the strategy candidates as potential victims and the strategy as the preemption filter. The first strategy that places all Pods with targets wins.
7. If no strategy works, it simulates on the empty cluster. If the Workload fits there, Kueue reserves the TAS capacity while the Workload waits for quota.
8. If a Pod still fails, the PodSet and the assignment become `NoFit` with the `QuotaReserved` reason `SchedulingSimulationFailed`.[^apis-kueue-v1beta2-workload_types.go]
9. Otherwise, the per-node Pod counts become the `TopologyAssignment` of each PodSet.

The virtual PodGroups exist only in the simulator. Kueue does not create PodGroup objects in the API server.
The hierarchy came in [PR #17605](https://github.com/kubernetes-sigs/kueue/pull/17605). See [gang-scheduling](gang-scheduling.md) for the difference from Kueue gang semantics.[^pr-17605]
The first planner draft ([PR #16483](https://github.com/kubernetes-sigs/kueue/pull/16483)) rejected all preemption.[^pr-16483]
PRs [#17679](https://github.com/kubernetes-sigs/kueue/pull/17679), [#17680](https://github.com/kubernetes-sigs/kueue/pull/17680) and [#17681](https://github.com/kubernetes-sigs/kueue/pull/17681) added preemption for missing topology capacity and for missing quota.[^pr-17679][^pr-17680][^pr-17681]
The simulator maps library victims back to Workload keys through the Pod tracker ([`pkg/cache/scheduler/was/preemptions.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/preemptions.go)).[^pkg-cache-scheduler-was-preemptions.go]

Limits of the deep planner at this commit:

- A preferred topology request returns `ErrUnsupportableWorkload` with the reason `PreferredTopologyNotSupported`. A tree deeper than 4 returns `HierarchyDepthExceeded`.[^pkg-cache-scheduler-was-virtual_podgroups.go] The job then stays suspended without a Warning event ([issue #17427](https://github.com/kubernetes-sigs/kueue/issues/17427)).[^issue-17427]
- Workloads with DRA devices are rejected (see above).
- An unsupported Workload blocks a `StrictFIFO` ClusterQueue ([issue #20725](https://github.com/kubernetes-sigs/kueue/issues/20725)). When `getAssignments` returns an error, `nominate` logs it, sets the `QuotaReserved` reason `AssignmentError`, and leaves the requeue reason empty (`RequeueReasonGeneric`)[^pkg-scheduler-scheduler.go-L1108]. `ClusterQueue.RequeueIfNotPresent` puts the Workload back in `active` for `StrictFIFO`, because only `RequeueReasonNamespaceMismatch` is not immediate there. `BestEffortFIFO` puts it in the inadmissible list[^pkg-cache-queue-cluster_queue.go-L881]. Thus, in a `StrictFIFO` queue, the Workload retries with the scheduler backoff (at most 10 ms), logs an error each time, and blocks the Workloads behind it[^pkg-util-wait-backoff.go-L95][^issue-20725]. Before PR #19154, the webhook rejected a preferred topology request, so such a Workload could not enter the queue.
- Known bugs on main: a scheduler panic when the library places a Pod on a node outside the TAS topology ([issue #20265](https://github.com/kubernetes-sigs/kueue/issues/20265)), wrong Pod mapping for Concurrent Admission Variants ([issue #18192](https://github.com/kubernetes-sigs/kueue/issues/18192)), and no preemption of quota-reserving Workloads without Pods ([issue #18962](https://github.com/kubernetes-sigs/kueue/issues/18962)).[^issue-20265][^issue-18192][^issue-18962]

### The node-outside-topology panic (issue-20265)

`TASFlavorSnapshot.BuildTopologyAssignmentsForPodSet` maps each node of the library placement to a leaf with `s.nodeToDomain`. On main it does not check that the node is in the map. A node that the TAS snapshot excluded thus gives a missing leaf, and the `kueue-controller-manager` process exits[^pkg-cache-scheduler-tas_flavor_snapshot.go-build-a3b8][^issue-20265]. Release-only: the release-0.21 branch has a guard ([PR #20967](https://github.com/kubernetes-sigs/kueue/pull/20967), a cherry-pick of the guard part of PR #20798). On that branch, such a placement fails the assignment. The planner records `NoFit` with `SchedulingSimulationFailed` for each failed PodSet and sets no preemption targets. The failure message lists at most three sorted node names, then a count[^pr-20967]. PR #20798 proposes the same guard for main.

### History: a long `podSetGroupName` panicked the deep planner (issue-21121)

Before [PR #21134](https://github.com/kubernetes-sigs/kueue/pull/21134), `virtualGroupName` computed `maxWlLen = 253 - len(basePrefix) - len(suffix)`. The suffix held the full group ID and a 5-character hash. The function sliced `wlName[:maxWlLen]` without a check for a negative value[^pkg-cache-scheduler-was-virtual_podgroups.go-a3b8]. Thus, a `podSetGroupName` of 222 characters or more (221 with an enclosing CompositePodGroup) gave `slice bounds out of range`, and the process exited. The panic needed `SchedulerLibraryIntegration`, `SchedulerLibraryDeepIntegration` (both Alpha, off), the `KubeSchedulerDeepIntegration` planner and a TAS flavor[^issue-21121].

PR #21134 fixed the panic[^pr-21134]. On main, `virtualGroupName` builds the name as `virtual-<prefix>-<workload name>-<group ID>-<hash>`, with at most 253 characters. It keeps the hash and truncates the Workload name first. If the group ID alone is too long, it truncates the group ID and drops the Workload name[^pkg-cache-scheduler-was-virtual_podgroups.go-228b].

### Failure reporting is linear (pr-17481)

`recordSimulationFailures` builds one `Status` with the `SchedulingSimulationFailed` reason for each failed PodSet. It then calls `Assignment.ResolvePodSetFailures` one time with the map[^pkg-scheduler-assignment-was-was_planner.go-a3b8]. That method goes through the PodSets one time, demotes each failed PodSet and the representative mode to `NoFit`, and stops when no failure is left. It updates the flavor attempts of the assigned flavors only when `UnadmittedWorkloadsObservability` is on[^pkg-scheduler-flavorassigner-assignment.go-a3b8]. [PR #17481](https://github.com/kubernetes-sigs/kueue/pull/17481) made this change (fixes issue #17347). It replaced repeated `PodSetAssignmentByName` lookups and does not change behaviour[^pr-17481].

The deep integration has no merged KEP at this commit.
The design is in PR [#17402](https://github.com/kubernetes-sigs/kueue/pull/17402) (KEP-13151), for issue [#13151](https://github.com/kubernetes-sigs/kueue/issues/13151).[^pr-17402][^issue-13151]
Treat it as a design proposal, not as shipped behaviour.

## WAS in kube-scheduler and Kueue jobs

The upstream WAS APIs also change real jobs.
With the Kubernetes gates `GenericWorkload` and `WorkloadWithJob` (KEP-5547), the upstream Job controller creates a PodGroup for a gang Job.
Kueue does not read or write these PodGroups at this commit.
The e2e suite `test/e2e/singlecluster/wasapi` checks that Kueue still admits such a Job, and that the PodGroup `minCount` matches the Workload Pod count.[^test-e2e-singlecluster-wasapi-job_test.go]
The suite needs Kubernetes 1.37 or newer.

## Tests

- Unit: `pkg/cache/scheduler/was/*_test.go`, `pkg/scheduler/assignment/was/was_planner_test.go`, and `pkg/scheduler/scheduler_tas_schedlib_test.go`.
- Contract tests for any `SchedulerSimulator` implementation: `pkg/cache/scheduler/simulator/testing/contract.go`.
- Integration: `test/integration/singlecluster/scheduler/was/`, with `deepintegration/` for the planner routing.
- e2e: the targets `test-e2e-was-tas-*` and `test-e2e-was-deep-tas-*` run the TAS e2e suites with the WAS settings. Most deep targets turn on both Kueue gates through `E2E_EXTRA_KUEUE_FEATURE_GATES`. The target `test-e2e-was-deep-tas-baseline-basic-fit` uses the config folder `tasapi/deepintegration` instead ([`hack/make/test.mk:421`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/hack/make/test.mk#L421)).[^hack-make-test.mk]

See [testing-e2e](testing-e2e.md).

## Related pages

- [topology-aware-scheduling](topology-aware-scheduling.md): the TAS algorithm that calls the node evaluator, and the history of the simulator fixes.
- [scheduler-internals](scheduler-internals.md): the scheduling cycle and `getAssignments`.
- [gang-scheduling](gang-scheduling.md): Kueue gang semantics and the virtual PodGroups.
- [dra](dra.md): the DRA device feasibility checker that wraps the evaluators.
- [admission-check](admission-check.md): AdmissionChecks are a separate gate after quota reservation. `PodSetUpdates` reach the simulated Pods.
- [job-framework-interface](job-framework-interface.md): the `kueue.x-k8s.io/workload` annotation on Pod templates.
- [feature-gates](feature-gates.md)
- [glossary](glossary.md)

[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go)
[^apis-kueue-v1beta2-constants.go]: [`apis/kueue/v1beta2/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/constants.go)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueue/app/server.go)
[^pkg-cache-scheduler-simulator-interface.go]: [`pkg/cache/scheduler/simulator/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/interface.go)
[^pkg-cache-scheduler-simulator-types.go]: [`pkg/cache/scheduler/simulator/types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/simulator/types.go)
[^pkg-cache-scheduler-was-simulator_factory.go]: [`pkg/cache/scheduler/was/simulator_factory.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/simulator_factory.go)
[^pkg-cache-scheduler-was-scheduler_simulator.go]: [`pkg/cache/scheduler/was/scheduler_simulator.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go)
[^pkg-cache-scheduler-was-scheduler_simulator_stub.go]: [`pkg/cache/scheduler/was/scheduler_simulator_stub.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator_stub.go)
[^pkg-cache-scheduler-was-virtual_pods.go]: [`pkg/cache/scheduler/was/virtual_pods.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_pods.go)
[^pkg-cache-scheduler-was-virtual_podgroups.go]: [`pkg/cache/scheduler/was/virtual_podgroups.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_podgroups.go)
[^pkg-cache-scheduler-was-preemptions.go]: [`pkg/cache/scheduler/was/preemptions.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/preemptions.go)
[^pkg-cache-scheduler-podtracker-pod_tracker.go]: [`pkg/cache/scheduler/podtracker/pod_tracker.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/podtracker/pod_tracker.go)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/cache.go)
[^pkg-cache-scheduler-snapshot.go]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go)
[^pkg-cache-scheduler-clusterqueue.go]: [`pkg/cache/scheduler/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/clusterqueue.go)
[^pkg-cache-scheduler-native_node_evaluator.go]: [`pkg/cache/scheduler/native_node_evaluator.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/native_node_evaluator.go)
[^pkg-controller-tas-pod_usage_controller.go]: [`pkg/controller/tas/pod_usage_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/tas/pod_usage_controller.go)
[^pkg-controller-core-helpers.go]: [`pkg/controller/core/helpers.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/helpers.go)
[^pkg-webhooks-clusterqueue_webhook.go]: [`pkg/webhooks/clusterqueue_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/clusterqueue_webhook.go)
[^pkg-scheduler-assignment-planner.go]: [`pkg/scheduler/assignment/planner.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/planner.go)
[^pkg-scheduler-assignment-plannerfactory-planner_factory.go]: [`pkg/scheduler/assignment/plannerfactory/planner_factory.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/plannerfactory/planner_factory.go)
[^pkg-scheduler-assignment-native-native.go]: [`pkg/scheduler/assignment/native/native.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/native/native.go)
[^pkg-scheduler-assignment-was-was_planner.go]: [`pkg/scheduler/assignment/was/was_planner.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/workload_types.go)
[^go.mod]: [`go.mod`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/go.mod)
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/make/test.mk)
[^test-e2e-singlecluster-wasapi-job_test.go]: [`test/e2e/singlecluster/wasapi/job_test.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/singlecluster/wasapi/job_test.go)
[^issue-8871]: [Issue #8871](https://github.com/kubernetes-sigs/kueue/issues/8871), see [the 0.19 plan](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4977824777)
[^issue-13151]: [Issue #13151](https://github.com/kubernetes-sigs/kueue/issues/13151)
[^issue-17427]: [Issue #17427](https://github.com/kubernetes-sigs/kueue/issues/17427)
[^issue-18192]: [Issue #18192](https://github.com/kubernetes-sigs/kueue/issues/18192)
[^issue-18962]: [Issue #18962](https://github.com/kubernetes-sigs/kueue/issues/18962)
[^issue-20265]: [Issue #20265](https://github.com/kubernetes-sigs/kueue/issues/20265)
[^pr-12256]: [PR #12256](https://github.com/kubernetes-sigs/kueue/pull/12256)
[^pr-13555]: [PR #13555](https://github.com/kubernetes-sigs/kueue/pull/13555)
[^pr-14203]: [PR #14203](https://github.com/kubernetes-sigs/kueue/pull/14203)
[^pr-14551]: [PR #14551](https://github.com/kubernetes-sigs/kueue/pull/14551)
[^pr-15412]: [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412)
[^pr-15436]: [PR #15436](https://github.com/kubernetes-sigs/kueue/pull/15436)
[^pr-15720]: [PR #15720](https://github.com/kubernetes-sigs/kueue/pull/15720)
[^pr-16347]: [PR #16347](https://github.com/kubernetes-sigs/kueue/pull/16347)
[^pr-16362]: [PR #16362](https://github.com/kubernetes-sigs/kueue/pull/16362)
[^pr-16483]: [PR #16483](https://github.com/kubernetes-sigs/kueue/pull/16483)
[^pr-17402]: [PR #17402](https://github.com/kubernetes-sigs/kueue/pull/17402)
[^pr-17605]: [PR #17605](https://github.com/kubernetes-sigs/kueue/pull/17605)
[^pr-17679]: [PR #17679](https://github.com/kubernetes-sigs/kueue/pull/17679)
[^pr-17680]: [PR #17680](https://github.com/kubernetes-sigs/kueue/pull/17680)
[^pr-17681]: [PR #17681](https://github.com/kubernetes-sigs/kueue/pull/17681)
[^pr-17809]: [PR #17809](https://github.com/kubernetes-sigs/kueue/pull/17809)
[^pr-18514]: [PR #18514](https://github.com/kubernetes-sigs/kueue/pull/18514)
[^pr-19152]: [PR #19152](https://github.com/kubernetes-sigs/kueue/pull/19152)
[^pr-19154]: [PR #19154](https://github.com/kubernetes-sigs/kueue/pull/19154)
[^pr-19877]: [PR #19877](https://github.com/kubernetes-sigs/kueue/pull/19877)
[^pr-20967]: [PR #20967](https://github.com/kubernetes-sigs/kueue/pull/20967)
[^issue-21121]: [Issue #21121](https://github.com/kubernetes-sigs/kueue/issues/21121)
[^pr-17481]: [PR #17481](https://github.com/kubernetes-sigs/kueue/pull/17481)
[^pkg-cache-scheduler-tas_flavor_snapshot.go-build-a3b8]: [`pkg/cache/scheduler/tas_flavor_snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/tas_flavor_snapshot.go#L1320-L1354)
[^pkg-cache-scheduler-was-virtual_podgroups.go-a3b8]: [`pkg/cache/scheduler/was/virtual_podgroups.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/virtual_podgroups.go#L84-L105)
[^pkg-scheduler-assignment-was-was_planner.go-a3b8]: [`pkg/scheduler/assignment/was/was_planner.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go#L216-L222)
[^pkg-scheduler-flavorassigner-assignment.go-a3b8]: [`pkg/scheduler/flavorassigner/assignment.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/assignment.go#L127-L148)
[^pr-20692]: [PR #20692](https://github.com/kubernetes-sigs/kueue/pull/20692)
[^pkg-cache-scheduler-snapshot.go-simulators-a3b8]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L478-L550)
[^pkg-cache-scheduler-snapshot.go-simulatorfor-a3b8]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/snapshot.go#L670-L682)
[^pr-17677]: [PR #17677](https://github.com/kubernetes-sigs/kueue/pull/17677)
[^pr-21134]: [PR #21134](https://github.com/kubernetes-sigs/kueue/pull/21134)
[^pkg-cache-scheduler-was-virtual_podgroups.go-228b]: [`pkg/cache/scheduler/was/virtual_podgroups.go`](https://github.com/kubernetes-sigs/kueue/blob/228b26ad08dacbf52323bf1e0847acd7a78bf6e7/pkg/cache/scheduler/was/virtual_podgroups.go#L83-L126)
[^pkg-cache-scheduler-was-committed-a3b8]: [`pkg/cache/scheduler/was/scheduler_simulator.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/was/scheduler_simulator.go#L212-L224)
[^issue-20725]: [Issue #20725](https://github.com/kubernetes-sigs/kueue/issues/20725)
[^pkg-scheduler-scheduler.go-L1108]: [`pkg/scheduler/scheduler.go` L1108-L1117](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L1108-L1117)
[^pkg-cache-queue-cluster_queue.go-L881]: [`pkg/cache/queue/cluster_queue.go` L881-L894](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/cluster_queue.go#L881-L894)
[^pkg-util-wait-backoff.go-L95]: [`pkg/util/wait/backoff.go` L95-L98](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/util/wait/backoff.go#L95-L98)
[^pkg-cache-scheduler-tas_nodes_cache.go-a3b8]: [`pkg/cache/scheduler/tas_nodes_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_nodes_cache.go#L57-L77)
