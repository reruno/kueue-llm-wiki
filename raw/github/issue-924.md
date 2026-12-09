---
kind: issue
number: 924
title: "Add the helm clusterrole rules that are missing"
url: "https://github.com/kubernetes-sigs/kueue/issues/924"
state: closed
state_reason: completed
author: stuton
author_association: CONTRIBUTOR
created: 2023-06-29T12:00:41Z
updated: 2023-06-29T12:55:39Z
closed: 2023-06-29T12:55:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [925]
reactions: 0
comments: 1
---

# Issue #924: Add the helm clusterrole rules that are missing

## Description

**What would you like to be cleaned**:
Update ```role.yaml```
**Why is this needed**:
While installing an operator via helm, there are not enough permissions for the kueue controller to work properly.

## Timeline

- 2023-06-29T12:00:41Z · @stuton labels: added `kind/cleanup`

### 2023-06-29T12:00:54Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/924#issuecomment-1613017928)

/assign

- 2023-06-29T12:00:55Z · @k8s-ci-robot assigned @stuton
- 2023-06-29T12:02:24Z · @stuton referenced in PR [#925](https://github.com/kubernetes-sigs/kueue/pull/925)
- 2023-06-29T12:55:40Z · @k8s-ci-robot closed this (completed)
- 2023-10-25T14:41:29Z · @stuton referenced in kubernetes/org issue [#4543](https://github.com/kubernetes/org/issues/4543)
