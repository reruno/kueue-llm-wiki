---
kind: issue
number: 2112
title: "[kueuectl] Add validation for ClusterQueue on creating LocalQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2112"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-02T05:46:31Z
updated: 2024-05-08T18:33:55Z
closed: 2024-05-08T18:33:55Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2122]
reactions: 0
comments: 2
---

# Issue #2112: [kueuectl] Add validation for ClusterQueue on creating LocalQueue

## Description

**What would you like to be added**:
- Error validation when creating a localqueue with an unknown clusterqueue.
- Option to ignore validation of an unknown clusterqueue when creating a localqueue.

**Why is this needed**:
To prevent the creation of a localqueue if a clusterqueue not exist.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-02T05:46:31Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-02T05:49:18Z · @mbobrovskyi referenced in PR [#2027](https://github.com/kubernetes-sigs/kueue/pull/2027)

### 2024-05-02T05:51:43Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2112#issuecomment-2089634205)

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#create-localqueue.

- 2024-05-02T05:54:02Z · @mbobrovskyi changed the title from "[kueuectl] Add validation for an unknown ClusterQueue on create a LocalQueue"

### 2024-05-02T07:10:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2112#issuecomment-2089768384)

/assign

- 2024-05-02T07:10:40Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-02T08:48:50Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)
- 2024-05-03T20:15:37Z · @mbobrovskyi referenced in PR [#2122](https://github.com/kubernetes-sigs/kueue/pull/2122)
- 2024-05-08T18:33:55Z · @k8s-ci-robot closed this (completed)
