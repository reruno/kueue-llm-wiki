---
kind: issue
number: 1833
title: "Local queues prometheus metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/1833"
state: closed
state_reason: not_planned
author: astefanutti
author_association: MEMBER
created: 2024-03-13T13:25:38Z
updated: 2025-11-09T08:06:10Z
closed: 2025-11-09T08:06:09Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["KPostOffice", "varshaprasad96"]
participants: ["alculquicondor", "astefanutti", "KPostOffice", "mimowo", "tenzen-y", "varshaprasad96"]
mentioned: ["alculquicondor", "astefanutti", "kpostoffice", "mimowo", "pbundyra", "tenzen-y", "varshaprasad96"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3673]
reactions: 0
comments: 37
---

# Issue #1833: Local queues prometheus metrics

## Description

**What would you like to be added**:

Expose Prometheus metrics for local queues, equivalent to the existing cluster queue metrics, but filtered and labeled by local queues.

Similarly to the visibility API, that serves information about pending workloads in local queues, it would be possible to get metrics like like pending workloads, admitted active workloads, resource usage, etc, for local queues.

If cardinality is a concern, those metrics could be exposed behind a feature flag.

**Why is this needed**:

Metrics about local queues can be useful for the batch users persona, so they can have visibility and historical trends about their workloads.

While some metrics are already available for cluster queues, exposing them to the batch users persona presents the following challenges / limitations:
* Cluster queues metrics are global and cannot be filtered by namespaces / tenants
* Querying "cluster-scoped" metrics in secured Prometheus instances is generally only authorised for cluster admin users that have access to all namespaces / tenants

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-13T13:25:38Z · @astefanutti labels: added `kind/feature`

### 2024-03-13T13:30:29Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994412534)

@alculquicondor @tenzen-y Do you think that'd be a useful / possible enhancement?

### 2024-03-13T13:58:54Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994473006)

> If cardinality is a concern, those metrics could be exposed behind a feature flag.

Yes, that's the primary concern. I wouldn't make it a feature flag, but a long-term configuration field.

### 2024-03-13T14:19:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994515161)

> @alculquicondor @tenzen-y Do you think that'd be a useful / possible enhancement?

I understand that this feature is so useful, but I have the same concern with @alculquicondor.
IIRC, previously, we had similar discussions when we designed Visibility/Visibility On-demand. 
So, if we introduce this feature, configurable this feature by [Config API](https://github.com/kubernetes-sigs/kueue/blob/74d17e38e76c2d8b47dbea74364aecc5529f3a78/config/components/manager/controller_manager_config.yaml) would be better.

Anyway, I guess that having a small KEP would be better since we may extend the existing Config API.

### 2024-03-13T15:11:56Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994629137)

That makes sense. There could be one or two options added to the Config API,  similar to the existing `.metrics.enableClusterQueueResources`, like `.metrics.enableLocalQueues` and `.metrics.enableLocalQueueResources`.

I can work on a small KEP if you guys give the green light.

### 2024-03-13T15:44:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994718080)

It seems simple enough.

### 2024-03-13T15:49:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994739191)

SGTM

### 2024-03-13T15:55:25Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-1994766335)

Thanks for your quick feedback! I'll work on it asap.

/assign

- 2024-03-13T15:55:26Z · @k8s-ci-robot assigned @astefanutti
- 2024-06-11T16:51:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2161211801)
- 2024-06-11T16:51:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-24T17:02:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2187024460)

@astefanutti are you still looking into this?

### 2024-06-25T06:51:32Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2188116855)

@alculquicondor I haven't, but hopefully we'll get back to it soon.

### 2024-06-25T06:51:42Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2188117111)

/remove-lifecycle stale

- 2024-06-25T06:51:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-06-25T06:51:55Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2188117431)

/unassign

- 2024-06-25T06:51:57Z · @k8s-ci-robot unassigned @astefanutti
- 2024-07-02T13:17:39Z · @varshaprasad96 referenced in PR [#2516](https://github.com/kubernetes-sigs/kueue/pull/2516)

### 2024-07-02T17:40:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2203934809)

@varshaprasad96, please write `/assign` in a comment to claim this issue. It's important to communicate that you are working on an issue so that other contributors don't try to work on the same thing.

### 2024-07-10T07:13:42Z · @varshaprasad96 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2219733444)

/assign

- 2024-07-10T07:13:43Z · @k8s-ci-robot assigned @varshaprasad96
- 2024-10-08T07:57:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2399123457)
- 2024-10-08T07:57:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-08T16:52:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2400375131)

/remove-lifecycle stale

@varshaprasad96 Do you still work on this enhancement?

- 2024-10-08T16:52:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-10-08T16:54:54Z · @varshaprasad96 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2400378776)

@tenzen-y  Yes. I'm planning to get the implementation PR up by next few days.

### 2024-10-08T16:56:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2400380741)

> @tenzen-y Yes. I'm planning to get the implementation PR up by next few days.

Awsome, thanks for your effort!

### 2024-11-18T16:52:34Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2483587869)

/assign

- 2024-11-18T16:52:36Z · @k8s-ci-robot assigned @KPostOffice

### 2024-11-18T17:22:27Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2483656251)

