---
kind: issue
number: 6992
title: "Introduce Retry mechanism to PATCH client"
url: "https://github.com/kubernetes-sigs/kueue/issues/6992"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-24T13:08:22Z
updated: 2025-11-26T12:00:37Z
closed: 2025-11-26T12:00:37Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: ["ichekrygin", "mbobrovskyi", "mimowo", "mszadkow", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7600]
reactions: 6
comments: 3
---

# Issue #6992: Introduce Retry mechanism to PATCH client

## Description

**What would you like to be added**:

I would like to introduce Retry mechanism to utilclient library: https://github.com/kubernetes-sigs/kueue/blob/77590bb5af3817b86b108b46ff26773c834efe44/pkg/util/client/client.go

The retry mechanism is similar to client-go library: https://github.com/kubernetes/client-go/blob/master/util/retry/util.go

**Why is this needed**:

As we discussed in https://github.com/kubernetes-sigs/kueue/pull/6962#discussion_r2372503647, we are trying to replace Apply operation with Patch operation which will introduce many CONFLICT error when Kueue updates resources, and fail to update Admission and Preemption.

It is significant problems for our ATOMIC operation.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-24T13:08:23Z · @tenzen-y labels: added `kind/feature`

### 2025-09-24T13:08:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6992#issuecomment-3328340838)

cc @mimowo @mbobrovskyi @mszadkow @mwysokin

- 2025-09-24T13:08:52Z · @tenzen-y referenced in PR [#6962](https://github.com/kubernetes-sigs/kueue/pull/6962)
- 2025-09-25T02:52:36Z · @tenzen-y referenced in issue [#6789](https://github.com/kubernetes-sigs/kueue/issues/6789)

### 2025-09-25T02:52:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6992#issuecomment-3331672647)

cc @ichekrygin

### 2025-09-25T07:12:08Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6992#issuecomment-3332492636)

/assign

- 2025-09-25T07:12:11Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-09-25T10:31:49Z · @mbobrovskyi referenced in PR [#6765](https://github.com/kubernetes-sigs/kueue/pull/6765)
- 2025-09-29T07:47:48Z · @mimowo referenced in issue [#7035](https://github.com/kubernetes-sigs/kueue/issues/7035)
- 2025-11-11T08:29:41Z · @mbobrovskyi referenced in PR [#7600](https://github.com/kubernetes-sigs/kueue/pull/7600)
- 2025-11-17T13:59:39Z · @mbobrovskyi referenced in PR [#7709](https://github.com/kubernetes-sigs/kueue/pull/7709)
- 2025-11-26T12:00:38Z · @k8s-ci-robot closed this (completed)
