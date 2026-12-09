---
kind: issue
number: 6244
title: "Generalize the updateSliceCountsToMinimum and updateCountsToMinimum code"
url: "https://github.com/kubernetes-sigs/kueue/issues/6244"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-07-29T13:11:00Z
updated: 2025-09-24T08:10:18Z
closed: 2025-09-24T08:10:18Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["lchrzaszcz", "vladikkuzn"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6733]
reactions: 0
comments: 1
---

# Issue #6244: Generalize the updateSliceCountsToMinimum and updateCountsToMinimum code

## Description

**What would you like to be cleaned**:
After introducing [PodSet grouping](https://github.com/kubernetes-sigs/kueue/pull/5845) in one of the [comments](https://github.com/kubernetes-sigs/kueue/pull/5845#discussion_r2228484296) it has been suggested that we have a duplicated logic on two functions:
- `updateSliceCountsToMinimum`
- `updateCountsToMinimum`

Both functions contain conditional logic depending on the remaining leader pods, however, logic on both branches is quite similar. In this issue we would like to explore possibilities to deduplicate that logic.

**Why is this needed**:
TAS algorithm grew in complexity due to the number of recently added features. This issue will potentially remove a lot of code and make code more generic and easy to understand.

## Timeline

- 2025-07-29T13:11:02Z · @lchrzaszcz labels: added `kind/cleanup`
- 2025-07-29T13:12:05Z · @lchrzaszcz referenced in PR [#5845](https://github.com/kubernetes-sigs/kueue/pull/5845)

### 2025-09-01T08:42:32Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6244#issuecomment-3241445454)

/assign

- 2025-09-01T08:42:34Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-09-05T08:36:24Z · @vladikkuzn referenced in PR [#6733](https://github.com/kubernetes-sigs/kueue/pull/6733)
- 2025-09-24T08:10:18Z · @k8s-ci-robot closed this (completed)
