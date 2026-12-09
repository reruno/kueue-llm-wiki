---
kind: issue
number: 200
title: "introduce priorityFIFO as another QueueingStrategy of ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/200"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-04-10T10:40:08Z
updated: 2022-04-10T15:09:46Z
closed: 2022-04-10T15:09:46Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["denkensk", "kerthcet"]
mentioned: ["denkensk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #200: introduce priorityFIFO as another QueueingStrategy of ClusterQueue

## Description

**What would you like to be added**:
Introduce another queue whose elements are ordered by the workload priority.
**Why is this needed**:
It's a general requirement as in kube-scheduler. We do have priority field introduced in Workload.

## Timeline

- 2022-04-10T10:40:08Z · @kerthcet labels: added `kind/feature`

### 2022-04-10T10:40:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/200#issuecomment-1094241640)

/assign

- 2022-04-10T10:40:14Z · @k8s-ci-robot assigned @kerthcet

### 2022-04-10T10:46:27Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/200#issuecomment-1094242886)

Well, I found @denkensk has already finished part of the feature https://github.com/kubernetes-sigs/kueue/pull/104, do you still working on the rest part?

### 2022-04-10T14:28:21Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/200#issuecomment-1094286657)

The workloads are already sorted by the priory. It's the default strategy.

### 2022-04-10T15:09:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/200#issuecomment-1094293932)

got it.

- 2022-04-10T15:09:46Z · @kerthcet closed this (completed)
