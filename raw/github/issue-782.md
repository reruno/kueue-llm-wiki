---
kind: issue
number: 782
title: "Add additional jobframework  util functions"
url: "https://github.com/kubernetes-sigs/kueue/issues/782"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-05-19T08:18:55Z
updated: 2023-06-29T12:07:39Z
closed: 2023-06-29T12:07:39Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [846]
reactions: 0
comments: 5
---

# Issue #782: Add additional jobframework  util functions

## Description

**What would you like to be cleaned**:
Add a set of util functions to be used in NodeSelector/PodSetInfo operations 

See: https://github.com/kubernetes-sigs/kueue/pull/667/files#r1197979881

Add a helper function to check if a generic job is managed by kueue.

https://github.com/kubernetes-sigs/kueue/pull/667/files#r1199797983
**Why is this needed**:

## Timeline

- 2023-05-19T08:18:55Z · @trasc labels: added `kind/cleanup`
- 2023-05-19T09:03:59Z · @trasc referenced in PR [#667](https://github.com/kubernetes-sigs/kueue/pull/667)
- 2023-05-22T07:15:09Z · @trasc changed the title from "Add a set of util functions to be used in NodeSelector/PodSetInfo operations "
- 2023-05-22T12:38:38Z · @trasc referenced in PR [#771](https://github.com/kubernetes-sigs/kueue/pull/771)

### 2023-05-22T18:03:08Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/782#issuecomment-1557665246)

+ https://github.com/kubernetes-sigs/kueue/pull/667#issuecomment-1556919374

### 2023-05-25T13:26:14Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/782#issuecomment-1562907522)

+ Chech if  `EquivalentTo..` interface method can be dropped:  https://github.com/kubernetes-sigs/kueue/pull/763/files#r1202427399

- 2023-05-25T13:31:51Z · @trasc referenced in PR [#763](https://github.com/kubernetes-sigs/kueue/pull/763)

### 2023-05-31T08:27:16Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/782#issuecomment-1569730988)

/assign

- 2023-05-31T08:27:17Z · @k8s-ci-robot assigned @trasc
- 2023-06-09T07:30:23Z · @trasc referenced in PR [#841](https://github.com/kubernetes-sigs/kueue/pull/841)
- 2023-06-09T11:56:34Z · @trasc referenced in PR [#842](https://github.com/kubernetes-sigs/kueue/pull/842)

### 2023-06-09T12:00:17Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/782#issuecomment-1584464314)

#841 covers 
> Add a set of util functions to be used in NodeSelector/PodSetInfo operations
> See: https://github.com/kubernetes-sigs/kueue/pull/667/files#r1197979881

#842 covers
> Add a helper function to check if a generic job is managed by kueue.
however I'm not convinced that we should too involved in reconciling jobs that are managed by other jubs,  https://github.com/kubernetes-sigs/kueue/issues/800#issuecomment-1584300879

### 2023-06-09T12:19:11Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/782#issuecomment-1584485494)

> Add a helper function to check if a generic job is managed by kueue.

the check is just an OR, and since `manageJobsWithoutQueueName`  is not globally available, I see very little added value in creating a function just for that OR.

- 2023-06-09T16:21:32Z · @trasc referenced in PR [#834](https://github.com/kubernetes-sigs/kueue/pull/834)
- 2023-06-13T05:31:50Z · @trasc referenced in PR [#846](https://github.com/kubernetes-sigs/kueue/pull/846)
- 2023-06-13T13:33:16Z · @trasc referenced in PR [#847](https://github.com/kubernetes-sigs/kueue/pull/847)
- 2023-06-29T12:07:39Z · @k8s-ci-robot closed this (completed)
