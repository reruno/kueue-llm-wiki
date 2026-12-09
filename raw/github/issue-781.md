---
kind: issue
number: 781
title: "[dep] Use a released version of Ray operator"
url: "https://github.com/kubernetes-sigs/kueue/issues/781"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-05-19T06:45:28Z
updated: 2023-07-04T12:32:59Z
closed: 2023-07-04T12:32:59Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [938]
reactions: 0
comments: 5
---

# Issue #781: [dep] Use a released version of Ray operator

## Description

**What would you like to be cleaned**:
A released version of `github.com/ray-project/kuberay/ray-operator` should be used instead of `v0.0.0-20230516192117-9bc5d854bd31` once https://github.com/ray-project/kuberay/commit/9bc5d854bd316c46a79920bbd7b2887fb0c6d0af is part of one, probably v0.6.0.

**Why is this needed**:

## Timeline

- 2023-05-19T06:45:28Z · @trasc labels: added `kind/cleanup`
- 2023-05-19T09:03:58Z · @trasc referenced in PR [#667](https://github.com/kubernetes-sigs/kueue/pull/667)

### 2023-05-19T13:39:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/781#issuecomment-1554591951)

do you know of any time estimates for this? I wonder if we can wait for the release before releasing Kueue 0.4 by the end-of-june

### 2023-05-19T13:47:19Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/781#issuecomment-1554600790)

It looks like they have ~2 releases per year,  and the last one was April 11, so maybe Q3-Q4, but we could ask.

### 2023-06-29T16:58:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/781#issuecomment-1613533695)

was there a release?

### 2023-06-29T17:00:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/781#issuecomment-1613536682)

> was there a release?

Here: https://github.com/ray-project/kuberay/releases/tag/v0.5.2

### 2023-06-29T17:17:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/781#issuecomment-1613556311)

/assign @trasc

- 2023-06-29T17:17:07Z · @k8s-ci-robot assigned @trasc
- 2023-07-03T06:48:07Z · @trasc referenced in PR [#938](https://github.com/kubernetes-sigs/kueue/pull/938)
- 2023-07-04T12:32:59Z · @k8s-ci-robot closed this (completed)
