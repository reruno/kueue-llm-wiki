---
kind: issue
number: 2136
title: "[kueuectl] Add stop ClusterQueue command"
url: "https://github.com/kubernetes-sigs/kueue/issues/2136"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-05-06T07:17:43Z
updated: 2024-05-21T06:28:51Z
closed: 2024-05-21T06:28:51Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2200]
reactions: 0
comments: 1
---

# Issue #2136: [kueuectl] Add stop ClusterQueue command

## Description

**What would you like to be added**:
Add stop ClusterQueue command on kueuectl.

**Why is this needed**:
To stops admission and execution inside the specified ClusterQueue, possibly limiting the action only to the selected ResourceFlavor.

Design details https://github.com/kubernetes-sigs/kueue/tree/main/keps/2076-kueuectl#stop-clusterqueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-06T07:17:43Z · @mbobrovskyi labels: added `kind/feature`
- 2024-05-06T07:31:43Z · @mbobrovskyi referenced in issue [#2076](https://github.com/kubernetes-sigs/kueue/issues/2076)

### 2024-05-13T00:08:26Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2136#issuecomment-2106422024)

/assign

- 2024-05-13T00:08:28Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-05-14T19:58:47Z · @vladikkuzn referenced in PR [#2200](https://github.com/kubernetes-sigs/kueue/pull/2200)
- 2024-05-21T06:28:51Z · @k8s-ci-robot closed this (completed)
