---
kind: issue
number: 4961
title: "[Fair Sharing] Preempting Nominal Quota when FairSharing Weight is 0"
url: "https://github.com/kubernetes-sigs/kueue/issues/4961"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-04-14T14:17:06Z
updated: 2025-05-06T09:43:03Z
closed: 2025-04-15T11:53:10Z
labels: ["kind/bug"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4962]
reactions: 0
comments: 2
---

# Issue #4961: [Fair Sharing] Preempting Nominal Quota when FairSharing Weight is 0

## Description

**What happened**:
When FairSharing weight=0, we even preempt even workloads using nominal quota

**What you expected to happen**:
Nominal quota workloads should be protected. Only borrowing should be immediately reclaimed/preempted

**How to reproduce it (as minimally and precisely as possible)**:
Create Queues/Cohorts of the following structure, with ReclaimWithinCohort=Any

- Root-Cohort
  - Best-Effort-Cohort(weight 0, nominal 1)
    - Best-Effort-Queue
  - High-Priority-Queue(weight 1, nominal 0)

Submit a workload to Best-Effort-Queue of size 1, then to High-Priority-Queue. Remark that high-priority-queue can preempt from best-effort, even when it is not borrowing. I'm not sure if this is also a problem in the flat case; this should also be tested:

- Root-Cohort
  - Best-Effort-Queue(weight 0, nominal 1)
  - High-Priority-Queue(weight 1, nominal 0)

- Kueue version: 0.11.3

## Timeline

- 2025-04-14T14:17:06Z · @gabesaba labels: added `kind/bug`

### 2025-04-14T14:29:26Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4961#issuecomment-2801908602)

/assign

- 2025-04-14T14:29:28Z · @k8s-ci-robot assigned @gabesaba
- 2025-04-14T14:47:02Z · @gabesaba referenced in PR [#4962](https://github.com/kubernetes-sigs/kueue/pull/4962)
- 2025-04-15T11:53:10Z · @k8s-ci-robot closed this (completed)

### 2025-05-06T09:43:02Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4961#issuecomment-2853918711)

Another consequence of this is that a Queue/Cohort with weight 0 is unable to reclaim its nominal quota. #4962 should fix this as well

- 2025-05-06T12:49:03Z · @gabesaba referenced in PR [#5171](https://github.com/kubernetes-sigs/kueue/pull/5171)
