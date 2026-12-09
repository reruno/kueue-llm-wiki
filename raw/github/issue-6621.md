---
kind: issue
number: 6621
title: "[Discussion] fairshare dws value issues"
url: "https://github.com/kubernetes-sigs/kueue/issues/6621"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-08-20T00:00:36Z
updated: 2026-01-14T09:32:03Z
closed: 2026-01-14T09:32:03Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "gabesaba", "PBundyra"]
mentioned: ["gabesaba", "pajakd", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6621: [Discussion] fairshare dws value issues

## Description

**What would you like to be cleaned**:
With this fix #6617...
```
	return max(1, int(dws)) // rounds all fractional dws values up to 1
```

...its opened up a lot of new considerations we should discuss. (Totally understand that this is an initial fix to stop the fairsharing reclamation bug). Let's use this issue to consider a longer term solution:

For a large enough cohort these could be equivalent for fairsharing tournaments:
- borrowing 4, weight 1 | borrowing 100, weight 99
- borrowing 4, weight 1 | borrowing 4, weight 99

How fairshare workload ordering happens today:
```
// candidatesOrdering criteria:
// 0. Workloads already marked for preemption first.
// 1. Workloads from other ClusterQueues in the cohort before the ones in the
// same ClusterQueue as the preemptor.
// 2. Workloads with lower priority first.
// 3. Workloads admitted more recently first. ⭐️ this one deserves discussion
func CandidatesOrdering(
```

Problem 1: For dws values that fall in the same int bucket, what is the tiebreaker? 
- The primary tiebreaker that's relevant to discuss here is timestamp
- Is this enough considering the scenarios above? (maybe it is)
- If its not enough, should CQ weight somehow be intermingled with timestamp for ordering?

Problem 2: How "similar" is similar for dws value precision bucketing? 
- float vs. int probably doesn't matter much, bc we could shift weights
- we should probably use `10K` instead of `1K` for these to accommodate large weights/cohorts:
```
ratio := b * 1000 / lr
dws := drs * 1000 / node.fairWeight().MilliValue()
```
---
Primarily using this github issue to track this discussion. We'll probably need to break this out into other issues if we decide these problems are worth pursuing. 

cc/ @pajakd @tenzen-y @PBundyra @gabesaba

## Timeline

- 2025-08-20T00:00:37Z · @amy labels: added `kind/cleanup`

### 2025-08-20T10:52:48Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6621#issuecomment-3205575723)

Related https://github.com/kubernetes-sigs/kueue/issues/4247

- 2025-09-13T00:13:38Z · @amy referenced in issue [#6774](https://github.com/kubernetes-sigs/kueue/issues/6774)

### 2025-09-15T11:49:19Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6621#issuecomment-3291767635)

For the sake of clarity and completeness, there are two algorithms to order candidates for FS:
1) For preemption there is the one you mentioned which is used to order workloads within a single CQ
2) For ordering workloads that  come from different CQs to determine which one should be handled first within a single scheduling cycle: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/fair_sharing_iterator.go#L167-L188
The criteria there are:
```
1. DRF
2. Priority
3. Timestamp
```

Regrading problems you mentioned:

Ad. 1 I like your proposal with falling back to CQ's weight a lot. Only after the weights are the same I would fall back to to timestamps.

Ad. 2 Please see my proposal here: https://github.com/kubernetes-sigs/kueue/issues/6774#issuecomment-3291706679

- 2025-09-15T20:07:40Z · @amy referenced in PR [#6846](https://github.com/kubernetes-sigs/kueue/pull/6846)
- 2025-12-14T12:14:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6621#issuecomment-3650845268)
- 2025-12-14T12:14:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-13T12:59:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6621#issuecomment-3744216457)
- 2026-01-13T12:59:44Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-14T09:32:03Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6621#issuecomment-3748623800)

I think that the concerns are addressed in https://github.com/kubernetes-sigs/kueue/pull/6925

- 2026-01-14T09:32:03Z · @gabesaba closed this (completed)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
