---
kind: issue
number: 2137
title: "[kueuectl] Add resume ClusterQueue command"
url: "https://github.com/kubernetes-sigs/kueue/issues/2137"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-06T07:20:04Z
updated: 2024-05-21T06:30:49Z
closed: 2024-05-21T06:30:47Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2137: [kueuectl] Add resume ClusterQueue command

## Description

**What would you like to be added**:
Add resume ClusterQueue command on kueuectl.

**Why is this needed**:
To resumes admission inside the specified ClusterQueue.

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#resume-clusterqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-06T07:20:04Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-06T07:31:43Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-05-13T00:08:37Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2137#issuecomment-2106422106)

/assign

- 2024-05-13T00:08:39Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-05-16T15:58:40Z · @vladikkuzn referenced in PR [#2200](https://github.com/kubernetes-sigs/kueue/pull/2200)

### 2024-05-21T06:30:43Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2137#issuecomment-2121848030)

/close

- 2024-05-21T06:30:47Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2137#issuecomment-2121848128)
- 2024-05-21T06:30:47Z · @k8s-ci-robot closed this (completed)
