---
type: Concept
title: Borrowing and lending
description: "Within a cohort, a cluster-queue that's below its nominal quota can lend its headroom to a sibling that's above. The lending CQ can reclaim it at any time via preemption. Per-CQ `borrowingLimit` and `lendingLimit` cap how much can move."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-17010
    resource: https://github.com/kubernetes-sigs/kueue/pull/17010
  - id: issue-16049
    resource: https://github.com/kubernetes-sigs/kueue/issues/16049
  - id: pr-16738
    resource: https://github.com/kubernetes-sigs/kueue/pull/16738
  - id: issue-16665
    resource: https://github.com/kubernetes-sigs/kueue/issues/16665
  - id: issue-16666
    resource: https://github.com/kubernetes-sigs/kueue/issues/16666
  - id: pr-16479
    resource: https://github.com/kubernetes-sigs/kueue/pull/16479
  - id: pr-16360
    resource: https://github.com/kubernetes-sigs/kueue/pull/16360
  - id: issue-17022
    resource: https://github.com/kubernetes-sigs/kueue/issues/17022
  - id: pr-17034
    resource: https://github.com/kubernetes-sigs/kueue/pull/17034
  - id: pr-17016
    resource: https://github.com/kubernetes-sigs/kueue/pull/17016
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: pr-17798
    resource: https://github.com/kubernetes-sigs/kueue/pull/17798
  - id: pr-17851
    resource: https://github.com/kubernetes-sigs/kueue/pull/17851
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18823
    resource: https://github.com/kubernetes-sigs/kueue/pull/18823
  - id: pr-18827
    resource: https://github.com/kubernetes-sigs/kueue/pull/18827
  - id: pkg-metrics-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go
  - id: pkg-cache-scheduler-resource_node.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go
  - id: pkg-webhooks-clusterqueue_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/clusterqueue_webhook.go
  - id: pkg-webhooks-cohort_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/cohort_webhook.go
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pr-1039
    resource: https://github.com/kubernetes-sigs/kueue/pull/1039
  - id: site-data-featuregates-removed_feature_list.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/data/featuregates/removed_feature_list.yaml#L156
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:25:08Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Borrowing and lending

## Nominal, borrowed, lent

- **Nominal quota** — configured in `ClusterQueue.spec.resourceGroups[].flavors[].resources[].nominalQuota`. The CQ's guaranteed floor.
- **Borrowed** — the CQ is using more than its nominal quota because siblings have headroom.
- **Lent** — the CQ is using less than its nominal quota; siblings may borrow the difference.

## Limits

- `borrowingLimit` (per resource) caps how much a CQ can consume *above* its nominal. `nil` means unlimited; `0` disables borrowing.
- `lendingLimit` caps how much of the CQ's nominal quota can be loaned out. Without a lending limit, the entire nominal is available for siblings; with a limit, `nominalQuota - lendingLimit` is "protected" and can't be borrowed even if idle.

### Validation of the limits

