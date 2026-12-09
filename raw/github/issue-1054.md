---
kind: issue
number: 1054
title: "Change a way to check if the GVK is registered"
url: "https://github.com/kubernetes-sigs/kueue/issues/1054"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-08-11T11:17:15Z
updated: 2023-09-19T18:59:08Z
closed: 2023-09-19T18:59:08Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1140]
reactions: 0
comments: 3
---

# Issue #1054: Change a way to check if the GVK is registered

## Description

**What would you like to be cleaned**:

Once https://github.com/kubernetes-sigs/controller-runtime/pull/2425 commit is released, we need to use only `!meta.IsNoMatchError(err)` to check if the GVK is registered.

https://github.com/kubernetes-sigs/kueue/blob/b95d0fd979ae210e1dd6834523f3bb407db86bf8/main.go#L223-L233

**Why is this needed**:

The behavior of `mgr.GetRESTMapper().RESTMapping()` will be changed once https://github.com/kubernetes-sigs/controller-runtime/pull/2425 is released.

Follow-ups: #1046

## Timeline

- 2023-08-11T11:17:15Z · @tenzen-y labels: added `kind/cleanup`
- 2023-08-11T11:17:56Z · @tenzen-y referenced in PR [#1046](https://github.com/kubernetes-sigs/kueue/pull/1046)

### 2023-09-12T13:41:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1054#issuecomment-1715749757)

I think this is unblocked after https://github.com/kubernetes-sigs/controller-runtime/pull/2472 is merged.

### 2023-09-12T14:11:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1054#issuecomment-1715806782)

> I think this is unblocked after [kubernetes-sigs/controller-runtime#2472](https://github.com/kubernetes-sigs/controller-runtime/pull/2472) is merged.

Oh, right. Thank you for the notifications!
/assign

- 2023-09-12T14:11:59Z · @k8s-ci-robot assigned @tenzen-y

### 2023-09-14T17:01:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1054#issuecomment-1719824069)

I will bump K8s dependencies to address this issue.

- 2023-09-16T06:42:15Z · @tenzen-y referenced in issue [#1125](https://github.com/kubernetes-sigs/kueue/issues/1125)
- 2023-09-19T18:44:54Z · @tenzen-y referenced in PR [#1140](https://github.com/kubernetes-sigs/kueue/pull/1140)
- 2023-09-19T18:59:09Z · @k8s-ci-robot closed this (completed)
