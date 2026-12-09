---
kind: issue
number: 6488
title: "Optimize overlapping preemption problem"
url: "https://github.com/kubernetes-sigs/kueue/issues/6488"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-08-06T21:00:19Z
updated: 2026-01-04T17:55:15Z
closed: 2026-01-04T17:55:14Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["amy"]
participants: ["amy"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #6488: Optimize overlapping preemption problem

## Description

**What would you like to be added**:
Kueue stalls horizontally across CQs on preemption target overlap within a single `schedule()` invocation. I want to remove preemption targets from being considered by subsequent CQ heads within a single `schedule()` invocation.

**Why is this needed**:
Results in scheduling stalling and an unnecessarily large number of scheduling cycles. (overlapping preemption targets causes `schedule()` to skip the head from being considered for scheduling.)

Also, you could have this:
- pod fails to terminate
- CQ-A has that as a preemption target
- CQ-B also has that as a preemption target, so it skips within the `schedule()`
- We've seen issues where this failing pod termination affects multiple CQ heads instead of just the preemptor CQ. We should isolate this to just affecting the preemptor CQ head.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-06T21:00:20Z · @amy labels: added `kind/feature`
- 2025-08-06T21:00:40Z · @amy referenced in issue [#6143](https://github.com/kubernetes-sigs/kueue/issues/6143)

### 2025-08-06T21:48:52Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6488#issuecomment-3161730156)

/assign

- 2025-08-06T21:48:54Z · @k8s-ci-robot assigned @amy

### 2025-08-07T15:39:58Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6488#issuecomment-3164755648)

Implementation context:

https://github.com/kubernetes-sigs/kueue/issues/6143#issuecomment-3159958252
drop this block of code:
[kueue/pkg/scheduler/scheduler.go](https://github.com/kubernetes-sigs/kueue/blob/36928e70fc50238b5b10ea2ed9c6391bfd399542/pkg/scheduler/scheduler.go#L278-L283)

Lines 278 to 283 in [36928e7](https://github.com/kubernetes-sigs/kueue/commit/36928e70fc50238b5b10ea2ed9c6391bfd399542)

```
 // We skip multiple-preemptions per cohort if any of the targets are overlapping 
 if preemptedWorkloads.HasAny(e.preemptionTargets) { 
 	setSkipped(e, "Workload has overlapping preemption targets with another workload") 
 	skippedPreemptions[cq.Name]++ 
 	continue 
 } 
```
modify [fits()](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L443-L447) function to deduplicate the workloads so that we don't double subtract for the new & overlapping targets
call IssuePreemptions only for newPreemptionTargets (e.preemptionTargets - preemptionTargets)

-----
https://github.com/kubernetes-sigs/kueue/issues/6143#issuecomment-3138204472

change `for iterator.hasNext() {.. here...}`
```
preemptedWorkloads := make(preemption.PreemptedWorkloads)
for iterator.hasNext() {
  ...
  ...
  // Conflict detected, get new assignments
  preemptionTargets := getAssignments(snapshot, preemptedWorkloads)
  // getAssignments removes preemptedWorkloads from snapshot to get new preemption target
  // add new preemption targets to growing list of actually preemptedWorkloads
  ...
  ...
  // complete admission
}
```
- This way, the tournament order is preserved. 
- Potential issue from @mimowo "Potentially, even the previous "Fit" workload may cause the second workload to choose a different flavor" 
  - ❓I'm not quite following the implications of this for either: 
    1.) admissible workloads from nominate -> Do you mean that the admissibility is stale? (I think that's the case for current implementation too. So waiting for the next `schedule()` invocation should be okay? maybe?)
    2.) potentially affecting tournament state or results

- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-08-11T15:37:43Z · @amy referenced in PR [#6541](https://github.com/kubernetes-sigs/kueue/pull/6541)
- 2025-08-14T15:29:43Z · @amy referenced in issue [#6581](https://github.com/kubernetes-sigs/kueue/issues/6581)
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-11-05T16:34:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6488#issuecomment-3492214491)
- 2025-11-05T16:34:05Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-05T17:29:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6488#issuecomment-3617822646)
- 2025-12-05T17:29:31Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-04T17:55:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6488#issuecomment-3708291188)
- 2026-01-04T17:55:14Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6488#issuecomment-3708291242)
- 2026-01-04T17:55:14Z · @k8s-ci-robot closed this (not_planned)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
- 2026-07-28T05:55:13Z · @amy referenced in issue [#13320](https://github.com/kubernetes-sigs/kueue/issues/13320)
- 2026-07-31T06:30:44Z · @amy referenced in issue [#13695](https://github.com/kubernetes-sigs/kueue/issues/13695)
