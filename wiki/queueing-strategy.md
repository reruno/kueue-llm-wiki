---
type: Concept
title: Queueing strategy
description: "Each cluster-queue has a `queueingStrategy` of `StrictFIFO` or `BestEffortFIFO`. The strategy controls whether a head-of-queue workload that can't be admitted blocks the rest of the queue (Strict) or gets skipped while subsequent workloads are tried (BestEffort)."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-18271
    resource: https://github.com/kubernetes-sigs/kueue/pull/18271
  - id: pr-18592
    resource: https://github.com/kubernetes-sigs/kueue/pull/18592
  - id: pr-19011
    resource: https://github.com/kubernetes-sigs/kueue/pull/19011
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
---

# Queueing strategy

## StrictFIFO

The head of the queue is always considered first. If it can't be admitted — quota missing, no preempt-able candidates, borrowing capped — the scheduler does not move on to the next workload. The intent is strict priority: a high-priority workload behind nothing else in the queue will never be overtaken.

Tradeoff: a big workload that nobody can currently satisfy can starve the CQ. Fixes have layered on top (preemption while borrowing, reclaim-in-cohort) but the fundamental "head blocks" property is preserved.

Known sharp edge: "StrictFIFO prevents borrowing when CQ has pending workloads" ([issue #4809](https://github.com/kubernetes-sigs/kueue/issues/4809)). This is working as intended — the pending head is why borrowing is suppressed — but surprising to operators until documented.

## BestEffortFIFO

If the head can't be admitted, try the next workload, and so on. Within priority classes the order is still preserved (higher priority before lower). Gets more throughput out of constrained queues at the cost of occasionally admitting a smaller workload before a blocked larger one.

This is typically the better default for mixed workloads.

## Priority within a queue

The queue heap is ordered by (priority descending, creation-time ascending). See [workload-priority](workload-priority.md). Both strategies respect this — the difference is solely what happens when the current candidate can't be admitted.

## Immutability

`spec.queueingStrategy` was made immutable early on ([issue #434](https://github.com/kubernetes-sigs/kueue/issues/434)); after user confusion ([issue #1877](https://github.com/kubernetes-sigs/kueue/issues/1877)) it became mutable again in v0.7 (#1934). The only remaining restriction is that `StrictFIFO` is rejected when `concurrentAdmissionPolicy` is set.

## Flaky-test heritage

StrictFIFO tests are often timing-sensitive — "should schedule workloads by their priority strictly" ([issue #678](https://github.com/kubernetes-sigs/kueue/issues/678)) and related cohort+StrictFIFO flakes ([issue #2020](https://github.com/kubernetes-sigs/kueue/issues/2020)) are recurring. This reflects the tight race between preemption, quota release, and head-of-queue re-consideration.

## Requeue behaviour fixes (v0.21 main)

- **Inadmissible retry after Namespace lookup failure.** The requeue worker retries failed Namespace lookups (incl. `NotFound`) with 5 s to 2 min exponential delay instead of dropping the notification[^pr-18592].
- **PreemptionConfig changes retry inadmissible Workloads.** Creating, deleting or editing a referenced `PreemptionConfig` retries the inadmissible Workloads of the ClusterQueues that reference it (see [configurable-preemptions](configurable-preemptions.md))[^pr-19011].
- **Timed retry** for `PreemptionNoCandidates`/`NoFit` entries when candidates become eligible at a known time[^pr-18271].

## Related pages

- [cluster-queue](cluster-queue.md) — where the strategy is declared.
- [preemption](preemption.md) — what the scheduler falls back to when head-of-queue can't fit.
- [workload-priority](workload-priority.md) — how priorities affect queue order.
- [fair-sharing](fair-sharing.md) — an orthogonal option that changes *which CQ* goes next, not *which workload within a CQ*.

[^pr-18592]: [PR #18592](https://github.com/kubernetes-sigs/kueue/pull/18592)
[^pr-19011]: [PR #19011](https://github.com/kubernetes-sigs/kueue/pull/19011)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
