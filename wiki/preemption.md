---
type: Concept
title: Preemption
description: "When a pending workload can't fit with currently available quota, Kueue may evict one or more admitted workloads to free capacity. Preemption has three distinct triggers: within the same cluster-queue (priority-driven), reclaim within cohort (a CQ wants its own nominal quota back), and preemption-while-borrowing (an above-threshold borrower is displaced by a lower-priority reclaimer)."
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16167
    resource: https://github.com/kubernetes-sigs/kueue/pull/16167
  - id: pr-16130
    resource: https://github.com/kubernetes-sigs/kueue/pull/16130
  - id: pr-16208
    resource: https://github.com/kubernetes-sigs/kueue/pull/16208
  - id: issue-16049
    resource: https://github.com/kubernetes-sigs/kueue/issues/16049
  - id: issue-14608
    resource: https://github.com/kubernetes-sigs/kueue/issues/14608
  - id: pr-17010
    resource: https://github.com/kubernetes-sigs/kueue/pull/17010
  - id: pr-16343
    resource: https://github.com/kubernetes-sigs/kueue/pull/16343
  - id: pr-16738
    resource: https://github.com/kubernetes-sigs/kueue/pull/16738
  - id: pr-16537
    resource: https://github.com/kubernetes-sigs/kueue/pull/16537
  - id: pr-16619
    resource: https://github.com/kubernetes-sigs/kueue/pull/16619
  - id: pr-16627
    resource: https://github.com/kubernetes-sigs/kueue/pull/16627
  - id: pr-17016
    resource: https://github.com/kubernetes-sigs/kueue/pull/17016
  - id: pr-17034
    resource: https://github.com/kubernetes-sigs/kueue/pull/17034
  - id: pr-17285
    resource: https://github.com/kubernetes-sigs/kueue/pull/17285
  - id: pr-16340
    resource: https://github.com/kubernetes-sigs/kueue/pull/16340
  - id: pr-17295
    resource: https://github.com/kubernetes-sigs/kueue/pull/17295
  - id: pr-17296
    resource: https://github.com/kubernetes-sigs/kueue/pull/17296
  - id: issue-16338
    resource: https://github.com/kubernetes-sigs/kueue/issues/16338
  - id: pr-17081
    resource: https://github.com/kubernetes-sigs/kueue/pull/17081
  - id: pr-17394
    resource: https://github.com/kubernetes-sigs/kueue/pull/17394
  - id: pr-17403
    resource: https://github.com/kubernetes-sigs/kueue/pull/17403
  - id: issue-10824
    resource: https://github.com/kubernetes-sigs/kueue/issues/10824
  - id: pr-16766
    resource: https://github.com/kubernetes-sigs/kueue/pull/16766
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-cache-scheduler-candidate_order_cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/candidate_order_cache.go
  - id: pkg-scheduler-preemption-classical-cache_candidate_generator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/classical/cache_candidate_generator.go
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/preemption.go
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/flavorassigner.go
  - id: pr-13307
    resource: https://github.com/kubernetes-sigs/kueue/pull/13307
  - id: pr-17798
    resource: https://github.com/kubernetes-sigs/kueue/pull/17798
  - id: pr-17851
    resource: https://github.com/kubernetes-sigs/kueue/pull/17851
  - id: pr-17746
    resource: https://github.com/kubernetes-sigs/kueue/pull/17746
  - id: issue-18597
    resource: https://github.com/kubernetes-sigs/kueue/issues/18597
  - id: pr-17991
    resource: https://github.com/kubernetes-sigs/kueue/pull/17991
  - id: pr-18127
    resource: https://github.com/kubernetes-sigs/kueue/pull/18127
  - id: pr-18271
    resource: https://github.com/kubernetes-sigs/kueue/pull/18271
  - id: pr-18598
    resource: https://github.com/kubernetes-sigs/kueue/pull/18598
  - id: pr-18827
    resource: https://github.com/kubernetes-sigs/kueue/pull/18827
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: pkg-scheduler-preemption-classical-candidate_generator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/classical/candidate_generator.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-19801
    resource: https://github.com/kubernetes-sigs/kueue/pull/19801
  - id: pr-19802
    resource: https://github.com/kubernetes-sigs/kueue/pull/19802
  - id: pr-20793
    resource: https://github.com/kubernetes-sigs/kueue/pull/20793
  - id: pr-20796
    resource: https://github.com/kubernetes-sigs/kueue/pull/20796
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T17:52:37Z" }
---

