---
kind: issue
number: 6239
title: "AFS: avoid heapifying ClusterQueus which don't require it"
url: "https://github.com/kubernetes-sigs/kueue/issues/6239"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-29T12:27:56Z
updated: 2025-07-30T18:21:10Z
closed: 2025-07-30T18:21:09Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["irvingmg", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6258]
reactions: 0
comments: 6
---

# Issue #6239: AFS: avoid heapifying ClusterQueus which don't require it

## Description

**What would you like to be added**:

Currently we call inside Scheduler this https://github.com/kubernetes-sigs/kueue/blob/2b55cef4a8e57f7fa4c2dd07394ee42150905b88/pkg/scheduler/scheduler.go#L199

However, heapifying cluster queues is costly so we should scope it to only doing this for CQs which use AFS, and have pending entry penalties.

**Why is this needed**:

To optimize performance of scheduling since performance of scheduling is quite important.

## Timeline

- 2025-07-29T12:27:57Z · @mimowo labels: added `kind/feature`

### 2025-07-29T12:28:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6239#issuecomment-3132274946)

cc @IrvingMg @PBundyra 
/remove-kind feature
/kind cleanup

- 2025-07-29T12:28:20Z · @k8s-ci-robot labels: added `kind/cleanup`; removed `kind/feature`

### 2025-07-29T13:10:39Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6239#issuecomment-3132475379)

Currently, heapifying happens if AFS is enabled and there are pending entry penalties:
https://github.com/kubernetes-sigs/kueue/blob/2c0cb71c6d49a2066b9c4dbf99a908cd3f247c0d/pkg/scheduler/scheduler.go#L198-L199

But  I think we can still add a third condition to check whether the ClusterQueue uses AFS, based on the presence of AdmissionScope:
https://github.com/kubernetes-sigs/kueue/blob/2c0cb71c6d49a2066b9c4dbf99a908cd3f247c0d/pkg/queue/cluster_queue.go#L88

### 2025-07-29T13:27:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6239#issuecomment-3132546489)

Yes, exactly.

### 2025-07-29T13:28:49Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6239#issuecomment-3132551298)

/assign

- 2025-07-29T13:28:51Z · @k8s-ci-robot assigned @IrvingMg
- 2025-07-30T18:16:32Z · @IrvingMg referenced in PR [#6258](https://github.com/kubernetes-sigs/kueue/pull/6258)

### 2025-07-30T18:21:04Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6239#issuecomment-3137393153)

/close

Fixed it in #6258

- 2025-07-30T18:21:09Z · @k8s-ci-robot (bot): @IrvingMg: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6239#issuecomment-3137393371)
- 2025-07-30T18:21:09Z · @k8s-ci-robot closed this (completed)
