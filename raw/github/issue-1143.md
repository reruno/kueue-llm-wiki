---
kind: issue
number: 1143
title: "Function ```CmpNoOrder``` in ```pkg/util/slices``` fails for a few edge cases"
url: "https://github.com/kubernetes-sigs/kueue/issues/1143"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2023-09-21T14:21:23Z
updated: 2023-09-21T15:20:31Z
closed: 2023-09-21T15:20:31Z
labels: ["kind/bug"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1144]
reactions: 0
comments: 2
---

# Issue #1143: Function ```CmpNoOrder``` in ```pkg/util/slices``` fails for a few edge cases

## Description

**What happened**: Given slices A[1,1,2], and B[1,2,2] or  A[1,2] B[1,1] function ```CmpNoOrder``` returns wrong output - as if those slices were equal.

**What you expected to happen**: The function should return ```false``` as those slices differ.

**How to reproduce it (as minimally and precisely as possible)**: Call the function with mentioned arguments.

**Anything else we need to know?**: None

## Timeline

- 2023-09-21T14:21:24Z · @PBundyra labels: added `kind/bug`

### 2023-09-21T14:21:33Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1143#issuecomment-1729684879)

/assign

- 2023-09-21T14:21:35Z · @k8s-ci-robot assigned @PBundyra
- 2023-09-21T14:44:31Z · @PBundyra referenced in PR [#1144](https://github.com/kubernetes-sigs/kueue/pull/1144)

### 2023-09-21T14:51:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1143#issuecomment-1729745405)

Can we say "Function CmpNoOrder does work correctly in case of duplicated items"? To be more specific.

- 2023-09-21T15:20:31Z · @k8s-ci-robot closed this (completed)
