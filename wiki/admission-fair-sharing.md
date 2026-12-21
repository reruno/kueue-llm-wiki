---
type: Feature
title: Admission Fair Sharing
description: "Admission Fair Sharing orders the pending Workloads of a ClusterQueue by the decayed past resource usage of their LocalQueues, so that LocalQueues that used less get admitted first, without preemption."
tags: [admission-and-scheduling]
sources:
  - id: pr-19991
    resource: https://github.com/kubernetes-sigs/kueue/pull/19991
  - id: keps-4136-admission-fair-sharing-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/4136-admission-fair-sharing/README.md
  - id: keps-4136-admission-fair-sharing-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/4136-admission-fair-sharing/kep.yaml
  - id: pr-15000
    resource: https://github.com/kubernetes-sigs/kueue/pull/15000
  - id: pr-16034
    resource: https://github.com/kubernetes-sigs/kueue/pull/16034
  - id: pr-16241
    resource: https://github.com/kubernetes-sigs/kueue/pull/16241
  - id: issue-15221
    resource: https://github.com/kubernetes-sigs/kueue/issues/15221
  - id: issue-13602
    resource: https://github.com/kubernetes-sigs/kueue/issues/13602
  - id: pr-12786
    resource: https://github.com/kubernetes-sigs/kueue/pull/12786
  - id: pr-13844
    resource: https://github.com/kubernetes-sigs/kueue/pull/13844
  - id: pr-13621
    resource: https://github.com/kubernetes-sigs/kueue/pull/13621
  - id: pr-13481
    resource: https://github.com/kubernetes-sigs/kueue/pull/13481
  - id: pr-13433
    resource: https://github.com/kubernetes-sigs/kueue/pull/13433
  - id: pr-12946
    resource: https://github.com/kubernetes-sigs/kueue/pull/12946
  - id: pkg-util-admissionfairsharing-admission_fair_sharing.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/admissionfairsharing/admission_fair_sharing.go
  - id: pkg-util-resource-resource.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/resource/resource.go
  - id: pr-18838
    resource: https://github.com/kubernetes-sigs/kueue/pull/18838
  - id: pr-19665
    resource: https://github.com/kubernetes-sigs/kueue/pull/19665
  - id: issue-18837
    resource: https://github.com/kubernetes-sigs/kueue/issues/18837
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/defaults.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: pr-19697
    resource: https://github.com/kubernetes-sigs/kueue/pull/19697
  - id: pr-19698
    resource: https://github.com/kubernetes-sigs/kueue/pull/19698
  - id: pr-20659
    resource: https://github.com/kubernetes-sigs/kueue/pull/20659
  - id: pr-20660
    resource: https://github.com/kubernetes-sigs/kueue/pull/20660
  - id: pr-20723
    resource: https://github.com/kubernetes-sigs/kueue/pull/20723
  - id: pr-20724
    resource: https://github.com/kubernetes-sigs/kueue/pull/20724
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go
  - id: pr-19267
    resource: https://github.com/kubernetes-sigs/kueue/pull/19267
  - id: pkg-controller-core-localqueue_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/localqueue_controller.go
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/manager.go
  - id: issue-20454
    resource: https://github.com/kubernetes-sigs/kueue/issues/20454
  - id: issue-20897
    resource: https://github.com/kubernetes-sigs/kueue/issues/20897
  - id: pkg-cache-queue-cluster_queue.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/cluster_queue.go
  - id: pkg-cache-scheduler-clusterqueue.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/clusterqueue.go
  - id: issue-19016
    resource: https://github.com/kubernetes-sigs/kueue/issues/19016
  - id: pr-19182
    resource: https://github.com/kubernetes-sigs/kueue/pull/19182
  - id: pr-19950
    resource: https://github.com/kubernetes-sigs/kueue/pull/19950
  - id: pkg-cache-queue-afs-usage.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/afs/usage.go
  - id: pkg-controller-core-workload_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go
  - id: pr-12697
    resource: https://github.com/kubernetes-sigs/kueue/pull/12697
  - id: pr-12891
    resource: https://github.com/kubernetes-sigs/kueue/pull/12891
  - id: pkg-cache-queue-afs-usage_ledger.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/afs/usage_ledger.go#L111-L146
  - id: pkg-controller-core-localqueue_controller.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/localqueue_controller.go#L373-L417
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Admission Fair Sharing

> **Stage: Beta** — Feature gate `AdmissionFairSharing`.[^keps-4136-admission-fair-sharing-kep.yaml]