# Preemption

## The three triggers

Before they were distinguished in condition messages and metrics, all preemptions said the same generic thing — which made diagnosis painful ([issue #1874](https://github.com/kubernetes-sigs/kueue/issues/1874)). They are now separate reasons:

1. **Within ClusterQueue.** A higher-priority workload arrives; a lower-priority admitted workload in the same CQ is evicted to make room. Policy: `spec.preemption.withinClusterQueue` (`LowerPriority` | `LowerOrNewerEqualPriority` | `Never`; default `Never`).
2. **Reclaim within Cohort.** CQ-A lent quota to CQ-B. CQ-A has a new workload that needs that nominal quota back. A workload in CQ-B is preempted (with `Any` regardless of priority, with `LowerPriority` only if lower priority). Policy: `spec.preemption.reclaimWithinCohort` (`LowerPriority` | `Any` | `Never`).
3. **Preemption while borrowing (`borrowWithinCohort`).** A borrower in CQ-A wants to displace a borrower in CQ-B that is below a priority threshold. Policy: `spec.preemption.borrowWithinCohort.policy` (`Never` | `LowerPriority`), with `maxPriorityThreshold` setting the cap. A `LowerPriorityBorrowersOnly` policy was proposed to protect nominal-quota workloads ([issue #10171](https://github.com/kubernetes-sigs/kueue/issues/10171)); its PR #10211 is not merged, so only `Never` and `LowerPriority` exist.

## How candidates are chosen

For each trigger, the scheduler gathers a candidate set (admitted workloads that, if evicted, would free enough quota), then picks a minimal subset ordered by lowest priority / most-recently-admitted. Workloads above priority threshold (for borrowWithinCohort) are excluded.

For TAS, preemption must free not just aggregate quota but a specific topology domain — this is more constrained ([issue #10497](https://github.com/kubernetes-sigs/kueue/issues/10497) — TAS preemption can under-select candidates needed to free a topology domain). See [topology-aware-scheduling](topology-aware-scheduling.md).

## What eviction looks like on the victim

An evicted Workload:

1. Gets `status.conditions.Evicted=True` with reason `Preempted`, plus a separate `Preempted=True` condition whose reason identifies the trigger (`InClusterQueue`, `InCohortReclamation`, `InCohortFairSharing`, `InCohortReclaimWhileBorrowing`, or `ConfigurablePreemption`); both carry the same message.[^pkg-scheduler-preemption-preemption.go][^apis-kueue-v1beta2-workload_types.go]
2. Has `status.admission` cleared.
3. Integration controller re-suspends the underlying job; Pods are deleted.
4. Quota is released.
5. Workload is requeued with backoff (per `requeuingStrategy`), or deactivated if eviction count exceeds the limit ([issue #2174](https://github.com/kubernetes-sigs/kueue/issues/2174)).

## Priority-sorting-within-cohort vs fair-share

When fair-sharing is enabled, priority-based preemption interacts non-trivially. Fair-share may select a victim CQ without regard to workload priorities within it; combined with hierarchical cohorts this has produced non-deterministic preemption ([issue #10131](https://github.com/kubernetes-sigs/kueue/issues/10131)). The `PrioritySortingWithinCohort` flag controls the older path; interactions with `borrowWithinCohort` have caused infinite preemption loops ([issue #2821](https://github.com/kubernetes-sigs/kueue/issues/2821)).

## Overadmission

Preemption accounting must stay consistent with quota: if a CQ's quota is reduced while workloads are admitted, Kueue cannot retroactively evict them — they "overadmit" until they finish ([issue #2678](https://github.com/kubernetes-sigs/kueue/issues/2678) — overadmission after deleting resource from a borrowing CQ). Similarly, unexpected preemption between CQs in a cohort is usually an accounting edge case ([issue #3210](https://github.com/kubernetes-sigs/kueue/issues/3210)).

## The `preemptionExpectations` store

After the scheduler issues preemptions for a workload it records the targets in an in-memory `preemptionExpectations` map and will not re-issue the same preemption until it observes the eviction (this is the "Preemption already issued, waiting for observation" behaviour). Because admission is *asynchronous*, an admitted workload that was never removed from `preemptionExpectations` could wedge a whole ClusterQueue: the eviction of a lower-priority victim gets overwritten by a lagging Server-Side-Apply admission patch (which omits the `Evicted` condition), so the preemptor waits forever (head-of-line blocking) or, alternatively, the goroutine admits an already-evicted workload with no quota check (oversubscription). This was a confirmed production outage ([issue #11480](https://github.com/kubernetes-sigs/kueue/issues/11480), fixed in [PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502); manual cherry-picks [PR #11648](https://github.com/kubernetes-sigs/kueue/pull/11648)/0.17, [PR #11647](https://github.com/kubernetes-sigs/kueue/pull/11647)/0.16, shipped in v0.17.4 / v0.16.9). The fix guarantees a workload is dropped from `preemptionExpectations` once it becomes Admitted. Full mechanics on [scheduler-internals: Admitted workloads must leave `preemptionExpectations`](scheduler-internals.md#admitted-workloads-must-leave-preemptionexpectations).

## Preemptor tracking on the ClusterQueue

A ClusterQueue records the Workload that most recently issued preemption as its `preemptorWorkload`, together with the `.metadata.generation` at which it was evaluated. `cq.IsPreemptor(wl)` requires a **strict generation match**, so a Workload that has since been modified stops being the tracked preemptor. Under the Alpha `PrioritizePreemptorWorkloads` gate this drives iterator ordering and lets the preemptor lock freed quota — and its TAS topology domains — into the cycle snapshot while it waits for staggered evictions. Full mechanism in [scheduler-internals: Preemptor prioritization](scheduler-internals.md#preemptor-prioritization) ([PR #13797](https://github.com/kubernetes-sigs/kueue/pull/13797)).

## Fair-sharing preemption changes

See [fair-sharing](fair-sharing.md) for: the `AlmostLCA` correction to how the two strategies are described, the `+Inf` dominant-resource-share tournament skip, the `FairSharingReevaluatePreemptionCandidates` re-run (Alpha/off in 0.20; Beta/on at 0.21 on main since pr-17285), and these loop fixes:

- **Correction (2026-10-21)**: this page said the fair-sharing infinite preemption loop [issue #14543](https://github.com/kubernetes-sigs/kueue/issues/14543) "remains open". It is fixed by pr-16343 (gate `FairSharingVerifyFinalTargets`, Beta/on; shipped v0.20.1 and v0.19.8): after fill-back, every cross-CQ target must still satisfy a fair-sharing strategy against the final simulated state, otherwise the target set is discarded ([fair-sharing: Final-target verification stops the "own-workload" preemption loop (`FairSharingVerifyFinalTargets`)](fair-sharing.md#final-target-verification-stops-the-own-workload-preemption-loop-fairsharingverifyfinaltargets)).
- pr-16738 (fixes issue-16665 and issue-16666) prunes candidate ClusterQueues/Cohorts that do not borrow the **contested** flavor-resources, along the path to the LCA with the preemptor ([fair-sharing: Candidate ClusterQueues are pruned by the *contested* flavor-resources (pr-16738)](fair-sharing.md#candidate-clusterqueues-are-pruned-by-the-contested-flavor-resources-pr-16738)).
- **Update (2026-10-21)**: issue-17022 (a loop caused by `FairSharingPreemptWithinNominal` and the admission tournament disagreeing on "within nominal") is fixed by pr-17034: the nominal-first shortcut now requires the preemptor CQ not to borrow **any** requested flavor-resource, not only the contested ones (`queueWithinNominalInRequestedResources`). Backports pr-17349 (0.20) and pr-17390 (0.19) merged after v0.20.2 / v0.19.9 and shipped in **v0.20.3 / v0.19.10** ([fair-sharing: Fixed: preemption loop from partial borrowing (issue-17022, pr-17034)](fair-sharing.md#fixed-preemption-loop-from-partial-borrowing-issue-17022-pr-17034)).
- **Update (2026-10-28)**: pr-13307 (fixes #9466) moves that within-nominal check from the preemptor CQ to the preemptor's `AlmostLCA` with **each** target. A Cohort's own nominal quota now gives its descendants a claim against outside borrowers. A CQ within its own nominal quota no longer preempts, without a DRS check, a target whose AlmostLCA with it is a borrowing Cohort. Main 2026-10-27; backports pr-17798 (0.20) and pr-17851 (0.19) are pending the next patch ([fair-sharing: Nominal claim is evaluated at the AlmostLCA with each target (pr-13307, fixes #9466)](fair-sharing.md#nominal-claim-is-evaluated-at-the-almostlca-with-each-target-pr-13307-fixes-9466)).
- **Log messages (pr-17746, main; backports pr-17835 / pr-17839 pending the next patch)**: `Preemption succeeded` became `Preemption target search succeeded`, and `All preemption strategies failed` became `Preemption target search found no suitable targets`. Both are now at V(5) instead of V(6), because the search also runs in simulations. The per-Workload record `Workload requires preemption, but there are no candidate workloads allowed for preemption` moved from V(2) to V(3), and the scheduler's `preempted` key became `preemptionTargets` ([debugging-guide: Step 4: Check Kueue manager logs](debugging-guide.md#step-4-check-kueue-manager-logs)).

## Target selection sizes the preemptor from the assignment (v0.20, cherry-picked to 0.19/0.18)

Entry points: the scheduler calls `Preemptor.GetPreemptionStrategyIterator` and then `GetTargetsWithStrategy`, which runs the internal `getTargets` loop. The old public `Preemptor.GetTargets` (left only for tests after #16000) was removed by pr-16537 (backport pr-16594 to 0.20). Each `PreemptionStrategy` carries its candidate iterator, `allowBorrowing`, the shared `preemptionCtx`, and an optional `verify` callback that runs after fill-back (used by fair sharing)[^pr-16537][^pkg-scheduler-preemption-preemption.go]. The shared candidate-ordering helpers moved from package `pkg/scheduler/preemption/common` to `pkg/scheduler/preemption/policy` (pure rename for the revive `package-naming` lint, pr-16619; backports pr-16803/0.20, pr-16804/0.19).

`getTargets` decides how many victims are needed by asking `workloadFits` (quota **and**, for TAS, topology) after removing candidates one by one, then `fillBackWorkloads` re-adds any victim that turned out unnecessary. The amount it must fit is `workloadUsage.Quota.Assigned = assignment.TotalRequestsFor(wl)`. pr-16167 (fixes issue-16142; backports pr-16200, pr-16201) changed that request to be built from the **assignment being admitted**, not the raw Workload spec: it uses the *assigned PodSet counts* (so partially admitted Workloads and workload-slice replacements are sized by what will actually be admitted) and **includes `pods`** when the ClusterQueue has quota for `pods`. A Workload that already holds a reservation may already carry `pods` in its requests, so it is not added twice. Symptom before the fix: too few (or the wrong) victims for pods-bound or partially-admitted elastic Workloads. `TotalRequestsFor` is used only by preemption target selection. PodSets missing from the assignment or from the replaced slice are now logged at V(1) instead of silently skipped (pr-16290).

The `frsNeedPreemption` set (flavor/resources whose assignment mode is `Preempt`) restricts candidates to Workloads actually using those flavor-resources (`classical.WorkloadUsesResources`).

## Classical preemption reuses a per-cycle candidate ordering (`ClassicalPreemptionCandidateOrderCache`)

**Problem (issue-16338).** Every preemptor and every flavor probe built the full classical candidate list and ran `slices.SortFunc` over it, although within one scheduling cycle a ClusterQueue's candidates sort the same way each time and usually only a few are consumed. Flame graphs at scale showed sorting as the hotspot[^issue-16338].

**Mechanism (pr-16340).** With the gate on, `NewCandidateIterator` returns a `cacheCandidateIterator` instead of the flat sorted list[^pkg-scheduler-preemption-classical-candidate_generator.go]:

- `Snapshot.CandidateOrder()` lazily creates a `CandidateOrderCache` scoped to the **snapshot (one cycle)**. Per ClusterQueue it stores the CQ's workloads sorted by the preemption `CandidatesOrdering`, their key set, and the length of the evicted prefix (evicted workloads must sort first; found with `sort.Search`). One entry is shared by all preemptors: the preemptor-dependent inputs of the ordering are equal for any two workloads of the same CQ, so they do not change the intra-CQ order[^pkg-cache-scheduler-candidate_order_cache.go].
- Reuse rule (`matches`): an entry is valid while the CQ's current workloads are a **subset** of the cached keys. Inside one cycle the scheduler only removes and restores existing snapshot workloads, never adds keys or replaces values, so a subset can reuse the original order. Missing entries are built concurrently with `Warm` (`parallelize.Until`).
- Candidates are produced lazily by a k-way merge over per-CQ buckets in **6 fixed segments**, consumed in order: evicted hierarchy, evicted priority, evicted same-queue, then the same three for non-evicted workloads. You pay only for the candidates actually consumed[^pkg-scheduler-preemption-classical-cache_candidate_generator.go].
- Ordering and semantics are meant to match the old iterator; maintainers preferred this approach over the pruning approach in #14610 for that reason[^pr-16340]. Fair-sharing preemption is not covered.

Benchmark from the issue (pure reclaim, 20 ClusterQueues in two child Cohorts, up to 10,000 Workloads, run with the extended performance scheduler from pr-16463): v0.20-rc.1 managed 18 to 36 scheduling ops/s, the cache raised it to 104 to 117 ops/s[^issue-16338].

**Gate.** `ClassicalPreemptionCandidateOrderCache`: on **main** it is registered **Beta, default on, at 0.21**. The backports pr-17296 (release-0.20) and pr-17295 (release-0.19), merged 2026-10-16 (after v0.20.2 / v0.19.9) and shipped in **v0.20.3 / v0.19.10**, register it as **Alpha, default off**[^pkg-features-kube_features.go][^pr-17295][^pr-17296][^pr-16340]. Turning the gate off restores the old sort-per-preemptor iterator.

## `TryNextFlavor` with ghost quota falls back to preemption (issue-10824)

The scenario: a ClusterQueue with several TAS flavors and `flavorFungibility.whenCanPreempt: TryNextFlavor`. The Workload needs preemption on flavor 1, so the assigner moves to flavor 2, which has free nominal quota but no reachable topology capacity (for example a cordoned node, "ghost quota"). TAS placement on flavor 2 fails, and nothing re-entered the flavor search to retry flavor 1 with preemption, so the Workload stayed Pending with `topology "<t>" doesn't allow to fit any of N pod(s)` while preemptable lower-priority Workloads kept running on flavor 1[^issue-10824].

It is fixed by the set-based flavor tracking of pr-16766: flavor 2 is recorded in `FlavorScanState.TriedFlavors`, so a later cycle skips it and the assigner falls back to `Preempt` mode on flavor 1, preempting the lower-priority Workload there ([scheduler-internals: Flavor scan progress across cycles (`FlavorScanState`)](scheduler-internals.md#flavor-scan-progress-across-cycles-flavorscanstate)). This needs `FlavorFungibilityPreserveScanProgress` (Beta, on, v0.20). pr-17081 (main; backports pr-17394/0.20 and pr-17403/0.19, all merged 2026-10-19, release note NONE) only adds coverage: flavorassigner unit cases and an integration test that cordons the second flavor's node and expects preemption plus admission on the first flavor. The behaviour itself shipped with pr-16766's backports in v0.20.2 (#17070) and v0.19.9 (#17072)[^pr-17081][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. TAS details are on [topology-aware-scheduling](topology-aware-scheduling.md).

## Configurable preemptions (Alpha, v0.20)

A ClusterQueue that references a cluster-scoped `PreemptionConfig` (annotation `kueue.x-k8s.io/preemption-config-name`, gate `ConfigurablePreemptions`) gets extra fallback candidates after the classical or fair-sharing candidates are exhausted, with new eviction reason `ConfigurablePreemption`. Details on [configurable-preemptions](configurable-preemptions.md).

## Fixed: classical preemption within a borrowing ClusterQueue (#16060)

**Correction (2026-10-21)**: this was listed as an open limitation. issue-16049 is now closed by #16060 (main, merged 2026-10-09). Backports: release-0.20 pr-17010, **shipped in v0.20.2**; release-0.19 pr-17016 (merged 2026-10-14; the first attempt pr-17009 was closed), **shipped in v0.19.9**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^pr-17016].

The symptom: with `withinClusterQueue: LowerPriority`, `reclaimWithinCohort: Any` and `borrowWithinCohort.policy: Never`, a high-priority Workload in a CQ that would need to **borrow** never preempted a lower-priority Workload of its *own* CQ, because `fitsResourceQuota` only simulated preemption when the request fit nominal quota, the hierarchy allowed reclaim, or `canPreemptWhileBorrowing()` was true; otherwise it returned `NoFit`[^issue-16049].

Now `fitsResourceQuota` has a last branch: if `withinClusterQueue` is set and not `Never` (`canPreemptWithinClusterQueue()`), it runs `oracle.SimulatePreemption`; if that finds candidates the flavor gets `Preempt` mode, otherwise it stays `NoFit` "so the Workload doesn't hold capacity in the cohort". The user docs now list a third eligibility condition: "`withinClusterQueue` preemption is enabled and there are preemption candidates in the same ClusterQueue"[^pkg-scheduler-flavorassigner-flavorassigner.go][^pr-17010]. Release note: "Scheduling: Fixed a bug where a Workload that needed to borrow quota could not preempt Workloads in its own ClusterQueue, even when withinClusterQueue allowed preemption."

## Preemption-gated Workloads report `PreemptionGated` (pr-16627)

When a Workload is in `Preempt` mode but its preemption gate is closed (MultiKueue orchestrated preemption, [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md)), `requeueAndUpdate` used to overwrite its `updated` flag with the result of `SetBlockedOnPreemptionGatesCondition`; once `BlockedOnPreemptionGates` was already set, the `QuotaReserved` and `status.resourceRequests` changes in the same patch were dropped. Fixing that exposed a status loop, because the scheduler wrote reason `AdmissionGated`, which the workload controller rewrites to `PendingEvaluation`. Now the flag is only set when the gate condition changes, and the `QuotaReserved=False` reason is **`PreemptionGated`**, which the workload controller preserves. Shipped v0.20.1 (pr-16699) and v0.19.8 (pr-16761)[^pr-16627][^CHANGELOG-CHANGELOG-0.20.md].

## A rejected AdmissionCheck during eviction now deactivates

An AdmissionCheck flipping to `Rejected` while an eviction is in flight used to be dropped silently, leaving `Admitted=True` next to a `Rejected` check. See [admission-check: A `Rejected` check during an in-flight eviction](admission-check.md#a-rejected-check-during-an-in-flight-eviction) ([PR #14309](https://github.com/kubernetes-sigs/kueue/pull/14309)).

## v0.21 main fixes and additions

- **Second-pass preemptor quota.** A Workload needing a second pass already holds quota counted in the snapshot; it is now sized at zero added quota so only the topology fit decides (details in [topology-aware-scheduling](topology-aware-scheduling.md))[^pr-18598] (fixes [issue #18597](https://github.com/kubernetes-sigs/kueue/issues/18597)).
- **Delayed preemption after a priority-boost change.** With `PriorityBoost`, an external controller edits the `kueue.x-k8s.io/priority-boost` annotation to offset priority without touching Pod priority. For WorkloadPriorityClass-backed Workloads this re-evaluated pending Workloads, but for Kubernetes `PriorityClass`-backed ones it did not, so a lowered boost that made an admitted Workload preemptable waited for an unrelated event. Boost annotation changes on PriorityClass-backed Workloads now trigger re-evaluation; Pod priority changes are still ignored[^pr-18127]. Likewise class-less Workloads (no WorkloadPriorityClass) now trigger re-evaluation on `priority-boost` changes when the gate is on, while direct `spec.priority` and Pod PriorityClass changes keep their old behaviour; MultiKueue updates a class-less remote Workload's priority in place[^pr-17991].
- **Flavors without quota count as borrowed** in Fair Sharing, so such a CQ can be preempted by a peer reclaiming nominal quota (see [fair-sharing](fair-sharing.md))[^pr-18827].
- **Timed requeue** when `PreemptionConfig` filters exclude candidates only until a known time: see [configurable-preemptions](configurable-preemptions.md)[^pr-18271].

## Deleted preemption targets count as preempted (pr-19268, cherry-picks pr-19801 / pr-19802)

`IssuePreemptions` evicts each target in turn. If a target is deleted while Kueue is evicting it, `Evict` returns NotFound (`workloads.kueue.x-k8s.io "mid" not found`). That used to be reported as `Failed doing preemption` and cancelled the evictions of the **other** targets. A new `targetDeleted` helper in the NotFound branch after `Evict` now counts the deleted target as preempted and continues. Backported to release-0.20 and release-0.19 (pr-19801, pr-19802); the 0.20 pick is a distilled change because release-0.20 has no partial preemption[^pr-19801][^pr-19802].

## Candidate merge uses a heap (pr-18505; picks pr-20793 / release-0.21, pr-20796 / release-0.20, merged 2026-12-09)

With the candidate-order cache enabled (`pkg/scheduler/preemption/classical/cache_candidate_generator.go`), Kueue makes the classical candidate list from a merge of the cached candidate lists of each ClusterQueue. The merge now uses a heap. Before, it scanned the head of each ClusterQueue again and again. The heap makes the target search faster when a Cohort has many ClusterQueues. The change is for performance only. The candidate order does not change[^pr-20793][^pr-20796]. The release note is the only description in the raw files. The raw files do not have the diff.

## Related pages

- [admission](admission.md) — preemption happens during the scheduling cycle.
- [cluster-queue](cluster-queue.md) — preemption policies live on the CQ.
- [cohort](cohort.md) — reclaim target.
- [fair-sharing](fair-sharing.md) — alternate ordering that interacts with preemption.
- [borrowing-and-lending](borrowing-and-lending.md) — borrowing is the precondition for reclaim.
- [configurable-preemptions](configurable-preemptions.md) — **[Alpha, v0.20]** cluster-scoped `PreemptionConfig` rules add fallback candidates.
- [preemption-cost](preemption-cost.md) — **[Alpha]** external controllers can boost a workload's effective priority via annotation.
- [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md) — **[Beta]** serializes preemption across MultiKueue worker clusters.

[^pkg-scheduler-preemption-preemption.go]: [`pkg/scheduler/preemption/preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/preemption.go)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^pr-16537]: [PR #16537](https://github.com/kubernetes-sigs/kueue/pull/16537)
[^issue-16338]: [issue #16338](https://github.com/kubernetes-sigs/kueue/issues/16338)
[^pkg-scheduler-preemption-classical-candidate_generator.go]: [`pkg/scheduler/preemption/classical/candidate_generator.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/classical/candidate_generator.go)
[^pkg-cache-scheduler-candidate_order_cache.go]: [`pkg/cache/scheduler/candidate_order_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/candidate_order_cache.go)
[^pkg-scheduler-preemption-classical-cache_candidate_generator.go]: [`pkg/scheduler/preemption/classical/cache_candidate_generator.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/classical/cache_candidate_generator.go)
[^pr-16340]: [PR #16340](https://github.com/kubernetes-sigs/kueue/pull/16340)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-17295]: [PR #17295](https://github.com/kubernetes-sigs/kueue/pull/17295)
[^pr-17296]: [PR #17296](https://github.com/kubernetes-sigs/kueue/pull/17296)
[^issue-10824]: [issue #10824](https://github.com/kubernetes-sigs/kueue/issues/10824)
[^pr-17081]: [PR #17081](https://github.com/kubernetes-sigs/kueue/pull/17081)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17016]: [PR #17016](https://github.com/kubernetes-sigs/kueue/pull/17016)
[^issue-16049]: [issue #16049](https://github.com/kubernetes-sigs/kueue/issues/16049)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/flavorassigner/flavorassigner.go)
[^pr-17010]: [PR #17010](https://github.com/kubernetes-sigs/kueue/pull/17010)
[^pr-16627]: [PR #16627](https://github.com/kubernetes-sigs/kueue/pull/16627)
[^pr-18598]: [PR #18598](https://github.com/kubernetes-sigs/kueue/pull/18598)
[^pr-18127]: [PR #18127](https://github.com/kubernetes-sigs/kueue/pull/18127)
[^pr-17991]: [PR #17991](https://github.com/kubernetes-sigs/kueue/pull/17991)
[^pr-18827]: [PR #18827](https://github.com/kubernetes-sigs/kueue/pull/18827)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
[^pr-19801]: [PR #19801](https://github.com/kubernetes-sigs/kueue/pull/19801)
[^pr-19802]: [PR #19802](https://github.com/kubernetes-sigs/kueue/pull/19802)
[^pr-20793]: [PR #20793](https://github.com/kubernetes-sigs/kueue/pull/20793)
[^pr-20796]: [PR #20796](https://github.com/kubernetes-sigs/kueue/pull/20796)
