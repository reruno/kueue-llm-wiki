---
kind: issue
number: 1102
title: "Add `QueueVisibility` to featureGate"
url: "https://github.com/kubernetes-sigs/kueue/issues/1102"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-09-08T15:53:44Z
updated: 2023-09-20T15:24:04Z
closed: 2023-09-20T15:24:04Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "mimowo", "stuton", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1139]
reactions: 0
comments: 4
---

# Issue #1102: Add `QueueVisibility` to featureGate

## Description

**What would you like to be cleaned**:
Adding `QueueVisibility` to featureGate to manage if Kueue enables the feature for the KEP 168.

**Why is this needed**:
To appropriately manage the new feature.

## Timeline

- 2023-09-08T15:53:44Z · @tenzen-y labels: added `kind/cleanup`
- 2023-09-08T15:54:22Z · @tenzen-y referenced in PR [#1069](https://github.com/kubernetes-sigs/kueue/pull/1069)

### 2023-09-08T16:51:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1102#issuecomment-1711964480)

/assign @mimowo

- 2023-09-08T16:51:31Z · @k8s-ci-robot assigned @mimowo

### 2023-09-11T13:47:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1102#issuecomment-1713924844)

Let's make the feature disabled by default as suggested by @tenzen-y here https://github.com/kubernetes-sigs/kueue/pull/1069#issuecomment-1711498601

### 2023-09-19T07:56:36Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1102#issuecomment-1725009444)

/assign

- 2023-09-19T07:56:38Z · @k8s-ci-robot assigned @stuton
- 2023-09-19T15:14:54Z · @stuton referenced in PR [#1139](https://github.com/kubernetes-sigs/kueue/pull/1139)

### 2023-09-19T17:41:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1102#issuecomment-1726208369)

/unassign @mimowo

- 2023-09-19T17:41:21Z · @k8s-ci-robot unassigned @mimowo
- 2023-09-20T15:24:04Z · @k8s-ci-robot closed this (completed)
