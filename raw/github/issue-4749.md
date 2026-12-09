---
kind: issue
number: 4749
title: "Output MultiKueue's Event to workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/4749"
state: closed
state_reason: completed
author: highpon
author_association: MEMBER
created: 2025-03-21T18:29:32Z
updated: 2025-03-24T07:34:41Z
closed: 2025-03-24T07:34:41Z
labels: ["kind/feature"]
milestone: null
assignees: ["highpon"]
participants: ["highpon"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4750]
reactions: 0
comments: 1
---

# Issue #4749: Output MultiKueue's Event to workload

## Description

**What would you like to be added**:
Enable to check which Worker Cluster was admitted by MultiKueue from the Workload Event of the Manager Cluster.

**Why is this needed**:
I would like to be able to check which worker clusters have been admitted by watching the events of the manager cluster's workloads.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-21T18:29:32Z · @highpon labels: added `kind/feature`

### 2025-03-21T18:32:20Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4749#issuecomment-2744152112)

/assign

- 2025-03-21T18:32:22Z · @k8s-ci-robot assigned @highpon
- 2025-03-21T18:35:08Z · @highpon referenced in PR [#4750](https://github.com/kubernetes-sigs/kueue/pull/4750)
- 2025-03-24T07:34:41Z · @k8s-ci-robot closed this (completed)
