---
kind: issue
number: 6245
title: "AFS: consider encapsulating the entry penalties logic within ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/6245"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-29T13:18:42Z
updated: 2025-09-05T09:15:29Z
closed: 2025-09-05T09:15:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6702]
reactions: 1
comments: 2
---

# Issue #6245: AFS: consider encapsulating the entry penalties logic within ClusterQueues

## Description

**What would you like to be cleaned**:

Currently Kueue scheduler is aware of the penalties and triggeres "fixing" of the ClusterQueues. 

I would like to investigate encapsulating the logic within ClusterQueues, at least so that they decide when to "rebuild" / "heapify" themselves. 

**Why is this needed**:

Drawbacks of the current design:
- Scheduler needs to know about the internals of the ClusterQueus - when Heapify/Rebuild needs to happen
- The access to ClusterQueues requires multiple calls, like HasPendingPenalties, Heapify etc, and the scope of locking is just one call. It means that results of the first call might get invalidated before the next call.

For example, we could consider a design in which scheduler just sets the penalties (or other controller), and the "Head()" function on Cluster Queue fixes the CQ if needed - if there are any pending penalties, then it would "rebuild" itself.

Similar design is often practiced in structures like self-balancing BFS trees, where the user of the structure does not need to "rebalance" the structure externally.

## Timeline

- 2025-07-29T13:18:43Z · @mimowo labels: added `kind/cleanup`

### 2025-07-29T13:18:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6245#issuecomment-3132508313)

cc @PBundyra @IrvingMg

### 2025-09-01T07:52:59Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6245#issuecomment-3241264518)

/assign

- 2025-09-01T07:53:02Z · @k8s-ci-robot assigned @IrvingMg
- 2025-09-02T10:22:36Z · @IrvingMg referenced in PR [#6702](https://github.com/kubernetes-sigs/kueue/pull/6702)
- 2025-09-05T09:15:29Z · @k8s-ci-robot closed this (completed)
