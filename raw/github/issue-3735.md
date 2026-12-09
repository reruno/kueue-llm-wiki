---
kind: issue
number: 3735
title: "TAS: Support rank-based ordering for StatefulSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/3735"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-04T11:50:20Z
updated: 2024-12-06T13:30:03Z
closed: 2024-12-06T13:30:03Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["gabesaba", "mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3751]
reactions: 0
comments: 3
---

# Issue #3735: TAS: Support rank-based ordering for StatefulSet

## Description

**What would you like to be added**:

Support rank-based ordering for StatefulSet.

**Why is this needed**:

To improve performance of running AI inferenced backed-up by StatefulSet when based on NCCL.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-04T11:50:20Z · @mimowo labels: added `kind/feature`

### 2024-12-04T11:50:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3735#issuecomment-2517113826)

cc @mbobrovskyi @gabesaba @PBundyra

### 2024-12-04T11:50:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3735#issuecomment-2517113971)

cc @tenzen-y

### 2024-12-06T09:17:42Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3735#issuecomment-2522614634)

/assign

- 2024-12-06T09:17:43Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-06T11:21:55Z · @mbobrovskyi referenced in PR [#3751](https://github.com/kubernetes-sigs/kueue/pull/3751)
- 2024-12-06T13:30:03Z · @k8s-ci-robot closed this (completed)
