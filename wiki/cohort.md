---
type: API Object
title: Cohort
description: A cohort is a group of cluster-queues that can share unused quota with each other. Cohorts can be flat (CQs point to a cohort name) or hierarchical (cohorts have parents). The cohort is the scope in which fair-sharing and borrowing-and-lending are computed.
tags: [core-api-objects]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16375
    resource: https://github.com/kubernetes-sigs/kueue/pull/16375
  - id: pr-16376
    resource: https://github.com/kubernetes-sigs/kueue/pull/16376
  - id: pr-16438
    resource: https://github.com/kubernetes-sigs/kueue/pull/16438
  - id: pr-16409
    resource: https://github.com/kubernetes-sigs/kueue/pull/16409
  - id: pr-15107
    resource: https://github.com/kubernetes-sigs/kueue/pull/15107
  - id: pr-16738
    resource: https://github.com/kubernetes-sigs/kueue/pull/16738
  - id: issue-16666
    resource: https://github.com/kubernetes-sigs/kueue/issues/16666
  - id: pr-16360
    resource: https://github.com/kubernetes-sigs/kueue/pull/16360
  - id: pr-16488
    resource: https://github.com/kubernetes-sigs/kueue/pull/16488
  - id: pr-17079
    resource: https://github.com/kubernetes-sigs/kueue/pull/17079
  - id: pr-17080
    resource: https://github.com/kubernetes-sigs/kueue/pull/17080
  - id: pr-17346
    resource: https://github.com/kubernetes-sigs/kueue/pull/17346
  - id: pr-17404
    resource: https://github.com/kubernetes-sigs/kueue/pull/17404
  - id: pr-17407
    resource: https://github.com/kubernetes-sigs/kueue/pull/17407
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: pr-17798
    resource: https://github.com/kubernetes-sigs/kueue/pull/17798
  - id: pr-17851
    resource: https://github.com/kubernetes-sigs/kueue/pull/17851
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.21.md
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-controller-core-cohort_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/cohort_controller.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/cache.go
  - id: pr-17957
    resource: https://github.com/kubernetes-sigs/kueue/pull/17957
  - id: pr-18078
    resource: https://github.com/kubernetes-sigs/kueue/pull/18078
  - id: pr-18314
    resource: https://github.com/kubernetes-sigs/kueue/pull/18314
  - id: pr-18486
    resource: https://github.com/kubernetes-sigs/kueue/pull/18486
  - id: pr-18594
    resource: https://github.com/kubernetes-sigs/kueue/pull/18594
  - id: pr-19824
    resource: https://github.com/kubernetes-sigs/kueue/pull/19824
  - id: pr-19826
    resource: https://github.com/kubernetes-sigs/kueue/pull/19826
  - id: pr-20686
    resource: https://github.com/kubernetes-sigs/kueue/pull/20686
  - id: pr-20687
    resource: https://github.com/kubernetes-sigs/kueue/pull/20687
  - id: apis-kueue-v1beta2-cohort_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go
  - id: pkg-webhooks-cohort_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/cohort_webhook.go
  - id: pkg-cache-hierarchy-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/hierarchy/manager.go
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pr-7318
    resource: https://github.com/kubernetes-sigs/kueue/pull/7318
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T12:08:27Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# Cohort

## Flat cohorts

In the original design, a cohort was just a string: any ClusterQueue that set `spec.cohort: "team-alpha"` joined that cohort implicitly, and all such CQs could lend/borrow amongst themselves. No explicit `Cohort` object existed.

