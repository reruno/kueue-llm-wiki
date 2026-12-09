---
kind: issue
number: 7394
title: "v1beta2: introduce unit tests for the conversions"
url: "https://github.com/kubernetes-sigs/kueue/issues/7394"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-27T09:02:51Z
updated: 2025-11-06T17:29:03Z
closed: 2025-11-06T17:29:03Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["bobsongplus", "mimowo", "sohankunkerkar"]
mentioned: ["bobsongplus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7567]
reactions: 0
comments: 5
---

# Issue #7394: v1beta2: introduce unit tests for the conversions

## Description

**What would you like to be cleaned**:

Add unit tests for localqueue_conversion.go, clusterqueue_conversion.go and workload_conversion.go

**Why is this needed**:

To make sure the logic is solid, and prevent bugs like for example https://github.com/kubernetes-sigs/kueue/pull/7369#discussion_r2464736602

## Timeline

- 2025-10-27T09:02:53Z · @mimowo labels: added `kind/cleanup`
- 2025-10-27T09:03:05Z · @mimowo referenced in PR [#7369](https://github.com/kubernetes-sigs/kueue/pull/7369)

### 2025-10-28T10:07:19Z · @bobsongplus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7394#issuecomment-3455608547)

/assign

- 2025-10-28T10:07:21Z · @k8s-ci-robot assigned @bobsongplus
- 2025-10-31T14:32:08Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)
- 2025-11-02T17:21:13Z · @kannon92 referenced in PR [#7490](https://github.com/kubernetes-sigs/kueue/pull/7490)

### 2025-11-05T16:02:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7394#issuecomment-3492052545)

@bobsongplus any progress here?

### 2025-11-05T16:04:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7394#issuecomment-3492063531)

/unassign bobsongplus 
because this is getting important for https://github.com/kubernetes-sigs/kueue/pull/7544/

if you have some progress made please continue and let's merge it with the other testing efforts.

- 2025-11-05T16:04:44Z · @k8s-ci-robot unassigned @bobsongplus
- 2025-11-05T16:06:12Z · @mimowo referenced in PR [#7544](https://github.com/kubernetes-sigs/kueue/pull/7544)

### 2025-11-05T19:13:21Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7394#issuecomment-3492906454)

/assign sohankunkerkar

- 2025-11-05T19:13:23Z · @k8s-ci-robot assigned @sohankunkerkar

### 2025-11-05T19:41:23Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7394#issuecomment-3493012621)

Let's focus on a basic unit test for workload first. 

We can add the unit tests for LQ and CQ in separate PRs.

- 2025-11-05T20:20:54Z · @sohankunkerkar referenced in PR [#7546](https://github.com/kubernetes-sigs/kueue/pull/7546)
- 2025-11-06T15:26:49Z · @sohankunkerkar referenced in PR [#7567](https://github.com/kubernetes-sigs/kueue/pull/7567)
- 2025-11-06T17:29:03Z · @k8s-ci-robot closed this (completed)
