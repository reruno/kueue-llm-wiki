---
kind: issue
number: 168
title: "A summary of Workloads order in queues"
url: "https://github.com/kubernetes-sigs/kueue/issues/168"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-31T17:53:44Z
updated: 2024-01-26T17:53:48Z
closed: 2024-01-26T17:53:47Z
labels: ["kind/feature", "priority/backlog", "lifecycle/frozen", "kind/ux"]
milestone: null
assignees: ["mimowo"]
participants: ["ahg-g", "alculquicondor", "maaft", "mimowo", "tenzen-y"]
mentioned: ["ahg-g", "alculquicondor", "maaft", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [991]
reactions: 2
comments: 16
---

# Issue #168: A summary of Workloads order in queues

## Description

**What would you like to be added**:

For a pending Workload, I would like to know how many pods are ahead of it.

Of course, this has to be in a best-effort fashion, but it could get pretty accurate in a cluster with lots of long running jobs.

However, this is not trivial to implement, as we use a heap, not a literal queue.

**Why is this needed**:

To provide some level of prediction to end-users for how long their workload will be queued.

## Timeline

- 2022-03-31T17:53:44Z · @alculquicondor labels: added `kind/feature`
- 2022-04-09T04:42:33Z · @ahg-g changed the title from "Include ClusterQueue depth in QueuedWorkload status"

### 2022-04-09T04:52:04Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1093687987)

Another concern is that for each update to the queue (new Workload added or removed), many Workloads statuses will need to be reconciled. This is expensive and can't be batched since the updates will need to be done for individual objects.

Perhaps we can update the `Queue` status with the order of the workloads, up to a specific limit. The order includes the workload name and its rank in the `ClusterQueue`.

- 2022-04-13T01:59:41Z · @ahg-g labels: added `kind/ux`
- 2022-04-13T02:19:23Z · @ahg-g labels: added `priority/backlog`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-12T03:12:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1181265381)
- 2022-07-12T03:12:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T13:14:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1181746114)

/lifecycle frozen

- 2022-07-12T13:14:32Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2023-02-07T10:29:10Z · @maaft commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1420544608)

I'm also very interested in this feature. Has there been any work in this direction? Are there workarounds that I can use **now**?

### 2023-02-07T14:45:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1420893713)

No progress yet. The exact number is hard to calculate or even keep accurate, depending on how fast jobs are being created. It might be easier to give a time estimate based on historical data?

Feel free to add proposals.

cc @mimowo

### 2023-02-08T07:49:38Z · @maaft commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1422174008)

I mean the obvious solution would be to switch out the heap you mentioned for actual (distributed) queue(s). 

Out of curiosity, what were the reasons to use a heap data-structure when implementing a "kueue"? And what kind of heap are you using? Knowing this, I can better start to think about proposals.

But another quick suggestion would be to store:

**Per Queue**:
- current max position int64 `m`
- number of processed elements int64 `p`
- when a workload finishes, increment `p`.

