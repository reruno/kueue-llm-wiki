---
type: Concept
title: Gang scheduling
description: "\"Gang scheduling\" in Kueue means: if a workload can't get *all* its Pods running within a deadline, tear it down and requeue — rather than leave it partially running and holding quota. The mechanism is `WaitForPodsReady`, configured globally in the Kueue Configuration (on by default with a 30m timeout; per-Workload overrides via annotation behind the Alpha gate WorkloadLevelWaitForPodsReady, see wait-for-pods-ready)."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16904
    resource: https://github.com/kubernetes-sigs/kueue/pull/16904
  - id: pr-16483
    resource: https://github.com/kubernetes-sigs/kueue/pull/16483
  - id: pr-17181
    resource: https://github.com/kubernetes-sigs/kueue/pull/17181
  - id: pr-17209
    resource: https://github.com/kubernetes-sigs/kueue/pull/17209
  - id: pr-17250
    resource: https://github.com/kubernetes-sigs/kueue/pull/17250
  - id: pr-17397
    resource: https://github.com/kubernetes-sigs/kueue/pull/17397
  - id: pr-17400
    resource: https://github.com/kubernetes-sigs/kueue/pull/17400
  - id: pr-17153
    resource: https://github.com/kubernetes-sigs/kueue/pull/17153
  - id: pr-17550
    resource: https://github.com/kubernetes-sigs/kueue/pull/17550
  - id: pr-17605
    resource: https://github.com/kubernetes-sigs/kueue/pull/17605
  - id: pr-17419
    resource: https://github.com/kubernetes-sigs/kueue/pull/17419
  - id: pkg-cache-scheduler-was-virtual_podgroups.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/was/virtual_podgroups.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: pkg-scheduler-assignment-was-was_planner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/assignment/was/was_planner.go
  - id: pr-19154
    resource: https://github.com/kubernetes-sigs/kueue/pull/19154
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go
  - id: pkg-util-waitforpodsready-waitforpodsready.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/waitforpodsready/waitforpodsready.go
  - id: pkg-controller-jobframework-interface.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/interface.go
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: issue-2594
    resource: https://github.com/kubernetes-sigs/kueue/issues/2594
  - id: issue-2732
    resource: https://github.com/kubernetes-sigs/kueue/issues/2732
  - id: pr-4301
    resource: https://github.com/kubernetes-sigs/kueue/pull/4301
  - id: issue-3231
    resource: https://github.com/kubernetes-sigs/kueue/issues/3231
  - id: issue-10660
    resource: https://github.com/kubernetes-sigs/kueue/issues/10660
  - id: pr-10666
    resource: https://github.com/kubernetes-sigs/kueue/pull/10666
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:02:20Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Gang scheduling

## The problem

All-or-nothing workloads (distributed training, MPI) only make progress once every replica is running. Without gang semantics, `kube-scheduler` may admit a partial set — say 60 of 64 Pods are Pending because 4 nodes worth of GPU capacity is stuck elsewhere. The job holds quota but does no useful work, and other jobs wait.

## WaitForPodsReady

When enabled, after a Workload is admitted (see [admission](admission.md)) Kueue watches the job's Pod readiness. If not every Pod reaches `Ready` within `waitForPodsReady.timeout`, Kueue evicts the Workload: it suspends the job, releases the quota after the Pods stop, and requeues the Workload (per `requeuingStrategy`).

Configuration fields (global Configuration `waitForPodsReady`)[^apis-config-v1beta2-configuration_types.go]:

