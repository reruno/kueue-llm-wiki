---
kind: issue
number: 8244
title: "TAS: scheduler should log the name of the node for which we cannot find replacement"
url: "https://github.com/kubernetes-sigs/kueue/issues/8244"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-15T15:08:55Z
updated: 2025-12-18T13:11:18Z
closed: 2025-12-18T13:11:18Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8324]
reactions: 0
comments: 2
---

# Issue #8244: TAS: scheduler should log the name of the node for which we cannot find replacement

## Description

**What would you like to be added**:

Make sure NodeName is logged for the node for which we fail to find replacement, if eviction fails in https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L251-L256

**Why is this needed**:

For debuggability.

## Timeline

- 2025-12-15T15:08:56Z · @mimowo labels: added `kind/feature`

### 2025-12-15T15:09:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8244#issuecomment-3656162996)

cc @PBundyra @mbobrovskyi

### 2025-12-18T11:57:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8244#issuecomment-3669937201)

/assign
Let me take that

- 2025-12-18T11:57:41Z · @k8s-ci-robot assigned @mimowo
- 2025-12-18T12:03:22Z · @mimowo referenced in PR [#8324](https://github.com/kubernetes-sigs/kueue/pull/8324)
- 2025-12-18T13:11:18Z · @k8s-ci-robot closed this (completed)
