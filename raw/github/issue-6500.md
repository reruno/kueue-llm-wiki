---
kind: issue
number: 6500
title: "Preemption: commonize code for checking if candidates satisfy preemption policy"
url: "https://github.com/kubernetes-sigs/kueue/issues/6500"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-08T09:48:43Z
updated: 2025-10-16T11:50:05Z
closed: 2025-10-16T11:50:05Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["j-skiba"]
participants: ["j-skiba", "mimowo"]
mentioned: ["gabesaba", "pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7269]
reactions: 1
comments: 2
---

# Issue #6500: Preemption: commonize code for checking if candidates satisfy preemption policy

## Description

**What would you like to be cleaned**:

Commonize the logic responsible for determining if candidates satisfy the preemption policy:
- [findCandidates](https://github.com/kubernetes-sigs/kueue/blob/d9645bd2be2ed7d767a3e71c2f6c3e8906c9eccf/pkg/scheduler/preemption/preemption.go#L417) used for fair sharing
- [satisfiesPreemptionPolicy](https://github.com/kubernetes-sigs/kueue/blob/d9645bd2be2ed7d767a3e71c2f6c3e8906c9eccf/pkg/scheduler/preemption/classical/hierarchical_preemption.go#L105-L122) used for classical preemption

**Why is this needed**:

The logic for filtering candidates is the same for all modes, yet non-trivial, especially when it comes to LowerOrNewerEqualPriority and so we don't want to duplicate the code.

## Timeline

- 2025-08-08T09:48:45Z · @mimowo labels: added `kind/cleanup`

### 2025-08-08T09:48:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6500#issuecomment-3167267780)

cc @gabesaba @pajakd @PBundyra

### 2025-10-13T12:41:51Z · @j-skiba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6500#issuecomment-3397371488)

/assign

- 2025-10-13T12:41:53Z · @k8s-ci-robot assigned @j-skiba
- 2025-10-15T06:27:50Z · @j-skiba referenced in PR [#7269](https://github.com/kubernetes-sigs/kueue/pull/7269)
- 2025-10-16T11:50:05Z · @k8s-ci-robot closed this (completed)
