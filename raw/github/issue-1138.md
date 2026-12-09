---
kind: issue
number: 1138
title: "Skip checking if the cluster queue pending workloads need a change based on the snapshot revision"
url: "https://github.com/kubernetes-sigs/kueue/issues/1138"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-09-19T11:44:49Z
updated: 2024-01-31T15:15:13Z
closed: 2024-01-31T15:15:11Z
labels: ["lifecycle/stale"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #1138: Skip checking if the cluster queue pending workloads need a change based on the snapshot revision

## Description

The idea is to extend the snapshot used for visibility with its revision (consecutive integers). The clusterQueuePendingWorkloads in the status would also keep the version of the snapshot used.  

Then, we can short-circuit the check of the update of the status, based on comparing revisions. Note that, previously the deep equal check was performed when the lastChangeTime was greater than updateStatusInterval (see https://github.com/kubernetes-sigs/kueue/blob/ee5b6ba29a1bbed1574262e362182573c5f6fa5e/pkg/controller/core/clusterqueue_controller.go#L603), while after https://github.com/kubernetes-sigs/kueue/pull/1135 eliminates this optimization. With the revisions we can do better in both cases.

## Timeline

### 2023-09-19T11:45:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1725343095)

FYI @tenzen-y @alculquicondor

- 2023-09-19T11:46:05Z · @mimowo referenced in PR [#1135](https://github.com/kubernetes-sigs/kueue/pull/1135)

### 2023-09-19T13:04:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1725473740)

/assign

- 2023-09-19T13:04:48Z · @k8s-ci-robot assigned @mimowo

### 2023-09-19T16:30:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1726042985)

> The idea is to extend the snapshot used for visibility with its revision (consecutive integers). The clusterQueuePendingWorkloads in the status would also keep the version of the snapshot used.

@mimowo Does that mean that we will add `revision` field to clusterQueuePendingWorkloads?

https://github.com/kubernetes-sigs/kueue/blob/84ac9527110faf24f165b7966756484a711f3417/apis/kueue/v1beta1/clusterqueue_types.go#L218-L226

If the external other controllers and humans modify the `revision`, what happens? Just reconciliation will be triggered?

### 2023-09-19T16:38:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1726056308)

Yes, this is the idea. If a user changes manually to a lower version, then it would safe-heal by overriding with the current revision in the in-memory snapshot counter. If you bump to an arbitrarily high number, then (a) stop updating as this is not supported, or (b) detect that the value is higher than the current max, and override.

### 2023-09-19T18:01:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1726237053)

Is this worth? These checks happen in a reconciler, which can have multiple workers. Is the CPU usage relevant, when compared to the latency of the API call?

### 2023-09-20T07:03:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1727090166)

> Is this worth? These checks happen in a reconciler, which can have multiple workers. Is the CPU usage relevant, when compared to the latency of the API call?

Yeah, we anyway call `equality.Semantic.DeepEqual(cq.Status, oldStatus)` + send the request if there are differences. In the worst case scenario the DeepEqual for pendingWorkloadStatus needs to compare 4000 items, which seems negligible.

I'm happy to park it for now until we have some experiment, or user feedback that this is an issue.

- 2024-01-28T17:59:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1913675575)
- 2024-01-28T17:59:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-31T15:15:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1919309168)

/close 
This is a performance optimization to the feature we deprecate in favor of VisibilityOnDemand, see discussion under: https://github.com/kubernetes-sigs/kueue/issues/1099

- 2024-01-31T15:15:11Z · @k8s-ci-robot closed this (completed)
- 2024-01-31T15:15:12Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1138#issuecomment-1919309310)
