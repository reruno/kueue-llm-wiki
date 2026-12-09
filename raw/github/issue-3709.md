---
kind: issue
number: 3709
title: "Node has `node.kubernetes.io/not-ready` taint in integration tests even if the Node is ready"
url: "https://github.com/kubernetes-sigs/kueue/issues/3709"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-12-02T16:16:14Z
updated: 2024-12-04T12:15:03Z
closed: 2024-12-04T12:15:03Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3732]
reactions: 1
comments: 3
---

# Issue #3709: Node has `node.kubernetes.io/not-ready` taint in integration tests even if the Node is ready

## Description

**What happened**:
In the integration tests nodes have `node.kubernetes.io/not-ready` taint even if in their status `Ready` condition is set to `true` 

**What you expected to happen**:
Nodes didn't have the taint

**How to reproduce it (as minimally and precisely as possible)**:
Run newly added integration test from this [PR](https://github.com/kubernetes-sigs/kueue/pull/3708/files#diff-f24b50c55e86bbae151e985e718b4280d2585110e1b692c579a4a0c6c191036d) with toleration deleted 

**Anything else we need to know?**:
I believe we should add util function that removes the taint based on `Ready` condition

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-12-02T16:16:14Z · @PBundyra labels: added `kind/bug`

### 2024-12-02T16:16:27Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3709#issuecomment-2511999541)

/cc @mbobrovskyi

### 2024-12-04T08:27:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3709#issuecomment-2516529219)

/assign

- 2024-12-04T08:27:14Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-12-04T08:29:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3709#issuecomment-2516534561)

> I believe we should add util function that removes the taint based on Ready condition

Or a function `createNode` which does 3 things: (1) creates the node, (2) updates status based on the object, (3) removes the taint if the node is Ready

- 2024-12-04T10:37:31Z · @mbobrovskyi referenced in PR [#3732](https://github.com/kubernetes-sigs/kueue/pull/3732)
- 2024-12-04T12:15:03Z · @k8s-ci-robot closed this (completed)
