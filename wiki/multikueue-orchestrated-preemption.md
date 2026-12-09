---
type: Feature
title: MultiKueue Orchestrated Preemption
description: MultiKueue puts a preemption gate on each remote Workload copy, so that only one worker cluster at a time can preempt lower-priority Workloads.
tags: [advanced-scheduling]
sources:
  - id: pkg-controller-admissionchecks-multikueue-workload.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pkg-scheduler-scheduler.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go
  - id: pkg-cache-queue-cluster_queue.go-272f
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go
  - id: keps-8303-multikueue-orchestrated-preemption-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8303-multikueue-orchestrated-preemption/README.md
  - id: keps-8303-multikueue-orchestrated-preemption-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8303-multikueue-orchestrated-preemption/kep.yaml
  - id: pr-16235
    resource: https://github.com/kubernetes-sigs/kueue/pull/16235
  - id: issue-13966
    resource: https://github.com/kubernetes-sigs/kueue/issues/13966
  - id: pkg-controller-admissionchecks-multikueue-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/workload.go
  - id: pr-17157
    resource: https://github.com/kubernetes-sigs/kueue/pull/17157
  - id: pr-17468
    resource: https://github.com/kubernetes-sigs/kueue/pull/17468
  - id: pr-17469
    resource: https://github.com/kubernetes-sigs/kueue/pull/17469
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: pr-17343
    resource: https://github.com/kubernetes-sigs/kueue/pull/17343
  - id: pr-17564
    resource: https://github.com/kubernetes-sigs/kueue/pull/17564
  - id: pr-17565
    resource: https://github.com/kubernetes-sigs/kueue/pull/17565
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T20:50:00Z" }
---

# MultiKueue Orchestrated Preemption

> **Stage: Beta since v0.20 (enabled by default)** — Feature gate `MultiKueueOrchestratedPreemption`; Alpha (off) in v0.17 through v0.19. Graduated by pr-16235 (tracked in issue-13966.md; a concrete Configuration API for the timeout is planned under issue-9852 and is not merged).[^pkg-features-kube_features.go][^pr-16235]

## The problem

