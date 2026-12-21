---
type: Feature
title: Fair sharing
description: "Fair Sharing (KEP-1714) orders admission and preemption in a Cohort tree by the weighted Dominant Resource Share of each ClusterQueue and Cohort, so that a ClusterQueue that borrows much cannot starve its siblings."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16343
    resource: https://github.com/kubernetes-sigs/kueue/pull/16343
  - id: pr-16911
    resource: https://github.com/kubernetes-sigs/kueue/pull/16911
  - id: pr-16912
    resource: https://github.com/kubernetes-sigs/kueue/pull/16912
  - id: pr-16738
    resource: https://github.com/kubernetes-sigs/kueue/pull/16738
  - id: issue-16665
    resource: https://github.com/kubernetes-sigs/kueue/issues/16665
  - id: issue-16666
    resource: https://github.com/kubernetes-sigs/kueue/issues/16666
  - id: pr-16487
    resource: https://github.com/kubernetes-sigs/kueue/pull/16487
  - id: pr-16488
    resource: https://github.com/kubernetes-sigs/kueue/pull/16488
  - id: pr-16528
    resource: https://github.com/kubernetes-sigs/kueue/pull/16528
  - id: pr-16581
    resource: https://github.com/kubernetes-sigs/kueue/pull/16581
  - id: pr-17057
    resource: https://github.com/kubernetes-sigs/kueue/pull/17057
  - id: issue-16530
    resource: https://github.com/kubernetes-sigs/kueue/issues/16530
  - id: pr-14348
    resource: https://github.com/kubernetes-sigs/kueue/pull/14348
  - id: pr-16360
    resource: https://github.com/kubernetes-sigs/kueue/pull/16360
  - id: pr-16361
    resource: https://github.com/kubernetes-sigs/kueue/pull/16361
  - id: pr-13433
    resource: https://github.com/kubernetes-sigs/kueue/pull/13433
  - id: pr-10776
    resource: https://github.com/kubernetes-sigs/kueue/pull/10776
  - id: issue-16529
    resource: https://github.com/kubernetes-sigs/kueue/issues/16529
  - id: issue-17022
    resource: https://github.com/kubernetes-sigs/kueue/issues/17022
  - id: pr-17034
    resource: https://github.com/kubernetes-sigs/kueue/pull/17034
  - id: pr-17349
    resource: https://github.com/kubernetes-sigs/kueue/pull/17349
  - id: pr-17390
    resource: https://github.com/kubernetes-sigs/kueue/pull/17390
  - id: pr-17285
    resource: https://github.com/kubernetes-sigs/kueue/pull/17285
  - id: pr-17171
    resource: https://github.com/kubernetes-sigs/kueue/pull/17171
  - id: pr-17196
    resource: https://github.com/kubernetes-sigs/kueue/pull/17196
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: pr-17798
    resource: https://github.com/kubernetes-sigs/kueue/pull/17798
  - id: pr-17851
    resource: https://github.com/kubernetes-sigs/kueue/pull/17851
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-scheduler-preemption-fair_strategy.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go
  - id: pkg-scheduler-preemption-fairsharing-ordering.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/ordering.go
  - id: pkg-cache-scheduler-fair_sharing.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go
  - id: pkg-scheduler-preemption-fairsharing-target.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/target.go
  - id: pkg-scheduler-preemption-fairsharing-least_common_ancestor.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/least_common_ancestor.go
  - id: pkg-cache-scheduler-cohort_snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cohort_snapshot.go
  - id: pkg-cache-scheduler-resource_node.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/resource_node.go
  - id: issue-14090
    resource: https://github.com/kubernetes-sigs/kueue/issues/14090
  - id: issue-18826
    resource: https://github.com/kubernetes-sigs/kueue/issues/18826
  - id: pr-18626
    resource: https://github.com/kubernetes-sigs/kueue/pull/18626
  - id: pr-18827
    resource: https://github.com/kubernetes-sigs/kueue/pull/18827
  - id: pr-19658
    resource: https://github.com/kubernetes-sigs/kueue/pull/19658
  - id: pr-19567
    resource: https://github.com/kubernetes-sigs/kueue/pull/19567
  - id: pr-16241
    resource: https://github.com/kubernetes-sigs/kueue/pull/16241
  - id: issue-13602
    resource: https://github.com/kubernetes-sigs/kueue/issues/13602
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/cluster_queue.go
  - id: issue-15957
    resource: https://github.com/kubernetes-sigs/kueue/issues/15957
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: pkg-scheduler-preemption-fairsharing-strategy.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/strategy.go
  - id: pkg-scheduler-fair_sharing_iterator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/fair_sharing_iterator.go
  - id: pr-13729
    resource: https://github.com/kubernetes-sigs/kueue/pull/13729
  - id: pkg-scheduler-refill.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/refill.go#L65
  - id: pkg-scheduler-scheduler.go-refill-4dee
    resource: https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/scheduler/scheduler.go#L638-L654
  - id: pkg-cache-queue-cluster_queue.go-requeue-4dee
    resource: https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/cache/queue/cluster_queue.go#L572-L586
  - id: issue-19933
    resource: https://github.com/kubernetes-sigs/kueue/issues/19933
  - id: pr-19934
    resource: https://github.com/kubernetes-sigs/kueue/pull/19934
  - id: issue-10872
    resource: https://github.com/kubernetes-sigs/kueue/issues/10872
  - id: pkg-cache-scheduler-fair_sharing.go-zwb-4dee
    resource: https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/cache/scheduler/fair_sharing.go#L97-L100
  - id: pkg-scheduler-preemption-preemption.go-accepts-4dee
    resource: https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/scheduler/preemption/preemption.go#L685-L732
  - id: pr-18598
    resource: https://github.com/kubernetes-sigs/kueue/pull/18598
  - id: pkg-scheduler-preemption-fairsharing-least_common_ancestor.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/fairsharing/least_common_ancestor.go#L56-L69
  - id: pkg-scheduler-preemption-fairsharing-target.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/fairsharing/target.go#L56-L59
  - id: pkg-scheduler-preemption-preemption.go-unsatisfiable-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go#L798-L801
  - id: pkg-scheduler-preemption-preemption.go-requested-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go#L927-L937
  - id: CHANGELOG-CHANGELOG-0.20.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L377-L404
  - id: CHANGELOG-CHANGELOG-0.19.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L256-L282
  - id: issue-17525
    resource: https://github.com/kubernetes-sigs/kueue/issues/17525
  - id: issue-17525-comment-pajakd
    resource: https://github.com/kubernetes-sigs/kueue/issues/17525#issuecomment-6972086769
  - id: issue-21486
    resource: https://github.com/kubernetes-sigs/kueue/issues/21486
  - id: pkg-scheduler-preemption-fairsharing-strategy.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/fairsharing/strategy.go#L38-L48
  - id: issue-13320
    resource: https://github.com/kubernetes-sigs/kueue/issues/13320
  - id: issue-13320-c5069334893
    resource: https://github.com/kubernetes-sigs/kueue/issues/13320#issuecomment-5069334893
  - id: pkg-scheduler-fair_sharing_iterator.go-L225
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/fair_sharing_iterator.go#L222-L299
  - id: pr-13154
    resource: https://github.com/kubernetes-sigs/kueue/pull/13154
  - id: pkg-scheduler-fair_sharing_iterator.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/fair_sharing_iterator.go#L305-L333
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "4deb3fef7556dfb456cbc998e941903886c64cdc"
---

# Fair sharing

## Motivation

With borrowing enabled, a CQ that consistently has demand will tend to consume the cohort's idle capacity faster than a bursty sibling. Over time this looks unfair — the bursty sibling can't get its "fair share" of the shared headroom. Fair sharing formalizes what "fair share" means so the scheduler can rebalance.

