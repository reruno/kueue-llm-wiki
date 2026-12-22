---
type: Concept
title: Preemption
description: "How Kueue evicts admitted Workloads to free quota for a pending Workload: the preemption policies of a ClusterQueue, the candidate selection and ordering of the classical and Fair Sharing algorithms, and the eviction of the targets."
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/candidate_order_cache.go
  - id: pkg-scheduler-preemption-classical-cache_candidate_generator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/cache_candidate_generator.go
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go
  - id: pkg-scheduler-preemption-classical-candidate_generator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/candidate_generator.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pr-19801
    resource: https://github.com/kubernetes-sigs/kueue/pull/19801
  - id: pr-19802
    resource: https://github.com/kubernetes-sigs/kueue/pull/19802
  - id: pr-20793
    resource: https://github.com/kubernetes-sigs/kueue/pull/20793
  - id: pr-20796
    resource: https://github.com/kubernetes-sigs/kueue/pull/20796
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pkg-scheduler-preemption-policy-preemption_policy.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/preemption_policy.go
  - id: pkg-scheduler-preemption-preemption_oracle.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption_oracle.go
  - id: pkg-scheduler-preemption-policy-ordering.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/ordering.go
  - id: pkg-scheduler-preemption-classical_strategy.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical_strategy.go
  - id: pkg-scheduler-preemption-classical-hierarchical_preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/hierarchical_preemption.go
  - id: pkg-scheduler-preemption-fair_strategy.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go
  - id: pr-19177
    resource: https://github.com/kubernetes-sigs/kueue/pull/19177
  - id: pkg-workload-evict.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go
  - id: issue-19016
    resource: https://github.com/kubernetes-sigs/kueue/issues/19016
  - id: pr-19182
    resource: https://github.com/kubernetes-sigs/kueue/pull/19182
  - id: pkg-scheduler-preemption-classical-candidate_generator.go-afs-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/classical/candidate_generator.go#L117-L227
  - id: issue-19064
    resource: https://github.com/kubernetes-sigs/kueue/issues/19064
  - id: pr-19068
    resource: https://github.com/kubernetes-sigs/kueue/pull/19068
  - id: pkg-cache-scheduler-snapshot.go-inactive-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L381-L600
  - id: pr-21026
    resource: https://github.com/kubernetes-sigs/kueue/pull/21026
  - id: pr-21048
    resource: https://github.com/kubernetes-sigs/kueue/pull/21048
  - id: pr-20982
    resource: https://github.com/kubernetes-sigs/kueue/pull/20982
  - id: pr-21051
    resource: https://github.com/kubernetes-sigs/kueue/pull/21051
  - id: pkg-scheduler-preemption-partial_preemption.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/partial_preemption.go#L73-L82
  - id: pkg-workload-partial_preemption.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workload/partial_preemption.go#L124-L132
  - id: pkg-scheduler-preemption-fairsharing-ordering.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/fairsharing/ordering.go#L201-L318
  - id: pr-19658
    resource: https://github.com/kubernetes-sigs/kueue/pull/19658
  - id: issue-10131
    resource: https://github.com/kubernetes-sigs/kueue/issues/10131
  - id: pr-10210
    resource: https://github.com/kubernetes-sigs/kueue/pull/10210
  - id: pr-10211
    resource: https://github.com/kubernetes-sigs/kueue/pull/10211
  - id: pkg-scheduler-flavorassigner-flavorassigner.go-modes-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L180-L222
  - id: pkg-scheduler-assignment-was-was_planner.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go#L178-L195
  - id: pkg-scheduler-preemption-fair_strategy.go-second-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/fair_strategy.go#L361-L404
  - id: pkg-scheduler-scheduler.go-priority-sorting-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1462-L1523
  - id: CHANGELOG-CHANGELOG-0.20.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-workload-partial_preemption.go-mk-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/partial_preemption.go#L44-L80
  - id: issue-21414
    resource: https://github.com/kubernetes-sigs/kueue/issues/21414
  - id: pr-21421
    resource: https://github.com/kubernetes-sigs/kueue/pull/21421
  - id: issue-19971
    resource: https://github.com/kubernetes-sigs/kueue/issues/19971
  - id: pkg-scheduler-preemption-classical_strategy.go-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/classical_strategy.go#L60-L86
  - id: pr-20498
    resource: https://github.com/kubernetes-sigs/kueue/pull/20498
  - id: issue-11480
    resource: https://github.com/kubernetes-sigs/kueue/issues/11480
  - id: pr-11502
    resource: https://github.com/kubernetes-sigs/kueue/pull/11502
  - id: pkg-scheduler-scheduler.go-admit-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L1316-L1394
  - id: pkg-scheduler-preemption-preemption.go-expectations-8b79
    resource: https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/preemption.go#L527-L607
generated: { by: kueue-llm-wiki/claude, at: "2026-12-22T09:34:14Z" }
x-code-commit: "8b7997538b68123f0039f339fb33c8833a6cfacb"
---

# Preemption

## The three triggers

