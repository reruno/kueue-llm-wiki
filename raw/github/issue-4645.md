---
kind: issue
number: 4645
title: "HierarchicalCohorts: Introduce a helper function to iterate to the root"
url: "https://github.com/kubernetes-sigs/kueue/issues/4645"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-17T10:22:09Z
updated: 2025-03-17T10:24:00Z
closed: 2025-03-17T10:23:58Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mimowo"]
mentioned: ["gabesaba"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #4645: HierarchicalCohorts: Introduce a helper function to iterate to the root

## Description

**What would you like to be cleaned**:

In a couple of places in the code we loop to iterate to the root, examples:
- https://github.com/kubernetes-sigs/kueue/pull/4572/files/fc1aaa51dae1c5e8ed7280b0483e343e575cd5be#diff-92413f1d0b96fa9ae57fe83440a2114578ac55edf9b7f108fef4d983b1cb8d81R36-R42
- https://github.com/kubernetes-sigs/kueue/pull/4572/files/fc1aaa51dae1c5e8ed7280b0483e343e575cd5be#diff-92413f1d0b96fa9ae57fe83440a2114578ac55edf9b7f108fef4d983b1cb8d81R52-R59
- https://github.com/kubernetes-sigs/kueue/pull/4572/files/fc1aaa51dae1c5e8ed7280b0483e343e575cd5be#diff-c791c7f8f43735ff11274e29bfe6eb9320dfc913d4a5a0f14b3ba03038b076b4R70-R74
- https://github.com/kubernetes-sigs/kueue/blob/f82aae0ba5a16cd6e3346d5d8d6b87772eba14f7/pkg/scheduler/fair_sharing_iterator.go#L212-L218

**Why is this needed**:

To make the "business logic" code not be mixed with technical iteration over the tree. (Single Level of Abstraction principle).

In some cases like [this](https://github.com/kubernetes-sigs/kueue/blob/f82aae0ba5a16cd6e3346d5d8d6b87772eba14f7/pkg/scheduler/fair_sharing_iterator.go#L207-L217) it also leads to a small duplication of code (DRY principle).

## Timeline

- 2025-03-17T10:22:09Z · @mimowo labels: added `kind/cleanup`

### 2025-03-17T10:22:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4645#issuecomment-2728964776)

cc @gabesaba

- 2025-03-17T10:23:20Z · @mimowo referenced in PR [#4572](https://github.com/kubernetes-sigs/kueue/pull/4572)

### 2025-03-17T10:23:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4645#issuecomment-2728969543)

/close
as duplicate of https://github.com/kubernetes-sigs/kueue/issues/4644

- 2025-03-17T10:23:58Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4645#issuecomment-2728969821)
- 2025-03-17T10:23:58Z · @k8s-ci-robot closed this (completed)
