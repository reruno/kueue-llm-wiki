---
kind: issue
number: 4000
title: "Commonize the code for checking if workload is managed by Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/4000"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-17T16:23:24Z
updated: 2025-02-26T09:38:33Z
closed: 2025-02-26T09:38:33Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4311]
reactions: 0
comments: 4
---

# Issue #4000: Commonize the code for checking if workload is managed by Kueue

## Description

**What would you like to be cleaned**:

As in the [comment](https://github.com/kubernetes-sigs/kueue/pull/3515/files#r1920426554) we have two instances of the same logic:
1. in [WorkloadShouldBeSuspended](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/defaults.go#L49-L57) - first two checks
2. and in the new LWS PR we have IsManagedByKueue

**Why is this needed**:

To avoid duplication of complex logic, and so to reduce a chance of bugs.

## Timeline

- 2025-01-17T16:23:24Z · @mimowo labels: added `kind/cleanup`

### 2025-01-17T16:23:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4000#issuecomment-2598721231)

/assign @mbobrovskyi

- 2025-01-17T16:23:32Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-01-17T17:00:16Z · @mimowo referenced in issue [#3232](https://github.com/kubernetes-sigs/kueue/issues/3232)

### 2025-01-28T15:21:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4000#issuecomment-2619312221)

@mbobrovskyi is it still a valid task?

### 2025-01-30T07:32:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4000#issuecomment-2623745243)

> [@mbobrovskyi](https://github.com/mbobrovskyi) is it still a valid task?

Yes, we need to use IsManagedByKueue function here https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobframework/defaults.go#L55-L57 and also need to check other places.

### 2025-01-30T07:58:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4000#issuecomment-2623782920)

Thanks!

- 2025-02-19T09:53:17Z · @mbobrovskyi referenced in PR [#4311](https://github.com/kubernetes-sigs/kueue/pull/4311)
- 2025-02-26T09:38:33Z · @k8s-ci-robot closed this (completed)
