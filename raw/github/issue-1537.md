---
kind: issue
number: 1537
title: "respect Pod/Job  PriorityClass"
url: "https://github.com/kubernetes-sigs/kueue/issues/1537"
state: closed
state_reason: completed
author: "panpan0000"
author_association: MEMBER
created: 2024-01-02T08:05:29Z
updated: 2024-01-10T01:07:15Z
closed: 2024-01-10T01:07:14Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["panpan0000"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #1537: respect Pod/Job  PriorityClass

## Description

**What would you like to be added**:

Among a ClusterQueue, workloads may carry with different PriorityClass, but it doesn't help for preemption.

Assuming case below:
1. a big workload with lower priority has been admitted and running,
2. then another workload created, but insufficient  resource and hit clusterQueue quota
3. the new workload will be pending( not admitted) by Kueue
4. no chance for new workloads' pods generation, even with higher priorityClass, they can not preempt the old workload pods with in-tree kubernetes PriorityClass mechanism . 

For underlaying solution ,I guess it's similar with issue https://github.com/kubernetes-sigs/kueue/issues/1530
But I'm stating a exact use case here.

**Why is this needed**:

Priority Preemption inside a Queue. for example, inside one namespace/tenant, offline batching job should be lower priority than real-time serving job.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-02T08:05:29Z · @panpan0000 labels: added `kind/feature`

### 2024-01-10T01:07:14Z · @panpan0000 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1537#issuecomment-1884033072)

I found there is `priority` field for `Workload` CR , and it will derive from the pod priority and priorityClass.
so the workload will be prioritized in kueue perspective .
I will close this .

- 2024-01-10T01:07:15Z · @panpan0000 closed this (completed)
