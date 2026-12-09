---
kind: issue
number: 2114
title: "[kueuectl] Add list ClusterQueue command"
url: "https://github.com/kubernetes-sigs/kueue/issues/2114"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-02T06:22:48Z
updated: 2024-05-14T09:47:13Z
closed: 2024-05-14T09:47:12Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["IrvingMg", "mbobrovskyi", "trasc", "vladikkuzn"]
mentioned: ["irvingmg", "mbobrovskyi", "trasc", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2156]
reactions: 0
comments: 4
---

# Issue #2114: [kueuectl] Add list ClusterQueue command

## Description

**What would you like to be added**:
Add list ClusterQueue command.

**Why is this needed**:
To get list all ClusterQueues, potentially limiting output to those that are active/inactive and matching the label selector.

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#list-clusterqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-02T06:22:48Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-02T08:48:50Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-05-02T23:22:43Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2114#issuecomment-2091899828)

/assign

- 2024-05-02T23:22:45Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-02T23:24:03Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2114#issuecomment-2091900902)

/assign @mbobrovskyi @vladikkuzn @IrvingMg @trasc

- 2024-05-02T23:24:05Z · @k8s-ci-robot assigned @IrvingMg
- 2024-05-02T23:24:05Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-02T23:24:05Z · @k8s-ci-robot assigned @trasc

### 2024-05-03T07:23:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2114#issuecomment-2092453435)

/unassign @mbobrovskyi @vladikkuzn @IrvingMg @trasc

- 2024-05-03T07:23:50Z · @k8s-ci-robot unassigned @mbobrovskyi
- 2024-05-03T07:23:50Z · @k8s-ci-robot unassigned @IrvingMg
- 2024-05-03T07:23:50Z · @k8s-ci-robot unassigned @vladikkuzn
- 2024-05-03T07:23:50Z · @k8s-ci-robot unassigned @trasc

### 2024-05-08T00:44:04Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2114#issuecomment-2099529186)

/assign

- 2024-05-08T00:44:06Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-05-08T01:02:00Z · @vladikkuzn referenced in PR [#2156](https://github.com/kubernetes-sigs/kueue/pull/2156)
- 2024-05-14T09:47:13Z · @k8s-ci-robot closed this (completed)
