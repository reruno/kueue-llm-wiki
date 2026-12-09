---
kind: issue
number: 82
title: "Add workload priority"
url: "https://github.com/kubernetes-sigs/kueue/issues/82"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-01T19:36:57Z
updated: 2022-03-28T00:59:44Z
closed: 2022-03-28T00:59:43Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["denkensk"]
participants: ["ahg-g", "ArangoGutierrez", "denkensk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #82: Add workload priority

## Description

This is a placeholder to discuss priority semantics.

We can have it at the workload level or queue level.

## Timeline

- 2022-03-01T19:36:57Z · @ahg-g labels: added `kind/feature`, `priority/important-longterm`

### 2022-03-02T16:54:17Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1057151019)

Agree, queues should re-shuffle to reflect job priority 
maybe "weight" is a better descriptor, as done in HPC (Slurm, HTCondor) 
```
Weight:
from 1 to 100
1 being very important
100 being opportunistic compute run
```
(or we can do 100 important and 1 not, as we like)

### 2022-03-04T20:43:47Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1059517355)

Given that we converged on the concept of ClusterQueue being the practical place where queueing is actually happening, then I think it is safe to say that priority should be at the workload level (not a priority of the namedspaced queue for example as it was proposed in the initial proposal).

I think we could rely on k8s priority classes and semantics. If the user doesn't wish for priority to have an impact on kube-scheduler preemption, they can create the class with `preemptionPolicy: Never`.

/assign

- 2022-03-04T20:43:47Z · @k8s-ci-robot assigned @ahg-g
- 2022-03-04T20:44:04Z · @ahg-g changed the title from "How should we introduce \"Priority\"?"

### 2022-03-09T01:24:27Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1062459108)

/unassign
/help

- 2022-03-09T01:24:28Z · @k8s-ci-robot unassigned @ahg-g
- 2022-03-09T01:24:29Z · @k8s-ci-robot labels: added `help wanted`

### 2022-03-09T02:47:21Z · @denkensk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1062500873)

I will take it because Priority is also related to the ClusterQueue QueueingStrategy.
/assign
/remove-help

- 2022-03-09T02:47:22Z · @k8s-ci-robot assigned @denkensk

### 2022-03-09T02:47:43Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1062500999)

/remove-help

- 2022-03-09T02:47:44Z · @k8s-ci-robot labels: removed `help wanted`
- 2022-03-09T12:56:16Z · @denkensk referenced in PR [#104](https://github.com/kubernetes-sigs/kueue/pull/104)

### 2022-03-28T00:59:33Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1080070426)

/close

- 2022-03-28T00:59:43Z · @k8s-ci-robot closed this (completed)
- 2022-03-28T00:59:44Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/82#issuecomment-1080070492)