## How this differs from preemption-based fair sharing

[fair-sharing](fair-sharing.md) (preemption-based) evicts running workloads from over-consuming queues to give capacity to under-consuming ones. It assumes workloads can be preempted.

Admission fair sharing works only at admission time: it reorders the candidates so that queues that have consumed less get to admit first. Running workloads are never touched. This is appropriate when:
- Workloads cannot be preempted (e.g. stateful jobs, no checkpoint).
- Users share a pool of resources but fairness should not block eventual completion.
- Throughput fairness over time is more important than instantaneous fairness.

[^keps-4136-admission-fair-sharing-README.md]

## Configuration

Admission fair sharing is configured in the Kueue `Configuration` in the top-level `admissionFairSharing` section (a sibling of `fairSharing`) and enabled per ClusterQueue via `spec.admissionScope`:

```yaml
admissionFairSharing:
  usageHalfLifeTime: 24h         # time after which usage decays by half
  usageSamplingInterval: 5m      # how often consumedResources is updated (default 5m)
  resourceWeights:
    nvidia.com/gpu: 10           # GPUs count 10x more than CPU (default weight 1)
    cpu: 1
```

[^apis-config-v1beta2-configuration_types.go][^apis-config-v1beta2-defaults.go] (the KEP's draft nested this under `fairSharing` with `usageHalfLifeDecayTime`, keps/4136-admission-fair-sharing/README.md)

## AdmissionScope

A ClusterQueue with `spec.admissionScope.admissionMode: UsageBasedAdmissionFairSharing` uses AFS, if the `Configuration` has an `admissionFairSharing` section and the gate is on ([`ResourceWeights`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/admissionfairsharing/admission_fair_sharing.go#L37)). The pending queue of that ClusterQueue sorts the Workloads with [`queueOrderingFunc`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go#L905)[^pkg-cache-queue-cluster_queue.go]:

1. The lower LocalQueue usage first (see the code map below).
2. Then `baseCompareFunc`: the sticky Workload first, then the higher effective priority, then the earlier queue-order timestamp.

[^keps-4136-admission-fair-sharing-README.md]

## Code map

| Step | Function | Code |
|---|---|---|
| LocalQueue usage for ordering | `CalculateUsage`: the sum of `weight(resource) * (consumed + pending penalty)`, divided by the LocalQueue weight. A weight `<= 0` gives `+Inf`. | [`admission_fair_sharing.go:87`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/admissionfairsharing/admission_fair_sharing.go#L87) |
| Decay of consumed usage | `CalculateDecayedConsumed`, with `alpha = 1 - 0.5^(elapsed / halfLife)` (`calculateAlphaRate`) | [`admission_fair_sharing.go:109`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/admissionfairsharing/admission_fair_sharing.go#L109) |
| Entry penalty size | `CalculateEntryPenalty`: `alpha(samplingInterval) * requests` | [`admission_fair_sharing.go:54`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/admissionfairsharing/admission_fair_sharing.go#L54) |
| Push of the entry penalty | The scheduler, when it assumes the Workload (`Scheduler.updateEntryPenalty`) | [`scheduler.go:1739`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go#L1739) |
| Settlement of the penalty | The workload controller at the AFS anchor (`reachedAfsAnchor`) | [`workload_controller.go:1987`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L1987) |
| Periodic sample | `LocalQueueReconciler.reconcileAfsUsage`, one sample in each `usageSamplingInterval` | [`localqueue_controller.go:230`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/localqueue_controller.go#L230) |
| Ledger | `AfsUsageLedger`: the consumed usage, the last update and the pending penalties of each LocalQueue | `pkg/cache/queue/afs/usage_ledger.go` |
| Preemption order | `policy.CandidatesOrdering` compares LocalQueue usage between Workloads of one ClusterQueue | [`ordering.go:42`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/ordering.go#L42) |

Since #19950, AFS keeps usage as `afs.Usage`, a map of exact nano-unit amounts (`nanoAmount` in `pkg/cache/queue/afs/usage.go`). `MulFloatRoundDown` multiplies at 9 decimals and rounds down, as #13621 required[^pkg-util-admissionfairsharing-admission_fair_sharing.go].

## Usage tracking with decay

Kueue updates `ConsumedResources` with an exponential decay (geometric average):

```
usage_sum = (1 - A) * previous_usage_sum + A * current_usage
A = 1 - 0.5 ^ (elapsed / usageHalfLifeTime)
```

The KEP writes `samplingInterval` in place of `elapsed`. The code uses the real time since the last update of the ledger entry, clamped to 0 or more. The LocalQueue controller samples one time in each `usageSamplingInterval` (default 5m), so `elapsed` is usually that interval[^pkg-util-admissionfairsharing-admission_fair_sharing.go].

A half-life of 24 hours means that the usage of yesterday counts half as much as the usage of today. Thus, old overconsumption does not penalize a queue permanently.[^keps-4136-admission-fair-sharing-README.md]

## Entry penalty

To prevent a tenant from exploiting the sampling delay (submitting thousands of jobs before the next usage update), Kueue adds an **entry penalty** immediately. The scheduler pushes the penalty as pending when it assumes the Workload. The workload controller folds it into the consumed usage at the anchor: admission in v0.19 and earlier, quota reservation by default since v0.20 (see below):

```
penalty = A * requested_resource
```

This is equivalent to a job's usage that has been running since the last sampling interval.[^keps-4136-admission-fair-sharing-README.md]

## Accounting anchor: quota reservation, not admission (v0.20, Beta)

Until v0.19 the entry penalty was charged and the LocalQueue's usage was sampled only once a Workload was **Admitted**. A Workload holding quota while waiting on [admission-check](admission-check.md)s therefore counted only a tiny entry penalty (about 0.034% of the request in the docs example with a 5m sampling interval and 168h half-life). Gate **`AdmissionFairSharingAnchorAtQuotaReservation`** (Beta, **default on since v0.20**, depends on `AdmissionFairSharing`) moves both sides of the boundary together to "actively holds a quota reservation"[^pr-15000][^pkg-features-kube_features.go]:

- **Penalty settlement** happens when `HasActiveQuotaReservation` flips false to true (`reachedAfsAnchor`); reactivating a Workload that still has a reservation crosses the anchor. With the gate off the old admission transition (`Admitted` and active) is used.
- **Sampled usage** used by the decay (`afsAccountedUsage`) is the LocalQueue's `ReservedUsage()` instead of `AdmittedUsage()`, but only for ClusterQueues that actually admit on usage (`ClusterQueueUsesAdmissionFairSharing`); other CQs keep admitted usage. Sampling behind the anchor would let a Workload's cost decay away while it still holds quota.
- Disabling `AdmissionFairSharing` now requires disabling the anchor gate too (dependency validated at startup).
- pr-16034 renamed the internal LocalQueue cache fields/getters for consistency (`totalReserved` to `reservedUsage`, `GetReservedUsage()`/`GetAdmittedUsage()` to `ReservedUsage()`/`AdmittedUsage()`); no behaviour change, backported to 0.19/0.18.

Penalty bookkeeping lives in `AfsUsageLedger` (`pkg/cache/queue/afs`), which stores a **per-Workload** pending-penalty record per LocalQueue. Settlement folds exactly the pushed amount into `consumed` and removes that record in the same write, so a repeated settlement folds nothing and other Workloads' penalties are untouched; a Workload deleted, deactivated without reservation, finished, or moved to another LocalQueue before settling has its penalty dropped (`SubPenalty`). A record missing (for example pushed before a manager restart) folds nothing; restart recovery is out of scope[^pkg-controller-core-workload_controller.go].

Known accounting quirks called out in pr-15000.md: (1) every reservation can settle another entry penalty, including retries that are not tenant-driven, and `TryPreferredFlavors` / [concurrent-admission](concurrent-admission.md) can amplify this when more-preferred Variants obtain further reservations; deduplication per Workload and LocalQueue is not implemented (open: issue-15221.md). (2) A LocalQueue reserving faster than `usageSamplingInterval` can defer its next published usage sample and heap rebuild until the burst pauses.

## Entry-penalty fixes that also apply to 0.18/0.19 (pre-ledger)

These fixes predate or sit beside the `AfsUsageLedger` above and were backported to the older lines:

- **Leak on the AdmissionCheck path (pr-12786, fixes #12539; backports pr-13795/0.19, pr-13805/0.18; v0.20.0).** After the consumed-resources cache refactor (#7780) settlement ran only in the `Pending -> Admitted` branch of the workload status-transition switch, so Workloads admitted through `Pending -> QuotaReserved -> Admitted` ([admission-check](admission-check.md)s: ProvisioningRequest, MultiKueue, TAS) kept their penalty forever and their LocalQueue was deprioritized. The PR centralized the settle call after the switch, covering every transition into `Admitted`, and made `AfsEntryPenalties.Sub` clamp at zero so a settle without a matching in-memory penalty (e.g. after a manager restart) cannot become a permanent usage discount. On main, `AfsEntryPenalties` does not exist: the per-Workload records of `AfsUsageLedger` (above) replace it, and a missing record folds nothing[^pkg-controller-core-workload_controller.go-0d9e]. Rollback paths (`QuotaReserved -> Pending`, deletion while reserved) were left to #12787[^pr-12786].
- **Push only where it will be settled (pr-13844, fixes #13495; backports pr-13851/0.19, pr-13853/0.18).** The scheduler pushes an entry penalty at assume time only for ClusterQueues with `UsageBasedAdmissionFairSharing` and only for Workloads that do not already hold a reservation (no re-push on a TAS second pass); the same predicate gates the rollback on a failed admission write. See [scheduler-internals: AFS entry penalties are pushed only where they will be settled (pr-13844)](scheduler-internals.md#afs-entry-penalties-are-pushed-only-where-they-will-be-settled-pr-13844).
- **Tick race (pr-12946, cherry-pick of #12939 to 0.17).** A sampling tick running concurrently with settlement could persist a skewed `ConsumedResources` in LocalQueue status; the tick computation is clamped and a future `LastUpdate` is handled[^pr-12946].
- **Lost penalty updates (pr-12697, fixes #12546, v0.19).** Concurrent Workload operations did a read-modify-write of the penalty map without a lock. One update could overwrite another, and a LocalQueue got an incorrect priority. The PR added an atomic `Update` / `UpdateOrDelete` to the synchronized map in `pkg/util/maps`[^pr-12697]. On main, the ledger keeps this contract: each write is a whole-entry rewrite through `AfsUsageLedger.Update` under the write lock of the map[^pkg-cache-queue-afs-usage_ledger.go-354e].

## Seeding the ledger from the persisted status (pr-12891)

Before PR #12891, the LocalQueue controller seeded the AFS cache from the live admitted usage. The scheduler can assume a Workload and push its entry penalty before the seed. Then the same admission counted two times: one time in the seed and one time in the penalty. The inflated usage changed the victim order of cohort preemption (#12783). Fixes #12783 and #12911; milestone v0.19[^pr-12891].

On main, `LocalQueueReconciler.initializeAfsIfNeeded` does these steps[^pkg-controller-core-localqueue_controller.go-354e]:

1. If `status.fairSharing.admissionFairSharingStatus` is nil, it creates it with `lastUpdate` set to now.
2. It reads the seed from the persisted `consumedResources` only. A LocalQueue without a persisted status starts at zero. Its first admissions come in through their entry penalties.
3. If the ledger has no entry, it writes the seed with `LastUpdate` set to now and `StatusAccounted: true`. The first sample in the same reconcile sees an elapsed time of about zero, so it does not fold live usage into the seed.
4. If settlement created the entry first (an admission after a restart, before the LocalQueue reconcile), it adds the persisted history to that entry one time. `StatusAccounted` records that the merge occurred.

The code comment gives one known limit of step 4. A second settlement before the reconcile can fold a small part of live usage that the persisted status also contains. The over-count is small, and it decays within one half-life[^pkg-controller-core-localqueue_controller.go-354e].

## Sub-milli usage is no longer truncated (pr-13621)

The decay multiplies usage by `1 - A` and the new sample by `A`, where `A` is tiny for a long half-life (about 0.00034 for 168h with a 5m interval). `resource.MulByFloat` used to round each product to whole milli-units before summing, so a 2 CPU contribution of 0.6875m became 0, the stored value never grew, and **CPU and GPU usage stayed at 0 forever** (memory was unaffected because its milli value is large). `CalculateEntryPenalty` shares the helper and was affected the same way. The PR changed `MulByFloat` to multiply in arbitrary-precision decimals (`inf.Dec`) at a fixed 9-decimal scale and to panic on a non-finite factor; the code rounded **down** so repeated decay reaches zero instead of settling on a non-zero fixed point (the PR text says half-up). At that time, a finer scale was rejected because a `Quantity` is `int64`-backed and `16Gi` in nano-units overflows. PR #19950 removed `MulByFloat`. On main, `afs.Usage.MulFloatRoundDown` keeps nano-unit amounts in `big.Int`, rounds down, and panics on a non-finite factor[^pr-19950][^pkg-cache-queue-afs-usage.go]. Expected after upgrade: LocalQueues that silently scored 0 start accumulating real usage, which can change admission order. Fixes #13596; backports pr-13761/0.19, pr-13763/0.18; v0.20.0[^pr-13621][^pkg-util-resource-resource.go].

## Weight configuration on LocalQueue / ClusterQueue

Both `LocalQueue` and `ClusterQueue` can set a `fairSharing.weight` field. A queue with higher weight gets a proportionally larger "fair share" of the shared resources (its usage is normalized by weight when comparing).[^keps-4136-admission-fair-sharing-README.md]

**A weight of 0 sorts last (pr-13481, fixes #13479; backports pr-13559/0.19, pr-13564/0.18; v0.20.0).** `CalculateUsage` divides the resource-weighted usage by the LocalQueue weight. Validation accepts `fairSharing.weight: 0`, and an idle zero-weight LocalQueue produced `0/0 = NaN`, which sorts **ahead** of every real value, so it was served first. `CalculateUsage` now returns `+Inf` for any weight `<= 0`, matching `DRS.PreciseWeightedShare` for ClusterQueues[^pr-13481][^pkg-util-admissionfairsharing-admission_fair_sharing.go].

## Interaction with DRA

DRA logical resource names (from `deviceClassMappings`) participate in admission fair sharing usage tracking via `TotalRequests`, the same way regular resources do. Use the logical name in `resourceWeights` to assign DRA resource weights.[^keps-4136-admission-fair-sharing-README.md]

## Combination with preemption-based fair sharing

Both mechanisms can be active simultaneously. Admission fair sharing reshuffles workloads at admission; if some workloads still can't fit, preemption-based fair sharing may evict running workloads. They are complementary.[^keps-4136-admission-fair-sharing-README.md]

## LocalQueue identity is namespace-qualified

Admission fair-sharing preemption orders candidate Workloads from different LocalQueues in the same [cluster-queue](cluster-queue.md) by their LocalQueue usage. The identity check compared **only `spec.queueName`** — but LocalQueue names are namespace-scoped, so `team-a/default` and `team-b/default` were treated as the *same* LocalQueue. Their usage comparison was skipped entirely, and a lower-priority or more recently admitted Workload could be picked for preemption even though its LocalQueue had lower usage.

[PR #14547](https://github.com/kubernetes-sigs/kueue/pull/14547) (cherry-picks [PR #14875](https://github.com/kubernetes-sigs/kueue/pull/14875), [PR #14876](https://github.com/kubernetes-sigs/kueue/pull/14876)) compares the full namespace-qualified reference via `utilqueue.KeyFromWorkload`. The regression test uses exactly `team-a/default` vs `team-b/default` and asserts the higher-usage LocalQueue stays first in the candidate order; it fails on the unpatched code.

This is the "namespace confusion" class — see [security-code-patterns](security-code-patterns.md) and the analogous ecosystem CVE noted in [security-authn-authz](security-authn-authz.md).

## Candidate order must be sorted per ClusterQueue first (pr-18838)

Fair-sharing preemption (`fairPreemptionStrategy`) used to sort the candidates of **all** ClusterQueues in the cohort with a single `CandidatesOrdering` call. That comparator only compares LocalQueue usage between Workloads of the **same ClusterQueue** and falls back to priority otherwise, so across ClusterQueues it is not a strict weak ordering. Example: `a` and `b` in an AFS ClusterQueue, `c` in another one; `a < b` by usage, but `b < c < a` by priority. The resulting order inside the AFS ClusterQueue then depended on the map iteration order in `findCandidates`, and the victim was sometimes a Workload from a lightly used LocalQueue instead of the most used one (the KEP-4136 rule).

Fix: candidates are sorted by ClusterQueue first, then with `CandidatesOrdering`. Only the order **within** each ClusterQueue is consumed later (`MakeClusterQueueOrdering` and the retry candidates), so decisions across ClusterQueues are unchanged. The V(5) "Simulating fair preemption" log now lists candidates grouped by ClusterQueue. The regression test (`TestFairPreemptions`) repeats the preemption on one snapshot (`runs` field, 300 iterations) because the bug only shows through map iteration. Backport: pr-19665 to release-0.20.

Gotcha: **classical** preemption (`classical/candidate_generator.go`) sorts mixed-ClusterQueue slices with the same comparator, but there the global order matters, so it was deliberately left unchanged; see issue-18837[^pr-18838][^pr-19665][^issue-18837].

**Classical preemption (pr-19182, fixes issue-19016).** The fix above left classical preemption out, because there the order across ClusterQueues matters. With the `ClassicalPreemptionCandidateOrderCache` gate off, the uncached iterator still sorted mixed-ClusterQueue groups with one flat sort, and the victim changed between identical reclaims[^issue-19016]. Now, with AFS, `newCandidateIterator` sorts each ClusterQueue separately and merges the heads in ClusterQueue-name order (`sortPerClusterQueue`). Thus, the LocalQueue usage order stays inside each ClusterQueue, and the result is deterministic. See [preemption](preemption.md) for the detail[^pr-19182].

## Weight lookup

The pending heap and the visibility snapshot both read LocalQueue weights from the same cached per-ClusterQueue map (`lqWeights`, default `1.0`); see [fair-sharing: LocalQueue weight lookup: one cached path for heap and snapshot (AFS ordering)](fair-sharing.md#localqueue-weight-lookup-one-cached-path-for-heap-and-snapshot-afs-ordering) (pr-16241). Earlier, pr-13433 made the snapshot fall back to base ordering for the whole snapshot on any lookup error (to keep the comparator transitive); pr-16241 made that path obsolete.

## Known gap

Scheduling-equivalence hashing does not compose correctly with usage-based admission fair sharing ([issue #14231](https://github.com/kubernetes-sigs/kueue/issues/14231), open).

## Known problem: an `admissionScope` change does not change the queue order

`spec.admissionScope` of a ClusterQueue is mutable. The scheduler cache copies the new value on update (`c.AdmissionScope = in.Spec.AdmissionScope` in `pkg/cache/scheduler/clusterqueue.go`)[^pkg-cache-scheduler-clusterqueue.go-68f4]. The queue manager does not:

- `newClusterQueue` calls `afs.ResourceWeights(cq.Spec.AdmissionScope, afsConfig)` one time. The result goes into `compareFunc` of the active heap and into `snapshotSort` ([`cluster_queue.go:256`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/cluster_queue.go#L256)).
- `ClusterQueue.Update` ([`cluster_queue.go:332`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/cluster_queue.go#L332)) updates the name, the queueing strategy, the namespace selector, the active state, the `ConcurrentAdmissionPolicy` and the configured resources. It does not read `spec.admissionScope`, and it does not rebuild the heap.

So after a change of `admissionMode`, the pending queue keeps the order of the old mode until the Kueue manager restarts. This is true in both directions. The AFS usage accounting and the preemption order of the scheduler cache use the new mode[^pkg-cache-queue-cluster_queue.go-68f4][^issue-20897]. Work-around: restart the Kueue manager after the change, or recreate the ClusterQueue.

## Sampling continues while the ClusterQueue is inactive (pr-19307, backports pr-19697 / pr-19698)

A LocalQueue whose ClusterQueue was inactive (for example `stopPolicy: Hold`) stopped sampling its consumed usage, so a Workload that finished or was evicted in that window was undercounted once the ClusterQueue became active again. Sampling now continues while the ClusterQueue is inactive[^pr-19697][^pr-19698] (flake [issue #19705](https://github.com/kubernetes-sigs/kueue/issues/19705) covered the held-ClusterQueue test).

**Docs fix (pr-19991).** The ClusterQueue example on the concept page used `resources:`; the field is `spec.resourceGroups`[^pr-19991].


## Sampling continues while a LocalQueue is stopped (pr-19267 picks pr-20659 / pr-20660)

The earlier fix covered an inactive ClusterQueue. A LocalQueue with `stopPolicy` `Hold` or `HoldAndDrain` also stopped the sampling of its consumed usage. Thus, after the LocalQueue resumed, Kueue undercounted a Workload that finished or was evicted during the stop. Now the sampling continues. While the LocalQueue is stopped, Kueue ranks its running Workloads as preemption victims by the usage sampled so far, not by the value at the stop. On release-0.21 and release-0.20, `reconcileAfsUsage` takes a flag: a stopped LocalQueue always waits for the sampling interval, because it writes status on each sample. On those branches, an active LocalQueue with a pending entry penalty skipped the interval until the pick of [PR #19911](https://github.com/kubernetes-sigs/kueue/pull/19911) (see the next section). The ledger field on those branches is `UsageLedgerEntry.Resources`[^pr-20659][^pr-20660].

**On main (pr-19267)**[^pr-19267]. The order in `LocalQueueReconciler.Reconcile` for a LocalQueue with `stopPolicy` other than `None` ([localqueue_controller.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/localqueue_controller.go#L192-L201)):
1. Set the `Active` condition to `False` with reason `Stopped`.
2. If AFS is enabled, call `reconcileAfsUsage` and return its result. Else return without a requeue.

A stopped LocalQueue does not read its ClusterQueue first, and it uses the same `usageSamplingInterval` as an active one. Edge cases[^pkg-controller-core-localqueue_controller.go]:
- If the ClusterQueue is not in the cache, `reconcileConsumedUsage` returns `ErrCqNotFound`. `reconcileAfsUsage` skips the sample, returns no error and requeues after the sampling interval. This is the same path as for an active LocalQueue (pr-19307).
- `reportAfsUsage` does not report `kueue_local_queue_admission_fair_sharing_usage` while the LocalQueue is stopped. Stopping the LocalQueue clears its gauges, and a sample must not create the series again.
- When `stopPolicy` changes back to `None`, the `Update` event handler reports the series from the `AfsUsageLedger` entry at once ([L361-L367](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/localqueue_controller.go#L361-L367)). It does not wait for the next sample.
- A stopped LocalQueue is not in the queue manager (`DeleteLocalQueue` on stop). `Manager.UpdateLocalQueueAfsUsage` writes the ledger entry and rebuilds the ClusterQueue heap only for a registered LocalQueue, so a sample of a stopped LocalQueue only updates the ledger ([manager.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/manager.go#L486-L509))[^pkg-cache-queue-manager.go].
- With `AdmissionFairSharingAnchorAtQuotaReservation`, the sample of a stopped LocalQueue also counts its quota-reserved Workloads, as for an active one.

A ClusterQueue on `Hold` is a separate case: the LocalQueue stays registered and is sampled through the inactive-ClusterQueue path above ([follow-up issue #19286](https://github.com/kubernetes-sigs/kueue/issues/19286)).

## Known problem: continuous admissions can delay the sampling

`reconcileAfsUsage` compares `usageSamplingInterval` with `UsageLedgerEntry.LastUpdate` ([L230-L239](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/localqueue_controller.go#L230-L239)). The Workload controller also sets `LastUpdate` to now in `updateAfsConsumedUsage`, when it settles an entry penalty at the AFS anchor (quota reservation by default, see `reachedAfsAnchor`[^pkg-controller-core-workload_controller.go-0d9e]) ([workload_controller.go](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/workload_controller.go#L2007-L2050))[^pkg-controller-core-workload_controller.go]. Thus, if Workloads of one LocalQueue reach the anchor more often than `usageSamplingInterval`, the LocalQueue sample, its status and its metric can stay late for a long time ([issue #20454](https://github.com/kubernetes-sigs/kueue/issues/20454)). The decay of the ledger itself still runs at each settlement. [PR #20462](https://github.com/kubernetes-sigs/kueue/pull/20462) proposes a separate `LastSample` timestamp for the interval check[^issue-20454].

## A pending entry penalty no longer skips the sampling interval (pr-19911 picks pr-20723 / pr-20724)

Before, a LocalQueue with a pending AFS entry penalty skipped `usageSamplingInterval`. Each status write on the LocalQueue then started another immediate reconcile. Thus, Kueue wrote the status again and again in a tight loop while the penalty stayed pending, for example while the ClusterQueue was inactive. The fix removes the bypass and the `penaltySkipsInterval` parameter of `reconcileAfsUsage(ctx, lq, penaltySkipsInterval)`. Now each LocalQueue samples one time in each interval. As a result, the AFS status of the LocalQueue can be up to one interval late while a penalty is pending. The fix is on main, release-0.21 (pr-20723, a manual pick after a conflict) and release-0.20 (pr-20724). The loop also caused part of the DRA AFS ordering flake ([issue #20702](https://github.com/kubernetes-sigs/kueue/issues/20702), [issue #20718](https://github.com/kubernetes-sigs/kueue/issues/20718); test-only fix [PR #20713](https://github.com/kubernetes-sigs/kueue/pull/20713)). On the release branches, the tests use the ledger names `Resources`, `initialConsumedResources` and `wantConsumedResources`, not `Usage`, `initialLedgerEntry` and `wantLedgerEntry`[^pr-20723][^pr-20724].

## Related pages

- [fair-sharing](fair-sharing.md)
- [cluster-queue](cluster-queue.md)
- [local-queue](local-queue.md)
- [cohort](cohort.md)
- [workload-priority](workload-priority.md)
- [admission](admission.md)
- [dra](dra.md)

[^keps-4136-admission-fair-sharing-kep.yaml]: [`keps/4136-admission-fair-sharing/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/4136-admission-fair-sharing/kep.yaml)
[^keps-4136-admission-fair-sharing-README.md]: [`keps/4136-admission-fair-sharing/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/4136-admission-fair-sharing/README.md)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go)
[^apis-config-v1beta2-defaults.go]: [`apis/config/v1beta2/defaults.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/defaults.go)
[^pr-15000]: [PR #15000](https://github.com/kubernetes-sigs/kueue/pull/15000)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^pr-12786]: [PR #12786](https://github.com/kubernetes-sigs/kueue/pull/12786)
[^pr-12946]: [PR #12946](https://github.com/kubernetes-sigs/kueue/pull/12946)
[^pr-12697]: [PR #12697](https://github.com/kubernetes-sigs/kueue/pull/12697)
[^pr-12891]: [PR #12891](https://github.com/kubernetes-sigs/kueue/pull/12891)
[^pkg-cache-queue-afs-usage_ledger.go-354e]: [`pkg/cache/queue/afs/usage_ledger.go#L111-L146`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/queue/afs/usage_ledger.go#L111-L146)
[^pkg-controller-core-localqueue_controller.go-354e]: [`pkg/controller/core/localqueue_controller.go#L373-L417`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/localqueue_controller.go#L373-L417)
[^pr-13621]: [PR #13621](https://github.com/kubernetes-sigs/kueue/pull/13621)
[^pkg-util-resource-resource.go]: [`pkg/util/resource/resource.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/resource/resource.go)
[^pr-13481]: [PR #13481](https://github.com/kubernetes-sigs/kueue/pull/13481)
[^pkg-util-admissionfairsharing-admission_fair_sharing.go]: [`pkg/util/admissionfairsharing/admission_fair_sharing.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/admissionfairsharing/admission_fair_sharing.go)
[^pr-18838]: [PR #18838](https://github.com/kubernetes-sigs/kueue/pull/18838)
[^pr-19665]: [PR #19665](https://github.com/kubernetes-sigs/kueue/pull/19665)
[^issue-18837]: [issue #18837](https://github.com/kubernetes-sigs/kueue/issues/18837)
[^pr-19697]: [PR #19697](https://github.com/kubernetes-sigs/kueue/pull/19697)
[^pr-19698]: [PR #19698](https://github.com/kubernetes-sigs/kueue/pull/19698)
[^pr-19991]: [PR #19991](https://github.com/kubernetes-sigs/kueue/pull/19991)
[^pr-20659]: [PR #20659](https://github.com/kubernetes-sigs/kueue/pull/20659)
[^pr-20660]: [PR #20660](https://github.com/kubernetes-sigs/kueue/pull/20660)
[^pr-20723]: [PR #20723](https://github.com/kubernetes-sigs/kueue/pull/20723)
[^pr-20724]: [PR #20724](https://github.com/kubernetes-sigs/kueue/pull/20724)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go)
[^pr-19267]: [PR #19267](https://github.com/kubernetes-sigs/kueue/pull/19267)
[^pkg-controller-core-localqueue_controller.go]: [`pkg/controller/core/localqueue_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/localqueue_controller.go)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/manager.go)
[^issue-20454]: [Issue #20454](https://github.com/kubernetes-sigs/kueue/issues/20454)
[^issue-20897]: [Issue #20897](https://github.com/kubernetes-sigs/kueue/issues/20897)
[^pkg-cache-queue-cluster_queue.go-68f4]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/queue/cluster_queue.go#L332-L348)
[^pkg-cache-scheduler-clusterqueue.go-68f4]: [`pkg/cache/scheduler/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/clusterqueue.go#L258)
[^issue-19016]: [Issue #19016](https://github.com/kubernetes-sigs/kueue/issues/19016)
[^pr-19182]: [PR #19182](https://github.com/kubernetes-sigs/kueue/pull/19182)
[^pr-19950]: [PR #19950](https://github.com/kubernetes-sigs/kueue/pull/19950)
[^pkg-cache-queue-afs-usage.go]: [`pkg/cache/queue/afs/usage.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/afs/usage.go#L69-L79)
[^pkg-controller-core-workload_controller.go-0d9e]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1987-L2050)
