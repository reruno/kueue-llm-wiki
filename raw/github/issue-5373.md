---
kind: issue
number: 5373
title: "Consolidate unit tests for TestFindTopologyAssignment"
url: "https://github.com/kubernetes-sigs/kueue/issues/5373"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-27T09:42:15Z
updated: 2025-08-05T14:19:41Z
closed: 2025-08-05T14:19:41Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["kaisoz", "lchrzaszcz", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["kaisoz", "lchrzaszcz", "mbobrovskyi", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6013]
reactions: 0
comments: 12
---

# Issue #5373: Consolidate unit tests for TestFindTopologyAssignment

## Description

**What would you like to be cleaned**:

Currently we have two tests TestFindTopologyAssignmentForTwoPodSets and TestFindTopologyAssignment.

I like to consolidate into one which allows to write test cases for an arbitrary number of PodSets.

**Why is this needed**:

To make it clear where to add new tests of similar nature, and don't require yet another test if we need to support 3 podsets.

## Timeline

- 2025-05-27T09:42:16Z · @mimowo labels: added `kind/cleanup`

### 2025-05-27T09:43:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2911876696)

it is a follow up to the comment https://github.com/kubernetes-sigs/kueue/pull/5325#discussion_r2104686113

cc @lchrzaszcz @mbobrovskyi @kaisoz

- 2025-05-27T09:43:29Z · @mimowo changed the title from "Consolidate unit tests for TestFindTopologyAssignment for single and multiple PodSets"

### 2025-05-27T09:43:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2911878094)

cc @PBundyra

### 2025-05-27T09:48:09Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2911890956)

/assign

I can take care of this one if that's ok for you guys :blush:

- 2025-05-27T09:48:11Z · @k8s-ci-robot assigned @kaisoz

### 2025-05-28T12:47:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2916185520)

I agree with @mimowo 
The following is what I expect:

1. Consolidate `TestFindTopologyAssignmentForTwoPodSets` (*1 to `TestFindTopologyAssignment`
2. Remove builders (*2

*1) https://github.com/kubernetes-sigs/kueue/blob/23700491fa890b769a96ab5d056728fd1b5e799b/pkg/cache/tas_cache_test.go#L2132
*2) https://github.com/kubernetes-sigs/kueue/blob/23700491fa890b769a96ab5d056728fd1b5e799b/pkg/cache/tas_cache_test.go#L2225-L2273

### 2025-06-16T11:53:48Z · @lchrzaszcz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2976272989)

Hi @kaisoz 👋 What is the status of this issue? I would like to add another test that contains 2 PodSets. I could work around it or fix it myself, but I do not want to conflict with your work.

### 2025-06-20T07:29:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2990118506)

@kaisoz Kindly ping, again. What is this your work status?
I would like to resolve this issue soon.

### 2025-06-20T07:45:27Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2990154428)

@lchrzaszcz @tenzen-y Apologies to both of you for this late reply, I've been busy lately (family issues) and couldn't pay attention to GH...

With regards to the issue, I've started with it but I don't want to be a blocker so please @lchrzaszcz feel free to take over if you need to, since I have low bandwidth atm

### 2025-06-20T07:50:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2990166352)

> [@lchrzaszcz](https://github.com/lchrzaszcz) [@tenzen-y](https://github.com/tenzen-y) Apologies to both of you for this late reply, I've been busy lately (family issues) and couldn't pay attention to GH...
> 
> With regards to the issue, I've started with it but I don't want to be a blocker so please [@lchrzaszcz](https://github.com/lchrzaszcz) feel free to take over if you need to, since I have low bandwidth atm

Thank you for letting us know! @lchrzaszcz Could you take this issue?

### 2025-06-20T09:07:04Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2990384583)

/unassign

- 2025-06-20T09:07:06Z · @k8s-ci-robot unassigned @kaisoz

### 2025-06-20T12:59:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-2991519130)

/assign @lchrzaszcz

- 2025-06-20T12:59:14Z · @k8s-ci-robot assigned @lchrzaszcz
- 2025-06-26T09:53:38Z · @lchrzaszcz referenced in issue [#5779](https://github.com/kubernetes-sigs/kueue/issues/5779)

### 2025-07-10T12:53:13Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-3057332852)

/assign

- 2025-07-10T12:53:15Z · @k8s-ci-robot assigned @vladikkuzn

### 2025-07-11T07:32:27Z · @lchrzaszcz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5373#issuecomment-3061033866)

/unassign

- 2025-07-11T07:32:31Z · @k8s-ci-robot unassigned @lchrzaszcz
- 2025-07-11T07:33:56Z · @lchrzaszcz referenced in kubernetes/org issue [#5696](https://github.com/kubernetes/org/issues/5696)
- 2025-07-18T08:36:07Z · @vladikkuzn referenced in PR [#6013](https://github.com/kubernetes-sigs/kueue/pull/6013)
- 2025-08-05T14:19:41Z · @k8s-ci-robot closed this (completed)
