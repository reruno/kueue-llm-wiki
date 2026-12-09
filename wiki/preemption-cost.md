---
type: Feature
title: Preemption Cost (Priority Boost)
description: "External controllers can set the `kueue.x-k8s.io/priority-boost` annotation on a Workload to dynamically adjust its effective scheduling priority, influencing both admission ordering and preemption candidate selection within a ClusterQueue."
tags: [admission-and-scheduling]
sources:
  - id: keps-7990-preemption-cost-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/7990-preemption-cost/README.md
  - id: keps-7990-preemption-cost-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/7990-preemption-cost/kep.yaml
  - id: keps-7990-priority-boost-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/7990-priority-boost/kep.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-20582
    resource: https://github.com/kubernetes-sigs/kueue/pull/20582
  - id: pr-20651
    resource: https://github.com/kubernetes-sigs/kueue/pull/20651
  - id: pr-20653
    resource: https://github.com/kubernetes-sigs/kueue/pull/20653
  - id: issue-20573
    resource: https://github.com/kubernetes-sigs/kueue/issues/20573
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T17:52:37Z" }
---

# Preemption Cost (Priority Boost)

> **Stage: Alpha** — Feature gate **`PriorityBoost`** (Alpha, off, since 0.17).[^keps-7990-priority-boost-kep.yaml][^pkg-features-kube_features.go]

## Motivation

Kueue's preemption decisions are based on static priority classes, fair-share weights, and recency. They have no mechanism to incorporate runtime signals like:
- A workload has been preempted many times and is starving.
- A workload is mid-epoch (expensive to interrupt vs. one that is still initializing).
- A workload holds a checkpoint and can restart cheaply.

[^keps-7990-preemption-cost-README.md]

## The annotation

```yaml
metadata:
  annotations:
    kueue.x-k8s.io/priority-boost: "150"   # signed integer; negative values lower priority
```

The annotation is set on the **Workload** object by an external controller — not on the job. This prevents batch users from self-serving priority increases.[^keps-7990-preemption-cost-README.md]

## Effective priority

```
effectivePriority = workload.priority + priorityBoost
```

Kueue uses `effectivePriority` everywhere it currently uses `workload.priority` within a [cluster-queue](cluster-queue.md), including:
- Scheduling order (higher effective priority → scheduled first).
- Preemption candidate selection (`LowerPriority`, `LowerOrNewerEqualPriority` policies use effective priority).

The boost **can cross priority class boundaries**. A `low` (100) workload with boost `150` has effective priority 250, placing it between `mid` (200) and `high` (300).[^keps-7990-preemption-cost-README.md]

## Validation

Invalid or non-integer values cause the Workload create/update to be rejected by the webhook.[^keps-7990-preemption-cost-README.md]

## RBAC

Only trusted external controllers should have `patch` access to `workloads.kueue.x-k8s.io`. Batch users who submit jobs do not get RBAC to patch Workloads in typical deployments.[^keps-7990-preemption-cost-README.md]

## Reference controller pattern

The KEP ships with a reference external controller that computes boost using a bounded heuristic:

- Starts at 0.
- Increments the boost after every N preemptions (threshold-based to avoid flapping).
- Can factor in job phase (initializing vs. running) or checkpoint status.

Platform teams replace this with organization-specific logic.[^keps-7990-preemption-cost-README.md]

## Risk: preemption flapping

If two workloads repeatedly preempt each other (A preempts B → B's boost increases → B preempts A → …), the cluster oscillates. Kueue does not impose anti-flapping policies internally; this is the external controller's responsibility. The reference controller uses threshold-based increments to limit oscillation.[^keps-7990-preemption-cost-README.md]

## Interaction with fair sharing

Priority boost affects scheduling order and preemption eligibility but does **not** affect DRS (Dominant Resource Share) calculations used by [fair-sharing](fair-sharing.md). Fair sharing operates on actual resource usage, not priority.[^keps-7990-preemption-cost-README.md]

## `kueue-priority-booster`: `timeSharing.negativeBoost` must be >= 0 (pr-20582; picks pr-20651 / pr-20653; issue-20573)

`timeSharing.negativeBoost` is the size of the priority decrease that the booster applies to admitted Workloads after each time-sharing interval. Before, the booster accepted a negative value and then **raised** `spec.priorityBoost`. Now the configuration loader rejects a negative value. `Parse` returns the exported `ErrInvalidNegativeBoost`, and the message includes the value. The booster then does not start. Zero and positive values do not change. The release note is ACTION REQUIRED: before you upgrade on release-0.20, release-0.21 or main, replace a configured `-100000` with `100000`. The `PriorityBoost` gate stays Alpha[^pr-20582][^pr-20651][^pr-20653][^issue-20573].

## Related pages

- [workload-priority](workload-priority.md)
- [preemption](preemption.md)
- [configurable-preemptions](configurable-preemptions.md) — its `priority.mode: Boosted` compares *effective* (boosted) priorities; `Base` ignores the boost.
- [fair-sharing](fair-sharing.md)
- [cluster-queue](cluster-queue.md)
- [workload](workload.md)
- [feature-gates](feature-gates.md)

[^keps-7990-priority-boost-kep.yaml]: [`keps/7990-priority-boost/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/7990-priority-boost/kep.yaml)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^keps-7990-preemption-cost-README.md]: [`keps/7990-preemption-cost/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/7990-preemption-cost/README.md)
[^pr-20582]: [PR #20582](https://github.com/kubernetes-sigs/kueue/pull/20582)
[^pr-20651]: [PR #20651](https://github.com/kubernetes-sigs/kueue/pull/20651)
[^pr-20653]: [PR #20653](https://github.com/kubernetes-sigs/kueue/pull/20653)
[^issue-20573]: [issue #20573](https://github.com/kubernetes-sigs/kueue/issues/20573)
