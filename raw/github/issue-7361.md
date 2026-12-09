---
kind: issue
number: 7361
title: "v1beta2: In FlavorFungibility API migrate Preempt/Borrow to MayStopSearch"
url: "https://github.com/kubernetes-sigs/kueue/issues/7361"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-23T11:19:15Z
updated: 2025-11-05T07:28:56Z
closed: 2025-11-05T07:28:56Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "nerdeveloper"]
mentioned: ["nerdeveloper", "pajakd"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7527]
reactions: 0
comments: 8
---

# Issue #7361: v1beta2: In FlavorFungibility API migrate Preempt/Borrow to MayStopSearch

## Description

**What would you like to be cleaned**:

In FlavorFungibility API, WhenCanPreempt should have options TryNextFlavor and MayStopSearch (instead of Preempt). Currently Preempt option is confusing: [#6187](https://github.com/kubernetes-sigs/kueue/issues/6187)

**Why is this needed**:

Part of the plan for https://docs.google.com/document/d/1VpSKMZP5cWXvr7NbVM2ay2HyQA6XeymwVGXxdqdhE6Q

https://github.com/kubernetes-sigs/kueue/issues/7113

## Timeline

- 2025-10-23T11:19:16Z · @mimowo labels: added `kind/cleanup`
- 2025-10-23T11:21:20Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)

### 2025-10-27T03:16:08Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3449340730)

if you can throw more details into that needs to be done here, i will like to take it

### 2025-10-27T03:16:15Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3449340909)

/assign

- 2025-10-27T03:16:17Z · @k8s-ci-robot assigned @nerdeveloper

### 2025-10-27T11:57:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3450909062)

> if you can throw more details into that needs to be done here, i will like to take it

Sure, basically in v1beta2 we no longer have whenCanPreempt: Preempt, and whenCanBorrow: Borrow. Both of these options are replaced by MayStopSearch. So, the conversion v1beta1-> v1beta2 for ClusterQueue should replace Preempt with MayStopSearch and Borrow with MayStopSearch. Conversion from v1beta2 to v1beta1 can be no-op since v1beta1 already introduced MayStopSearch.

### 2025-10-27T11:57:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3450909852)

cc @pajakd

### 2025-11-04T09:39:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3484914270)

@nerdeveloper let us know if this is work-in-progress, I would like this to get merged this week to leave safe buffer before the release

### 2025-11-04T12:06:35Z · @nerdeveloper commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3485654513)

I haven’t started working on it. If it’s urgent. You can definitely take it. I plan to do it next week

### 2025-11-04T12:41:10Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3485803488)

/assign

- 2025-11-04T12:41:12Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-11-04T12:41:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7361#issuecomment-3485805085)

/unassign nerdeveloper

- 2025-11-04T12:41:27Z · @k8s-ci-robot unassigned @nerdeveloper
- 2025-11-04T14:49:08Z · @mbobrovskyi referenced in PR [#7527](https://github.com/kubernetes-sigs/kueue/pull/7527)
- 2025-11-05T07:28:56Z · @k8s-ci-robot closed this (completed)
