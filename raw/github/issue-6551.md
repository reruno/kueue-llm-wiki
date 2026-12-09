---
kind: issue
number: 6551
title: "TAS: Filter Node Reconcile events"
url: "https://github.com/kubernetes-sigs/kueue/issues/6551"
state: closed
state_reason: completed
author: "utam0k"
author_association: MEMBER
created: 2025-08-11T23:40:48Z
updated: 2025-08-21T19:41:08Z
closed: 2025-08-21T19:41:07Z
labels: []
milestone: null
assignees: ["Ladicle", "utam0k"]
participants: ["Ladicle", "mimowo", "tenzen-y", "utam0k"]
mentioned: ["utam0k"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #6551: TAS: Filter Node Reconcile events

## Description

The node reconciler used in TAS does not filter events. QueueInadmissibleWorkloads is called each time a reconciliation occurs.
https://github.com/kubernetes-sigs/kueue/blob/3ff67d04883d1e091400acfba120a02a348d3e66/pkg/controller/tas/resource_flavor.go#L151-L157

As a result, in large clusters, InadmissibleWorkloads may return to the heap before scanning the entire heap.

How about adding a filter to node events to avoid this issue? The kube-scheduler implementation may be helpful.
https://github.com/kubernetes/kubernetes/blob/ee065dfc80b5762d53c5d9d896a8cc4b1d9c6bd2/pkg/scheduler/framework/events.go#L161-L169

// I wasn't sure which issue template would be appropriate, so I created one from blank.

## Timeline

### 2025-08-12T07:04:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3177976563)

To mitigate the "too often reconciles" we implement [batching by 1s](https://github.com/kubernetes-sigs/kueue/blob/3ff67d04883d1e091400acfba120a02a348d3e66/pkg/controller/tas/resource_flavor.go#L133). 

Still, this sounds like a useful optimization. I think we can use the same list of Node properties: nodeChangeExtracters as in kube-scheduler (node labels which are primarily used by TAS are already included).

### 2025-08-12T08:04:59Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3178193251)

Let me add something about this optimization (@utam0k and I work in the same team). 
We've tested this behavior in our environment, and most of this reconciliation is triggered by the node's `LastHeartbeatTime` condition updates.  We use the kubelet default `node-status-update-frequency`,  so at least one unnecessary reconciliation will run every 10 seconds.

### 2025-08-12T08:19:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3178239421)

This seems to be a common starvation problem due to inadmissible workload updating regardless of TAS.
We have mitigation ways to resolve that `requeuingStrategy`. Did you optimize those (https://kueue.sigs.k8s.io/docs/tasks/manage/setup_wait_for_pods_ready/#enabling-waitforpodsready)? Especially `requeuingStrategy.timestamp`

### 2025-08-12T08:24:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3178271122)

> We've tested this behavior in our environment, and most of this reconciliation is triggered by the node's LastHeartbeatTime condition updates. 

+1, these would be helpful to skip reconciles triggered just by heartbeat.

### 2025-08-12T08:26:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3178280506)

> > We've tested this behavior in our environment, and most of this reconciliation is triggered by the node's LastHeartbeatTime condition updates.
> 
> +1, these would be helpful to skip reconciles triggered just by heartbeat.

SGTM as well.

### 2025-08-12T12:03:32Z · @utam0k commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3179034075)

/assign utam0k ladicle

- 2025-08-12T12:03:34Z · @k8s-ci-robot assigned @Ladicle
- 2025-08-12T12:03:34Z · @k8s-ci-robot assigned @utam0k

### 2025-08-12T12:07:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3179045327)

To clarify, I would like to start introducing a predicate or an event handler to filter out only `LastHeartbeatTime` updates for now.

- 2025-08-13T12:52:00Z · @utam0k referenced in PR [#6570](https://github.com/kubernetes-sigs/kueue/pull/6570)

### 2025-08-21T19:41:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3211855328)

/close 
by #6570

- 2025-08-21T19:41:07Z · @k8s-ci-robot closed this (completed)
- 2025-08-21T19:41:08Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6551#issuecomment-3211855596)
