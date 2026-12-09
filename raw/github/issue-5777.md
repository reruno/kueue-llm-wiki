---
kind: issue
number: 5777
title: "Validate upper-bound of slice size"
url: "https://github.com/kubernetes-sigs/kueue/issues/5777"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-06-26T09:25:15Z
updated: 2025-07-28T10:06:31Z
closed: 2025-07-28T10:06:31Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["lchrzaszcz", "mykysha", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5967]
reactions: 0
comments: 3
---

# Issue #5777: Validate upper-bound of slice size

## Description

**What would you like to be cleaned**:
Slice-level topology in Kueue TAS has been added recently:
- https://github.com/kubernetes-sigs/kueue/pull/5596 - new API 
- https://github.com/kubernetes-sigs/kueue/pull/5353 - TAS algorithm change
- https://github.com/kubernetes-sigs/kueue/pull/5582 - validation of the annotations

In the last PR we validate that slice size is greater than 0, however we should also validate that it is lower than the number of pods in PodSet.

**Why is this needed**:
Values greater than the number of pods in a PodSet make no sense. In edge cases, setting that number to a high value might result in calculating number of slices as 0.

## Timeline

- 2025-06-26T09:25:16Z · @lchrzaszcz labels: added `kind/cleanup`

### 2025-06-26T09:25:59Z · @lchrzaszcz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5777#issuecomment-3007814927)

There is a draft PR with my experiment how to tackle that problem: https://github.com/kubernetes-sigs/kueue/pull/5618

### 2025-06-26T16:24:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5777#issuecomment-3009055480)

/remove-kind cleanup
/kind feature

Actually, this is an enhancement to improve UX so that users can avoid accidental errors.

- 2025-06-26T16:24:23Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/cleanup`

### 2025-07-04T08:41:23Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5777#issuecomment-3035004110)

/assign

- 2025-07-04T08:41:25Z · @k8s-ci-robot assigned @mykysha
- 2025-07-11T07:33:56Z · @lchrzaszcz referenced in kubernetes/org issue [#5696](https://github.com/kubernetes/org/issues/5696)
- 2025-07-14T12:08:02Z · @mykysha referenced in PR [#5967](https://github.com/kubernetes-sigs/kueue/pull/5967)
- 2025-07-28T10:06:31Z · @k8s-ci-robot closed this (completed)
