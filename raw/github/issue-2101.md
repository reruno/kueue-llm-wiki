---
kind: issue
number: 2101
title: "Add priority to LocalQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2101"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2024-04-29T18:50:39Z
updated: 2024-05-01T11:26:45Z
closed: 2024-05-01T11:26:43Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["amy", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #2101: Add priority to LocalQueue

## Description

**What would you like to be added**:
We would like to add priority to LocalQueue.

**Why is this needed**:
We have a need to introduce 2 dimensions of priority/preemption. Here is an example:

- We have 2 types of workloads (A & B)
- A should always preempt B
- We also want ordering within A
- We have an indefinite number of workload types where we don't want to statically define say 4 priorities (Ex: A-high-priority, A-low-priority, B-high-priority, B-low-priority)
- So with the following submission order (Where A preempts all B): (A, workload priority 0) (B, 100) (A,100) (B,0) -> Queue order should be: (A,100) (A, 0) (B, 100) (B, 0)

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-29T18:50:39Z · @amy labels: added `kind/feature`

### 2024-05-01T11:26:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2101#issuecomment-2088314481)

This is duplicated with #752 
/close

- 2024-05-01T11:26:43Z · @k8s-ci-robot closed this (completed)
- 2024-05-01T11:26:44Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2101#issuecomment-2088314538)