Before Kueue gave each trigger its own reason in condition messages and metrics, all preemptions had the same generic message. This made diagnosis difficult ([issue #1874](https://github.com/kubernetes-sigs/kueue/issues/1874)). The three triggers of classical preemption are:

1. **Within ClusterQueue.** A higher-priority Workload arrives. Kueue evicts a lower-priority admitted Workload in the same ClusterQueue. Policy: `spec.preemption.withinClusterQueue`.
2. **Reclaim within Cohort.** ClusterQueue A lent quota to ClusterQueue B. A new Workload in A needs that nominal quota back. Kueue evicts a Workload in B. Policy: `spec.preemption.reclaimWithinCohort`.
3. **Preemption while borrowing.** A Workload in A must borrow to fit. Kueue evicts a lower-priority Workload of another ClusterQueue that is above its nominal quota, if the candidate priority is at or below `maxPriorityThreshold`. Policy: `spec.preemption.borrowWithinCohort`. A `LowerPriorityBorrowersOnly` policy was proposed to protect nominal-quota Workloads ([issue #10171](https://github.com/kubernetes-sigs/kueue/issues/10171)). Its PR #10211 was closed without a merge. A docs change (PR #10210) closed the issue.[^pr-10211][^pr-10210] The API has only `Never` and `LowerPriority`[^apis-kueue-v1beta2-clusterqueue_types.go].

Fair Sharing and configurable preemptions add two more reasons. The table gives all five reasons of the `Preempted` condition[^apis-kueue-v1beta2-workload_types.go]:

| Reason | Set when | Code |
|---|---|---|
| `InClusterQueue` | The target is in the ClusterQueue of the preemptor. | [`workload_types.go:1185`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1185) |
| `InCohortReclamation` | Classical: the preemptor reclaims quota of its subtree, or it does not borrow after the preemption. Fair Sharing: the preemptor has a nominal claim against the target. | [`workload_types.go:1189`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1189) |
| `InCohortFairSharing` | Fair Sharing: the target passes a fair sharing strategy. | [`workload_types.go:1193`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1193) |
| `InCohortReclaimWhileBorrowing` | Classical: the preemptor borrows after the preemption, under `borrowWithinCohort`. | [`workload_types.go:1197`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1197) |
| `ConfigurablePreemption` | A `PreemptionConfig` rule selected the target ([configurable-preemptions](configurable-preemptions.md)). | [`workload_types.go:1202`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1202) |

## The preemption policies of a ClusterQueue

`spec.preemption` (`ClusterQueuePreemption`) has three fields[^apis-kueue-v1beta2-clusterqueue_types.go]:

| Field | Values | Default | Which candidates it controls |
|---|---|---|---|
| `withinClusterQueue` | `Never`, `LowerPriority`, `LowerOrNewerEqualPriority` | `Never` | Workloads in the ClusterQueue of the preemptor. |
| `reclaimWithinCohort` | `Never`, `LowerPriority`, `Any` | `Never` | Workloads in other ClusterQueues of the Cohort tree that use more than their nominal quota. |
| `borrowWithinCohort.policy` | `Never`, `LowerPriority` | `Never` | Classical preemption only. Lets a preemptor that borrows after admission preempt in other ClusterQueues. `maxPriorityThreshold` limits the candidates. |

[`SatisfiesPreemptionPolicy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/preemption_policy.go#L27) applies a policy to one candidate. It compares effective priorities: `spec.priority` plus `spec.priorityBoost` when the `PriorityBoost` gate is on ([preemption-cost](preemption-cost.md))[^pkg-scheduler-preemption-policy-preemption_policy.go]:

- `LowerPriority`: the candidate has a lower effective priority than the preemptor.
- `LowerOrNewerEqualPriority`: as `LowerPriority`, or the two priorities are equal and the queue-order timestamp of the preemptor is earlier.
- `Any`: all candidates pass.
- `Never`: no candidate passes. The callers skip the scope before they call the function.

The API says that `borrowWithinCohort` is only for classical preemption, not for Fair Sharing. The Fair Sharing algorithm does not read it[^apis-kueue-v1beta2-clusterqueue_types.go].

### When the flavor assigner asks for preemption

The flavor assigner calls preemption only when a flavor-resource has no free quota. [`fitsResourceQuota`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go#L1333) runs [`PreemptionOracle.SimulatePreemption`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption_oracle.go#L43) if one of these conditions is true[^pkg-scheduler-flavorassigner-flavorassigner.go]:

1. The request fits in the nominal quota of the ClusterQueue.
2. A subtree of the Cohort tree that contains the ClusterQueue fits the request (`FindHeightOfLowestSubtreeThatFits`).
3. `canPreemptWhileBorrowing()` is true: `borrowWithinCohort` is not `Never`, or Fair Sharing is on and `reclaimWithinCohort` is not `Never`, or the ClusterQueue references a `PreemptionConfig`.
4. `withinClusterQueue` is not `Never` and the oracle finds candidates in the same ClusterQueue (#16060, see below).

The oracle runs the full target search for one flavor-resource on the snapshot. It returns `Preempt` if a target is in the preemptor ClusterQueue, `Reclaim` if all targets are in other ClusterQueues, or `NoCandidates`[^pkg-scheduler-preemption-preemption_oracle.go].

## Candidate selection and ordering

### The flow

```mermaid
flowchart TD
  FA["FlavorAssigner.fitsResourceQuota"] -->|"no free quota"| OR["PreemptionOracle.SimulatePreemption<br/>one flavor-resource"]
  OR -->|"NoCandidates"| NF["noPreemptionCandidates: mode Preempt, lowest rank<br/>(NoFit in the withinClusterQueue-only branch)"]
  OR -->|"Preempt or Reclaim"| PM["preempt or reclaim: mode Preempt"]
  PM --> IT["Preemptor.GetPreemptionStrategyIterator"]
  IT -->|"Configuration has fairSharing"| FS["fairPreemptionStrategy"]
  IT -->|"no fairSharing"| CL["classicalPreemptionStrategy"]
  FS --> GT["getTargets: one strategy at a time"]
  CL --> GT
  GT --> RM["remove the next candidate from the snapshot"]
  RM --> FIT{"workloadFits?<br/>quota and TAS"}
  FIT -->|"no"| RM
  FIT -->|"yes"| FB["fillBackWorkloads"]
  FB --> VER{"verify passes?"}
  VER -->|"no"| NEXT["try the next strategy"]
  NEXT --> GT
  VER -->|"yes"| IP["Scheduler calls IssuePreemptions"]
```

`fromPreemptionPossibility` maps the oracle result to a mode of the flavor assigner. `NoCandidates` becomes `noPreemptionCandidates`, and `flavorAssignmentMode` turns it into the assignment mode `Preempt`, like `preempt` and `reclaim`. The flavor assigner ranks `noPreemptionCandidates` below `preempt` and `reclaim`. Only the last `withinClusterQueue` branch of `fitsResourceQuota` returns `NoFit` when the oracle finds no candidates[^pkg-scheduler-flavorassigner-flavorassigner.go-modes-a3b8].

The planner in `pkg/scheduler/assignment/native/native.go` calls [`GetPreemptionStrategyIterator`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L307) and [`GetTargetsWithStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L337). The planner in `pkg/scheduler/assignment/was/was_planner.go` calls only `GetPreemptionStrategyIterator`. It gives the candidates of each strategy to its Pod simulator, and then calls `PreemptionStrategy.GetTargets`[^pkg-scheduler-assignment-was-was_planner.go-a3b8]. The iterator selects the algorithm at [`preemption.go:319`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L319): Fair Sharing if the Kueue `Configuration` has a `fairSharing` section, else classical[^pkg-scheduler-preemption-preemption.go].

### Steps that both algorithms share

1. [`buildContext`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L341) sizes the preemptor from the assignment (`TotalRequestsFor`). It sets `frsNeedPreemption` to the flavor-resources in `Preempt` mode ([`flavorResourcesNeedPreemption`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L803)). A Workload in a second pass adds zero quota ([`quotaToAdd`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L427)).
2. A candidate must use at least one flavor-resource of `frsNeedPreemption` (`classical.WorkloadUsesResources`).
3. Each strategy yields its candidates lazily. `policy.YieldFromSnapshot` removes each candidate from the snapshot before the caller sees it.
4. [`searchTargets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L685) takes candidates until [`workloadFits`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L882) is true. `workloadQuotaFits` checks the available quota, and also that the preemptor does not borrow when the strategy forbids borrowing. `workloadTopologyFits` checks the TAS placement.
5. [`fillBackWorkloads`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L741) adds the targets back in reverse order, from the second-to-last target. It keeps a target out only if the preemptor does not fit without that eviction.
6. If the strategy has a `verify` function (Fair Sharing), it checks the final target set. If the check fails, `getTargets` tries the next strategy. The first accepted strategy wins ([`getTargets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L673)).
7. With the Alpha `PartialPreemption` gate (off, since 0.21), a `partialPlan` first tries to shrink opted-in elastic victims to `partialPreemption.minRetainedCount` before it evicts a victim (`pkg/scheduler/preemption/partial_preemption.go`). The floor is not `PodSet.minCount`, which is the floor of partial admission[^pkg-features-kube_features.go][^pkg-scheduler-preemption-partial_preemption.go-a3b8][^pkg-workload-partial_preemption.go-a3b8].

### Candidate order (`CandidatesOrdering`)

[`policy.CandidatesOrdering`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/ordering.go#L42) sorts candidates. The first candidate in the order is the first to preempt[^pkg-scheduler-preemption-policy-ordering.go]:

1. Workloads that Kueue already evicts (`Evicted` condition).
2. Workloads in other ClusterQueues before Workloads in the preemptor ClusterQueue.
3. With Admission Fair Sharing, and only between two Workloads of the same ClusterQueue and different LocalQueues: the higher LocalQueue usage first ([admission-fair-sharing](admission-fair-sharing.md)).
4. The lower effective priority first.
5. The more recent quota reservation first (`QuotaReserved` transition time; "now" if the condition is not true).
6. The Workload UID, for a deterministic order.

### Classical algorithm

[`classicalPreemptionStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical_strategy.go#L41) uses three groups of candidates[^pkg-scheduler-preemption-classical_strategy.go][^pkg-scheduler-preemption-classical-hierarchical_preemption.go]:

1. **Hierarchy candidates.** The preemptor has a hierarchical advantage over them.
2. **Priority candidates.** Candidates in other ClusterQueues without a hierarchical advantage.
3. **Same-queue candidates.** Candidates in the preemptor ClusterQueue, if `withinClusterQueue` is not `Never`.

**Hierarchical advantage.** [`collectCandidatesForHierarchicalReclaim`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/hierarchical_preemption.go#L230) walks from the preemptor ClusterQueue to the root. At each Cohort, it collects the ClusterQueues of that subtree that are above nominal quota in `frsNeedPreemption`. It skips subtrees that are within nominal quota and the subtree that it visited before. The preemptor has the advantage when its request fits in the quota of its own ClusterQueue, or of a lower subtree on the path (`QuantitiesFitInQuota`). After the walk finds such a subtree, the advantage stays true for all higher levels. The step runs only if the ClusterQueue has a parent and `reclaimWithinCohort` is not `Never`.

[`classifyPreemptionVariant`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/hierarchical_preemption.go#L81) gives each candidate a variant. It first applies `withinClusterQueue` (same ClusterQueue) or `reclaimWithinCohort` (other ClusterQueues). A candidate that fails the policy is `Never`:

| Variant | Condition | Reason |
|---|---|---|
| `WithinCQ` | The candidate is in the preemptor ClusterQueue. | `InClusterQueue` |
| `HiearchicalReclaim` | The preemptor has a hierarchical advantage. | `InCohortReclamation` |
| `ReclaimWithoutBorrowing` | `borrowWithinCohort` is `Never`, or the candidate priority is not lower than the preemptor priority, or it is above `maxPriorityThreshold`. | `InCohortReclamation` |
| `ReclaimWhileBorrowing` | All other candidates in other ClusterQueues. | `InCohortReclaimWhileBorrowing` |

A `ReclaimWithoutBorrowing` candidate is valid only in an attempt that does not let the preemptor borrow. [`isAboveBorrowingThreshold`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/hierarchical_preemption.go#L115) has the threshold rule.

**Order of the candidates.** [`newCandidateIterator`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/candidate_generator.go#L112) sorts each group with `CandidatesOrdering`. It then puts them in six segments: evicted hierarchy, evicted priority, evicted same-queue, then the same three groups for Workloads that are not evicted. With the `ClassicalPreemptionCandidateOrderCache` gate (Beta, on, since 0.21), the cache iterator gives the same order (see below)[^pkg-scheduler-preemption-classical-candidate_generator.go].

**Order with Admission Fair Sharing (pr-19182, fixes issue-19016).** With AFS, `CandidatesOrdering` compares LocalQueue usage only for two Workloads of the same ClusterQueue. Across ClusterQueues it compares priority. Thus, it is not a transitive order, and one flat sort of a mixed group gave victims that changed with the input order. The issue measured victims `a` 52 times and `c` 8 times in 60 runs with the cache gate off[^issue-19016]. Now, with AFS, the uncached iterator sorts each group per ClusterQueue (`sortPerClusterQueue`). It sorts the candidates of each ClusterQueue with `CandidatesOrdering`. Then it merges the ClusterQueues: at each step it takes the head that comes first in `CandidatesOrdering`. The ClusterQueue name breaks a tie between two heads. Thus, the LocalQueue usage order stays inside each ClusterQueue, and the result does not depend on map iteration order. All comparisons use one `now` timestamp. For the borrowing pass, the iterator also builds a second order (`borrowCandidates`) without the `ReclaimWithoutBorrowing` candidates, so that an ineligible head does not hide the next candidate of its ClusterQueue during the merge. It builds this order only when such a candidate is present. Without AFS, the iterator uses a plain sort[^pr-19182][^pkg-scheduler-preemption-classical-candidate_generator.go-afs-a3b8]. The cache iterator (`ClassicalPreemptionCandidateOrderCache`) already gave a stable order in the issue (`c` 60 of 60 runs)[^issue-19016]. The fair-sharing counterpart of this fix is in [admission-fair-sharing](admission-fair-sharing.md). Backports: PR #20982 (release-0.21) and PR #21051 (release-0.20)[^pr-20982][^pr-21051].

**Validity check during the walk.** [`candidateIsValid`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/candidate_generator.go#L170) runs for each candidate after the earlier removals. It drops a candidate of another ClusterQueue if that ClusterQueue, or a Cohort between it and the lowest common ancestor, is now within nominal quota. Same-queue candidates are always valid.

**Borrowing attempts.** The strategy yields one or two `PreemptionStrategy` values, one for each `allowBorrowing` value. The order is at [`classical_strategy.go:77`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/classical_strategy.go#L77-L86):[^pkg-scheduler-preemption-classical_strategy.go-8b79]

1. Only `true`: if no candidate comes from other ClusterQueues.
2. `false`, then `true`: if `borrowWithinCohort` is `Never`, there is no hierarchy candidate, and the preemptor ClusterQueue is below nominal quota in a resource of `frsNeedPreemption`.
3. `true`, then `false`: in all other cases. This includes a preemptor ClusterQueue that is at or above its nominal quota.

The third case is a fix of [PR #20498](https://github.com/kubernetes-sigs/kueue/pull/20498), which closed issue #19971.[^pr-20498] Before it, a `borrowWithinCohort: Never` ClusterQueue at or above nominal quota got only the `true` attempt. The `true` attempt skips `ReclaimWithoutBorrowing` candidates of other ClusterQueues. Thus, the search missed a plan that needs a same-queue preemption plus a reclaim from a borrowing peer. Example from the issue: ClusterQueue A (4 CPU nominal, 4 used by priority 0) and B (nominal lowered from 8 to 4, 8 used). A new 4-CPU Workload of priority 10 in A got no targets, but the eviction of A's Workload and one of B's Workloads makes it fit without borrowing.[^issue-19971] The final quota check (`workloadQuotaFits` with the attempt's `allowBorrowing`) still rejects a plan that needs borrowing in the `false` attempt.

With `ConfigurablePreemptions`, each attempt appends the candidates of the `PreemptionConfig` after the classical candidates.

### Fair Sharing algorithm

[`fairPreemptionStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go#L61) always lets the preemptor borrow. The steps are[^pkg-scheduler-preemption-fair_strategy.go]:

1. [`findCandidates`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L845) collects the Workloads of the preemptor ClusterQueue that pass `withinClusterQueue`. It also collects the Workloads that pass `reclaimWithinCohort` in each ClusterQueue of the Cohort tree that borrows on a flavor-resource of `frsNeedPreemption` (`cqIsBorrowing`).
2. It sorts the candidates by ClusterQueue, then with `CandidatesOrdering` (pr-18838).
3. It adds the usage of the preemptor to the snapshot, so that the shares include the admission.
4. `TargetClusterQueueOrdering` selects the ClusterQueue with the highest share, from the root down. See [fair-sharing](fair-sharing.md#how-fair-sharing-preemption-selects-targets).
5. For each selected ClusterQueue, [`iterateWithFirstFsStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go#L291) does one of these:
   - If it is the preemptor ClusterQueue, it yields the next Workload with reason `InClusterQueue`, without a share check.
   - If the preemptor has a nominal claim against the target (`FairSharingPreemptWithinNominal`), it yields the next Workload with reason `InCohortReclamation`.
   - Else it tests the first strategy on each Workload. It yields the first Workload that passes with reason `InCohortFairSharing`, and selects the ClusterQueue again. Workloads that fail go to a retry list.
6. With `FairSharingReevaluatePreemptionCandidates` (Beta, on, since 0.21), the first strategy runs again on the retry list if a target came from the preemptor ClusterQueue.
7. If two strategies are configured, [`iterateWithSecondFsStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go#L363) tests `LessThanInitialShare` on the retry list. The whole-eviction search takes at most one Workload for each ClusterQueue. In the shrink pass of the Alpha `PartialPreemption` gate, the step can select the same ClusterQueue again[^pkg-scheduler-preemption-fair_strategy.go-second-a3b8].
8. With `ConfigurablePreemptions`, the `PreemptionConfig` candidates come last.
9. After fill-back, [`verifyFairSharingTargets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go#L217) checks each target against the final state (`FairSharingVerifyFinalTargets`, Beta, on).
10. If the check rejects the targets, `FairSharingPreemptWithinClusterQueueFallback` (Beta, on, since 0.21) runs the same search on the candidates of the preemptor ClusterQueue only. It runs only if the eviction of all of those candidates frees enough quota.

The default strategies are `[LessThanOrEqualToFinalShare, LessThanInitialShare]` ([`parseStrategies`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L760)). The strategies and the share math are on [fair-sharing](fair-sharing.md).

### Issuing the preemptions

The scheduler calls [`IssuePreemptions`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L513) at [`pkg/scheduler/scheduler.go:871`](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L871). It evicts up to 8 targets in parallel (`parallelPreemptions`). It skips a target that Kueue already evicts, and a target with an unobserved earlier preemption in `preemptionExpectations`. For each other target, it calls `workload.Evict` with reason `Preempted` and sets the `Preempted` condition with the target reason. It records a `Preempted` event on the target and a `PreemptedWorkload` event on the preemptor, with the base priority, the boost and the effective priority of both. It reports the preemption metric with the target reason[^pkg-scheduler-preemption-preemption.go].

For TAS, preemption must free a topology domain, not only quota. This is more constrained ([issue #10497](https://github.com/kubernetes-sigs/kueue/issues/10497): TAS preemption can select too few candidates to free a domain). See [topology-aware-scheduling](topology-aware-scheduling.md).

## What eviction looks like on the victim

An evicted Workload:

1. Gets `status.conditions.Evicted=True` with reason `Preempted`, plus a separate `Preempted=True` condition whose reason identifies the trigger (`InClusterQueue`, `InCohortReclamation`, `InCohortFairSharing`, `InCohortReclaimWhileBorrowing`, or `ConfigurablePreemption`); both carry the same message.[^pkg-scheduler-preemption-preemption.go][^apis-kueue-v1beta2-workload_types.go]
2. Has `status.admission` cleared.
3. Integration controller re-suspends the underlying job; Pods are deleted.
4. Quota is released.
5. The Workload gets `Requeued=True` at once, with the reason `Preempted`, and goes back to its queue without backoff. `IsRequeuedOnEviction` is true only for the eviction reasons `Preempted` and node failures.[^pkg-workload-evict.go] Backoff (`status.requeueState`) and deactivation after too many evictions apply only to evictions by `PodsReadyTimeout` or by an AdmissionCheck `Retry` ([issue #2174](https://github.com/kubernetes-sigs/kueue/issues/2174)).

## Priority-sorting-within-cohort vs fair-share

Fair Sharing selects the victim ClusterQueue by DRS first. Thus, a higher-DRS ClusterQueue gives a victim before a lower-DRS one, whatever the priorities. Before [PR #19658](https://github.com/kubernetes-sigs/kueue/pull/19658), a tie between child Cohorts on the highest DRS went to the Cohort that came last in an unordered set. With hierarchical Cohorts, this gave non-deterministic preemption that ignored priority ([issue #10131](https://github.com/kubernetes-sigs/kueue/issues/10131))[^issue-10131]. Now `nextTarget` collects all ClusterQueues and Cohorts that tie on the highest DRS. `bestTargetOf` enters each tied Cohort and picks the target whose next candidate comes first in `CandidatesOrdering`. A Cohort wins an exact tie with a ClusterQueue[^pr-19658][^pkg-scheduler-preemption-fairsharing-ordering.go-a3b8].

The `PrioritySortingWithinCohort` gate (Beta, on, since 0.6) orders the classical scheduling heads by effective priority after the non-borrowing heads. It does not change the preemption algorithm[^pkg-scheduler-scheduler.go-priority-sorting-a3b8]. In the past, `PrioritySortingWithinCohort=false` together with `borrowWithinCohort` could cause an infinite preemption loop ([issue #2821](https://github.com/kubernetes-sigs/kueue/issues/2821), closed by PR #2807).

## Overadmission

Preemption accounting must stay consistent with quota: if a CQ's quota is reduced while workloads are admitted, Kueue cannot retroactively evict them — they "overadmit" until they finish ([issue #2678](https://github.com/kubernetes-sigs/kueue/issues/2678) — overadmission after deleting resource from a borrowing CQ). Similarly, unexpected preemption between CQs in a cohort is usually an accounting edge case ([issue #3210](https://github.com/kubernetes-sigs/kueue/issues/3210)).

## The `preemptionExpectations` store

After the scheduler issues preemptions for a workload it records the targets in an in-memory `preemptionExpectations` map and will not re-issue the same preemption until it observes the eviction (this is the "Preemption already issued, waiting for observation" behaviour). Because admission is *asynchronous*, an admitted workload that was never removed from `preemptionExpectations` could wedge a whole ClusterQueue: the eviction of a lower-priority victim gets overwritten by a lagging Server-Side-Apply admission patch (which omits the `Evicted` condition), so the preemptor waits forever (head-of-line blocking) or, alternatively, the goroutine admits an already-evicted workload with no quota check (oversubscription). [Issue #11480](https://github.com/kubernetes-sigs/kueue/issues/11480) reports both scenarios. Only scenario 1 (the stuck preemption) was observed in production. The author reproduced scenario 2 (the oversubscription), but did not trace it closely.[^issue-11480]

[PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502) fixed scenario 1. Manual cherry-picks: [PR #11648](https://github.com/kubernetes-sigs/kueue/pull/11648)/0.17 and [PR #11647](https://github.com/kubernetes-sigs/kueue/pull/11647)/0.16, shipped in v0.17.4 / v0.16.9.[^pr-11502] PR #11502 does not fix scenario 2. On main, the first-pass admission write still uses a loose apply with a retry on conflict. Thus, the API server does not reject an admission write that lands after an eviction. The wiki maintainer reproduced scenario 2 in a local envtest at an older commit. No test at the current commit confirms it.[^pkg-scheduler-scheduler.go-admit-8b79]

The fix clears the preemption expectation of a Workload when its admission patch (the quota reservation) returns no error. It does not wait for the `Admitted` condition. With AdmissionChecks, the clear thus comes before `Admitted`. If the patch returns an error, the expectation stays, also when the API server committed the patch (for example, a timeout).[^pkg-scheduler-scheduler.go-admit-8b79] `IssuePreemptions` also clears the expectation when the target is already evicted, when the eviction write fails, and when the target has no quota reservation.[^pkg-scheduler-preemption-preemption.go-expectations-8b79] Full mechanics on [scheduler-internals: Admitted workloads must leave `preemptionExpectations`](scheduler-internals.md#admitted-workloads-must-leave-preemptionexpectations).

## Preemptor tracking on the ClusterQueue

A ClusterQueue records the Workload that most recently issued preemption as its `preemptorWorkload`, together with the `.metadata.generation` at which it was evaluated. `cq.IsPreemptor(wl)` requires a **strict generation match**, so a Workload that has since been modified stops being the tracked preemptor. Under the Alpha `PrioritizePreemptorWorkloads` gate this drives iterator ordering and lets the preemptor lock freed quota — and its TAS topology domains — into the cycle snapshot while it waits for staggered evictions. Full mechanism in [scheduler-internals: Preemptor prioritization](scheduler-internals.md#preemptor-prioritization) ([PR #13797](https://github.com/kubernetes-sigs/kueue/pull/13797)).

## Fair-sharing preemption changes

See [fair-sharing](fair-sharing.md) for: the `AlmostLCA` correction to how the two strategies are described, the `+Inf` dominant-resource-share tournament skip, the `FairSharingReevaluatePreemptionCandidates` re-run (Alpha/off in 0.20; Beta/on at 0.21 on main since pr-17285), and these loop fixes:

- **Correction (2026-10-21)**: this page said the fair-sharing infinite preemption loop [issue #14543](https://github.com/kubernetes-sigs/kueue/issues/14543) "remains open". It is fixed by pr-16343 (gate `FairSharingVerifyFinalTargets`, Beta/on; shipped v0.20.1 and v0.19.8): after fill-back, every cross-CQ target must still satisfy a fair-sharing strategy against the final simulated state, otherwise the target set is discarded ([fair-sharing: Final-target verification stops the "own-workload" preemption loop (`FairSharingVerifyFinalTargets`)](fair-sharing.md#final-target-verification-stops-the-own-workload-preemption-loop-fairsharingverifyfinaltargets)).
- pr-16738 (fixes issue-16665 and issue-16666) prunes candidate ClusterQueues/Cohorts that do not borrow the **contested** flavor-resources, along the path to the LCA with the preemptor ([fair-sharing: Candidate ClusterQueues are pruned by the *contested* flavor-resources (pr-16738)](fair-sharing.md#candidate-clusterqueues-are-pruned-by-the-contested-flavor-resources-pr-16738)).
- **Update (2026-10-21)**: issue-17022 (a loop caused by `FairSharingPreemptWithinNominal` and the admission tournament disagreeing on "within nominal") is fixed by pr-17034: the nominal-first shortcut now requires the preemptor CQ not to borrow **any** requested flavor-resource, not only the contested ones (`queueWithinNominalInRequestedResources`). Backports pr-17349 (0.20) and pr-17390 (0.19) merged after v0.20.2 / v0.19.9 and shipped in **v0.20.3 / v0.19.10** ([fair-sharing: Fixed: preemption loop from partial borrowing (issue-17022, pr-17034)](fair-sharing.md#fixed-preemption-loop-from-partial-borrowing-issue-17022-pr-17034)).
- **Update (2026-10-28)**: pr-13307 (fixes #9466) moves that within-nominal check from the preemptor CQ to the preemptor's `AlmostLCA` with **each** target. A Cohort's own nominal quota now gives its descendants a claim against outside borrowers. A CQ within its own nominal quota no longer preempts, without a DRS check, a target whose AlmostLCA with it is a borrowing Cohort. Main 2026-10-27; backports pr-17798 (0.20) and pr-17851 (0.19) shipped in v0.20.4 and v0.19.11[^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8] ([fair-sharing: Nominal claim is evaluated at the AlmostLCA with each target (pr-13307, fixes #9466)](fair-sharing.md#nominal-claim-is-evaluated-at-the-almostlca-with-each-target-pr-13307-fixes-9466)).
- **Log messages (pr-17746, main; backports pr-17835 / pr-17839 shipped in v0.20.4 / v0.19.11)**: `Preemption succeeded` became `Preemption target search succeeded`, and `All preemption strategies failed` became `Preemption target search found no suitable targets`. Both are now at V(5) instead of V(6), because the search also runs in simulations. The per-Workload record `Workload requires preemption, but there are no candidate workloads allowed for preemption` moved from V(2) to V(3), and the scheduler's `preempted` key became `preemptionTargets` ([debugging-guide: Step 4: Check Kueue manager logs](debugging-guide.md#step-4-check-kueue-manager-logs)).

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
- **Delayed preemption after a priority-boost change.** Note: since pr-19177 (main, v0.21) the boost is the `spec.priorityBoost` field, and Kueue does not read the annotation. The text below describes the fixes as they shipped with the annotation[^pr-19177]. With `PriorityBoost`, an external controller edits the `kueue.x-k8s.io/priority-boost` annotation to offset priority without touching Pod priority. For WorkloadPriorityClass-backed Workloads this re-evaluated pending Workloads, but for Kubernetes `PriorityClass`-backed ones it did not, so a lowered boost that made an admitted Workload preemptable waited for an unrelated event. Boost annotation changes on PriorityClass-backed Workloads now trigger re-evaluation; Pod priority changes are still ignored[^pr-18127]. Likewise class-less Workloads (no WorkloadPriorityClass) now trigger re-evaluation on `priority-boost` changes when the gate is on, while direct `spec.priority` and Pod PriorityClass changes keep their old behaviour; MultiKueue updates a class-less remote Workload's priority in place[^pr-17991].
- **Flavors without quota count as borrowed** in Fair Sharing, so such a CQ can be preempted by a peer reclaiming nominal quota (see [fair-sharing](fair-sharing.md))[^pr-18827].
- **Timed requeue** when `PreemptionConfig` filters exclude candidates only until a known time: see [configurable-preemptions](configurable-preemptions.md)[^pr-18271].

## Known limitation: partial preemption can shrink the manager copy of a MultiKueue Workload (issue-21414)

`workload.PartialPreemptionPodSet` returns no shrinkable PodSet for a Workload that has the MultiKueue origin label (`isMultiKueueWorker`). Only the copy on a worker cluster has that label. The manager copy of a dispatched Workload has `status.clusterName`, but no origin label. Thus, on the manager, the `PartialPreemption` gate (Alpha, off) can shrink such a victim. The manager then releases quota, but the worker keeps all of its Pods[^pkg-workload-partial_preemption.go-mk-354e][^issue-21414][^pr-21421]. PR #21421 proposes to treat a Workload with `status.clusterName` as a worker Workload too, so that both copies are evicted whole[^pr-21421].

## Deleted preemption targets count as preempted (pr-19268, cherry-picks pr-19801 / pr-19802)

`IssuePreemptions` evicts each target in turn. If a target is deleted while Kueue is evicting it, `Evict` returns NotFound (`workloads.kueue.x-k8s.io "mid" not found`). That used to be reported as `Failed doing preemption` and cancelled the evictions of the **other** targets. A new `targetDeleted` helper in the NotFound branch after `Evict` now counts the deleted target as preempted and continues. Backported to release-0.20 and release-0.19 (pr-19801, pr-19802); the 0.20 pick is a distilled change because release-0.20 has no partial preemption[^pr-19801][^pr-19802].

## Candidate merge uses a heap (pr-18505; picks pr-20793 / release-0.21, pr-20796 / release-0.20, merged 2026-12-09)

With the candidate-order cache enabled (`pkg/scheduler/preemption/classical/cache_candidate_generator.go`), Kueue makes the classical candidate list from a merge of the cached candidate lists of each ClusterQueue. The merge now uses a heap. Before, it scanned the head of each ClusterQueue again and again. The heap makes the target search faster when a Cohort has many ClusterQueues. The change is for performance only. The candidate order does not change[^pr-20793][^pr-20796]. The release note is the only description in the raw files. The raw files do not have the diff.

## An inactive ClusterQueue keeps its borrowed quota reclaimable (pr-19068, fixes issue-19064)

A ClusterQueue with `stopPolicy: Hold`, or a deleted ClusterQueue that its finalizer still holds, is not active. Before the fix, `Cache.Snapshot` left such a ClusterQueue out of the snapshot tree, but the Cohort usage still counted its admitted Workloads. Preemption looks for victims only in the ClusterQueues of the tree. Thus, a lender with `reclaimWithinCohort: Any` stayed pending with `insufficient unused quota`, and the borrowing Workloads kept running[^issue-19064].

Now `recordInactiveClusterQueues` still puts each inactive ClusterQueue in `InactiveClusterQueueSets`, so it admits nothing. But it returns the ClusterQueues whose reason is `inactiveCQReasonNotActive`, and `snapshotActiveClusterQueues` keeps them in the tree. Thus, the lender can preempt their Workloads to reclaim its nominal quota. `skipInactiveCQReason` checks `NotActive` last, because a ClusterQueue in a Cohort cycle is also not active, and a cycle or unsynced TAS usage must still remove the ClusterQueue from the tree[^pr-19068][^pkg-cache-scheduler-snapshot.go-inactive-a3b8]. The PR also covers a ClusterQueue that is not active because its ResourceFlavor was deleted[^pr-19068]. Backports: PR #21026 (release-0.21) and PR #21048 (release-0.20)[^pr-21026][^pr-21048].

The `stopPolicy` doc text "Admitted workloads will run to completion" means that a stop does not evict the Workloads. It does not protect the quota that they borrow from preemption[^issue-19064].

## Related pages

- [admission](admission.md) — preemption happens during the scheduling cycle.
- [cluster-queue](cluster-queue.md) — preemption policies live on the CQ.
- [cohort](cohort.md) — reclaim target.
- [fair-sharing](fair-sharing.md) — alternate ordering that interacts with preemption.
- [borrowing-and-lending](borrowing-and-lending.md) — borrowing is the precondition for reclaim.
- [configurable-preemptions](configurable-preemptions.md) — **[Alpha, v0.20]** cluster-scoped `PreemptionConfig` rules add fallback candidates.
- [preemption-cost](preemption-cost.md) — **[Alpha]** an external controller sets `spec.priorityBoost` to change the effective priority of a Workload.
- [multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md) — **[Beta]** serializes preemption across MultiKueue worker clusters.

[^pkg-scheduler-preemption-preemption.go]: [`pkg/scheduler/preemption/preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go)
[^pr-16537]: [PR #16537](https://github.com/kubernetes-sigs/kueue/pull/16537)
[^issue-16338]: [issue #16338](https://github.com/kubernetes-sigs/kueue/issues/16338)
[^pkg-scheduler-preemption-classical-candidate_generator.go]: [`pkg/scheduler/preemption/classical/candidate_generator.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/candidate_generator.go)
[^pkg-cache-scheduler-candidate_order_cache.go]: [`pkg/cache/scheduler/candidate_order_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/candidate_order_cache.go)
[^pkg-scheduler-preemption-classical-cache_candidate_generator.go]: [`pkg/scheduler/preemption/classical/cache_candidate_generator.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/cache_candidate_generator.go)
[^pr-16340]: [PR #16340](https://github.com/kubernetes-sigs/kueue/pull/16340)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pr-17295]: [PR #17295](https://github.com/kubernetes-sigs/kueue/pull/17295)
[^pr-17296]: [PR #17296](https://github.com/kubernetes-sigs/kueue/pull/17296)
[^issue-10824]: [issue #10824](https://github.com/kubernetes-sigs/kueue/issues/10824)
[^pr-17081]: [PR #17081](https://github.com/kubernetes-sigs/kueue/pull/17081)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17016]: [PR #17016](https://github.com/kubernetes-sigs/kueue/pull/17016)
[^issue-16049]: [issue #16049](https://github.com/kubernetes-sigs/kueue/issues/16049)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go)
[^pr-17010]: [PR #17010](https://github.com/kubernetes-sigs/kueue/pull/17010)
[^pr-16627]: [PR #16627](https://github.com/kubernetes-sigs/kueue/pull/16627)
[^pr-18598]: [PR #18598](https://github.com/kubernetes-sigs/kueue/pull/18598)
[^pr-18127]: [PR #18127](https://github.com/kubernetes-sigs/kueue/pull/18127)
[^pr-17991]: [PR #17991](https://github.com/kubernetes-sigs/kueue/pull/17991)
[^pr-18827]: [PR #18827](https://github.com/kubernetes-sigs/kueue/pull/18827)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
[^pr-19801]: [PR #19801](https://github.com/kubernetes-sigs/kueue/pull/19801)
[^pkg-workload-partial_preemption.go-mk-354e]: [`pkg/workload/partial_preemption.go#L44-L80`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/workload/partial_preemption.go#L44-L80)
[^issue-21414]: [Issue #21414](https://github.com/kubernetes-sigs/kueue/issues/21414)
[^issue-19971]: [Issue #19971](https://github.com/kubernetes-sigs/kueue/issues/19971)
[^pkg-scheduler-preemption-classical_strategy.go-8b79]: [`pkg/scheduler/preemption/classical_strategy.go` L60-L86](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/classical_strategy.go#L60-L86)
[^pr-20498]: [PR #20498](https://github.com/kubernetes-sigs/kueue/pull/20498)
[^issue-11480]: [Issue #11480](https://github.com/kubernetes-sigs/kueue/issues/11480)
[^pr-11502]: [PR #11502](https://github.com/kubernetes-sigs/kueue/pull/11502)
[^pkg-scheduler-scheduler.go-admit-8b79]: [`pkg/scheduler/scheduler.go` L1316-L1394](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/scheduler.go#L1316-L1394)
[^pkg-scheduler-preemption-preemption.go-expectations-8b79]: [`pkg/scheduler/preemption/preemption.go` L527-L607](https://github.com/kubernetes-sigs/kueue/blob/8b7997538b68123f0039f339fb33c8833a6cfacb/pkg/scheduler/preemption/preemption.go#L527-L607)
[^pr-21421]: [PR #21421](https://github.com/kubernetes-sigs/kueue/pull/21421)
[^pr-19802]: [PR #19802](https://github.com/kubernetes-sigs/kueue/pull/19802)
[^pr-20793]: [PR #20793](https://github.com/kubernetes-sigs/kueue/pull/20793)
[^pr-20796]: [PR #20796](https://github.com/kubernetes-sigs/kueue/pull/20796)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go)
[^pkg-scheduler-preemption-policy-preemption_policy.go]: [`pkg/scheduler/preemption/policy/preemption_policy.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/preemption_policy.go)
[^pkg-scheduler-preemption-preemption_oracle.go]: [`pkg/scheduler/preemption/preemption_oracle.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption_oracle.go)
[^pkg-scheduler-preemption-policy-ordering.go]: [`pkg/scheduler/preemption/policy/ordering.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/policy/ordering.go)
[^pkg-scheduler-preemption-classical_strategy.go]: [`pkg/scheduler/preemption/classical_strategy.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical_strategy.go)
[^pkg-scheduler-preemption-classical-hierarchical_preemption.go]: [`pkg/scheduler/preemption/classical/hierarchical_preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical/hierarchical_preemption.go)
[^pkg-scheduler-preemption-fair_strategy.go]: [`pkg/scheduler/preemption/fair_strategy.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go)
[^pr-19177]: [PR #19177](https://github.com/kubernetes-sigs/kueue/pull/19177)
[^pkg-workload-evict.go]: [`pkg/workload/evict.go:233`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go#L233)
[^issue-19016]: [Issue #19016](https://github.com/kubernetes-sigs/kueue/issues/19016)
[^pr-19182]: [PR #19182](https://github.com/kubernetes-sigs/kueue/pull/19182)
[^pkg-scheduler-preemption-classical-candidate_generator.go-afs-a3b8]: [`pkg/scheduler/preemption/classical/candidate_generator.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/classical/candidate_generator.go#L117-L227)
[^issue-19064]: [Issue #19064](https://github.com/kubernetes-sigs/kueue/issues/19064)
[^pr-19068]: [PR #19068](https://github.com/kubernetes-sigs/kueue/pull/19068)
[^pkg-cache-scheduler-snapshot.go-inactive-a3b8]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/snapshot.go#L381-L600)
[^pr-21026]: [PR #21026](https://github.com/kubernetes-sigs/kueue/pull/21026)
[^pr-21048]: [PR #21048](https://github.com/kubernetes-sigs/kueue/pull/21048)
[^pr-20982]: [PR #20982](https://github.com/kubernetes-sigs/kueue/pull/20982)
[^pr-21051]: [PR #21051](https://github.com/kubernetes-sigs/kueue/pull/21051)
[^pkg-scheduler-preemption-partial_preemption.go-a3b8]: [`pkg/scheduler/preemption/partial_preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/partial_preemption.go#L73-L82)
[^pkg-workload-partial_preemption.go-a3b8]: [`pkg/workload/partial_preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/workload/partial_preemption.go#L124-L132)
[^pkg-scheduler-preemption-fairsharing-ordering.go-a3b8]: [`pkg/scheduler/preemption/fairsharing/ordering.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/fairsharing/ordering.go#L201-L318)
[^pr-19658]: [PR #19658](https://github.com/kubernetes-sigs/kueue/pull/19658)
[^issue-10131]: [Issue #10131](https://github.com/kubernetes-sigs/kueue/issues/10131)
[^pr-10210]: [PR #10210](https://github.com/kubernetes-sigs/kueue/pull/10210)
[^pr-10211]: [PR #10211](https://github.com/kubernetes-sigs/kueue/pull/10211)
[^pkg-scheduler-flavorassigner-flavorassigner.go-modes-a3b8]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/flavorassigner/flavorassigner.go#L180-L222)
[^pkg-scheduler-assignment-was-was_planner.go-a3b8]: [`pkg/scheduler/assignment/was/was_planner.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/assignment/was/was_planner.go#L178-L195)
[^pkg-scheduler-preemption-fair_strategy.go-second-a3b8]: [`pkg/scheduler/preemption/fair_strategy.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/fair_strategy.go#L361-L404)
[^pkg-scheduler-scheduler.go-priority-sorting-a3b8]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1462-L1523)
[^CHANGELOG-CHANGELOG-0.20.md-a3b8]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md-a3b8]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md)
