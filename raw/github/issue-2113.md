---
kind: issue
number: 2113
title: "[kueuectl] Allow create ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2113"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-02T06:07:59Z
updated: 2024-06-12T15:31:56Z
closed: 2024-06-12T15:31:56Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "trasc", "vladikkuzn"]
mentioned: ["irvingmg", "mbobrovskyi", "trasc", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2201]
reactions: 0
comments: 4
---

# Issue #2113: [kueuectl] Allow create ClusterQueue

## Description

**What would you like to be added**:
Create ClusterQueue command.

**Why is this needed**:
To allow user create ClusterQueue using kueuectl.

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#create-clusterqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-02T06:07:59Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-02T06:10:25Z · @mbobrovskyi changed the title from "[kueuectl] Create ClusterQueue"
- 2024-05-02T08:48:50Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-05-02T23:22:30Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2113#issuecomment-2091899700)

/assign

- 2024-05-02T23:22:33Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-02T23:23:43Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2113#issuecomment-2091900695)

/assign @mbobrovskyi @vladikkuzn @IrvingMg @trasc

- 2024-05-02T23:23:45Z · @k8s-ci-robot assigned @IrvingMg
- 2024-05-02T23:23:45Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-02T23:23:45Z · @k8s-ci-robot assigned @trasc

### 2024-05-03T07:04:19Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2113#issuecomment-2092427789)

/unassign

- 2024-05-03T07:04:21Z · @k8s-ci-robot unassigned @vladikkuzn

### 2024-05-03T07:23:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2113#issuecomment-2092452547)

/unassign @mbobrovskyi @trasc

- 2024-05-03T07:23:12Z · @k8s-ci-robot unassigned @mbobrovskyi
- 2024-05-03T07:23:12Z · @k8s-ci-robot unassigned @trasc
- 2024-05-15T01:20:27Z · @IrvingMg referenced in PR [#2201](https://github.com/kubernetes-sigs/kueue/pull/2201)
- 2024-06-12T15:31:56Z · @k8s-ci-robot closed this (completed)
