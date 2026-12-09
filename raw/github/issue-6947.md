---
kind: issue
number: 6947
title: "Inadmissible Workload Blocks ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/6947"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-09-22T13:41:23Z
updated: 2025-09-23T07:32:28Z
closed: 2025-09-23T07:32:27Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["amy", "gabesaba", "ichekrygin"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6947: Inadmissible Workload Blocks ClusterQueue

## Description

**What happened**:
Consider the following structure:
- Cohort
  - ClusterQueueA(Nominal=3, ReclaimWithinCohort=any, QueueingStrategy=BestEffortFifo)
  - ClusterQueueB(Nominal=0)

Submit the following workloads, in order:
- workload(1) -> ClusterQueueB
- workload(4) -> ClusterQueueA
- workload(3) -> ClusterQueueA

Workload(3) yields to Workload(4) for a single cycle, triggering preemption of Workload(1). However, the next cycle we try to schedule Workload(4) and Workload(1). This cycle repeats, resulting in Workload(1) being preempted indefinitely, and even worse, Workload(3) failing to schedule.

**What you expected to happen**:
Workload(3) should schedule after reclaming quota, despite pathological Workload(4)

**How to reproduce it (as minimally and precisely as possible)**:
See integration test: https://github.com/kubernetes-sigs/kueue/commit/6883dcca570536fe3c506b2fae6e4a565144891a

**Anything else we need to know?**:

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`): v0.14.0-rc.0-5-g6883dcca5 (main at commit efc4a1bc10eacdd8a86129ccae34eadf3dd75424)

## Timeline

- 2025-09-22T13:41:25Z · @gabesaba labels: added `kind/bug`

### 2025-09-22T13:47:25Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6947#issuecomment-3319152251)

Two paths worth considering:

1) exponential backoff workloads which failed to schedule for certain reasons e.g. `NoFit` assigned by FlavorAssigner, as in the case of Workload(4) in this issue
2) exponential backoff for preempted workloads (related to https://github.com/kubernetes-sigs/kueue/issues/6861, if we wanted to have a mechanism to stop preemption loops/frequent preemptions)

### 2025-09-22T16:03:16Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6947#issuecomment-3319921200)

It looks like this could be related to: https://github.com/kubernetes-sigs/kueue/issues/6929

### 2025-09-22T16:12:42Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6947#issuecomment-3319966515)

If its the same, I prefer to close this one to continue the discussion on https://github.com/kubernetes-sigs/kueue/issues/6929

Just in case its there's some nuanced difference. I dont like exponential backoff bc it introduces the possibility that during the backoff a lower priority workload could slip in while the head is backing off, violating CQ priority ordering.

This could mean that p1 inadmissible blocks p2 admissible forever / a really long time. For which... maybe there's a way to provide metrics insight on when a head is blocking admissible candidates. (Thinking about the algorithm though, this seems really hard.)

### 2025-09-23T07:32:22Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6947#issuecomment-3322767967)

Yes, it is the same. Will close in favor of #6929 

/close

- 2025-09-23T07:32:27Z · @k8s-ci-robot closed this (completed)
- 2025-09-23T07:32:28Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6947#issuecomment-3322768249)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
