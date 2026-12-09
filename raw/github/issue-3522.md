---
kind: issue
number: 3522
title: "Optimize memory usage of TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/3522"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-13T13:17:08Z
updated: 2024-11-20T11:32:57Z
closed: 2024-11-20T11:32:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["PBundyra"]
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3592]
reactions: 1
comments: 1
---

# Issue #3522: Optimize memory usage of TAS

## Description

**What would you like to be cleaned**:
Replace current tree representation of topology in `TASFlavorSnapshot` to more pointers oriented

**Why is this needed**:
To improve memory usage of Kueue
Improve code clarity

## Timeline

- 2024-11-13T13:17:08Z · @PBundyra labels: added `kind/cleanup`

### 2024-11-13T13:17:13Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3522#issuecomment-2473595821)

/assign

- 2024-11-13T13:17:16Z · @k8s-ci-robot assigned @PBundyra
- 2024-11-19T15:58:17Z · @PBundyra referenced in PR [#3592](https://github.com/kubernetes-sigs/kueue/pull/3592)
- 2024-11-20T11:32:57Z · @k8s-ci-robot closed this (completed)
