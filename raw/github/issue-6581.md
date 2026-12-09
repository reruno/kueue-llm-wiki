---
kind: issue
number: 6581
title: "Consider allowing 1 preemption target to be attributed to multiple preemptors"
url: "https://github.com/kubernetes-sigs/kueue/issues/6581"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-08-14T15:29:42Z
updated: 2026-01-11T22:20:27Z
closed: 2026-01-11T22:20:26Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["amy"]
participants: ["amy"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6581: Consider allowing 1 preemption target to be attributed to multiple preemptors

## Description

**What would you like to be added**:
This is moreso an early idea what I'd like to explore down the line. We should consider allowing 1 preemption target to be attributed to multiple preemptors. 

So lets say you have this:

Schedule 1:
Borrow-CQ: borrows 8CPU from cohort
Preemptor-CQ1: has 4CPU nominal
Preemptor-CQ2: has 4CPU nominal

Schedule 2: 
Preemptor-CQ1: submits 4CPU 
Preemptor-CQ2: submits 4CPU
- Preemptor-CQ1 gets Requeue pending preemption of target. 
- Borrow-CQ: starts eviction/preemption
- Preemptor-CQ2 gets skipped despite being able to fit within the previous preemption target

Today, the second workload would be skipped despite being able to fit. To improve this logic, its more than just refreshing assignments on target overlap seen here:
- https://github.com/kubernetes-sigs/kueue/issues/6488
- https://github.com/kubernetes-sigs/kueue/pull/6541

This is because, once a workload is marked as a preemption target, the entire workload and its resources is removed from consideration by following heads.

It would involve changes probably in `preempted_workloads.go` where you track what portion of the preemption target gets claimed by the preemptor. And in next iterations within 1 `schedule` invocation, other preemptors can check if there's enough GPUs left to fit. 

Allowing multiple preemptors to set a single target within`entry{...preemptionTargets    []*preemption.Target}` is important especially in the case for pod workload type, because we need to requeue until eviction of the preemption target completes.

**Why is this needed**:
Optimization in scheduling algorithm. Generally... I feel like we shouldn't skip within 1 schedule invocation if something can clearly fit. Also theoretically... this behavior could cause overpreemption despite fit if 2 head workloads by happenstance target 2 different preemption targets. Despite the second workload being able to fit within the preemption target triggered by the first preemptor. 

**Completion requirements**:
Will fill this out later....

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-14T15:29:44Z · @amy labels: added `kind/feature`

### 2025-08-14T15:36:36Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6581#issuecomment-3188901110)

/assign

- 2025-08-14T15:36:39Z · @k8s-ci-robot assigned @amy
- 2025-08-17T06:48:18Z · @amy referenced in PR [#6541](https://github.com/kubernetes-sigs/kueue/pull/6541)
- 2025-11-12T21:50:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6581#issuecomment-3524066884)
- 2025-11-12T21:50:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-12T21:53:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6581#issuecomment-3648266500)
- 2025-12-12T21:53:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-11T22:20:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6581#issuecomment-3736097166)
- 2026-01-11T22:20:26Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-11T22:20:27Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6581#issuecomment-3736097328)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
- 2026-07-28T05:55:13Z · @amy referenced in issue [#13320](https://github.com/kubernetes-sigs/kueue/issues/13320)
- 2026-07-31T06:30:44Z · @amy referenced in issue [#13695](https://github.com/kubernetes-sigs/kueue/issues/13695)
