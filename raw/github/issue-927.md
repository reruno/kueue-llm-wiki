---
kind: issue
number: 927
title: "Ability to install controller in other namespaces"
url: "https://github.com/kubernetes-sigs/kueue/issues/927"
state: closed
state_reason: completed
author: stuton
author_association: CONTRIBUTOR
created: 2023-06-29T12:54:00Z
updated: 2023-06-29T14:43:39Z
closed: 2023-06-29T14:43:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [928]
reactions: 0
comments: 1
---

# Issue #927: Ability to install controller in other namespaces

## Description

**What would you like to be cleaned**:
Get the current namespace instead of its declaration in the configuration
**Why is this needed**:
This will allow you to install the manager controller in any namespaces instead of ```kueue-system``` as it is done now. This will give us the opportunity to install the operator using the helm without keeping in mind having to change the configuration

## Timeline

- 2023-06-29T12:54:01Z · @stuton labels: added `kind/cleanup`

### 2023-06-29T12:54:08Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/927#issuecomment-1613134860)

/assign

- 2023-06-29T12:54:09Z · @k8s-ci-robot assigned @stuton
- 2023-06-29T12:55:34Z · @stuton referenced in PR [#928](https://github.com/kubernetes-sigs/kueue/pull/928)
- 2023-06-29T14:43:39Z · @k8s-ci-robot closed this (completed)
- 2023-10-25T14:41:29Z · @stuton referenced in kubernetes/org issue [#4543](https://github.com/kubernetes/org/issues/4543)
