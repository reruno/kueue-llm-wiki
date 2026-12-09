---
kind: issue
number: 5614
title: "Parametrize the priority of kueue-controller-manager in Helm"
url: "https://github.com/kubernetes-sigs/kueue/issues/5614"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-11T06:28:10Z
updated: 2025-06-13T08:48:57Z
closed: 2025-06-13T08:48:57Z
labels: ["kind/feature"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["kaisoz", "mbobrovskyi", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5631]
reactions: 0
comments: 4
---

# Issue #5614: Parametrize the priority of kueue-controller-manager in Helm

## Description

**What would you like to be added**:

Helm parameter to allow setting the priority class for `kueue-controller-manager`.

Name proposal: `controllerManager.manager.priorityClassName`.

**Why is this needed**:

On some deployments Kueue is a critical Pod,  and to reflect that users would like to set the priority as `system-cluster-critical`. 

This, for example, allows to make sure Kueue can find quickly replacement node when the original node fails.

## Timeline

- 2025-06-11T06:28:11Z · @mimowo labels: added `kind/feature`

### 2025-06-11T06:28:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5614#issuecomment-2961406328)

cc @tenzen-y @mbobrovskyi

### 2025-06-11T06:30:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5614#issuecomment-2961409814)

cc @mwysokin

### 2025-06-11T07:33:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5614#issuecomment-2961561154)

cc @kaisoz in case you have free cycles

### 2025-06-11T10:39:23Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5614#issuecomment-2962165239)

/assign 

Yes! I can work on this thanks!

- 2025-06-11T10:39:25Z · @k8s-ci-robot assigned @kaisoz
- 2025-06-12T11:12:14Z · @kaisoz referenced in PR [#5631](https://github.com/kubernetes-sigs/kueue/pull/5631)
- 2025-06-13T08:48:58Z · @k8s-ci-robot closed this (completed)
