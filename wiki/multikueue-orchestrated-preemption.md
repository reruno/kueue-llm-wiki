---
type: Feature
title: MultiKueue Orchestrated Preemption
description: When a high-priority workload is dispatched to multiple worker clusters in a MultiKueue setup, all of them may simultaneously attempt to preempt lower-priority workloads. This KEP introduces preemption gates to serialize those preemption attempts, letting only one worker cluster preempt at a time.
tags: [advanced-scheduling]
sources:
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
generated: { by: kueue-llm-wiki/agent, at: "2026-10-28T00:00:00Z" }
---

# MultiKueue Orchestrated Preemption

> **Stage: Beta since v0.20 (enabled by default)** — Feature gate `MultiKueueOrchestratedPreemption`; Alpha (off) in v0.17 through v0.19. Graduated by pr-16235 (tracked in issue-13966.md; a concrete Configuration API for the timeout is planned under issue-9852 and is not merged).[^pkg-features-kube_features.go][^pr-16235]

## The problem

In a [multikueue](multikueue.md) setup, a workload's replicas are dispatched to multiple worker clusters simultaneously. If the workload needs to preempt lower-priority workloads to gain quota, every worker cluster independently decides to preempt — even though the workload will only run on one cluster. All the preempted workloads on the other clusters were needlessly disrupted.[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Solution: preemption gates

A new `spec.preemptionGates` field on the [workload](workload.md) object lets the MultiKueue controller mark a replica as "gated" — it can schedule normally but will not execute preemptions until the manager removes the gate.

```yaml
spec:
  preemptionGates:
  - name: kueue.x-k8s.io/multikueue
```

The gate has a `position` (in `status.preemptionGates[]`, entries `name`, `position`, `lastTransitionTime`): `Closed` = cannot preempt; `Open` = may preempt. **A gate listed in `spec.preemptionGates` with no state in status is closed.**[^keps-8303-multikueue-orchestrated-preemption-README.md][^apis-kueue-v1beta2-workload_types.go]

## Orchestration flow

1. The MultiKueue controller adds the `kueue.x-k8s.io/multikueue` preemption gate to all replicated workloads.
2. When a worker cluster scheduler tries to preempt but the gate is `Closed`, it sets the `BlockedOnPreemptionGates` condition on the workload replica and does not proceed.
3. The manager-level preemption orchestration controller watches for this condition:
   - If no gate was opened in the last `SingleClusterPreemptionTimeout` (5 min default), it opens the gate for the replica that signaled first (lowest `LastTransitionTime`).
   - After opening a gate, it waits `SingleClusterPreemptionTimeout` before ungating another replica.
4. The ungated worker cluster proceeds with preemption. The workload is admitted on that cluster.
5. The other replicas remain gated and are eventually cleaned up when the workload is placed.

[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Timeout mechanism

The timeout is a hard-coded constant, `singleClusterPreemptionTimeout = 5 * time.Minute`, in `pkg/controller/admissionchecks/multikueue/workload.go` (the ConcurrentAdmission controller has its own identical `preemptionTimeout = 5m` for Variants; see [concurrent-admission](concurrent-admission.md)). Neither is configurable yet.


If the ungated preemption fails (worker crashes, pod never starts), the 5-minute `SingleClusterPreemptionTimeout` eventually elapses, and the orchestrator opens the gate for the next waiting replica. This prevents a single failing preemption from blocking all others.[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Gate states are written only when a gate opens (pr-17157)

**Regression.** After the gate went Beta/on in v0.20 (pr-16235), every Workload that MultiKueue replicates carries the `kueue.x-k8s.io/multikueue` gate. The worker's Workload controller (`syncPreemptionGateStates`, since renamed `removeOrphanedPreemptionGateStates`) wrote a `Closed` state for it into `status.preemptionGates`; the scheduler's admission apply, built from its queued copy without that state and sent with the same `kueue-admission` field manager, removed it again; the Workload controller re-added it. That was two extra status writes per replicated Workload, plus the watch events and reconciles they cause; the periodic MultiKueue perf job dropped from about 46 to about 33 workloads/s[^pr-17157].

**Now.** `removeOrphanedPreemptionGateStates` only **removes** states of gates that are no longer in `spec.preemptionGates`. The function was called `syncPreemptionGateStates` until [PR #17343](https://github.com/kubernetes-sigs/kueue/pull/17343) renamed it, with no behaviour change; backports pr-17564 (0.20) and pr-17565 (0.19) are merged[^pr-17343][^pkg-controller-core-workload_controller.go]. It never adds a `Closed` state. States are still written when a gate is opened, and eviction still resets existing states to `Closed`. All readers already treat a missing state as closed: the scheduler (`HasClosedPreemptionGate`), MultiKueue orchestration (`workloadToOpenPreemptionGate`) and [concurrent-admission](concurrent-admission.md) (`HasOpenPreemptionGate`, `latestOpenGateTime`). User-visible effect: `status.preemptionGates` no longer lists `Closed` entries for gates that were never opened. Local benchmark (1,000 Workloads, 3 workers): 99 to 100 workloads/s with the fix versus 86 to 94 on main, matching the gate-disabled run; worker status applies fell from about 3,000 to 1,000[^pr-17157][^pkg-controller-core-workload_controller.go].

Release note: "MultiKueue: Fixed a regression where `MultiKueueOrchestratedPreemption`, enabled by default since v0.20, added two status writes for every Workload replicated to a worker cluster, reducing MultiKueue admission throughput. `status.preemptionGates` no longer lists a `Closed` state for gates that have not been previously opened; such gates are considered closed by default." Main merged 2026-10-20; backports pr-17468 (0.20) and pr-17469 (0.19, where the gate is still Alpha/off) merged the same day, after v0.20.2 / v0.19.9[^pr-17157][^pr-17468][^pr-17469].

## Interaction with FlavorFungibility

The preemption gate does not affect flavor assignment. The scheduler picks a flavor normally; the gate only blocks the preemption step. With `whenCanPreempt: TryNextFlavor`, if another flavor has free quota, the scheduler admits without preempting — the gate is never triggered.[^keps-8303-multikueue-orchestrated-preemption-README.md]

## Interaction with queueing strategy

- `BestEffortFIFO`: gated workloads are marked inadmissible; newer/lower-priority workloads can leapfrog them until the gate opens.
- `StrictFIFO`: gated workloads block the entire ClusterQueue queue.

[^keps-8303-multikueue-orchestrated-preemption-README.md]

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
