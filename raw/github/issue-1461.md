---
kind: issue
number: 1461
title: "Automatically sync webhookConfigurations to helm charts"
url: "https://github.com/kubernetes-sigs/kueue/issues/1461"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-15T14:46:52Z
updated: 2024-01-29T12:41:53Z
closed: 2024-01-29T12:41:53Z
labels: ["kind/feature"]
milestone: null
assignees: ["B1F030"]
participants: ["B1F030", "tenzen-y"]
mentioned: ["b1f030", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1560]
reactions: 0
comments: 2
---

# Issue #1461: Automatically sync webhookConfigurations to helm charts

## Description

**What would you like to be added**:
We should implement scripts to sync webhookConfigurations to helm charts and validate automatically.

**Why is this needed**:
To avoid forgetting to sync webhookConfigurations to helm charts.

ref: https://github.com/kubernetes-sigs/kueue/issues/1407

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-15T14:46:52Z · @tenzen-y labels: added `kind/feature`
- 2024-01-09T03:25:04Z · @B1F030 referenced in PR [#1560](https://github.com/kubernetes-sigs/kueue/pull/1560)

### 2024-01-09T03:26:50Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1461#issuecomment-1882330523)

Hi! I wirte a PR to resolve this, can you take a look? @tenzen-y

### 2024-01-10T10:29:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1461#issuecomment-1884581437)

/assign @B1F030

- 2024-01-10T10:30:01Z · @k8s-ci-robot assigned @B1F030
- 2024-01-29T12:41:53Z · @k8s-ci-robot closed this (completed)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