In a [multikueue](multikueue.md) setup, copies of a workload are dispatched to multiple worker clusters simultaneously. If the workload needs to preempt lower-priority workloads to gain quota, every worker cluster independently decides to preempt — even though the workload will only run on one cluster. All the preempted workloads on the other clusters were needlessly disrupted.[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Solution: preemption gates

A new `spec.preemptionGates` field on the [workload](workload.md) object lets the MultiKueue controller mark a copy as "gated" — it can schedule normally but will not execute preemptions until the manager removes the gate.

```yaml
spec:
  preemptionGates:
  - name: kueue.x-k8s.io/multikueue
```

The gate has a `position` (in `status.preemptionGates[]`, entries `name`, `position`, `lastTransitionTime`): `Closed` = cannot preempt; `Open` = may preempt. **A gate listed in `spec.preemptionGates` with no state in status is closed.**[^keps-8303-multikueue-orchestrated-preemption-README.md][^apis-kueue-v1beta2-workload_types.go]

## Orchestration flow

1. When the manager creates a remote copy for a nominated worker, `cloneForCreate` removes the gates of the manager Workload from the copy. Then it adds the `kueue.x-k8s.io/multikueue` gate ([`cloneForCreate`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1988), [`MultiKueuePreemptionGate`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go#L81)). The manager Workload itself has no MultiKueue gate. A copy for an elastic Workload that already runs on a cluster gets no gate.
2. On the worker, the scheduler finds preemption targets for the copy. If the copy has a closed gate (`workload.HasClosedPreemptionGate`), the scheduler does not preempt ([`blockPreempt`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go#L667)). It sets the `BlockedOnPreemptionGates` condition with reason `PreemptionGated` ([`scheduler.go:1582`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go#L1582), [`WorkloadBlockedOnPreemptionGates`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1037)).
3. On the manager, `wlReconciler.reconcileGroup` calls `openNextPreemptionGate` on each reconcile, after it handles an admitted remote ([`openNextPreemptionGate`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1052)). `workloadToOpenPreemptionGate` picks the copy with the oldest `BlockedOnPreemptionGates` condition ([`workloadToOpenPreemptionGate`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go#L1929)):
   - If no gate of the group is open yet, the manager opens the gate of that copy at once.
   - Else the manager waits until `singleClusterPreemptionTimeout` (5 minutes) passes after the latest open. It requeues the group for the remaining time.
4. The worker with the open gate preempts, and its copy is admitted there.
5. The manager picks that worker as usual and deletes the other copies (see [multikueue](multikueue.md)).

[^keps-8303-multikueue-orchestrated-preemption-README.md][^pkg-controller-admissionchecks-multikueue-workload.go-272f][^pkg-scheduler-scheduler.go-272f]

## Timeout mechanism

The timeout is a hard-coded constant, `singleClusterPreemptionTimeout = 5 * time.Minute`, in `pkg/controller/admissionchecks/multikueue/workload.go` (the ConcurrentAdmission controller has its own identical `preemptionTimeout = 5m` for Variants; see [concurrent-admission](concurrent-admission.md)). Neither is configurable yet.


If the ungated preemption fails (worker crashes, pod never starts), the 5-minute `SingleClusterPreemptionTimeout` eventually elapses, and the orchestrator opens the gate for the next waiting copy. This prevents a single failing preemption from blocking all others.[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Gate states are written only when a gate opens (pr-17157)

**Regression.** After the gate went Beta/on in v0.20 (pr-16235), every Workload that MultiKueue copies to a worker carries the `kueue.x-k8s.io/multikueue` gate. The worker's Workload controller (`syncPreemptionGateStates`, since renamed `removeOrphanedPreemptionGateStates`) wrote a `Closed` state for it into `status.preemptionGates`; the scheduler's admission apply, built from its queued copy without that state and sent with the same `kueue-admission` field manager, removed it again; the Workload controller re-added it. That was two extra status writes for each remote copy, plus the watch events and reconciles they cause; the periodic MultiKueue perf job dropped from about 46 to about 33 workloads/s[^pr-17157].

**Now.** `removeOrphanedPreemptionGateStates` only **removes** states of gates that are no longer in `spec.preemptionGates`. The function was called `syncPreemptionGateStates` until [PR #17343](https://github.com/kubernetes-sigs/kueue/pull/17343) renamed it, with no behaviour change; backports pr-17564 (0.20) and pr-17565 (0.19) are merged[^pr-17343][^pkg-controller-core-workload_controller.go]. It never adds a `Closed` state. States are still written when a gate is opened, and eviction still resets existing states to `Closed`. All readers already treat a missing state as closed: the scheduler (`HasClosedPreemptionGate`), MultiKueue orchestration (`workloadToOpenPreemptionGate`) and [concurrent-admission](concurrent-admission.md) (`HasOpenPreemptionGate`, `latestOpenGateTime`). User-visible effect: `status.preemptionGates` no longer lists `Closed` entries for gates that were never opened. Local benchmark (1,000 Workloads, 3 workers): 99 to 100 workloads/s with the fix versus 86 to 94 on main, matching the gate-disabled run; worker status applies fell from about 3,000 to 1,000[^pr-17157][^pkg-controller-core-workload_controller.go].

Release note: "MultiKueue: Fixed a regression where `MultiKueueOrchestratedPreemption`, enabled by default since v0.20, added two status writes for every Workload replicated to a worker cluster, reducing MultiKueue admission throughput. `status.preemptionGates` no longer lists a `Closed` state for gates that have not been previously opened; such gates are considered closed by default." Main merged 2026-10-20; backports pr-17468 (0.20) and pr-17469 (0.19, where the gate is still Alpha/off) merged the same day, after v0.20.2 / v0.19.9[^pr-17157][^pr-17468][^pr-17469].

## Interaction with FlavorFungibility

The preemption gate does not affect flavor assignment. The scheduler picks a flavor normally; the gate only blocks the preemption step. With `whenCanPreempt: TryNextFlavor`, if another flavor has free quota, the scheduler admits without preempting — the gate is never triggered.[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Interaction with queueing strategy

The scheduler requeues a gated Workload with the reason `PreemptionGated`. `ClusterQueue.RequeueIfNotPresent` treats this reason as follows:

- `BestEffortFIFO`: the requeue is not immediate. The Workload goes to the inadmissible list. Newer or lower-priority Workloads can be admitted before it until the gate opens.
- `StrictFIFO`: the requeue is immediate. The Workload goes back to the head of the queue and blocks the ClusterQueue.

[^keps-8303-multikueue-orchestrated-preemption-README.md][^pkg-cache-queue-cluster_queue.go-272f]

## Related pages

- [multikueue](multikueue.md)
- [preemption](preemption.md)
- [workload](workload.md)
- [queueing-strategy](queueing-strategy.md)
- [feature-gates](feature-gates.md)
- [admission](admission.md)

[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-16235]: [PR #16235](https://github.com/kubernetes-sigs/kueue/pull/16235)
[^keps-8303-multikueue-orchestrated-preemption-README.md]: [`keps/8303-multikueue-orchestrated-preemption/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8303-multikueue-orchestrated-preemption/README.md)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^pr-17157]: [PR #17157](https://github.com/kubernetes-sigs/kueue/pull/17157)
[^pr-17343]: [PR #17343](https://github.com/kubernetes-sigs/kueue/pull/17343)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^pr-17468]: [PR #17468](https://github.com/kubernetes-sigs/kueue/pull/17468)
[^pr-17469]: [PR #17469](https://github.com/kubernetes-sigs/kueue/pull/17469)
[^pkg-controller-admissionchecks-multikueue-workload.go-272f]: [`pkg/controller/admissionchecks/multikueue/workload.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/admissionchecks/multikueue/workload.go)
[^pkg-scheduler-scheduler.go-272f]: [`pkg/scheduler/scheduler.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go)
[^pkg-cache-queue-cluster_queue.go-272f]: [`pkg/cache/queue/cluster_queue.go` at `272f3f31d`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go)
