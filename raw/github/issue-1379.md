---
kind: issue
number: 1379
title: "Confusing QueueingStrategy API description"
url: "https://github.com/kubernetes-sigs/kueue/issues/1379"
state: closed
state_reason: completed
author: "yaroslava-serdiuk"
author_association: MEMBER
created: 2023-11-29T11:01:09Z
updated: 2024-02-27T13:57:35Z
closed: 2024-02-27T13:57:35Z
labels: ["kind/support", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["aleksandra-malinowska", "tenzen-y", "yaroslava-serdiuk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #1379: Confusing QueueingStrategy API description

## Description

From API: 
```
type QueueingStrategy string

const (
	// StrictFIFO means that workloads are ordered strictly by creation time.
	// Older workloads that can't be admitted will block admitting newer
	// workloads even if they fit available quota.
	StrictFIFO QueueingStrategy = "StrictFIFO"

	// BestEffortFIFO means that workloads are ordered by creation time,
	// however older workloads that can't be admitted will not block
	// admitting newer workloads that fit existing quota.
	BestEffortFIFO QueueingStrategy = "BestEffortFIFO"
)
```

however in fact we use priority queueing: 
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/queue/cluster_queue_strict_fifo.go#L47

I found it confusing and doesn't correspond to the API description.

## Timeline

- 2023-11-29T11:01:09Z · @yaroslava-serdiuk labels: added `kind/support`

### 2023-11-29T11:06:01Z · @aleksandra-malinowska commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1379#issuecomment-1831682704)

+1, also got confused by this. If we can't change strategy names, maybe sth like this would help?

```
	// StrictFIFO means that workloads of the same priority are ordered strictly by creation time.
	(...)
	// BestEffortFIFO means that workloads of the same priority are ordered by creation time,
```

### 2023-11-29T11:18:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1379#issuecomment-1831702010)

We mention priority in this document: https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#queueing-strategy
So, I guess that we missed to update the API description.

### 2023-11-29T12:04:36Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1379#issuecomment-1831767719)

If we can't change names, maybe worth introduce the new proper names and depreciate those ones?

- 2024-02-27T13:02:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1379#issuecomment-1966500000)
- 2024-02-27T13:02:28Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-27T13:57:35Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1379#issuecomment-1966609661)

The comments were updated in https://github.com/kubernetes-sigs/kueue/pull/1399

- 2024-02-27T13:57:35Z · @yaroslava-serdiuk closed this (completed)
