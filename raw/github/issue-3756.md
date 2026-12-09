---
kind: issue
number: 3756
title: "TAS: optimize the algorithm to minimize fragmentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/3756"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-06T15:07:15Z
updated: 2025-02-14T11:02:23Z
closed: 2025-02-14T11:02:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4228]
reactions: 0
comments: 1
---

# Issue #3756: TAS: optimize the algorithm to minimize fragmentation

## Description

**What would you like to be added**:

In some cases there are low-hanging fruit optimizations to the algorithm. For example, if the workload requires 2GPU, and there are two nodes allowing to fit the workload, we currently choose the one with more space, say 4GPUs, which leaves us with 2 nodes each having 2 GPUs free - the capacity gets fragmented. Similar heuristics are possible for cases with 2 nodes, but probably it is a hard problem in general. 

We may need to decide if we just go with the low-hanging fruit heuristics or we have some API which allows to control fragmentation vs. complexity of the scheduling algorithm.

**Why is this needed**:

The current algorithm leads to create unnecessary fragmentation of the capacity, as indicated in the simple example above.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T15:07:15Z · @mimowo labels: added `kind/feature`

### 2025-01-21T13:13:10Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3756#issuecomment-2604701504)

/assign

- 2025-01-21T13:13:12Z · @k8s-ci-robot assigned @PBundyra
- 2025-02-11T14:07:10Z · @PBundyra referenced in PR [#4228](https://github.com/kubernetes-sigs/kueue/pull/4228)
- 2025-02-14T11:02:23Z · @k8s-ci-robot closed this (completed)