- A ClusterQueue without `cohortName` cannot set `borrowingLimit` (CEL on the spec, [`clusterqueue_types.go:85`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L85)) or `lendingLimit`. The webhook `validateLimit` also rejects both limits ([`clusterqueue_webhook.go:382`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/clusterqueue_webhook.go#L382))[^apis-kueue-v1beta2-clusterqueue_types.go][^pkg-webhooks-clusterqueue_webhook.go].
- A ClusterQueue `lendingLimit` cannot be greater than its `nominalQuota` ([`clusterqueue_webhook.go:397`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/clusterqueue_webhook.go#L397)).
- A Cohort can set both limits only when it has a `parentName`. Its `lendingLimit` can be greater than its own `nominalQuota`, because the subtree lends quota that its children own[^pkg-webhooks-cohort_webhook.go]. See [cohort](cohort.md#field-reference-v1beta2).
- The limits and the quota must not be negative.

The API comment on `lendingLimit` still says "This field is in beta stage". That comment is stale: the field has no gate (see below).

## How the cache computes what a ClusterQueue can use

ClusterQueues and Cohorts share one type, `resourceNode`, in `pkg/cache/scheduler/resource_node.go`[^pkg-cache-scheduler-resource_node.go] ([`resource_node.go:31`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go#L31)). For each (flavor, resource) pair it keeps:

- `Quotas`: the `nominalQuota`, `borrowingLimit` and `lendingLimit` of the node.
- `SubtreeQuota`: for a ClusterQueue, its `nominalQuota`. For a Cohort, its own `nominalQuota` plus, for each child, the child's `SubtreeQuota` minus the child's local quota (`accumulateFromChild`, [`resource_node.go:254`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go#L254)).
- `Usage`: for a ClusterQueue, the usage of its Workloads. For a Cohort, the sum of the child usage above the child's local quota.

The **local quota** of a node is `SubtreeQuota - lendingLimit` (at least 0), or 0 when there is no `lendingLimit` (`localQuota`, [`resource_node.go:80`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go#L80)). Only the subtree of the node can use it. The rest of `SubtreeQuota` is "stored in the parent", where siblings can borrow it.

`available(node, fr)` ([`resource_node.go:119`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go#L119)) gives the capacity that a node can still use:

1. At a root, it is `SubtreeQuota - Usage`.
2. Otherwise, it is the unused local quota (`LocalAvailable`) plus what the parent has available.
3. If the node has a `borrowingLimit`, the part from the parent is at most the node's quota stored in the parent, minus its usage in the parent, plus `borrowingLimit`.

The recursion goes up to the root, so every Cohort level applies its own `borrowingLimit`. There is no "siblings first" order: the parent's `available` already includes the unused quota of all its children. `available` can be negative after quota was removed or the node moved to another Cohort, because admitted Workloads stay (see [Shrinking capacity does not evict](#shrinking-capacity-does-not-evict)).

`addUsage` and `removeUsage` ([`resource_node.go:157`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go#L157)) keep the tree current: usage above the local quota of a node goes up to its parent, and so on to the root. `potentialAvailable` ([`resource_node.go:142`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go#L142)) is the same computation with no usage. [fair-sharing](fair-sharing.md) uses it for the lendable capacity of a Cohort.

Example: Cohort `root` (no quota) has `cq-a` (`nominalQuota` 10, `lendingLimit` 4) and `cq-b` (`nominalQuota` 6, no limits). `cq-a` has local quota 6 and stores 4 in `root`. `cq-b` has local quota 0 and stores 6 in `root`. So `root` has `SubtreeQuota` 10. With no usage, `cq-a` can use 6 + 10 = 16, and `cq-b` can use 0 + 10 = 10.

### Oversized limits are no longer collapsed to "unlimited" (pr-15026, v0.20)

Quota amounts are exact integers past `int64` ([cache-architecture: Quota amounts are exact past int64 (pr-15026)](cache-architecture.md#quota-amounts-are-exact-past-int64-pr-15026)). Before, a `1E` nominal quota with a `10P` `lendingLimit` turned both into the `Unlimited` sentinel, so nothing stayed local; now `990P` stays local. A `borrowingLimit` beyond `int64` used to equal everything the Cohort had spare; now it bounds what the ClusterQueue can reach. An unset limit is still unset (unlimited). Since pr-16479 the Workload side is exact as well: a Workload whose total request exceeds `int64` is checked against `borrowingLimit`/nominal with its real total, not a saturated `MaxInt64`.

## When reclaim happens

If CQ-A is lending and a new workload arrives at CQ-A needing that nominal quota, the scheduler can preempt borrowers in the cohort to free it. This happens only when `preemption.reclaimWithinCohort` of CQ-A is not `Never`. The default is `Never`, so by default the lent quota is not reclaimed by preemption ([`clusterqueue_types.go:632`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go#L632))[^apis-kueue-v1beta2-clusterqueue_types.go] ([issue #1149](https://github.com/kubernetes-sigs/kueue/issues/1149) — reclaim consumed resources once quit from cohort; [issue #1337](https://github.com/kubernetes-sigs/kueue/issues/1337) — support preemption while borrowing). This is the "reclaim within cohort" preemption trigger described in [preemption](preemption.md).

## Fungibility across flavors

Within a CQ, `flavorFungibility` controls what to try first when a flavor is full: the next flavor in the list, or preemption in the current one, or borrowing from the cohort. Mis-interactions with preemption and borrowing are well-represented in the issue tracker ([issue #1344](https://github.com/kubernetes-sigs/kueue/issues/1344), [issue #2560](https://github.com/kubernetes-sigs/kueue/issues/2560)).

## Blocking of borrowing in the cohort (fixed)

History: in old versions, a ClusterQueue with pending workloads could block borrowing in other flavors of the cohort ([issue #1036](https://github.com/kubernetes-sigs/kueue/issues/1036)). [PR #1039](https://github.com/kubernetes-sigs/kueue/pull/1039) fixed this in August 2023. Since that PR, the scheduler can admit more than one borrowing workload in one cycle of a cohort, when this cannot cause overadmission.[^pr-1039]

## Hierarchical cohorts

When cohorts have parents, `available` walks up the tree, and each Cohort level applies its own `borrowingLimit` and `lendingLimit` (see [How the cache computes what a ClusterQueue can use](#how-the-cache-computes-what-a-clusterqueue-can-use)). Hierarchical borrowing math is tricky enough that dedicated validation is needed ([issue #3644](https://github.com/kubernetes-sigs/kueue/issues/3644) — HierarchicalCohort: Support validations to avoid accidental parent cohort removal).

## Monitoring

Per-CQ metrics expose `kueue_cluster_queue_resource_usage`, `kueue_cluster_queue_resource_reservation`, `kueue_cluster_queue_nominal_quota`, `kueue_cluster_queue_borrowing_limit` and `kueue_cluster_queue_lending_limit`[^pkg-metrics-metrics.go]; dashboards typically surface "usage / nominal" per CQ and "borrowed / lendingLimit" per pair. See [metrics](metrics.md).

## The `LendingLimit` feature gate is gone

`lendingLimit` is no longer gated: [PR #13067](https://github.com/kubernetes-sigs/kueue/pull/13067) removes the `LendingLimit` feature gate entirely and marks it removed in the versioned feature-gate list. The field itself is unchanged; there is simply no switch to turn it off any more. History of the gate: Alpha in v0.6 to v0.8, Beta (on by default) in v0.9 to v0.16, GA in v0.17 to v0.18[^site-data-featuregates-removed_feature_list.yaml].

## Shrinking capacity does not evict

Reparenting a cohort under a smaller root, dropping an ancestor's nominal quota below current usage, tightening a lender's `lendingLimit`, or setting `borrowingLimit: 0` on an actively-borrowing ClusterQueue all leave already-admitted Workloads running — only future admissions see the reduced capacity. Pinned by [PR #14598](https://github.com/kubernetes-sigs/kueue/pull/14598); see [cluster-queue: Shrinking capacity never evicts admitted Workloads](cluster-queue.md#shrinking-capacity-never-evicts-admitted-workloads).

## Preemption knobs beyond borrowing

`borrowWithinCohort` gates preemption that would leave the preemptor borrowing; a `PreemptionConfig` (feature gate `ConfigurablePreemptions`, Alpha since v0.20, off by default) can additionally allow preemption in that situation ([configurable-preemptions](configurable-preemptions.md)). **Correction (2026-10-21)**: the limitation "with `borrowWithinCohort: Never`, a borrowing ClusterQueue cannot preempt lower-priority Workloads of its *own* queue" is fixed by #16060 (main; release-0.20 pr-17010, shipped in v0.20.2; release-0.19 pr-17016, shipped in v0.19.9): when `withinClusterQueue` is not `Never`, the flavor assigner simulates in-CQ preemption for a Workload that would borrow and returns `Preempt` if candidates exist ([preemption: Fixed: classical preemption within a borrowing ClusterQueue (#16060)](preemption.md#fixed-classical-preemption-within-a-borrowing-clusterqueue-16060)).

## "Borrowing" is per flavor-resource, and per subtree, in fair-sharing preemption

Fair-sharing preemption only targets ClusterQueues that borrow the flavor-resources the preemptor actually needs, and only if every Cohort between the candidate and the LCA with the preemptor is also borrowing them (pr-16738, fixes issue-16665 / issue-16666). Borrowing on an unrelated flavor, or borrowing from a sibling inside a sub-cohort that is itself within quota, no longer exposes Workloads within nominal quota to outside preemption. See [fair-sharing: Candidate ClusterQueues are pruned by the *contested* flavor-resources (pr-16738)](fair-sharing.md#candidate-clusterqueues-are-pruned-by-the-contested-flavor-resources-pr-16738). **Update (2026-10-21)**: the mismatch where preemption (`FairSharingPreemptWithinNominal`, contested resources only) and admission ordering (any requested resource) defined "borrowing" differently, and looped, is fixed by pr-17034 (issue-17022): the within-nominal preemption shortcut now applies only if the preemptor CQ borrows **none** of the flavor-resources the incoming Workload requests. Main and both backports (pr-17349, pr-17390) merged after v0.20.2 / v0.19.9 and shipped in v0.20.3 / v0.19.10 ([fair-sharing: Fixed: preemption loop from partial borrowing (issue-17022, pr-17034)](fair-sharing.md#fixed-preemption-loop-from-partial-borrowing-issue-17022-pr-17034)). **Update (2026-10-28)**: since pr-13307, "within nominal" for this shortcut is checked at the preemptor's AlmostLCA with each target. For a Cohort, that means its `SubtreeQuota` against its usage. Quota a parent Cohort holds in its own `nominalQuota` is therefore reclaimable by its descendants even when the Cohort's DRS is inflated by an unrelated flavor. A ClusterQueue within its own nominal quota no longer bypasses DRS against a target reached through a borrowing parent Cohort. Main 2026-10-27, released in v0.21.0; backports pr-17798 (0.20) and pr-17851 (0.19) shipped in v0.20.4 and v0.19.11[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md] ([fair-sharing: Nominal claim is evaluated at the AlmostLCA with each target (pr-13307, fixes #9466)](fair-sharing.md#nominal-claim-is-evaluated-at-the-almostlca-with-each-target-pr-13307-fixes-9466)).

## Flavor with one borrowed and one preempted resource (v0.21.0)

Within one flavor, preemption mode and borrowing level are tracked independently (worst preemption mode, deepest borrowing level). Previously a Workload borrowing cpu and needing preemption for memory under `PreemptionOverBorrowing` was reported as `Fit` and never admitted; see [scheduler-internals](scheduler-internals.md)[^pr-18823].

## Usage on a removed flavor counts as borrowing

Usage on flavors a ClusterQueue no longer has quota for is treated as borrowed against zero quota in the dominant-resource-share computation, so peers can reclaim from it; see [fair-sharing](fair-sharing.md)[^pr-18827].

## Related pages

- [cluster-queue](cluster-queue.md) — where limits are configured.
- [cohort](cohort.md) — the scope of borrowing.
- [preemption](preemption.md) — how lent capacity is reclaimed.
- [fair-sharing](fair-sharing.md) — an alternate policy over the same borrowing substrate.

[^pkg-metrics-metrics.go]: [`pkg/metrics/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go)
[^pr-18823]: [PR #18823](https://github.com/kubernetes-sigs/kueue/pull/18823)
[^pr-1039]: [PR #1039](https://github.com/kubernetes-sigs/kueue/pull/1039)
[^site-data-featuregates-removed_feature_list.yaml]: [`site/data/featuregates/removed_feature_list.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/data/featuregates/removed_feature_list.yaml#L156)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md` (v0.20.4)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md#L377)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md` (v0.19.11)](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md#L256)
[^pr-18827]: [PR #18827](https://github.com/kubernetes-sigs/kueue/pull/18827)
[^pkg-cache-scheduler-resource_node.go]: [`pkg/cache/scheduler/resource_node.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/resource_node.go)
[^pkg-webhooks-clusterqueue_webhook.go]: [`pkg/webhooks/clusterqueue_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/clusterqueue_webhook.go)
[^pkg-webhooks-cohort_webhook.go]: [`pkg/webhooks/cohort_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/cohort_webhook.go#L67)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go)
