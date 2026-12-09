---
kind: issue
number: 2701
title: "Kueuectl doesn't allow \"-\" in ResourceFlavor name in create cq"
url: "https://github.com/kubernetes-sigs/kueue/issues/2701"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2024-07-25T16:37:20Z
updated: 2024-07-26T14:31:42Z
closed: 2024-07-26T14:31:42Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["mwielgus", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2703]
reactions: 0
comments: 1
---

# Issue #2701: Kueuectl doesn't allow "-" in ResourceFlavor name in create cq

## Description

**What happened**:

Kueuectl doesn't allow "-" in ResourceFlavor name in create cq.

**What you expected to happen**:

Kueuectl allows "-" in ResourceFlavor name in create cq. 

**How to reproduce it (as minimally and precisely as possible)**:

kueue create cq cluster-queue --nominal-quota=default-flavor:cpu=2;memory=5Gi

**Anything else we need to know?**:

**Environment**:
- Kueue version:  0.8

## Timeline

- 2024-07-25T16:37:20Z · @mwielgus labels: added `kind/bug`

### 2024-07-25T18:04:36Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2701#issuecomment-2251102381)

/assign

- 2024-07-25T18:04:38Z · @k8s-ci-robot assigned @trasc
- 2024-07-26T07:10:32Z · @trasc referenced in PR [#2703](https://github.com/kubernetes-sigs/kueue/pull/2703)
- 2024-07-26T14:31:42Z · @k8s-ci-robot closed this (completed)