The KEP-1714 PR ([PR #1773](https://github.com/kubernetes-sigs/kueue/pull/1773)) defines the formal model; subsequent work extends it to hierarchical cohorts.

## How it works

Fair Sharing is on when the Kueue `Configuration` has a `fairSharing` section (`fairsharing.Enabled`). It changes two things[^pkg-scheduler-preemption-fairsharing-strategy.go]:

1. **Admission order.** In each scheduling cycle, a tournament in the Cohort tree selects the next Workload. The child with the lowest Dominant Resource Share (DRS), after the simulated admission of its head Workload, wins at each level.
2. **Preemption.** A pending Workload can preempt Workloads of ClusterQueues with a higher DRS, if a fair sharing strategy allows it. See [preemption](preemption.md#fair-sharing-algorithm).

Each ClusterQueue and each Cohort has a `fairSharing.weight` (default 1). A higher weight divides the share, so the node can borrow more before it looks unfair.

## How Kueue computes the Dominant Resource Share

The code is [`dominantResourceShare`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go#L166) in `pkg/cache/scheduler/fair_sharing.go`. `ClusterQueueSnapshot.DominantResourceShare()` and `CohortSnapshot.DominantResourceShare()` call it[^pkg-cache-scheduler-fair_sharing.go]. For a node N (a ClusterQueue or a Cohort) with the parent Cohort P:

1. If N has no parent, the DRS is 0, and N does not borrow.
2. For each flavor-resource in `N.Usage`, Kueue computes `borrowed = Usage - SubtreeQuota`. For a ClusterQueue, `SubtreeQuota` is the nominal quota. For a Cohort, it is the Cohort quota plus what its children can lend. A flavor-resource without quota counts as quota 0 (pr-18827).
3. Kueue adds the positive `borrowed` values for each resource name, over all flavors. It records the borrowed flavor-resources in `borrowedFRs`.
4. If N borrows nothing, the DRS is 0.
5. For each resource name, `ratio = borrowed * 1000 / P.Lendable[resource]` ([`Amount.PerThousandOf`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/resources/amount.go#L371)). Kueue skips a resource with no lendable capacity.
6. The dominant resource is the resource with the largest ratio. For equal ratios, the resource name that comes first in alphabetical order wins.
7. The weighted share is `ratio / weight` ([`PreciseWeightedShare`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go#L97)).

`P.Lendable` is the sum, over all flavors of a resource, of `potentialAvailable(P, flavor-resource)`. That is the most capacity that P can get with no usage, with the borrowing limits on the path to the root. The cache keeps it per Cohort in `resourceNode.Lendable`. [`updateCohortLendable`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/resource_node.go#L237) rebuilds it together with `SubtreeQuota`. [`computeLendable`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go#L210) does the calculation[^pkg-cache-scheduler-resource_node.go].

The `DRS` struct ([`fair_sharing.go:47`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go#L47)) holds `fairWeight`, `unweightedRatio`, `dominantResource`, `borrowing` and `borrowedFRs`. Its methods:

| Method | Use |
|---|---|
| `CompareDRS(a, b)` | Orders two shares. A zero-weight node that borrows is above all other nodes. Two such nodes compare by the unweighted ratio. Else the weighted shares compare ([`fair_sharing.go:126`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go#L126)). |
| `ZeroWeightBorrows()` | Weight 0 and `borrowing`. The share is `+Inf`. |
| `IsBorrowing()`, `IsBorrowingOn(frq)`, `IsBorrowingOnAny(frs)` | Borrowing on any flavor-resource, or on the given ones. The tournament and the preemption ordering use the last two. |
| `PreciseWeightedShare()` | The float64 share. A positive share never rounds down to 0 (pr-16528). |
| `PreciseWeightedShareSerialized()` | The share as a string for logs, so that `+Inf` does not break JSON. At log level 4, `logDrsValuesWhenVerbose` writes the message `DominantResourceShare values used during tournament` with a sorted `drsValues` list of `{parentCohort, workload, drs}`. Before PR #13154, a zero-weight share made the JSON logger write only `drsValuesError: json: unsupported value: +Inf`[^pr-13154][^pkg-scheduler-fair_sharing_iterator.go-354e]. |
| `roundedWeightedShare()` | The int64 value (ceiling, saturated at `MaxInt64`) for `status.fairSharing.weightedShare`. |

The weight comes from `spec.fairSharing.weight` of the ClusterQueue or Cohort ([`parseFairWeight`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go#L228), default `1.0`).

Example: the parent Cohort has a `Lendable` of 100 CPU and 400Gi. Its child ClusterQueue has 10 CPU nominal and uses 30 CPU and 40Gi of 50Gi nominal. Only CPU is borrowed: 20 CPU. The ratio is `20 * 1000 / 100 = 200`. With weight 2, the weighted share is 100.

## Admission order: the tournament

`fairSharingIterator` ([`pkg/scheduler/fair_sharing_iterator.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/fair_sharing_iterator.go#L162)) orders the heads of the ClusterQueues in one cycle[^pkg-scheduler-fair_sharing_iterator.go]:

1. [`computeDRS`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/fair_sharing_iterator.go#L265) adds the usage of each ClusterQueue's first entry to the snapshot. It records the DRS of the ClusterQueue and of each ancestor, keyed by the parent Cohort. Then it removes the usage again.
2. `runTournament` recurses from the root Cohort. Each child Cohort nominates its winner. At each Cohort, the child values compare with `entryComparer.less`.
3. `pop` returns the root winner and removes it from its ClusterQueue list. The next `pop` computes the DRS again.

[`entryComparer.less`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/fair_sharing_iterator.go#L214) uses these rules in order:

1. With `PrioritizePreemptorWorkloads` (Alpha, off): the Workload that waits for its preemptions to finish.
2. With `FairSharingPrioritizeNonBorrowing` (Beta, on): the Workload whose subtree at this level does not borrow on the flavor-resources that the Workload requests (`IsBorrowingOn`).
3. The lower DRS (`CompareDRS`).
4. With `PrioritySortingWithinCohort` (Beta, on): the higher effective priority.
5. The earlier queue-order timestamp.

The weight of a node applies at the level where the node competes with its siblings in the parent Cohort.

## How fair sharing preemption selects targets

**Strategies.** The `fairSharing.preemptionStrategies` list of the `Configuration` accepts `[LessThanOrEqualToFinalShare]`, `[LessThanInitialShare]`, or both in this order (the default)[^pkg-scheduler-preemption-fairsharing-strategy.go]. With P = `AlmostLCA(preemptor, target)` and T = `AlmostLCA(target, preemptor)`:

| Strategy | KEP rule | Passes when | Code |
|---|---|---|---|
| `LessThanOrEqualToFinalShare` | S2-a | share(P) with the preemptor admitted `<=` share(T) without the target Workload | [`strategy.go:41`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/strategy.go#L41) |
| `LessThanInitialShare` | S2-b | share(P) with the preemptor admitted `<` share(T) with the target Workload | [`strategy.go:46`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/strategy.go#L46) |

**AlmostLCA.** [`AlmostLCAs`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/least_common_ancestor.go#L36) finds the lowest common ancestor (LCA) Cohort of the two ClusterQueues. It returns the child of the LCA on each side. On each side, that child is the ClusterQueue itself if the parent of the ClusterQueue is the LCA. Else it is a Cohort. Thus one side can be a ClusterQueue and the other side a Cohort[^pkg-scheduler-preemption-fairsharing-least_common_ancestor.go-0d9e].

**Target order.** [`TargetClusterQueueOrdering`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/ordering.go#L48) yields the next target ClusterQueue[^pkg-scheduler-preemption-fairsharing-ordering.go]:

1. [`nextTarget`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/ordering.go#L209) starts at the root Cohort and keeps the children with the highest DRS.
2. It prunes a ClusterQueue that has no candidate left, or that does not borrow on a flavor-resource of `frsNeedPreemption`. It never prunes the preemptor ClusterQueue for the borrowing check.
3. It prunes a Cohort that does not borrow on those flavor-resources, unless the Cohort is on the path from the root to the preemptor.
4. A candidate Workload counts only if its ClusterQueue, and each Cohort up to the first ancestor of the preemptor, borrows a flavor-resource that the Workload uses (`candidateBorrowsFromLCA`, pr-16738).
5. For equal DRS values, [`bestTargetOf`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/ordering.go#L294) selects the child whose next candidate comes first in `CandidatesOrdering` (pr-19658).
6. The iteration stops when the root Cohort is pruned. A ClusterQueue without a Cohort yields only its own candidates.

For each target ClusterQueue, `ComputeShares` gives share(P) and share(T). `ComputeTargetShareAfterRemoval` simulates the removal of one Workload, because the usage of a Cohort depends on the lending limits of its children ([`target.go:95`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/target.go#L95))[^pkg-scheduler-preemption-fairsharing-target.go]. The full step list of the strategy is on [preemption](preemption.md#fair-sharing-algorithm).

## Where you can set `fairSharing.weight` — CQ vs Cohort

`fairSharing.weight` lives on **both** [cluster-queue](cluster-queue.md) (`spec.fairSharing.weight`) and [cohort](cohort.md) (`spec.fairSharing.weight`). They are not redundant; they apply at different levels of the cohort tree:

- The **cohort weight** governs how the parent cohort's headroom is split among its **child cohorts**.
- The **CQ weight** governs how a leaf cohort's headroom is split among its **child ClusterQueues**.

Reading the comparison goes top-down. At each Cohort, the tournament compares the DRS of each child after the simulated admission of the child's nominee, and the lowest DRS wins (see [Admission order: the tournament](#admission-order-the-tournament)). If you set a weight on a ClusterQueue but leave the Cohort weight unset, the Cohort has weight 1. Then sibling Cohorts compete with equal weights, whatever the weights of their ClusterQueues are. To get the expected behaviour in a multi-level tree, set the weights at each level that you care about. [Issue #10872](https://github.com/kubernetes-sigs/kueue/issues/10872) asked about this difference. The triage bot closed it as not planned[^issue-10872].

## `FairSharingPrioritizeNonBorrowing`

A policy variant prefers admitting a workload to a CQ from its nominal quota over admitting it to a CQ that would need to borrow. Misordering between these classes caused a bug where borrowers were admitted before non-borrowers ([issue #10126](https://github.com/kubernetes-sigs/kueue/issues/10126) — Incorrect admission ordering with FairSharingPrioritizeNonBorrowing).

**Known limitation: the check uses the subtree at each level, not the leaf ClusterQueue (issue #13320).** At a Cohort, `less` compares the DRS values that `computeDRS` stored for that parent Cohort. For a level above the leaf, the value is the DRS of the child Cohort that holds the ClusterQueue, with the Workload added[^pkg-scheduler-fair_sharing_iterator.go-L225]. Thus a Workload that fits in the nominal quota of its own ClusterQueue counts as "borrowing" at the root when a sibling ClusterQueue makes the child Cohort borrow. If both sides borrow, the tie-break goes to DRS, and a large request has a higher DRS. In the report, a large Workload came last in each cycle for about 12 hours. Its preemption targets overlapped with the targets of earlier entries, so the scheduler skipped it each cycle[^issue-13320].

The maintainers did not change the ordering. They added a recompute of the assignment when preemption targets overlap, behind `RecomputeAssignmentUponPreemptionTargetsOverlap` (Beta, on since 0.20). See [scheduler-internals](scheduler-internals.md) and [feature-gates](feature-gates.md)[^issue-13320-c5069334893]. The ordering gap of issue #13320 stays on main. The temporary mitigation in the issue: set `borrowingLimit: 0` (and, if necessary, `lendingLimit: 0`) on the parent Cohort of that ClusterQueue, or detach that Cohort from its parent[^issue-13320-c5069334893].

## Subtree accounting in hierarchical cohorts

For hierarchical cohorts, subtree borrowing has to be counted at each level of the tree. A recent bug: "Subtree borrowing ignored when scheduling" ([issue #10615](https://github.com/kubernetes-sigs/kueue/issues/10615)). Preemption under fair-sharing + hierarchy is similarly subtle: "Priority is not respected and causes non-deterministic preemption using hierarchical cohort with fair sharing" ([issue #10131](https://github.com/kubernetes-sigs/kueue/issues/10131)).

### `SubtreeQuota` invalidation on cohort deletion

The cache stores per-ancestor `SubtreeQuota` values used to compute fair-share denominators and the `kueue_cohort_subtree_quota` / `kueue_cohort_subtree_resource_reservations` metrics. When a child Cohort or ClusterQueue is deleted, all of its ancestors' `SubtreeQuota` values must be recomputed in the same transaction; otherwise the next `RecordCohortMetrics` call will republish the **pre-deletion** numbers (and the scheduler will admit against stale denominators, leading to over-admission). Fixed in [PR #10797](https://github.com/kubernetes-sigs/kueue/pull/10797) (Fixes #10417 and #10771). The fix walks all ancestors of the deleted cohort and re-derives `SubtreeQuota` immediately after the cache mutation. History: an earlier attempt (#10579) was reverted by pr-10776 (fixes #10771, a flaky cohort-deletion integration test) before pr-10797 landed[^pr-10776]. The precomputed `Lendable` (see Performance note) must be refreshed on the same path.

### Nil-pointer panic on cohort-less CQs

`TargetClusterQueueOrdering.Iter()` (`pkg/scheduler/preemption/fairsharing/ordering.go`) has a special-case branch for a preemptor ClusterQueue that has **no parent cohort** (`!t.preemptorCq.HasParent()`). Without an explicit return at the end of that branch, control fell through to the general path and dereferenced `t.preemptorCq.Parent().Root()` — `Parent()` is nil for a cohort-less CQ, so the scheduler panicked. The bug only triggers on clusters that enable FairSharing **and** have ClusterQueues outside any cohort. [PR #10891](https://github.com/kubernetes-sigs/kueue/pull/10891) adds the missing `return` and a regression test. Released in v0.18.0.

## Interaction with priority and preemption

Fair sharing picks *which CQ* gets the next admission slot. [queueing-strategy](queueing-strategy.md) and [workload-priority](workload-priority.md) still pick *which workload within that CQ* goes first. When fair-share decides CQ-B should go and CQ-B's head-of-queue is lower priority than CQ-A's, the lower-priority workload wins — which is surprising if you expected global priority ordering. This is intentional: fair-share is the whole point.

## Preemption strategies compare `AlmostLCA`, not the preemptor's ClusterQueue

The two fair-sharing preemption strategies are named after a share comparison:

- `LessThanOrEqualToFinalShare` (rule **S2-a**)
- `LessThanInitialShare` (rule **S2-b**)

The user documentation used to describe both in terms of "the share of the preempting ClusterQueue". That is only correct for a flat, two-level cohort. KEP-1714 states the rule over **`AlmostLCA(x, y)`** — the child of the lowest common ancestor of the preemptor `x` and the target `y`, on `x`'s side of the tree. In a hierarchy deeper than two levels, `AlmostLCA(x, y)` can be an ancestor *cohort*, not the preempting ClusterQueue. Then the share that Kueue compares is a subtree share. It is the ClusterQueue only when the parent of `x` is the LCA[^pkg-scheduler-preemption-fairsharing-least_common_ancestor.go-0d9e]. The docs were corrected to match the KEP and the code ([issue #14548](https://github.com/kubernetes-sigs/kueue/issues/14548), fixed by #14701; branch/website ports [PR #14741](https://github.com/kubernetes-sigs/kueue/pull/14741), [PR #14742](https://github.com/kubernetes-sigs/kueue/pull/14742), [PR #14743](https://github.com/kubernetes-sigs/kueue/pull/14743)).

Concretely, S2-a reads: the value of `AlmostLCA(y, x)` without target `z` is still higher than or equal to the value of `AlmostLCA(x, y)` with the incoming workload `w` admitted.

## Unsatisfiable tournaments are skipped (`+Inf` dominant resource share)

A preemptor share that is `+Inf` is ranked above **every** finite-share target by `CompareDRS`, so both default strategies reject every candidate. The preemptor share is the DRS of the preemptor-side `AlmostLCA` (`ComputeShares`). It is `+Inf` when that node (the preemptor ClusterQueue or an ancestor Cohort) has fair weight 0 and borrows (`fsStrategyUnsatisfiable`)[^pkg-scheduler-preemption-fairsharing-target.go-0d9e][^pkg-scheduler-preemption-preemption.go-unsatisfiable-0d9e]. Before [PR #14490](https://github.com/kubernetes-sigs/kueue/pull/14490) (fixes #14487) `runFirstFsStrategy` (now `iterateWithFirstFsStrategy`) still walked the full per-candidate tournament (each walk goes to the cohort root) and `runSecondFsStrategy` (now `iterateWithSecondFsStrategy`) iterated the same candidates again, all provably failing. On a saturated cluster this is `O(candidate workloads)` of wasted work per attempt, every cycle, and it was the dominant source of the `Evaluating FairSharing strategy` log line at `V(4)`.

`fsStrategyUnsatisfiable` now detects the case and skips the per-candidate loop, **draining the candidates into `retryCandidates`** so rule S2-b still runs against a snapshot the loop may have mutated (it deliberately does not `DropQueue`).

The zero-vs-zero case (target also `+Inf`) is **not** skipped: `CompareDRS` falls back to the raw ratio there and preemption can still succeed.

Follow-up [PR #14765](https://github.com/kubernetes-sigs/kueue/pull/14765) (fixes [issue #14675](https://github.com/kubernetes-sigs/kueue/issues/14675)) replaced the ad-hoc `math.IsInf(PreciseWeightedShare(...))` test with the cache's own predicate, exported as `ZeroWeightBorrows()`. At that time, `PreciseWeightedShare` returned `+Inf` exactly when `isWeightZero() && !IsZero()`, which is what `zeroWeightBorrows` checked. Since pr-16488, `ZeroWeightBorrows()` is `isWeightZero() && IsBorrowing()`, and `PreciseWeightedShare` returns `+Inf` when it is true[^pkg-cache-scheduler-fair_sharing.go-zwb-4dee].

## Re-evaluating candidates after preempting from the preemptor's own CQ

Preempting Workloads from the **preemptor's own** ClusterQueue lowers that CQ's DRS, which can make candidates in *other* CQs newly fair to preempt. The old algorithm did not notice: if the first strategy walked all candidates, found nothing fair, then reached the preemptor's own CQ and took workloads from there without fitting, it fell through to the second strategy — which might pick worse targets, or not enough of them.

Under the `FairSharingReevaluatePreemptionCandidates` gate, the first strategy is re-run over the retry candidates in exactly that situation ([PR #14128](https://github.com/kubernetes-sigs/kueue/pull/14128), fixes [issue #14122](https://github.com/kubernetes-sigs/kueue/issues/14122); cherry-picks [PR #14767](https://github.com/kubernetes-sigs/kueue/pull/14767), [PR #14768](https://github.com/kubernetes-sigs/kueue/pull/14768)). The release note carried an explicit caveat: enabling the gate increased exposure to the fair-sharing infinite preemption loop [issue #14543](https://github.com/kubernetes-sigs/kueue/issues/14543). **Update (2026-10-21)**: that loop is now fixed by final-target verification, see the next section[^pr-16343].

**Gate stage (updated 2026-10-21).** The gate is **Alpha, off** at version `0.20` and **Beta, on** at `0.21` (main only; no backport), promoted by pr-17285 because issue-14543, the stated blocker in the gate comment, is resolved. So v0.20.x and v0.19.x still need it enabled explicitly; main enables it by default[^pr-17285][^pkg-features-kube_features.go].

## Final-target verification stops the "own-workload" preemption loop (`FairSharingVerifyFinalTargets`)

**The loop (issue-14543).** The fair-sharing strategies compare shares while the candidates are being *removed one by one* from the snapshot. Removing a Workload from the **preemptor's own** ClusterQueue lowers the preemptor's DRS, which can make a cross-ClusterQueue victim look fair. But `fillBackWorkloads` (or the next scheduling cycle) can put that own Workload back, so the preemptor's real post-admission share is higher than the share used to justify the cross-CQ eviction. The evicted cross-CQ Workload then wins the next round and preempts the preemptor back, forever[^pr-16343].

Counter-example from the PR analysis: Cohort of 100 CPU, `QP` and `QT` both with nominal 0 and weight 1, default strategies `[LessThanOrEqualToFinalShare, LessThanInitialShare]`. `QP` runs `P_small` (30 CPU) and receives `P_hero` (60 CPU), so its share with `P_hero` is 0.90; `QT` runs `T_hero` (70 CPU, share 0.70). `QP` cannot preempt `T_hero` at 0.90, so it evicts `P_small` (share drops to 0.60), now `0.60 < 0.70` passes and `T_hero` is chosen; fill-back then restores `P_small`, leaving `QP` at 0.90 against an empty `QT`, and `T_hero` preempts `P_hero` on the next cycle[^pr-16343].

**The fix ("fast path").** `fairPreemptionStrategy` now attaches a `verify` callback to its `PreemptionStrategy` (`withVerify`). In `PreemptionStrategy.searchTargets`, after a candidate set fits and `fillBackWorkloads` has run, `PreemptionStrategy.accepts` calls `verifyFairSharingTargets`. It re-simulates the incoming Workload's usage and checks **every surviving cross-CQ target** against the **final** state: preemptor share = `AlmostLCA(preemptor, target)` DRS, `TargetNewShare` = target-side AlmostLCA DRS with the target removed, `TargetOldShare` = same with the target's usage temporarily added back. At least one configured strategy must still pass for each target. If any target fails, the whole target set is discarded (V(5) log "Discarding preemption targets: strategy verification failed" with the shares, serialized via `PreciseWeightedShareSerialized`), and this strategy issues no preemption in this attempt[^pkg-scheduler-preemption-preemption.go-accepts-4dee][^pkg-scheduler-preemption-fair_strategy.go].

Targets that are **not** re-verified: reason `InClusterQueue`, reason `ConfigurablePreemption` ([configurable-preemptions](configurable-preemptions.md)), and `InCohortReclamation` when `FairSharingPreemptWithinNominal` gives the preemptor a nominal claim against **that target** (since pr-13307: `AlmostLCA(preemptor, target)`, with the incoming Workload simulated, does not borrow **any** flavor-resource the Workload requests; pr-17034 had checked the preemptor CQ itself; see the two sections below)[^pkg-scheduler-preemption-fair_strategy.go][^pr-13307].

**Gate.** `FairSharingVerifyFinalTargets`, **Beta, default on** (registered at version `0.21` in `kube_features.go`); disabling it restores the old behaviour. The gate was added at reviewers' request as a mitigation[^pr-16343][^pkg-features-kube_features.go]. Backported to release-0.20 (pr-16912.md) and release-0.19 (pr-16911.md); shipped in **v0.20.1** and **v0.19.8**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

**Accepted trade-off.** Some "own-only" scenarios — where the only fair answer evicts only the preemptor's own Workloads — are no longer admitted, because the candidate walk still visits cross-CQ targets first and verification then rejects the set. Reviewers framed it as choosing guarantee 1 ("no infinite preemption loops") over guarantee 2 ("a CQ can always use up to its nominal quota") for these cases; a "fast-path + locking" variant was rejected as too invasive. Treat a preemptor stuck pending behind repeated "strategy verification failed" V(5) lines as this limitation; turning the gate off unsticks it at the cost of re-exposing the loop[^pr-16343].

## Candidate ClusterQueues are pruned by the *contested* flavor-resources (pr-16738)

`TargetClusterQueueOrdering` walks the Cohort tree from the root picking the highest-DRS child; it prunes nodes that are not borrowing. It used to test `drs.IsBorrowing()`, i.e. borrowing on **any** flavor-resource. Two bugs followed[^issue-16665][^issue-16666][^pr-16738]:

- **issue-16665**: a victim CQ within nominal on the contested flavor but borrowing heavily on an unrelated flavor stayed a candidate, so Workloads within its nominal quota were preempted (repro: victim with 2 CPU nominal on `default` running 3 CPU, plus 10 CPU on `other`; a 5-CPU preemptor evicted two `default` Workloads although after the first eviction the victim no longer borrowed `default`).
- **issue-16666**: with hierarchical Cohorts, a leaf CQ borrowing *inside its own sub-cohort* looked like a borrower to an outside preemptor even though the sub-cohort was within its quota on that flavor. Preemption used the global DRS (inflated by another flavor), while the admission tournament (`FairSharingPrioritizeNonBorrowing`) only looks at the requested flavor, so the two disagreed and produced an infinite preempt/re-admit loop. This was **distinct** from issue-14543 and not fixed by pr-16343.

The fix passes `frsNeedPreemption` into `MakeClusterQueueOrdering`:

- `isBorrowing(drs)` uses the new `DRS.IsBorrowingOnAny(frsNeedPreemption)` when the set is non-empty (falls back to `IsBorrowing()` otherwise), for both ClusterQueues and non-ancestor Cohorts.
- `hasWorkload` now drops, from the head of each CQ's candidate list, Workloads that do not use a borrowed contested flavor-resource (`candidateUsesBorrowedResource`, V(6) "Skipping candidate workload whose flavor-resources are not borrowed"). A Workload qualifies only if `candidateBorrowsFromLCA` holds: the CQ borrows that flavor-resource **and every Cohort on the path up to (excluding) the first ancestor shared with the preemptor** also borrows it (`CohortSnapshot.Borrowing(fr)`). The preemptor's own CQ is exempt, so in-CQ preemption is unaffected.

Release note: "Fixed the preemption bug where workloads within nominal quota were preempted if the ClusterQueue borrowed on an uncontested flavor or within an internal sub-cohort." Backports: release-0.20 pr-17031, release-0.19 pr-17095 (manual, because `fair_strategy.go` does not exist on 0.19). Merged 2026-10-09, after v0.20.1/v0.19.8 were cut; **shipped in v0.20.2 (#17031) and v0.19.9 (#17095)**[^pr-16738][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. A reviewer noted that two bypasses of DRS now exist (this one and `FairSharingPreemptWithinNominal`) and suggested DRS may need to be computed only over contested resources[^pr-16738].

## Fixed: preemption loop from partial borrowing (issue-17022, pr-17034)

**The loop.** Preemption and admission defined "within nominal" differently. With `FairSharingPreemptWithinNominal` (Beta, on since 0.17), the nominal-first shortcut (`queueWithinNominalInResourcesNeedingPreemption`) looked only at the flavor-resources **needing preemption** in the preemptor's CQ. A preemptor within nominal on CPU but borrowing memory therefore preempted a CPU borrower without any DRS check, `FairSharingVerifyFinalTargets` skipped that within-nominal `InCohortReclamation` target, and the admission tournament then re-admitted the victim first because the preemptor was still borrowing memory: preempt, re-admit, preempt. Repro: `cq-p` (4 CPU, 2Gi) with `p` asking 4 CPU / 6Gi, `cq-w` (0/0) running `w1` on 4 CPU borrowed from `cq-p`[^issue-17022][^pr-17034].

**The fix.** The shortcut is now `queueWithinNominalInRequestedResources(preemptionCtx)`: with the incoming Workload's usage already simulated, it iterates `workloadUsage.Quota.Assigned` and returns false if the preemptor CQ is `Borrowing(fr)` (nominal < usage) for **any** flavor-resource with a positive request. Requests `<= 0` are skipped; a reviewer pointed out they can be negative for `ElasticJobsViaWorkloadSlices` scale-down. It treats usage equal to nominal as within nominal. The same predicate is used in `fairPreemptionStrategy` (to bypass the strategy check and take cross-CQ candidates unconditionally) and in `verifyFairSharingTargets` (to exempt `InCohortReclamation` targets), so the two stay consistent. If any requested resource borrows, the normal DRS strategies apply[^pkg-scheduler-preemption-preemption.go][^pkg-scheduler-preemption-fair_strategy.go][^pr-17034]. **Superseded on main by pr-13307** (next section): the same predicate is now evaluated per target at the AlmostLCA instead of on the preemptor CQ, and `queueWithinNominalInRequestedResources` was replaced by `requestedFlavorResources` plus `fairsharing.PreemptorWithinNominal`.

Release note: "Scheduling: Fixed a bug where fair-sharing preemption could repeatedly evict and re-admit Workloads when a preemptor was within nominal quota for one requested resource but still borrowing another." Merged on main 2026-10-16; backports pr-17349 (release-0.20, merged 2026-10-16) and pr-17390 (release-0.19, manual, adapted to the 0.19 preemption layout, merged 2026-10-19). All three merged after v0.20.2 / v0.19.9 were tagged (2026-10-15); the fix **shipped in v0.20.3 (#17349) and v0.19.10 (#17390)**[^pr-17034][^pr-17349][^pr-17390][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Nominal claim is evaluated at the AlmostLCA with each target (pr-13307, fixes #9466)

**The bug.** `FairSharingPreemptWithinNominal` lets a preemptor that is within nominal quota preempt regardless of DRS. The claim was checked only on the preemptor's ClusterQueue, so in a hierarchy a Cohort's own `nominalQuota` gave its descendants no preference: a Workload could be blocked from reclaiming quota that belongs to its parent Cohort because that Cohort's aggregate DRS was inflated by borrowing on an unrelated flavor[^pr-13307].

**The fix.** The claim is evaluated **per candidate target ClusterQueue**, at the preemptor-side `AlmostLCA(preemptor, target)`, which is the node where the admission tournament compares the two subtrees (`computeDRS` keys a Cohort's tournament by its children):

- `fairsharing.PreemptorWithinNominal(preemptorCq, targetCq, frs)` takes the preemptor-side node from `AlmostLCAs` and returns true when `borrowsAny(node, frs)` is false. `BorrowingWith(fr, amount)` was added to the `AlmostLCA` interface for this. For a ClusterQueue it compares usage with `Nominal`; for a Cohort it compares with `SubtreeQuota`, which is the Cohort's own nominal plus what its children make lendable. Cohort `Usage` likewise counts only what children use beyond their non-lendable `localQuota`. Usage equal to quota counts as within nominal[^pkg-scheduler-preemption-fairsharing-target.go][^pkg-cache-scheduler-cohort_snapshot.go][^pkg-cache-scheduler-resource_node.go].
- `frs` = `requestedFlavorResources(preemptionCtx)`: every flavor-resource with a positive request in `preemptionCtx.requestedQuota` (from `assignment.TotalRequestsFor`). It is computed once per strategy run and only when the gate is on. A `nil` set disables the claim. The incoming Workload is already simulated on the preemptor CQ, so its usage also reaches the ancestors[^pkg-scheduler-preemption-preemption.go-requested-0d9e]. History: before pr-18598, the function read `workloadUsage.Quota.Assigned`. pr-18598 sets that usage to 0 for a preemptor in its second pass, because the snapshot already counts its quota reservation. The set of requested flavor-resources stays the full request[^pr-18598].
- `iterateWithFirstFsStrategy` calls `candCQ.PreemptorWithinNominal(requestedFrs)` for each candidate CQ from `TargetClusterQueueOrdering`. When it holds, the head Workload is yielded with reason `InCohortReclamation` without a strategy comparison. Before, one CQ-level answer applied to all candidates: when true, every cross-CQ candidate was taken unconditionally and no retry candidates were produced. Now candidates in a subtree where the claim does not hold go through the DRS strategies as usual.
- `verifyFairSharingTarget` exempts an `InCohortReclamation` target from final-target verification only if `PreemptorWithinNominal(preemptorCQ, t.WorkloadCq, requestedFrs)` holds, so candidate selection and verification use the same predicate[^pkg-scheduler-preemption-fair_strategy.go].

**Why only at the AlmostLCA.** If a claim were granted at a lower level (the preemptor CQ, or an intermediate Cohort within nominal) while the AlmostLCA borrows, the next cycle would undo it: the tournament at the AlmostLCA's parent admits the evicted Workload ahead of the preemptor, and the preemption repeats. Unit case: "no claim when the AlmostLCA borrows, even if a lower cohort is within nominal". Boundary cases put the preemptor subtree one CPU past the applicable Cohort's nominal and check that the preemption must then win on DRS alone[^pr-13307].

**Behaviour change.** A ClusterQueue within its own nominal quota no longer has a nominal claim against a target whose AlmostLCA with it is a **borrowing Cohort**. The DRS strategies decide those targets. For a target in the same Cohort, the AlmostLCA is the preemptor CQ itself, so the result equals pr-17034. In `TestScheduleRecomputePreemptionTargets` "hierarchical nominal-first prefers non-borrowing leaf CQ", the final preemptions are unchanged, but `wl-hero` now targets `wl-noisy-admitted` directly instead of first targeting `wl-rest-admitted` in another Cohort and recomputing[^pr-13307].

Gate: `FairSharingPreemptWithinNominal` (Beta, on since 0.17). Its comment now says "the preemptor's AlmostLCA with the target is within nominal quota for the requested resources"[^pkg-features-kube_features.go]. Release note: "FairSharing: Fixed a bug where a workload could be blocked from reclaiming its parent Cohort's nominal quota when that Cohort's DominantResourceShare was inflated by borrowing on an unrelated flavor..." Main merged 2026-10-27. Backports: pr-17798 (release-0.20, automated) and pr-17851 (release-0.19, manual, because `fair_strategy.go` does not exist there, so the change goes into the same functions in `preemption.go`). Both merged 2026-10-27, after v0.20.3 / v0.19.10. The fix shipped in **v0.20.4** (#17798) and **v0.19.11** (the 0.19 release note cites #13307)[^pr-13307][^pr-17798][^pr-17851][^CHANGELOG-CHANGELOG-0.20.md-0d9e][^CHANGELOG-CHANGELOG-0.19.md-0d9e].

## Known limitations: preemption loops that remain on main

The no-loop proof in the user docs assumes that an admission raises the share of a ClusterQueue and that a preemption lowers it. Two open issues show loops on main with the default strategies. The strategy functions compare only three DRS values: `LessThanOrEqualToFinalShare` passes when `preemptorNewShare <= targetNewShare`, and `LessThanInitialShare` passes when `preemptorNewShare < targetOldShare`.[^pkg-scheduler-preemption-fairsharing-strategy.go-354e]

- **Shares that preemption does not change (issue-17525).** ClusterQueues `a` and `b` (weight 1) each borrow 1 GPU that a third ClusterQueue lends, so each has a DRS of 500. Each also runs a 2-CPU Workload against 1 nominal CPU, and the Cohort has 2 CPUs. The CPU Workloads do not use the dominant resource, so the DRS of each ClusterQueue stays 500 with or without them. `LessThanOrEqualToFinalShare` compares 500 with 500 and passes in both directions. In envtest the two CPU Workloads preempted each other about 100 times in 25 seconds, as long as each eviction finished. `PrioritizePreemptorWorkloads` does not stop it.[^issue-17525] A maintainer agreed with the proposed direction: S2-a must also require that at least one of `preemptorNewShare <= targetNewShare <= targetOldShare` is strict. This changes rule S2-a of KEP-1714, so it needs a KEP update first.[^issue-17525-comment-pajakd]
- **`LessThanInitialShare` cycles (issue-21486).** One resource, one ResourceFlavor, and every preemption changes the shares. In each fair-sharing step, the share on the target side drops to 0 without the target Workload, so S2-a rejects the preemption and S2-b allows it. Two setups cycle:
  - Hierarchical Cohorts: a Workload counts with the weight of its ClusterQueue when Kueue compares it inside its Cohort, and with the weight of the Cohort when Kueue compares it at the root. The order becomes `w2 < w1 < wy < w2`.
  - One Cohort: two fair-sharing preemptions plus one `withinClusterQueue: LowerPriority` preemption close a cycle. Kueue does not compare shares for the preemption in the ClusterQueue. With `BestEffortFIFO`, a lower-priority Workload of the same ClusterQueue gets the turn after the higher-priority head fails.

  With `preemptionStrategies: [LessThanOrEqualToFinalShare]` only, neither setup preempts, but this also turns off the preemptions that S2-b exists for. `PrioritizePreemptorWorkloads` does not change the result. The reporter says that this loop differs from issue-17525 and from the fixed loops issue-14543, issue-16666 and issue-17022.[^issue-21486]

## Weighted share edge cases (v0.20.1 / v0.19.8)

`DRS.PreciseWeightedShare()` (float64) drives `CompareDRS`; `status.fairSharing.weightedShare` (int64) and the weighted-share gauges are derived from it. Three fixes from umbrella issue-16477[^pr-16487][^pr-16488][^pr-16528]:

| Case | Before | Now |
|---|---|---|
| Finite share `>= 2^63` (e.g. weight `2n` borrowing 30000 CPU against `1m` lendable) | `int64(math.Ceil(f))` is implementation-defined; on amd64 status read `-9223372036854775808` | `SaturatingCeil` (`pkg/util/math`) reports `math.MaxInt64`, like `+Inf` already was (pr-16487) |
| Weight 0, borrowing only resources the Cohort has nothing lendable for (reachable when quota is withdrawn under a running Workload) | ratio 0, so share 0: ranked as within quota | `ZeroWeightBorrows()` reads the `borrowing` flag (`IsBorrowing`) instead of inferring it from a non-zero ratio; share is `+Inf`, status `MaxInt64` (pr-16488) |
| Positive ratio that divides down to 0 in float64 (weight `1e308`, or `1e400` which is `+Inf` as a float) | share 0, tied with a non-borrower | floor at `math.SmallestNonzeroFloat64`; status reports `1`, gauges `5e-324` (pr-16528) |

Caveats from the PRs: two floored shares compare equal and float64 ordering for such extreme weights is still lossy; `fsStrategyUnsatisfiable` relies on "removing a Workload can only clear `borrowing`, never set it", which still holds. Scheduling comparisons other than these edge cases are unchanged. All three shipped in **v0.20.1** and **v0.19.8**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

**Known limitation on main (issue-16529):** a **positive-weight** CQ that borrows only resources with nothing lendable still gets share 0 (status shows `borrowed: "4"` next to `weightedShare: 0`), contradicting the API doc "0 means usage is below nominal".

**Metric semantics.** `kueue_cluster_queue_weighted_share` and `kueue_cohort_weighted_share` report **NaN** when the weight is 0 and the node borrows; the Cohort gauge used to report `+Inf` (issue-16530, fixed by pr-16581, shipped v0.20.1/v0.19.8). pr-17057 made all four reporting sites test `ZeroWeightBorrows()` (now carried in the usage stats the controllers read) instead of `share == +Inf`; values unchanged. Backported as pr-17171 (release-0.20) and pr-17196 (release-0.19, manual because `Cache.AddOrUpdateWorkload` takes no context there; the automated pr-17170 was closed), both merged 2026-10-14, before the v0.20.2 / v0.19.9 tags; release note NONE[^pr-17171][^pr-17196]. Status keeps `MaxInt64` because an int64 cannot hold NaN. Metric details belong to [metrics](metrics.md).

## LocalQueue weight lookup: one cached path for heap and snapshot (AFS ordering)

With [admission-fair-sharing](admission-fair-sharing.md) the pending queue orders Workloads by LocalQueue usage divided by LocalQueue weight. Two code paths sort pending Workloads: the live heap comparator (`queueOrderingFunc`) and the lock-free `Snapshot()` used by the [visibility-api](visibility-api.md) (`buildSnapshotSort`). The heap always read weights from the per-ClusterQueue cache `c.lqWeights` (kept in sync by LocalQueue add/update/delete hooks, no API read). The snapshot path used to call `afs.ResolveLQWeight`, i.e. a LocalQueue `client.Get` per sort, and on a transient lookup error **fell back to base ordering for the whole snapshot**, so the visibility API could show a different order than the scheduler would use.

pr-16241 (fixes issue-13602; backports pr-16307 to 0.19 and pr-16308 to 0.18) makes both paths use the shared helper `lookupLQWeight(lqWeights, lqKey)` (default weight `1.0` when the LocalQueue is unknown). `Snapshot()` clones the map with `maps.Clone(c.lqWeights)` under the same `c.rwm.RLock()` that dumps the pending Workloads, then sorts after releasing the lock; that keeps comparisons transitive even if `UpdateLocalQueueWeight`, `addLocalQueue` or `deleteLocalQueue` run concurrently. Release note: "AdmissionFairSharing: Fix incorrect pending-workload ordering in the visibility API caused by failed LocalQueue lookups."[^pr-16241][^issue-13602][^pkg-cache-queue-cluster_queue.go]

Invariant to preserve when touching this code: never read `c.lqWeights` during the sort without either the lock or a pre-taken copy.

History: before pr-16241, pr-13433 (v0.20.0; backports pr-13546/0.19, pr-13525/0.18) had made the snapshot sort fall back to base ordering for the **whole** snapshot when any LocalQueue lookup failed, because a partially populated usage cache mixed fair-sharing and base comparisons and made the comparator non-transitive (fixes #12534). pr-16241 removed the per-sort lookup, which made the fallback moot[^pr-13433].

## Performance note: lendable capacity is precomputed per Cohort

`dominantResourceShare` used to recompute the cohort's lendable capacity (`calculateLendable`, walking to the root and summing `potentialAvailable` for every FlavorResource) once per preemption candidate, although nothing it reads changes during the tournament; ~11.5% of sampled CPU on two preemption-heavy v0.19.3 clusters[^issue-15957].

**Correction (2026-10-21)**: the previous version of this page said maintaining lendable per Cohort was not merged. It was merged as #15955 (main, 2026-09-29) and backported to release-0.18 (pr-16360.md, manual) and release-0.19 (pr-16361.md); release note "Improved preemption performance by up to 20%", shipped in **v0.19.7** and **v0.18.11**[^pr-16360][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md]. **Correction (2026-10-21)**: this page said no 0.20 changelog lists it. CHANGELOG-0.20.md lists #15955 under **v0.20.0** ("FairSharing: Improved preemption performance by up to 20% by precomputing lendable Cohort capacity..."), so all 0.20.x releases carry it[^CHANGELOG-CHANGELOG-0.20.md]. The cache keeps `resourceNode.Lendable` next to `SubtreeQuota` (`updateCohortLendable`), carries it into the snapshot, and `dominantResourceShare` reads the parent's `Lendable`; `computeLendable` is the fresh derivation used only for maintenance and tests. Invariant: every `SubtreeQuota` mutation, including `DeleteCohort` where the deleted cohort survives because a child still references it, must refresh `Lendable`[^pkg-cache-scheduler-resource_node.go][^pr-16360].

## Preemption logging volume

pr-14348 (v0.20.0; branch ports [PR #14531](https://github.com/kubernetes-sigs/kueue/pull/14531), [PR #14532](https://github.com/kubernetes-sigs/kueue/pull/14532)) collapsed the per-candidate `V(4)` "Evaluating FairSharing strategy" entry into **one entry per candidate ClusterQueue**, carrying the constant fields (preemptor share, target CQ, target old share) once plus a `strategyEvaluations` array with `targetWorkload`, `targetNewShare`, `strategyPassed` per evaluated candidate; nothing is accumulated when V(4) is off. All DRS values are logged through `PreciseWeightedShareSerialized()` (strings), because a raw `+Inf` float made zapcore drop the whole array. Benchmark at 100 candidates: log bytes -69%, logging time -83%[^pr-14348]. Companion to the `+Inf` skip above.

## Every entry of a ClusterQueue takes part in the cycle (pr-18626)

A ClusterQueue can contribute several candidates to one cycle: Workloads awaiting a second pass (delayed topology assignment, node replacement) plus its own pending head. `fairSharingIterator` kept one entry per CQ, so the head replaced second-pass entries; those were never evaluated, got `SecondPassFailed` and were requeued with growing backoff while still holding quota, starving as long as the CQ had a head. The iterator now keeps a per-CQ list ordered like the classical iterator (quota-reserved entries first); only the first entry per CQ enters the tournament; `push` (used by the fair-sharing refill) inserts into the list rather than replacing it. Takes over pr-13179[^pr-18626] (fixes [issue #14090](https://github.com/kubernetes-sigs/kueue/issues/14090)).

## Usage on flavors the ClusterQueue has no quota for counts as borrowed (pr-18827)

After a flavor is removed from a ClusterQueue, admitted Workloads keep running, so their usage remains in the CQ's and Cohorts' `Usage` but there is no `SubtreeQuota` entry. `dominantResourceShare` iterated only `SubtreeQuota`, so the CQ had DRS 0 and looked non-borrowing; `TargetClusterQueueOrdering` pruned it, so a peer could not reclaim its nominal quota (`InCohortReclamation`). It now also counts usage on flavor-resources without a `SubtreeQuota` entry against quota 0, for Cohorts too. Visible side effect: that CQ's `status.fairSharing.weightedShare` and metric are no longer 0[^pr-18827] (fixes [issue #18826](https://github.com/kubernetes-sigs/kueue/issues/18826)).

## Tie between sibling Cohorts with equal share value (pr-19658, fixes #10131)

In a Cohort tree the target search walks down from the root and enters the child with the highest share value. For equal share values among child Cohorts it used to enter whichever came last in `ChildCohorts()`, a set, so the choice was random. Two symptoms: priority ignored (a high-priority Workload in team-a was picked as often as a normal-priority one in team-b), and **over-preemption**: while the first target was still being evicted, the next cycle could enter the other Cohort and preempt a second Workload, then both incoming and second victim were admitted again. Now, when several child Cohorts share the highest share value, the search enters **each** and returns the target whose next candidate ranks first under `policy.CandidatesOrdering`: already being evicted, then lower priority, then most recently admitted. Ties between a Cohort and a ClusterQueue still go to the Cohort; a ClusterQueue replaces the best Cohort target only if its next candidate ranks strictly first (the ClusterQueue-vs-ClusterQueue case came from pr-6764). Pruning while trying a Cohort that is not chosen is safe because a node is pruned only when it has nothing left to offer. Code: `pkg/scheduler/preemption/fairsharing/ordering.go`[^pr-19658] (main).

## Own-ClusterQueue fallback after a rejected plan (`FairSharingPreemptWithinClusterQueueFallback`)

When the final fair sharing check (`FairSharingVerifyFinalTargets`) rejects the targets, Kueue runs the same search again on the Workloads of the preemptor ClusterQueue only, as `withinClusterQueue` allows. It does this only if the eviction of all of those Workloads frees enough quota. The gate depends on `FairSharingVerifyFinalTargets`. On main (pr-19009) the gate is **Beta, on, since 0.21**. The release-0.20 pick (pr-19567) registers it as **Alpha, off**[^pr-19567][^pkg-features-kube_features.go][^pkg-scheduler-preemption-fair_strategy.go].

## Refill: more Workloads from one ClusterQueue in one cycle (`FairSharingRefill`, Alpha)

Without refill, a ClusterQueue gives one head Workload to each scheduling cycle. When it admits that Workload, its next Workload waits for the next cycle. Thus free capacity can take many cycles to reach a ClusterQueue that is below its fair share (issue #9345). PR #13729 added the `FairSharingRefill` gate (Alpha, off by default, v0.20) to fix this.[^pr-13729][^pkg-features-kube_features.go]

Behaviour in the code:[^pkg-scheduler-refill.go]

- `newRefillPass` returns nil, and refill does not run, when the gate is off, when the iterator is not the fair-sharing iterator (classical ordering), or when the cache tracks PodsReady (`waitForPodsReady.blockAdmission`).
- After a ClusterQueue admits an entry, `tryRefill` takes the next Workload of the same ClusterQueue and puts it in the tournament. It then competes with the other ClusterQueues under the new DRS order.
- The budget is 8 refilled Workloads for each cycle (`defaultRefillBudget`). The scheduler option `WithRefillBudget` changes it; 0 disables refill.
- A refilled Workload is admitted only when its flavor assignment mode is `Fit`. Preemption and other modes wait for a later cycle.

The PR reports that a concentrated backlog drained in 4 cycles instead of 32 in its benchmark.[^pr-13729] The steps inside the cycle are in [scheduler-internals](scheduler-internals.md). Under Concurrent Admission, refill stops after it admits a Variant (see [concurrent-admission](concurrent-admission.md)).

**A deferred refill keeps the preemptor record (issue-19933, PR #19934).** `deferRefilledEntry` requeues a refilled entry that is not `Fit` with the reason `DeferredMidCycle`[^pkg-scheduler-scheduler.go-refill-4dee]. `requeueIfNotPresent` keeps the preemptor record of the ClusterQueue for this reason, because a mid-cycle deferral does not evaluate the Workload. For each other reason except `PendingPreemption` and `PendingMigration`, it clears the record[^pkg-cache-queue-cluster_queue.go-requeue-4dee]. History: before PR #19934, the deferral used `FailedAfterNomination`, which cleared the record. Thus, in a StrictFIFO ClusterQueue, refill could pop a waiting preemptor behind a higher-priority head and defer it. In the next cycle, the Workload lost the `PrioritizePreemptorWorkloads` priority, and another ClusterQueue could take the capacity that its evictions freed[^issue-19933][^pr-19934]. The PR description names the new reason `RefillDeferred`. The code on main uses `RequeueReasonDeferredMidCycle` (`"DeferredMidCycle"`).

## Related pages

- [configurable-preemptions](configurable-preemptions.md) — **[Alpha]** Kueue appends the configurable candidates after both fair sharing strategies fail.
- [admission-fair-sharing](admission-fair-sharing.md) — ordering by past LocalQueue usage, without preemption.
- [cohort](cohort.md) — the scope fair-share is computed over.
- [borrowing-and-lending](borrowing-and-lending.md) — what unused capacity means.
- [cluster-queue](cluster-queue.md) — where `fairSharing.weight` is set.
- [preemption](preemption.md) — what fair-share triggers when a higher-share CQ wants its capacity back.

[^pr-10776]: [PR #10776](https://github.com/kubernetes-sigs/kueue/pull/10776)
[^pr-16343]: [PR #16343](https://github.com/kubernetes-sigs/kueue/pull/16343)
[^pr-17285]: [PR #17285](https://github.com/kubernetes-sigs/kueue/pull/17285)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-scheduler-preemption-fair_strategy.go]: [`pkg/scheduler/preemption/fair_strategy.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go)
[^pkg-scheduler-preemption-preemption.go]: [`pkg/scheduler/preemption/preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go)
[^pr-13307]: [PR #13307](https://github.com/kubernetes-sigs/kueue/pull/13307)
[^pr-13154]: [PR #13154](https://github.com/kubernetes-sigs/kueue/pull/13154)
[^pkg-scheduler-fair_sharing_iterator.go-354e]: [`pkg/scheduler/fair_sharing_iterator.go#L305-L333`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/fair_sharing_iterator.go#L305-L333)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^issue-16665]: [issue #16665](https://github.com/kubernetes-sigs/kueue/issues/16665)
[^issue-16666]: [issue #16666](https://github.com/kubernetes-sigs/kueue/issues/16666)
[^pr-16738]: [PR #16738](https://github.com/kubernetes-sigs/kueue/pull/16738)
[^issue-17022]: [issue #17022](https://github.com/kubernetes-sigs/kueue/issues/17022)
[^pr-17034]: [PR #17034](https://github.com/kubernetes-sigs/kueue/pull/17034)
[^pr-17349]: [PR #17349](https://github.com/kubernetes-sigs/kueue/pull/17349)
[^pr-17390]: [PR #17390](https://github.com/kubernetes-sigs/kueue/pull/17390)
[^pkg-scheduler-preemption-fairsharing-target.go]: [`pkg/scheduler/preemption/fairsharing/target.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/target.go)
[^pkg-cache-scheduler-cohort_snapshot.go]: [`pkg/cache/scheduler/cohort_snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/cohort_snapshot.go)
[^pkg-cache-scheduler-resource_node.go]: [`pkg/cache/scheduler/resource_node.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/resource_node.go)
[^pr-17798]: [PR #17798](https://github.com/kubernetes-sigs/kueue/pull/17798)
[^pr-17851]: [PR #17851](https://github.com/kubernetes-sigs/kueue/pull/17851)
[^pr-16487]: [PR #16487](https://github.com/kubernetes-sigs/kueue/pull/16487)
[^pr-16488]: [PR #16488](https://github.com/kubernetes-sigs/kueue/pull/16488)
[^pr-16528]: [PR #16528](https://github.com/kubernetes-sigs/kueue/pull/16528)
[^pr-17171]: [PR #17171](https://github.com/kubernetes-sigs/kueue/pull/17171)
[^pr-17196]: [PR #17196](https://github.com/kubernetes-sigs/kueue/pull/17196)
[^pr-16241]: [PR #16241](https://github.com/kubernetes-sigs/kueue/pull/16241)
[^issue-13602]: [issue #13602](https://github.com/kubernetes-sigs/kueue/issues/13602)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/cluster_queue.go)
[^pr-13433]: [PR #13433](https://github.com/kubernetes-sigs/kueue/pull/13433)
[^issue-15957]: [issue #15957](https://github.com/kubernetes-sigs/kueue/issues/15957)
[^pr-16360]: [PR #16360](https://github.com/kubernetes-sigs/kueue/pull/16360)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md)
[^pr-14348]: [PR #14348](https://github.com/kubernetes-sigs/kueue/pull/14348)
[^pr-18626]: [PR #18626](https://github.com/kubernetes-sigs/kueue/pull/18626)
[^pr-18827]: [PR #18827](https://github.com/kubernetes-sigs/kueue/pull/18827)
[^pr-19658]: [PR #19658](https://github.com/kubernetes-sigs/kueue/pull/19658)
[^pr-19567]: [PR #19567](https://github.com/kubernetes-sigs/kueue/pull/19567)
[^pkg-scheduler-preemption-fairsharing-strategy.go]: [`pkg/scheduler/preemption/fairsharing/strategy.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/strategy.go)
[^pkg-scheduler-preemption-fairsharing-strategy.go-354e]: [`pkg/scheduler/preemption/fairsharing/strategy.go#L38-L48`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/fairsharing/strategy.go#L38-L48)
[^issue-17525]: [Issue #17525](https://github.com/kubernetes-sigs/kueue/issues/17525)
[^issue-17525-comment-pajakd]: [Issue #17525, comment of a fair-sharing maintainer](https://github.com/kubernetes-sigs/kueue/issues/17525#issuecomment-6972086769)
[^issue-21486]: [Issue #21486](https://github.com/kubernetes-sigs/kueue/issues/21486)
[^pkg-scheduler-fair_sharing_iterator.go]: [`pkg/scheduler/fair_sharing_iterator.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/fair_sharing_iterator.go)
[^issue-13320]: [Issue #13320](https://github.com/kubernetes-sigs/kueue/issues/13320)
[^issue-13320-c5069334893]: [Issue #13320, comment of the maintainers on the fix and the mitigation](https://github.com/kubernetes-sigs/kueue/issues/13320#issuecomment-5069334893)
[^pkg-scheduler-fair_sharing_iterator.go-L225]: [`pkg/scheduler/fair_sharing_iterator.go` L222-L299](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/fair_sharing_iterator.go#L222-L299)
[^pkg-cache-scheduler-fair_sharing.go]: [`pkg/cache/scheduler/fair_sharing.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/fair_sharing.go)
[^pkg-scheduler-preemption-fairsharing-least_common_ancestor.go]: [`pkg/scheduler/preemption/fairsharing/least_common_ancestor.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/least_common_ancestor.go)
[^pkg-scheduler-preemption-fairsharing-ordering.go]: [`pkg/scheduler/preemption/fairsharing/ordering.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fairsharing/ordering.go)
[^pr-13729]: [PR #13729](https://github.com/kubernetes-sigs/kueue/pull/13729)
[^pkg-scheduler-refill.go]: [`pkg/scheduler/refill.go#L65`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/refill.go#L65)
[^pkg-scheduler-scheduler.go-refill-4dee]: [`pkg/scheduler/scheduler.go#L638-L654`](https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/scheduler/scheduler.go#L638-L654)
[^pkg-cache-queue-cluster_queue.go-requeue-4dee]: [`pkg/cache/queue/cluster_queue.go#L572-L586`](https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/cache/queue/cluster_queue.go#L572-L586)
[^issue-19933]: [Issue #19933](https://github.com/kubernetes-sigs/kueue/issues/19933)
[^pr-19934]: [PR #19934](https://github.com/kubernetes-sigs/kueue/pull/19934)
[^issue-10872]: [Issue #10872](https://github.com/kubernetes-sigs/kueue/issues/10872)
[^pkg-cache-scheduler-fair_sharing.go-zwb-4dee]: [`pkg/cache/scheduler/fair_sharing.go#L97-L100`](https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/cache/scheduler/fair_sharing.go#L97-L100)
[^pkg-scheduler-preemption-preemption.go-accepts-4dee]: [`pkg/scheduler/preemption/preemption.go#L685-L732`](https://github.com/kubernetes-sigs/kueue/blob/4deb3fef7556dfb456cbc998e941903886c64cdc/pkg/scheduler/preemption/preemption.go#L685-L732)
[^pr-18598]: [PR #18598](https://github.com/kubernetes-sigs/kueue/pull/18598)
[^pkg-scheduler-preemption-fairsharing-least_common_ancestor.go-0d9e]: [`pkg/scheduler/preemption/fairsharing/least_common_ancestor.go#L56-L69`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/fairsharing/least_common_ancestor.go#L56-L69)
[^pkg-scheduler-preemption-fairsharing-target.go-0d9e]: [`pkg/scheduler/preemption/fairsharing/target.go#L56-L59`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/fairsharing/target.go#L56-L59)
[^pkg-scheduler-preemption-preemption.go-unsatisfiable-0d9e]: [`pkg/scheduler/preemption/preemption.go#L798-L801`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go#L798-L801)
[^pkg-scheduler-preemption-preemption.go-requested-0d9e]: [`pkg/scheduler/preemption/preemption.go#L927-L937`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/preemption.go#L927-L937)
[^CHANGELOG-CHANGELOG-0.20.md-0d9e]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.4)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L377-L404)
[^CHANGELOG-CHANGELOG-0.19.md-0d9e]: [`CHANGELOG/CHANGELOG-0.19.md` (v0.19.11)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L256-L282)
