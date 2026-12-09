---
kind: issue
number: 5624
title: "TAS cleanup: move optional parameters for FindTopologyAssignmentsForFlavor to options"
url: "https://github.com/kubernetes-sigs/kueue/issues/5624"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-11T13:55:36Z
updated: 2025-06-12T17:08:57Z
closed: 2025-06-12T17:08:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["kaisoz", "lchrzaszcz", "mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5634]
reactions: 0
comments: 3
---

# Issue #5624: TAS cleanup: move optional parameters for FindTopologyAssignmentsForFlavor to options

## Description

**What would you like to be cleaned**:

I would like to move optional parameters to FindTopologyAssignmentsForFlavor as [cache options](https://github.com/kubernetes-sigs/kueue/blob/9535437ade9479a691994dad69dbe093de50a3ef/pkg/cache/cache.go#L62-L99) (simulateEmpty and Workload). 

Similar pattern as for example 

**Why is this needed**:

Improve code readability by skipping optional parameters. 

These parameters are not essential for the function. For example when calling in [unit tests](https://github.com/kubernetes-sigs/kueue/blob/9535437ade9479a691994dad69dbe093de50a3ef/pkg/cache/tas_cache_test.go#L1928C26-L1928C58) we pass false and nil.

## Timeline

- 2025-06-11T13:55:37Z · @mimowo labels: added `kind/cleanup`

### 2025-06-11T13:56:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5624#issuecomment-2962902583)

@PBundyra @lchrzaszcz  ptal

cc @kaisoz @mbobrovskyi

### 2025-06-12T16:22:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5624#issuecomment-2967474436)

I think we should also use the opts for FindTopologyAssignmentsForWorkload, then we can just propagate them when calling `FindTopologyAssignmentsForFlavor` from that function.

### 2025-06-12T16:30:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5624#issuecomment-2967498919)

/assign

- 2025-06-12T16:30:17Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-06-12T16:43:26Z · @mimowo referenced in PR [#5634](https://github.com/kubernetes-sigs/kueue/pull/5634)
- 2025-06-12T17:08:57Z · @k8s-ci-robot closed this (completed)
