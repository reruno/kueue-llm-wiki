---
kind: issue
number: 8194
title: "TAS: add unit test for preemption when TopologyAwareScheduling is disabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/8194"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-12T06:21:56Z
updated: 2025-12-19T08:20:31Z
closed: 2025-12-19T08:20:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["zhifei92"]
participants: ["mimowo", "zhifei92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8209]
reactions: 0
comments: 1
---

# Issue #8194: TAS: add unit test for preemption when TopologyAwareScheduling is disabled

## Description

**What would you like to be cleaned**:

Add unit test for this fix: https://github.com/kubernetes-sigs/kueue/pull/8167

**Why is this needed**:

To make sure the code does not regress in the future.

## Timeline

- 2025-12-12T06:21:57Z · @mimowo labels: added `kind/cleanup`

### 2025-12-12T06:29:15Z · @zhifei92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8194#issuecomment-3645110854)

/assign

- 2025-12-12T06:29:18Z · @k8s-ci-robot assigned @zhifei92
- 2025-12-12T12:12:25Z · @zhifei92 referenced in PR [#8209](https://github.com/kubernetes-sigs/kueue/pull/8209)
- 2025-12-19T08:20:31Z · @k8s-ci-robot closed this (completed)