**Per Workload**:
- has an index parameter `i` int64
- on creation: `i = m` ( also update queue's max positon)

Then, a workloads queue position could be evaluated as `pos = i - p`.

In this way, we'd only need to update 2 variables per queue instead of every node.

Of course one have to figure out what happens when a workload is deleted, but I'm optimistic that a solution can be found. E.g.
- store indices that were deleted
- queue position: `pos = i - p - number_of_deleted_items_before_the_node`
- some smart mechanism for housekeeping to decrease storage requirements

### 2023-02-08T09:31:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1422296536)

@maaft IIUC the complication with the proposal is that workloads are ordered by priority and creationTimestamp's: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/queue/cluster_queue_strict_fifo.go#L48-L58. So for a newly created workload with the highest priority the position will be `pos=1` (not `i-p`).

Two proposals from me (I suppose the ideas can be combined):
1. extend the kubectl describe command with the computed information. The on-the-fly computation could probably use the cache and would only happen on demand - when `kubectl describe` is invoked.
2. a dedicated CRD, say `WorkloadQueueOrder` which in the `Reconcile` loop would update its status with the workload order within a ClusterQueue, similarly as @ahg-g  suggested with the `Queue` status, but extract the information to a dedicated CRD to avoid conflicts with other BAU updates.

@alculquicondor @ahg-g @maaft WDYT?

### 2023-02-08T15:10:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1422748561)

Correct, a heap allows us to efficiently maintain a head that satisfies the criteria: `O(log(n))` insertion, `O(1)` query. A red-black tree could potentially give us similar performance, but there is no built-in implementation in golang. We probably shouldn't implement our own, but use a well tested implementation.

A linked-list based queue would probably be too slow in clusters with lots of jobs.

Back to proposals from @mimowo:
1. `kubectl describe` can't access information from cache or even trigger an on-the-fly computation, unless it's all client-side. Unless I misunderstood the suggestion.
2. I would not encourage yet another object, for performance reasons of etcd/apiserver. We should probably maintain the status of the Workloads somehow. But ideally it should be best-effort, to avoid consuming valuable QPS.

### 2023-02-08T15:21:01Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1422765601)

> 1. `kubectl describe` can't access information from cache or even trigger an on-the-fly computation, unless it's all client-side. Unless I misunderstood the suggestion.

I was hoping to be able to instantiate a `kubectl describe` handler for workloads, passing it a pointer to cache so that it has access. Once created register it as a handler in the extension point for `kubectl describe`. However, I haven't investigated yet if the API of the extension point actually allows to create such a handler.

### 2023-02-08T23:20:38Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1423367042)

@mimowo Which cache are you referring to?

### 2023-02-09T07:34:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1423756133)

> @mimowo Which cache are you referring to?

The Kueue's server side cache. There is server-side printing: https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#additional-printer-columns, but apparently it only allows to use `jsonPath` syntax to compute the value, so seems no go. I was hoping the API would allow to run custom code to compute the value.

- 2023-05-15T06:49:30Z · @tenzen-y referenced in issue [#770](https://github.com/kubernetes-sigs/kueue/issues/770)

### 2023-07-11T13:29:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1630837981)

/assign @mimowo

- 2023-07-11T13:29:43Z · @k8s-ci-robot assigned @mimowo
- 2023-07-11T13:30:23Z · @alculquicondor changed the title from "Include ClusterQueue depth in Workload status"
- 2023-07-11T13:32:22Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)
- 2023-07-11T18:43:14Z · @alculquicondor referenced in PR [#967](https://github.com/kubernetes-sigs/kueue/pull/967)
- 2023-07-17T13:24:20Z · @mimowo referenced in PR [#991](https://github.com/kubernetes-sigs/kueue/pull/991)
- 2023-08-08T10:10:17Z · @k8s-ci-robot closed this (completed)

### 2023-08-08T10:11:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1669327025)

/reopen

- 2023-08-08T10:11:25Z · @k8s-ci-robot reopened this
- 2023-08-08T10:11:26Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1669327111)
- 2023-09-05T07:12:08Z · @mimowo referenced in PR [#1069](https://github.com/kubernetes-sigs/kueue/pull/1069)
- 2023-09-25T08:21:09Z · @mimowo referenced in issue [#1159](https://github.com/kubernetes-sigs/kueue/issues/1159)
- 2023-10-24T16:28:49Z · @PBundyra referenced in PR [#1251](https://github.com/kubernetes-sigs/kueue/pull/1251)
- 2023-10-26T13:03:39Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)
- 2023-10-30T16:31:45Z · @PBundyra referenced in PR [#1300](https://github.com/kubernetes-sigs/kueue/pull/1300)
- 2023-11-27T10:24:02Z · @PBundyra referenced in PR [#1362](https://github.com/kubernetes-sigs/kueue/pull/1362)
- 2023-11-29T10:15:27Z · @PBundyra referenced in issue [#1377](https://github.com/kubernetes-sigs/kueue/issues/1377)
- 2024-01-26T17:51:24Z · @alculquicondor changed the title from "A summary of Workloads' depth in queues"
- 2024-01-26T17:51:48Z · @alculquicondor changed the title from "A summary of Workloads order in ClusterQueues"
- 2024-01-26T17:53:34Z · @alculquicondor referenced in issue [#1657](https://github.com/kubernetes-sigs/kueue/issues/1657)

### 2024-01-26T17:53:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1912456377)

/close

Follow up split in https://github.com/kubernetes-sigs/kueue/issues/1657

- 2024-01-26T17:53:47Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/168#issuecomment-1912456458)
- 2024-01-26T17:53:47Z · @k8s-ci-robot closed this (completed)
