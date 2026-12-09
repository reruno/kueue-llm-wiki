# Preemption Cost (Priority Boost)

**Summary**: External controllers can set the `kueue.x-k8s.io/priority-boost` annotation on a Workload to dynamically adjust its effective scheduling priority, influencing both admission ordering and preemption candidate selection within a ClusterQueue.

**Sources**: `raw/kueue/keps/7990-preemption-cost/README.md`, `raw/kueue/keps/7990-preemption-cost/kep.yaml`; 2026-12-09 batch: pr-20582.md, pr-20651.md, pr-20653.md, issue-20573.md

**Last updated**: 2026-12-09

---

> **Stage: Alpha** — Feature gate **`PriorityBoost`** (Alpha, off, since 0.17). (source: keps/7990-priority-boost/kep.yaml, raw/kueue/pkg/features/kube_features.go)

## Motivation

Kueue's preemption decisions are based on static priority classes, fair-share weights, and recency. They have no mechanism to incorporate runtime signals like:
- A workload has been preempted many times and is starving.
- A workload is mid-epoch (expensive to interrupt vs. one that is still initializing).
- A workload holds a checkpoint and can restart cheaply.

(source: keps/7990-preemption-cost/README.md)

## The annotation

```yaml
metadata:
  annotations:
    kueue.x-k8s.io/priority-boost: "150"   # signed integer; negative values lower priority
```

The annotation is set on the **Workload** object by an external controller — not on the job. This prevents batch users from self-serving priority increases. (source: keps/7990-preemption-cost/README.md)

## Effective priority

```
effectivePriority = workload.priority + priorityBoost
```

Kueue uses `effectivePriority` everywhere it currently uses `workload.priority` within a [[cluster-queue]], including:
- Scheduling order (higher effective priority → scheduled first).
- Preemption candidate selection (`LowerPriority`, `LowerOrNewerEqualPriority` policies use effective priority).

The boost **can cross priority class boundaries**. A `low` (100) workload with boost `150` has effective priority 250, placing it between `mid` (200) and `high` (300). (source: keps/7990-preemption-cost/README.md)

## Validation

Invalid or non-integer values cause the Workload create/update to be rejected by the webhook. (source: keps/7990-preemption-cost/README.md)

## RBAC

Only trusted external controllers should have `patch` access to `workloads.kueue.x-k8s.io`. Batch users who submit jobs do not get RBAC to patch Workloads in typical deployments. (source: keps/7990-preemption-cost/README.md)

## Reference controller pattern

The KEP ships with a reference external controller that computes boost using a bounded heuristic:

- Starts at 0.
- Increments the boost after every N preemptions (threshold-based to avoid flapping).
- Can factor in job phase (initializing vs. running) or checkpoint status.

Platform teams replace this with organization-specific logic. (source: keps/7990-preemption-cost/README.md)

## Risk: preemption flapping

If two workloads repeatedly preempt each other (A preempts B → B's boost increases → B preempts A → …), the cluster oscillates. Kueue does not impose anti-flapping policies internally; this is the external controller's responsibility. The reference controller uses threshold-based increments to limit oscillation. (source: keps/7990-preemption-cost/README.md)

## Interaction with fair sharing

Priority boost affects scheduling order and preemption eligibility but does **not** affect DRS (Dominant Resource Share) calculations used by [[fair-sharing]]. Fair sharing operates on actual resource usage, not priority. (source: keps/7990-preemption-cost/README.md)

## `kueue-priority-booster`: `timeSharing.negativeBoost` must be >= 0 (pr-20582; picks pr-20651 / pr-20653; issue-20573)

`timeSharing.negativeBoost` is the size of the priority decrease the booster applies to admitted Workloads after each time-sharing interval. A negative value was accepted and the booster then **raised** `spec.priorityBoost`. The configuration loader now rejects it: `Parse` returns the exported `ErrInvalidNegativeBoost` (message includes the value) and the booster fails to start. Zero and positive values are unchanged. Release note is ACTION REQUIRED: replace a configured `-100000` with `100000` before upgrading on release-0.20, release-0.21 and main. The `PriorityBoost` gate itself is still Alpha (source: pr-20582.md, pr-20651.md, pr-20653.md, issue-20573.md).

## Related pages

- [[workload-priority]]
- [[preemption]]
- [[configurable-preemptions]] — its `priority.mode: Boosted` compares *effective* (boosted) priorities; `Base` ignores the boost.
- [[fair-sharing]]
- [[cluster-queue]]
- [[workload]]
- [[feature-gates]]
