---
kind: issue
number: 2115
title: "[kueuectl] Add list LocalQueue command"
url: "https://github.com/kubernetes-sigs/kueue/issues/2115"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-02T06:24:56Z
updated: 2024-05-13T14:14:49Z
closed: 2024-05-13T14:14:49Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["IrvingMg", "mbobrovskyi", "tenzen-y", "trasc", "vladikkuzn"]
mentioned: ["irvingmg", "mbobrovskyi", "trasc", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2157]
reactions: 0
comments: 5
---

# Issue #2115: [kueuectl] Add list LocalQueue command

## Description

**What would you like to be added**:
Add list LocalQueue command.

**Why is this needed**:
To get list LocalQueues that match the given criteria: point to a specific CQ, being active/inactive, belonging to the specified namespace or matching the label selector.

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#list-localqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-02T06:24:56Z · @mbobrovskyi labels: added `kind/feature`

### 2024-05-02T06:44:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2115#issuecomment-2089731927)

@mbobrovskyi Could you track all commands by https://github.com/kubernetes-sigs/kueue/issues/2076?

- 2024-05-02T08:48:50Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-05-02T23:22:59Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2115#issuecomment-2091899998)

/assign

- 2024-05-02T23:23:01Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-05-02T23:24:10Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2115#issuecomment-2091900981)

/assign @mbobrovskyi @vladikkuzn @IrvingMg @trasc

- 2024-05-02T23:24:12Z · @k8s-ci-robot assigned @IrvingMg
- 2024-05-02T23:24:12Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-02T23:24:12Z · @k8s-ci-robot assigned @trasc

### 2024-05-03T07:24:14Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2115#issuecomment-2092454000)

/unassign @mbobrovskyi @vladikkuzn @IrvingMg @trasc

- 2024-05-03T07:24:16Z · @k8s-ci-robot unassigned @mbobrovskyi
- 2024-05-03T07:24:16Z · @k8s-ci-robot unassigned @IrvingMg
- 2024-05-03T07:24:16Z · @k8s-ci-robot unassigned @vladikkuzn
- 2024-05-03T07:24:16Z · @k8s-ci-robot unassigned @trasc

### 2024-05-03T17:38:43Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2115#issuecomment-2093478731)

/assign @mbobrovskyi

- 2024-05-03T17:38:46Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-08T05:28:32Z · @mbobrovskyi referenced in PR [#2157](https://github.com/kubernetes-sigs/kueue/pull/2157)
- 2024-05-13T14:14:49Z · @k8s-ci-robot closed this (completed)
