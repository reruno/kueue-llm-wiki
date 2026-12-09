---
kind: issue
number: 6243
title: "AFS: rename functions on ClusterQueues to avoid leaking implementation details about heaps"
url: "https://github.com/kubernetes-sigs/kueue/issues/6243"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-29T13:00:23Z
updated: 2025-07-30T15:36:31Z
closed: 2025-07-30T15:36:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6287]
reactions: 0
comments: 2
---

# Issue #6243: AFS: rename functions on ClusterQueues to avoid leaking implementation details about heaps

## Description

**What would you like to be cleaned**:

Currently, the implementation of AFS leaks implementation details to scheduler, for example: https://github.com/kubernetes-sigs/kueue/blob/2c0cb71c6d49a2066b9c4dbf99a908cd3f247c0d/pkg/scheduler/scheduler.go#L198-L201

Currently the function is named Heapify... leaks the implementation detail of the ClusterQueue as a heap. However, I would prefer to keep the API agnostic of the internals. We can rename it to "Repair" or "Rebuild".

**Why is this needed**:

It is anti-pattern to leak implementation details in the public API of a struct. Using heaps by ClusterQueues is an implementation detail. We have considered a couple of times in the past to change the underlying structure to BFS trees, or nested heaps.

## Timeline

- 2025-07-29T13:00:25Z · @mimowo labels: added `kind/cleanup`

### 2025-07-29T13:00:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6243#issuecomment-3132435009)

cc @PBundyra @IrvingMg

### 2025-07-29T13:30:38Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6243#issuecomment-3132557757)

/assign

- 2025-07-29T13:30:40Z · @k8s-ci-robot assigned @IrvingMg
- 2025-07-30T13:39:34Z · @IrvingMg referenced in PR [#6287](https://github.com/kubernetes-sigs/kueue/pull/6287)
- 2025-07-30T15:36:31Z · @k8s-ci-robot closed this (completed)