- `timeout`: the deadline for `PodsReady=True` after admission. The default is 30 minutes.
- `blockAdmission`: if `true`, Kueue admits no other Workload until all admitted Workloads are ready. The default is `false`.
- `recoveryTimeout`: the deadline after a running Workload goes back to `PodsReady=False`, for example when a replacement Pod waits. The default is the value of `timeout`. `0s` turns it off.
- `unscheduledTimeout`: the deadline for all Pods to be scheduled after admission. It needs the Alpha gate `WaitForPodsReadyUnscheduledTimeout` (0.20, off).
- `maxTimeoutOnWorkload`: the upper limit for a per-Workload override in the `kueue.x-k8s.io/wait-for-pods-ready` annotation. The default is 2 hours. Kueue reads the annotation only when the Alpha gate `WorkloadLevelWaitForPodsReady` (0.20, off) is on.[^pkg-util-waitforpodsready-waitforpodsready.go][^pkg-features-kube_features.go]
- `requeuingStrategy.timestamp`: requeue by creation time or by eviction time.
- `requeuingStrategy.backoffBaseSeconds`: the base of the exponential backoff. The default and its relation to `timeout` were debated ([issue #2215](https://github.com/kubernetes-sigs/kueue/issues/2215)).
- `requeuingStrategy.backoffMaxSeconds`: the maximum backoff ([issue #2216](https://github.com/kubernetes-sigs/kueue/issues/2216)).
- `requeuingStrategy.backoffLimitCount`: after N evictions, Kueue deactivates the Workload ([issue #2174](https://github.com/kubernetes-sigs/kueue/issues/2174)).

The full description, defaults and the per-Workload override are on [wait-for-pods-ready](wait-for-pods-ready.md).

## When gang eviction fires

The Workload controller, not the Kueue scheduler, evicts the Workload. [`reconcileNotReadyTimeout`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L1568) calls `workload.Evict` with the reason `PodsReadyTimeout` and updates the requeue state (backoff)[^pkg-controller-core-workload_controller.go]. Kueue records an event (the absence of events was a bug in the past: [issue #2012](https://github.com/kubernetes-sigs/kueue/issues/2012)). `status.conditions.Requeued` tracks re-entry into the queue ([issue #2291](https://github.com/kubernetes-sigs/kueue/issues/2291)).

A running Workload can also go back to `PodsReady=False`, for example when a *replacement* Pod cannot schedule. Kueue then evicts it after `recoveryTimeout`, measured from that transition (`WaitForRecovery` reason).[^pkg-controller-core-workload_controller.go] [Issue #2732](https://github.com/kubernetes-sigs/kueue/issues/2732) asked for this behaviour. [PR #4301](https://github.com/kubernetes-sigs/kueue/pull/4301) closed it.[^issue-2732][^pr-4301]

## Integrations supported

Each integration implements the `PodsReady` method of the `GenericJob` interface, so each integration reports Pod readiness to WaitForPodsReady.[^pkg-controller-jobframework-interface.go] In the past, "Adding waitForPodsReady capability for all the jobs kueue supports" tracked a gap ([issue #2594](https://github.com/kubernetes-sigs/kueue/issues/2594)). That issue is closed as completed.[^issue-2594] PyTorchJob-specific gang scheduling on AWS EKS was a recurring ask ([issue #2796](https://github.com/kubernetes-sigs/kueue/issues/2796), [issue #2508](https://github.com/kubernetes-sigs/kueue/issues/2508)).

For multi-template jobs (JobSet, RayJob), gang means "all PodSets' replicas must reach Ready" — one PodSet finishing its startup doesn't excuse another that's slower.

## Interaction with AdmissionChecks

The `waitForPodsReady` timer does not run while an [admission-check](admission-check.md) is pending. Kueue checks the timeout only for an admitted Workload, and it measures `timeout` from the last transition of the `Admitted` condition.[^pkg-controller-core-workload_controller.go] A Workload becomes `Admitted` only after all its AdmissionChecks are `Ready`. So a long ProvisioningRequest check does not use the `timeout`. [Issue #3231](https://github.com/kubernetes-sigs/kueue/issues/3231) ("Extend waitForPodsReady config to account for AdmissionChecks") asked for a config change. It is closed as not planned.[^issue-3231]

## Interaction with TAS

History: with [topology-aware-scheduling](topology-aware-scheduling.md), an admitted Workload with `UnhealthyNodes` was not evicted for an AdmissionCheck `Retry` or for `PodsReadyTimeout` ([issue #10660](https://github.com/kubernetes-sigs/kueue/issues/10660) — TAS: admitted workload with UnhealthyNodes is not evicted due to AdmissionCheck Retry or PodsReadyTimeout). [PR #10666](https://github.com/kubernetes-sigs/kueue/pull/10666) fixed it, and the issue is closed.[^issue-10660][^pr-10666]

## Not the same thing: Kubernetes gang `PodGroup`s in the WAS simulator

Kubernetes workload-aware scheduling has its own gang object, `scheduling.k8s.io/v1beta1` `PodGroup` with `spec.schedulingPolicy.gang.minCount`. History: for the Alpha `SchedulerLibraryDeepIntegration` work, Kueue first gained `was.BuildVirtualPodGroup(wl)` (pr-16904). It built one **in-memory** gang PodGroup per Workload, named `virtual-pg-<workload>-<sha1>` with `minCount` equal to the sum of PodSet counts, so the scheduler library's `ScheduleWorkload()` could simulate all-or-nothing placement. Nothing is written to the API server. From 2026-10-21, the WAS planner (pr-16483) used it on every plan. It registered the PodGroup in the simulator with `SchedulerSimulator.AddPodGroup` (pr-17209), linked each candidate virtual Pod to it through `spec.schedulingGroup.podGroupName` (pr-17181; only candidate Pods, not Pods of already-placed Workloads, pr-17250), called `ScheduleWorkload`, and removed the PodGroup again with `RemovePodGroup` (pr-17400). The hierarchy below replaced the single PodGroup. On main, if Pods still cannot be placed after the planner tries preemption, the Workload is `NoFit` with reason `SchedulingSimulationFailed`. Real PodGroups are still ignored. It does not change `WaitForPodsReady` semantics[^pr-16904][^pr-16483][^pr-17397][^pkg-cache-scheduler-was-virtual_podgroups.go][^pkg-scheduler-assignment-was-was_planner.go].

**Update (2026-10-28): a hierarchy instead of one gang.** The gate is still Alpha and off by default. It is registered for 0.21, and v0.21.0 ships it[^pkg-features-kube_features.go][^CHANGELOG-CHANGELOG-0.21.md]. pr-17605 replaced the single Workload-wide PodGroup with `was.BuildVirtualPodGroups(wl)` (builder from pr-17153). The builder produces a tree:

- **Leaf `PodGroup`s** (`scheduling.k8s.io/v1beta1`, `gang.minCount`) are built one per unsliced PodSet, or one per innermost slice of a `podsetSliceRequiredTopologyConstraints` PodSet. The tail slice may be smaller. Exception: if all PodSets of a PodSet group (more than one PodSet, no slices) request the same required topology, they share one leaf PodGroup, for example the leader and workers of a LeaderWorkerSet[^pkg-cache-scheduler-was-virtual_podgroups.go].
- **`CompositePodGroup`s** (`scheduling.k8s.io/v1alpha3`, `gang.minGroupCount` = number of children) are built for outer slice levels, for a PodSet group that needs an enclosing group, and as a root when several top-level groups exist.
- Each group may carry the matching required topology key in `schedulingConstraints.topology`.

Each candidate virtual Pod is linked to its leaf PodGroup, and the planner registers all groups with `AddCompositePodGroup`/`AddPodGroup` (pr-17550) before `ScheduleWorkload`, then removes them. So the gang structure that the scheduler library simulates now follows the Workload's slice and PodSet-group hierarchy, not one flat Workload-wide gang. The builder refuses preferred topology (`PreferredTopologyNotSupported`) and trees deeper than 4 (`HierarchyDepthExceeded`). pr-17419 also made the Workload webhook reject new `preferred` requests while the gate is on, but PR #19154 removed that check: a ClusterQueue that uses the WAS planner reports an assignment error instead[^pr-19154]. Details: [workload-aware-scheduling](workload-aware-scheduling.md) and [topology-aware-scheduling](topology-aware-scheduling.md) (sections "Deep integration" and "Virtual PodGroup hierarchy").

## Related pages

- [workload](workload.md) — the object being evicted.
- [admission](admission.md) — the admission state machine.
- [admission-check](admission-check.md) — AdmissionChecks and their interaction with the PodsReady timer.
- [elastic-jobs](elastic-jobs.md) — dynamic Pod-count changes on admitted Workloads.
- [wait-for-pods-ready](wait-for-pods-ready.md) — config, defaults and per-workload override.
- [workload-aware-scheduling](workload-aware-scheduling.md) — the WAS planner and its gang simulation.
- [topology-aware-scheduling](topology-aware-scheduling.md) — WAS simulator and the virtual PodGroup / CompositePodGroup hierarchy.

[^pr-16904]: [PR #16904](https://github.com/kubernetes-sigs/kueue/pull/16904)
[^pr-16483]: [PR #16483](https://github.com/kubernetes-sigs/kueue/pull/16483)
[^pr-17397]: [PR #17397](https://github.com/kubernetes-sigs/kueue/pull/17397)
[^pkg-cache-scheduler-was-virtual_podgroups.go]: [`pkg/cache/scheduler/was/virtual_podgroups.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/was/virtual_podgroups.go#L312-L338)
[^pkg-scheduler-assignment-was-was_planner.go]: [`pkg/scheduler/assignment/was/was_planner.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/assignment/was/was_planner.go#L59-L119)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1618-L1636)
[^pr-19154]: [PR #19154](https://github.com/kubernetes-sigs/kueue/pull/19154)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go#L335-L385)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1568), [`admittedNotReadyWorkload`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L2266-L2296)
[^pkg-util-waitforpodsready-waitforpodsready.go]: [`pkg/util/waitforpodsready/waitforpodsready.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/waitforpodsready/waitforpodsready.go)
[^pkg-controller-jobframework-interface.go]: [`pkg/controller/jobframework/interface.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/interface.go#L74)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^issue-2594]: [Issue #2594](https://github.com/kubernetes-sigs/kueue/issues/2594)
[^issue-2732]: [Issue #2732](https://github.com/kubernetes-sigs/kueue/issues/2732)
[^pr-4301]: [PR #4301](https://github.com/kubernetes-sigs/kueue/pull/4301)
[^issue-3231]: [Issue #3231](https://github.com/kubernetes-sigs/kueue/issues/3231)
[^issue-10660]: [Issue #10660](https://github.com/kubernetes-sigs/kueue/issues/10660)
[^pr-10666]: [PR #10666](https://github.com/kubernetes-sigs/kueue/pull/10666)
