---
kind: issue
number: 1657
title: "Report the position of a Workload in a queue via the visibility API"
url: "https://github.com/kubernetes-sigs/kueue/issues/1657"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2024-01-26T17:53:34Z
updated: 2025-04-25T03:57:20Z
closed: 2025-04-25T03:57:18Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["alaypatel07"]
participants: ["alaypatel07", "alculquicondor", "highpon", "tenzen-y"]
mentioned: ["alaypatel07", "alculquicondor", "highpon", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 24
---

# Issue #1657: Report the position of a Workload in a queue via the visibility API

## Description

**What would you like to be added**:

Provide a visibility endpoint that returns the position of a workload in a LocalQueue or ClusterQueue.

This is a continuation of https://github.com/kubernetes-sigs/kueue/issues/168

**Why is this needed**:

To improve visibility to end users so they can estimate how long they will have to wait for their workloads to run

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-26T17:53:34Z · @alculquicondor labels: added `kind/feature`
- 2024-01-26T17:53:44Z · @alculquicondor referenced in issue [#168](https://github.com/kubernetes-sigs/kueue/issues/168)
- 2024-04-25T18:15:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2077882389)
- 2024-04-25T18:15:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-25T18:23:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2077897610)

/remove-lifecycle stale

- 2024-04-25T18:23:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-07-03T15:09:59Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2206477918)

/assign

- 2024-07-03T15:10:01Z · @k8s-ci-robot assigned @highpon

### 2024-07-03T15:15:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2206501069)

Note that this issue requires a design (in the keps/ folder) prior to implementation.

### 2024-07-03T17:07:10Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2206812552)

@alculquicondor 
Thanks for letting me know!
I have no experience writing KEP ... I would be glad to know if you have any resources to help me!

### 2024-07-03T18:26:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2206949767)

The best starting point would be to read the existing KEP for the visibility API.
https://github.com/kubernetes-sigs/kueue/tree/main/keps/168-2-pending-workloads-visibility

### 2024-07-06T05:20:08Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2211648195)

@alculquicondor 
I have a question.
Is what you want to accomplish with this issue to estimate the number of minutes until the pending workload is executed?

### 2024-07-08T16:23:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2214596966)

> @alculquicondor I have a question. Is what you want to accomplish with this issue to estimate the number of minutes until the pending workload is executed?

From my understanding, the answer is no. I would like to assume the goal of this enhancement is to provide the ability to specify workload name query parameters something like `/apis/visibility.kueue.x-k8s.io/v1alpha1/namespaces/default/localqueues/user-queue/pendingworkloads?workload=myworkload`.

### 2024-07-08T19:36:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2215021758)

yeah, we only want to know what is the current position of the workload in the queue.
We don't have the means to estimate the wait time at the moment (Kueue doesn't have long term memory).

However, this feature is a step towards that.

### 2024-08-26T21:14:59Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2311110621)

If this has not been worked on, I can help with making this feature possible. @alculquicondor @tenzen-y

### 2024-08-27T00:23:37Z · @highpon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2311336505)

@alaypatel07 
I have been too busy with work lately to work on this issue.
If you are able to get to it, I would be very grateful for your help in resolving this issue!

### 2024-08-27T01:41:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2311405998)

@alaypatel07 If you want to work on this issue, feel free to assign yourself with `/assign`.

### 2024-08-27T01:43:43Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2311407649)

yes I can help with this issue, thanks folks.

/assign

- 2024-08-27T01:43:45Z · @k8s-ci-robot assigned @alaypatel07

### 2024-08-27T01:50:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2311413425)

/unassign @highpon

- 2024-08-27T01:50:15Z · @k8s-ci-robot unassigned @highpon

### 2024-08-27T02:34:51Z · @alaypatel07 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2311453215)

@tenzen-y @alculquicondor I have been playing around the visibility API and I can create the kep for implementing
```
/apis/visibility.kueue.x-k8s.io/v1alpha1/namespaces/default/localqueues/user-queue/pendingworkloads?workload=myworkload
```
Since workload is a namespaced resource, I wonder if this feature should only apply on localqueues?

The issue with fetching the workload from cluster queue is two fold:
1. in order to correctly resolve the workload name in cluster queue, the URI will require additional arg workloadNamespace, something like this:
```
kubectl get --raw "/apis/visibility.kueue.x-k8s.io/v1alpha1/clusterqueues/cluster-queue/pendingworkloads?workloadName=myworkload&workloadNamespace=default"
```
2. The information on where the workload is in global queue is already available from localqueue response in `positionInClusterQueue` field so not sure why the same information will be needed from globalqueue URL. 

Any thoughts on this will be helpful, TIA

### 2024-08-27T15:09:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2312832853)

I don't think you should be piggy-backing on the existing URLs.
We should have a new URL just for workloads, something like this:

`/apis/visibility.kueue.x-k8s.io/v1alpha1/namespaces/<ns>/workloads/<name>`

The next question is whether it should present any information if it's not pending, and what it should present.

### 2024-08-27T16:13:57Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2312991798)

@alculquicondor out of curiosity why would having a new URL be preferable?

IIUC, visibility API w.r.t. workload only provides information about a workload on the queue and extending the existing URL will give users a way to filter the 1 WL out of all the pending ones
 May be in the future have an additional arg of label selector as query to filter from pending workloads URL.

Are there any use case that I'm missing which will be achieved better with a separate URL?

### 2024-08-27T17:19:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2313121403)

Think of it the other way: I want a way to know all the queueing information for a particular workload.

Then the endpoint gives me in which queue it's queued and what its position.

- 2024-11-25T17:30:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2498627468)
- 2024-11-25T17:30:14Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-26T03:07:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2499555383)

/remove-lifecycle stale

- 2024-11-26T03:07:05Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-02-24T03:32:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2677365735)
- 2025-02-24T03:32:16Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-03-26T03:37:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2753157638)
- 2025-03-26T03:37:13Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-04-25T03:57:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2829317379)
- 2025-04-25T03:57:18Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1657#issuecomment-2829317443)
- 2025-04-25T03:57:18Z · @k8s-ci-robot closed this (not_planned)
- 2026-07-17T16:24:38Z · @sohankunkerkar referenced in issue [#13159](https://github.com/kubernetes-sigs/kueue/issues/13159)
