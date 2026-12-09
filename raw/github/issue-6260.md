---
kind: issue
number: 6260
title: "Optimize 2 phase scheduling approach to 1 phase"
url: "https://github.com/kubernetes-sigs/kueue/issues/6260"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-07-29T21:27:40Z
updated: 2025-12-27T17:30:51Z
closed: 2025-12-27T17:30:50Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: ["ichekrygin", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6260: Optimize 2 phase scheduling approach to 1 phase

## Description

**What would you like to be cleaned**:
@ichekrygin proposal:
```
In the current two-phase approach: for-all-candidates(nominate) followed by for-all-candidates(process),
In the proposed one-phase inline approach: for-each-candidate(nominate + schedule)
```

**Why is this needed**: reduces runtime complexity which is important to ramp up throughput of scheduling. 

**Context**: No, really, you actually do need to catch up on this thread https://github.com/kubernetes-sigs/kueue/issues/6143#issuecomment-3114656497

## Timeline

- 2025-07-29T21:27:41Z · @amy labels: added `kind/cleanup`

### 2025-07-29T21:28:18Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6260#issuecomment-3134132436)

> https://github.com/kubernetes-sigs/kueue/issues/6143#issuecomment-3133810305
> @ichekrygin 
> I believe the number of operations per scheduling cycle is the same in both models:
> 
> In the current two-phase approach: for-all-candidates(nominate) followed by for-all-candidates(process),
> In the proposed one-phase inline approach: for-each-candidate(nominate + schedule)
> Similarly, the time required to preempt an individual workload should remain unchanged between the two.
> 
> The key difference is in execution flow,
> In the one-phase model, we eliminate preemption target collisions by performing flavor assignment, preemption evaluation, and scheduling inline, per workload. This removes the need to track or deduplicate preemption targets across workloads and avoids retrying skipped workloads in a subsequent scheduling cycle.
> 
> While the cost per workload for flavor assignment and preemption evaluation is the same, the difference lies in how those evaluations are sequenced and isolated, which could result in a runtime complexity reduction in some cases.

Ah its clicking! Going to restate what you've already said @ichekrygin, but do you mean this?

```
Today:
schedule()
- get heads
- snapshot
- nominate() // find admissible workloads from heads, in my approach need to remove list of preemption targets within snapshot to prevent overlap within nominate. 
- process() // process all admissible heads, simulate preemption again, check "fitness" after previous workload was admitted
```

```
@ichekrygin proposal:
schedule()
- get heads
- snapshot
- foreach head:
  - check admissibility
  - if admissible, admit()
  - update snapshot with preempted & admitted workloads
    - probably need to track admissions to block them from being preempted within the same schedule(). 
      Perhaps this doesn't matter, depending on how workload heads are sorted. (ie, subsequent heads probably 
      wouldn't preempt the current head within a single schedule())
```

If my understanding is correct... I think here's what I'll do:
- implement what I proposed first in https://github.com/kubernetes-sigs/kueue/issues/6143 because it doesn't branch off too much from existing implementation
- interested to also take a stab at @ichekrygin your proposal as a follow up. I'm sure the concern is that any large divergence from existing implementation would need a lot of guidance/consideration for testing. By doing both, I can make sure I have a fix, and something to revert back to with the 1 phase approach.

cc/ @mimowo @tenzen-y

- 2025-07-29T21:28:30Z · @amy referenced in issue [#6143](https://github.com/kubernetes-sigs/kueue/issues/6143)
- 2025-07-30T16:15:04Z · @amy changed the title from "Refactor 2 phase scheduling approach to 1 phase"
- 2025-10-28T17:10:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6260#issuecomment-3457572233)
- 2025-10-28T17:10:06Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-27T17:10:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6260#issuecomment-3586823457)
- 2025-11-27T17:10:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-27T17:30:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6260#issuecomment-3694112645)
- 2025-12-27T17:30:50Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-27T17:30:51Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6260#issuecomment-3694112697)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
