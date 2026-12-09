---
kind: issue
number: 5779
title: "Write a unit test to make sure `sliceState` is set to 0 between TAS fitting consecutive PodSets in a single Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/5779"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-06-26T09:53:37Z
updated: 2025-09-08T10:59:29Z
closed: 2025-09-08T10:59:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi", "vladikkuzn"]
participants: ["lchrzaszcz", "mbobrovskyi", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6576]
reactions: 0
comments: 2
---

# Issue #5779: Write a unit test to make sure `sliceState` is set to 0 between TAS fitting consecutive PodSets in a single Workload

## Description

**What would you like to be cleaned**:
Slice-level topology in Kueue TAS has been added recently:
- https://github.com/kubernetes-sigs/kueue/pull/5596 - new API 
- https://github.com/kubernetes-sigs/kueue/pull/5353 - TAS algorithm change
- https://github.com/kubernetes-sigs/kueue/pull/5582 - validation of the annotations

As suggested in a [comment](https://github.com/kubernetes-sigs/kueue/pull/5353#discussion_r2142290756) we should add unit test with two or more PodSets that check if we actually reset the `sliceState` between trying to fit consecutive PodSets from the same Workload.

It would be best to tackle [this](https://github.com/kubernetes-sigs/kueue/issues/5373) task first to add a new test in already consolidated suite.

**Why is this needed**:
As far as I know we had a hard to track bug connected with not resetting `state`, which is similar to `sliceState`. Given that, we should write a test for this as it is easy to break in the future.

## Timeline

- 2025-06-26T09:53:39Z · @lchrzaszcz labels: added `kind/cleanup`

### 2025-07-10T11:06:22Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5779#issuecomment-3056962876)

/assign

- 2025-07-10T11:06:25Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-07-11T07:33:56Z · @lchrzaszcz referenced in kubernetes/org issue [#5696](https://github.com/kubernetes/org/issues/5696)

### 2025-08-11T08:41:11Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5779#issuecomment-3173779994)

/assign

- 2025-08-11T08:41:12Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-08-13T21:45:30Z · @vladikkuzn referenced in PR [#6576](https://github.com/kubernetes-sigs/kueue/pull/6576)
- 2025-09-08T10:59:29Z · @k8s-ci-robot closed this (completed)
