---
kind: issue
number: 1195
title: "[clusterQueue] Keep different counters of `reserved` and `in use` resources in the queues status."
url: "https://github.com/kubernetes-sigs/kueue/issues/1195"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-11T14:04:03Z
updated: 2023-10-20T17:28:49Z
closed: 2023-10-20T17:28:49Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1206]
reactions: 0
comments: 4
---

# Issue #1195: [clusterQueue] Keep different counters of `reserved` and `in use` resources in the queues status.

## Description

**What would you like to be added**:
Different counters of `reserved` and `in use` resources in the queues status.

**Why is this needed**:

To be able to check the difference between the quota that is reserved and the one that is reserved and workload admitted. In a tow stem admission scenario.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-11T14:04:03Z · @trasc labels: added `kind/feature`

### 2023-10-11T14:06:37Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1195#issuecomment-1757772904)

/assign

- 2023-10-11T14:06:37Z · @trasc closed this (completed)

### 2023-10-11T15:10:15Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1195#issuecomment-1757913142)

/reopen

- 2023-10-11T15:10:20Z · @k8s-ci-robot (bot): @trasc: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1195#issuecomment-1757913326)
- 2023-10-11T15:10:20Z · @k8s-ci-robot reopened this

### 2023-10-11T17:54:32Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1195#issuecomment-1758194861)

/assign

- 2023-10-11T17:54:34Z · @k8s-ci-robot assigned @trasc
- 2023-10-13T10:24:45Z · @trasc referenced in PR [#1206](https://github.com/kubernetes-sigs/kueue/pull/1206)
- 2023-10-20T17:28:49Z · @k8s-ci-robot closed this (completed)