This still works in v1beta2, where the field is `spec.cohortName` (renamed by pr-7318)[^pr-7318]. If a ClusterQueue or a Cohort names a Cohort that has no object, the cache makes an **implicit Cohort**: no quota, no limits, no parent. The cache deletes an implicit Cohort when it has no children. When a user deletes a Cohort object that still has children, the cache replaces it with an implicit Cohort of the same name and moves the children to it[^pkg-cache-hierarchy-manager.go] ([`manager.go:110`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/hierarchy/manager.go#L110)). The API comment on `cohortName` still says that a cohort "doesn't reference any object". That comment is older than the Cohort API.

## Field reference (v1beta2)

The Go type is `Cohort` in `apis/kueue/v1beta2/cohort_types.go`[^apis-kueue-v1beta2-cohort_types.go]. The object is cluster-scoped, has the short name `co`, and has a `status` subresource. It has no finalizer and no print columns.

| Field | Meaning |
| :--- | :--- |
| [`spec.parentName`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go#L36) | The parent Cohort. Empty makes this Cohort a root. A name without an object makes an implicit parent. A cycle makes all ClusterQueues in it inactive (see below). |
| [`spec.resourceGroups`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go#L65) | At most 16 groups, with the same shape as on a ClusterQueue. The `nominalQuota` of a Cohort is extra quota on top of its children, shared by the subtree. `borrowingLimit` limits what the subtree can borrow from the parent. `lendingLimit` limits what the subtree can lend to the parent. |
| [`spec.fairSharing.weight`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go#L71) | The weight of this Cohort in [fair-sharing](fair-sharing.md) among its siblings. Default `1`. |
| [`status.conditions`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go#L85) | At most 16. DQO sets `EffectiveQuotaActive`. |
| [`status.fairSharing.weightedShare`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go#L91) | The share of the Cohort, when fair sharing is on. |
| [`status.effectiveQuotas`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go#L100) | Alpha. Written by DQO, used instead of `spec.resourceGroups`. |

The validating webhook `validateCohort`[^pkg-webhooks-cohort_webhook.go] ([`cohort_webhook.go:67`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/cohort_webhook.go#L67)) uses the same resource-group checks as the ClusterQueue webhook, with two differences:

- A Cohort can set `borrowingLimit` and `lendingLimit` only when it has `parentName`.
- A Cohort `lendingLimit` can be greater than its `nominalQuota` (`enforceNominalGreaterThanLending: false`), because the subtree can lend quota that its children own. A ClusterQueue `lendingLimit` cannot be greater than its `nominalQuota`.

## Hierarchical cohorts

Later work added a first-class `Cohort` CRD with an optional parent reference, so cohorts form a tree. Borrowing is evaluated bottom-up: a CQ first tries its parent cohort, then that cohort's parent, and so on, subject to each level's `resourceGroups` limits ([issue #3644](https://github.com/kubernetes-sigs/kueue/issues/3644), [issue #3583](https://github.com/kubernetes-sigs/kueue/issues/3583)).

Hierarchical cohorts complicate preemption: the "cohort to reclaim from" is not obvious when multiple levels are in play. Issues like "Preemption only fetches candidates of ClusterQueue's parent Cohort" ([issue #3583](https://github.com/kubernetes-sigs/kueue/issues/3583)) and "Priority is not respected and causes non-deterministic preemption using hierarchical cohort with fair sharing" ([issue #10131](https://github.com/kubernetes-sigs/kueue/issues/10131)) track the edge cases.

## What cohort does and doesn't do

- **Does** let a CQ that's using less than its nominal quota lend that headroom to sibling CQs that are over-nominal — see [borrowing-and-lending](borrowing-and-lending.md).
- **Does** provide the scope for [fair-sharing](fair-sharing.md) if enabled; fair-share weights and usage are computed across cohort members.
- **Does** provide a target for [preemption](preemption.md) reclaim — when a CQ needs to admit a workload using its nominal quota that's currently lent out, Kueue preempts borrowers in the same cohort ([issue #1874](https://github.com/kubernetes-sigs/kueue/issues/1874)).
- **Does not** guarantee borrowing. A `borrowingLimit` on a CQ caps how much it can borrow. A `lendingLimit` on a CQ caps how much it will lend.
- **Does not** lend quota for a (flavor, resource) pair that the borrowing ClusterQueue does not list in its own `resourceGroups`. Borrowing is evaluated for each (flavor, resource) pair, not for each resource group[^apis-kueue-v1beta2-clusterqueue_types.go].

## Subtree borrowing

Fair-sharing and subtree borrowing across hierarchy levels had a bug where subtree borrowing was ignored during scheduling ([issue #10615](https://github.com/kubernetes-sigs/kueue/issues/10615)); that's the kind of subtle accounting issue that hierarchical cohorts introduce. Tests around cohort metrics reliability are also ongoing ([issue #10195](https://github.com/kubernetes-sigs/kueue/issues/10195), [issue #10417](https://github.com/kubernetes-sigs/kueue/issues/10417)).

## Cycles in the Cohort hierarchy

A Cohort update can make the parent chain cyclic (e.g. swapping two Cohorts' parents in two steps). Current behaviour[^pr-16375][^pr-16438][^pkg-controller-core-cohort_controller.go][^pkg-cache-scheduler-cache.go]:

- **The cache applies the new parent anyway** and `AddOrUpdateCohort` returns `ErrCohortHasCycle`; it re-evaluates ClusterQueues when a cohort becomes or stops being cyclic.
- **ClusterQueues under the cycle become inactive** with `Active=False`, reason **`CohortCycleDetected`**, message `Cohort "<name>" has a cycle in hierarchy`; the Cohort reconciler notifies affected CQs through `ClusterQueueReconciler.NotifyCohortUpdate` / `Cache.ClusterQueuesUsingCohort`. While the cycle exists, CQ usage changes are applied to the CQ's own node only, because the recursive `addUsage`/`removeUsage` would loop forever through `parentHRN()`; ancestor usage is rebuilt when the cycle is resolved. The cache does not compute fair-sharing stats for a CQ whose parent chain is cyclic. This is #13774 ("Fixed a possible controller hang after an invalid Cohort hierarchy cycle update"), v0.20.0, backported in pr-16375 (0.18, v0.18.11) and pr-16376 (0.19, v0.19.7). Integration coverage: "Hierarchical Cohorts - t4 cohort cycle detection" (#15933; backports pr-16409, pr-16410).
- **The queue manager is updated too (pr-16438).** After #13774 the Cohort reconciler returned early on `ErrCohortHasCycle` *before* `qManager.AddOrUpdateCohort` and no longer retried, so when another Cohort later resolved the cycle the queue manager's tree no longer matched the cache and freeing quota could skip requeueing ClusterQueues now in the same tree (only an incidental CQ status update repaired it). Now the reconciler records the new parent in the queue manager (which tolerates cycles) and notifies watchers before returning; while the cycle exists, Reconcile skips the consumers that need a valid tree: the Cohort metrics and the Cohort status update ([`cohort_controller.go:380`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/cohort_controller.go#L380)). Backports pr-17079 (0.20), pr-17080 (0.19), merged after v0.20.1/v0.19.8 and **shipped in v0.20.2 and v0.19.9** ("Scheduling: Fixed a bug that could prevent ClusterQueues in the same tree from requeueing workloads when quota became available after a Cohort cycle was resolved.")[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

**Correction (2026-10-21)**: [cache-architecture](cache-architecture.md) described a cycle as "rejected". It is not rejected by the cache; it is recorded and surfaced as `CohortCycleDetected` on the affected ClusterQueues.

## Cohorts are cached on every replica (pr-17346)

Since pr-17346 the Cohort controller's `Create`/`Update`/`Delete` event handlers update the scheduler cache and queue manager on **every replica**, like the ClusterQueue and ResourceFlavor handlers; `Reconcile` (leader only) repeats the same idempotent update and owns status, ClusterQueue notifications and metrics. Before, a follower that took over leadership had no explicit Cohorts (and so none of their quota) for up to one lease duration, so borrowing ClusterQueues could not admit and subtrees were detached. An update event only touches the cache when `spec` or the effective Cohort resource groups changed. A cyclic parent is still recorded in both the cache and the queue manager. Release note: "Cohorts are now kept in the scheduler cache on every replica, so a replica that takes over leadership can admit from Cohort quota right away." The fix is in v0.21.0. The backports pr-17404 (0.20) and pr-17407 (0.19) shipped in v0.20.3 and v0.19.10[^CHANGELOG-CHANGELOG-0.21.md][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. The Cohort source is also one of those the scheduler waits on at startup (pr-16630). See [cache-architecture: Initial-sync barrier and Cohorts on every replica](cache-architecture.md#initial-sync-barrier-and-cohorts-on-every-replica)[^pr-17346][^pkg-controller-core-cohort_controller.go].

## Effective quota on a Cohort (DQO, Alpha)

With gate `DynamicQuotaOrchestration`, a Cohort's `status.effectiveQuotas.resourceGroups` replaces `spec.resourceGroups` for the scheduler cache (`resourcegroups.EffectiveCohortResourceGroups`), and the Cohort reconciler re-processes a Cohort when its effective resource groups change; clearing `status.effectiveQuotas` restores the spec quotas[^pr-15107]. See [dynamic-quota-orchestration](dynamic-quota-orchestration.md).

## Lendable capacity and fair-share weight

The cache keeps each Cohort's lendable capacity (`resourceNode.Lendable`) next to `SubtreeQuota` so [fair-sharing](fair-sharing.md) does not recompute it per preemption candidate (#15955; pr-16360/pr-16361). A Cohort with `fairSharing.weight: 0` that borrows has share `+Inf` (status `MaxInt64`, gauge NaN), including when it borrows only resources with nothing lendable (pr-16488).

## Borrowing inside a sub-cohort is not borrowing from outside

In fair-sharing preemption a candidate ClusterQueue counts as a borrower of a contested flavor-resource only if it **and every Cohort up to the lowest common ancestor with the preemptor** borrow that flavor-resource (`candidateBorrowsFromLCA`). A leaf CQ with zero local quota that borrows from a sibling inside a sub-cohort that is within its own quota is therefore not preemptable by an outside preemptor (issue-16666, fixed by pr-16738). See [fair-sharing: Candidate ClusterQueues are pruned by the *contested* flavor-resources (pr-16738)](fair-sharing.md#candidate-clusterqueues-are-pruned-by-the-contested-flavor-resources-pr-16738).

## A Cohort's own nominal quota gives its descendants a preemption claim (pr-13307)

With fair sharing and `FairSharingPreemptWithinNominal` (Beta, on), the "within nominal, bypass DRS" preemption claim is evaluated at the preemptor's `AlmostLCA` with each target. If that node is a Cohort, it is within nominal when its usage does not exceed its `SubtreeQuota` (own `nominalQuota` plus lendable child quota) for every flavor-resource the incoming Workload requests. Descendants of a Cohort therefore get preferential access to that Cohort's quota against outside borrowers, even when the Cohort borrows on an unrelated flavor. Conversely, a ClusterQueue within its own nominal quota has no claim against a target reached through a **borrowing** parent Cohort. The fix is in v0.21.0. The backports pr-17798 (0.20) and pr-17851 (0.19) shipped in v0.20.4 and v0.19.11[^CHANGELOG-CHANGELOG-0.21.md][^pr-13307][^pr-17798][^pr-17851]. See [fair-sharing: Nominal claim is evaluated at the AlmostLCA with each target (pr-13307, fixes #9466)](fair-sharing.md#nominal-claim-is-evaluated-at-the-almostlca-with-each-target-pr-13307-fixes-9466).

## Notification and requeue behaviour (v0.21.0)

- A Cohort reconcile notifies its ClusterQueues only when the Cohort was created or its spec/quotas changed, or (with fair sharing) a CQ under it was created, deleted or had spec/quota changes; a CQ status write alone no longer re-sweeps the tree. With fair sharing the whole tree is enqueued since weighted share divides by the tree's lendable quota[^pr-17957].
- `kueue_cohort_subtree_admitted_active_workloads` with `CustomMetricLabels`: each series counts only the CQs whose label values match; relabeling a CQ under the same parent moves its count at once via incremental per-label counts in the Cohort; an old series is deleted only when its last contributing CQ leaves[^pr-18078][^pr-18486] (see [metrics](metrics.md)).

## DQO handoff between subtrees (Alpha)

A ClusterQueue or Cohort moving between two active DynamicQuotaOrchestrator subtrees kept its `orchestratorRef`, making the destination DQO report `EffectiveQuotasConflict` for the whole subtree. The destination may now take over once the previous DQO's resolved subtree no longer covers the target (also when the previous DQO changes root). Foreign owners are protected; missing roots, missing targets and cycles are treated conservatively; a referenced Cohort without an object is an implicit root. Membership uses the controller cache, so an in-flight reconcile may briefly use an older view; an object moved outside every eligible DQO subtree keeps its last effective quota[^pr-18594].

Opt-in expiration: `spec.capacityDistribution.effectiveQuotasTTLSeconds` on the DQO (60 to 604800, no default) makes the DQO write `status.effectiveQuotas.expirationTime` (now + TTL on each successful distribution; kept while the quota is unchanged and more than half the TTL remains). ClusterQueue and Cohort controllers set condition `EffectiveQuotaActive` (`True` reason `Issued`/`Renewed`, `False` reason `Expired`) and requeue at `expirationTime`; cache, queue manager, metrics and the MultiKueue capacity provider fall back to `spec.resourceGroups` only when the condition is `False` (they read the condition, not the clock). Cohort also gains `status.conditions`[^pr-18314].

## Requeue when a member leaves a Cohort (pr-18834, backports pr-19824 / pr-19826)

When a ClusterQueue, or a child Cohort, that had **borrowed** quota from a Cohort left it or moved to another Cohort, pending Workloads in the old Cohort were not retried, so they stayed pending after the quota was freed. The Cohort the member leaves is now requeued. The fix is in v0.21.0. The backports shipped in v0.20.9 and v0.19.16[^pr-19824][^pr-19826][^CHANGELOG-CHANGELOG-0.21.md].

## Requeue after a child Cohort is deleted (pr-20501 picks pr-20686 / pr-20687)

When a user deletes a child Cohort, Kueue frees the quota that the child borrowed from its parent Cohort. Before, Workloads pending in the former parent could wait for an unrelated scheduling event. Now Kueue requeues the parent when the child is deleted, as in the member-leaves case above. The backports shipped in v0.21.1 and v0.20.10[^pr-20686][^pr-20687][^CHANGELOG-CHANGELOG-0.21.md].

## Related pages

- [cluster-queue](cluster-queue.md) — member of a cohort.
- [borrowing-and-lending](borrowing-and-lending.md) — how idle capacity moves around.
- [fair-sharing](fair-sharing.md) — how "fair" is computed across cohort members.
- [preemption](preemption.md) — reclaiming borrowed quota.
- [dynamic-quota-orchestration](dynamic-quota-orchestration.md) — `status.effectiveQuotas` on Cohorts.
- [cache-architecture](cache-architecture.md) — hierarchy manager and cycle handling.

[^pr-16375]: [PR #16375](https://github.com/kubernetes-sigs/kueue/pull/16375)
[^pr-16438]: [PR #16438](https://github.com/kubernetes-sigs/kueue/pull/16438)
[^pkg-controller-core-cohort_controller.go]: [`pkg/controller/core/cohort_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/cohort_controller.go)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/cache.go)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.21.md)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17346]: [PR #17346](https://github.com/kubernetes-sigs/kueue/pull/17346)
[^pr-15107]: [PR #15107](https://github.com/kubernetes-sigs/kueue/pull/15107)
[^pr-13307]: [PR #13307](https://github.com/kubernetes-sigs/kueue/pull/13307)
[^pr-17798]: [PR #17798](https://github.com/kubernetes-sigs/kueue/pull/17798)
[^pr-17851]: [PR #17851](https://github.com/kubernetes-sigs/kueue/pull/17851)
[^pr-17957]: [PR #17957](https://github.com/kubernetes-sigs/kueue/pull/17957)
[^pr-18078]: [PR #18078](https://github.com/kubernetes-sigs/kueue/pull/18078)
[^pr-18486]: [PR #18486](https://github.com/kubernetes-sigs/kueue/pull/18486)
[^pr-18594]: [PR #18594](https://github.com/kubernetes-sigs/kueue/pull/18594)
[^pr-18314]: [PR #18314](https://github.com/kubernetes-sigs/kueue/pull/18314)
[^pr-19824]: [PR #19824](https://github.com/kubernetes-sigs/kueue/pull/19824)
[^pr-19826]: [PR #19826](https://github.com/kubernetes-sigs/kueue/pull/19826)
[^pr-20686]: [PR #20686](https://github.com/kubernetes-sigs/kueue/pull/20686)
[^pr-20687]: [PR #20687](https://github.com/kubernetes-sigs/kueue/pull/20687)
[^apis-kueue-v1beta2-cohort_types.go]: [`apis/kueue/v1beta2/cohort_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/cohort_types.go)
[^pkg-webhooks-cohort_webhook.go]: [`pkg/webhooks/cohort_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/cohort_webhook.go)
[^pkg-cache-hierarchy-manager.go]: [`pkg/cache/hierarchy/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/hierarchy/manager.go)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L104)
[^pr-7318]: [PR #7318](https://github.com/kubernetes-sigs/kueue/pull/7318)