I've been working on the this KEP for the last couple days and overall it seemed pretty straightforward, until I got to adding the LocalQueueByStatus metric since afaict the status metric for CQs is a bubbling up of the internal [cq.status](https://github.com/kubernetes-sigs/kueue/blob/9987c0d730c1d226993428cc4709ca2b2e5142f4/pkg/cache/clusterqueue.go#L67). The only representation of LQ states exists inside the [CQ struct](https://github.com/kubernetes-sigs/kueue/blob/9987c0d730c1d226993428cc4709ca2b2e5142f4/pkg/cache/clusterqueue.go#L74), and I felt like adding all LQs to the cache struct felt wrong. My current thought is to add a new Type in metrics `LocalQueueStatus` which has the following values (`active`, `pending`, and `orphaned`) where the LQ will inherit the status from its CQ parent. If the parent is terminating the LQ status will move to pending and if the CQ is deleted then the status would move to orphaned. When reconciling the LQ to update status I can just directly grab the status from the CQ in cache.

### 2024-11-18T17:23:12Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2483658516)

cc @mimowo @PBundyra @tenzen-y

### 2024-11-19T14:29:52Z · @varshaprasad96 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2485875460)

@KPostOffice Could you elaborate on where exactly in `localqueue_controller` are you trying to update the metrics. IIUC - the local queue reconciler [watches](https://github.com/kubernetes-sigs/kueue/blob/b0665c7d41b998d490e1f5f8a15dba278836868e/pkg/controller/core/localqueue_controller.go#L298) the CQ, and any status updates would be reflected in [here](https://github.com/kubernetes-sigs/kueue/blob/b0665c7d41b998d490e1f5f8a15dba278836868e/pkg/controller/core/localqueue_controller.go#L110-L122).

>  I felt like adding all LQs to the cache struct felt wrong

Also, the local_queue has reference to the respective [cluster queue](https://github.com/kubernetes-sigs/kueue/blob/b0665c7d41b998d490e1f5f8a15dba278836868e/pkg/queue/local_queue.go#L34). Can't we just directly query CQ's [cache status](https://github.com/kubernetes-sigs/kueue/blob/b0665c7d41b998d490e1f5f8a15dba278836868e/pkg/controller/core/localqueue_controller.go#L61) instead while reporting metrics?

### 2024-11-19T15:52:58Z · @KPostOffice commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2486096408)

@varshaprasad96 I wasn't planning on adding the metrics to the `localqueue_controller` I was adding them to either `manager.go` or `cache` so that the metrics were reflective of Kueue's operational state, this is what is done for CQ status metrics, see [here](https://github.com/kubernetes-sigs/kueue/blob/b0665c7d41b998d490e1f5f8a15dba278836868e/pkg/cache/clusterqueue.go#L252). I'm having trouble figuring out how to exactly represent the LQ's status. I think it can just update when either:

1. a LQ is added
2. a LQ is updated
3. the LQ's underlying CQ status is updated

- 2024-11-21T20:59:55Z · @KPostOffice referenced in PR [#3609](https://github.com/kubernetes-sigs/kueue/pull/3609)
- 2024-11-27T18:22:07Z · @KPostOffice referenced in PR [#3673](https://github.com/kubernetes-sigs/kueue/pull/3673)
- 2024-11-28T07:49:50Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-12-05T15:06:05Z · @k8s-ci-robot closed this (completed)

### 2024-12-05T15:15:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2520597690)

/reopen 
we can use the issue for follow up API changes and Beta graduation.

- 2024-12-05T15:15:50Z · @k8s-ci-robot reopened this
- 2024-12-05T15:15:51Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2520597948)

### 2024-12-05T15:17:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2520601786)

Let's also update the documentation https://kueue.sigs.k8s.io/docs/reference/metrics/ to mention the LocalQueue metrics

### 2024-12-13T16:13:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2541787221)

I added a comment for the guarding this metric by Config API: https://github.com/kubernetes-sigs/kueue/pull/3673#discussion_r1884162004

I am still wondering if we should guard this metric by that.

### 2024-12-13T16:25:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2541809419)

As we discussed in https://github.com/kubernetes-sigs/kueue/pull/3673#discussion_r1884172427, we will introduce the feature knob to the Config API in the v0.11 version, and then we will guard the slown down Prometheus query performance.

- 2025-02-20T20:32:34Z · @KPostOffice referenced in PR [#4337](https://github.com/kubernetes-sigs/kueue/pull/4337)
- 2025-03-12T20:25:21Z · @KPostOffice referenced in PR [#4581](https://github.com/kubernetes-sigs/kueue/pull/4581)
- 2025-03-13T17:00:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2722006742)
- 2025-03-13T17:00:05Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-13T17:06:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2722027085)

/remove-lifecycle stale

- 2025-03-13T17:06:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-16T11:57:48Z · @mimowo referenced in issue [#5002](https://github.com/kubernetes-sigs/kueue/issues/5002)
- 2025-06-11T17:10:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2963581386)
- 2025-06-11T17:10:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-11T17:36:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-2963650068)

/remove-lifecycle stale

- 2025-06-11T17:36:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)
- 2025-07-16T08:24:37Z · @mimowo referenced in issue [#5989](https://github.com/kubernetes-sigs/kueue/issues/5989)
- 2025-09-09T17:38:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-3271688300)
- 2025-09-09T17:38:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-10T07:17:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-3273642939)

@tenzen-y I want to re-evaluate this entire KEP. 

Rather than introducing new metrics, I would like to have an extra label "local_queue" in the existing once. 

For users concerns with the cardinality, we could have configuration indicating that value for "local_queue" is left empty.

I propose similar apporach inspired by the recent proposal to introduce workload_priority label. https://github.com/kubernetes-sigs/kueue/issues/5989

- 2025-10-10T07:28:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-3388636117)
- 2025-10-10T07:28:28Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-09T08:06:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-3507643393)
- 2025-11-09T08:06:09Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-09T08:06:10Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1833#issuecomment-3507643451)
