---
kind: issue
number: 3661
title: "TAS: cleanup and introduce node wrapper for testing"
url: "https://github.com/kubernetes-sigs/kueue/issues/3661"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-27T08:16:56Z
updated: 2024-12-02T11:03:08Z
closed: 2024-12-02T11:03:08Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo", "tenzen-y"]
mentioned: ["kaisoz", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3689, 3701]
reactions: 0
comments: 6
---

# Issue #3661: TAS: cleanup and introduce node wrapper for testing

## Description

**What would you like to be cleaned**:

Introduce NodeWrapper for testing, similarly as we have a wrapper for creating pods.

**Why is this needed**:

Currently creating nodes for testing is quite verbose, [example](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/pkg/cache/tas_cache_test.go#L48-L114).
For comparison, pods can be created much more compactly, [example](https://github.com/kubernetes-sigs/kueue/blob/560e4340b746aa811cec06b7a072a1a3faedc80f/pkg/controller/tas/topology_ungater_test.go#L143C17-L147)

## Timeline

- 2024-11-27T08:16:56Z · @mimowo labels: added `kind/cleanup`

### 2024-11-27T08:17:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3661#issuecomment-2503208243)

cc @mbobrovskyi @tenzen-y @kaisoz

### 2024-11-27T13:24:29Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3661#issuecomment-2503872555)

/assign

I can take care of this one if this is ok for you 😊

- 2024-11-27T13:24:31Z · @k8s-ci-robot assigned @kaisoz

### 2024-11-27T13:25:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3661#issuecomment-2503874442)

sure, thanks!

### 2024-11-27T13:26:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3661#issuecomment-2503875928)

> /assign
> 
> I can take care of this one if this is ok for you 😊

Awsome contribution!

- 2024-11-29T11:50:49Z · @kaisoz referenced in PR [#3689](https://github.com/kubernetes-sigs/kueue/pull/3689)
- 2024-12-02T06:43:02Z · @k8s-ci-robot closed this (completed)

### 2024-12-02T07:03:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3661#issuecomment-2510728805)

/reopen
To refactor remaining tests

- 2024-12-02T07:03:23Z · @k8s-ci-robot reopened this
- 2024-12-02T07:03:24Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3661#issuecomment-2510728942)
- 2024-12-02T10:30:22Z · @kaisoz referenced in PR [#3701](https://github.com/kubernetes-sigs/kueue/pull/3701)
- 2024-12-02T11:03:08Z · @k8s-ci-robot closed this (completed)
