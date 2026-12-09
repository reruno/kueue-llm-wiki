---
kind: issue
number: 1243
title: "Support assign more resources to Partial Admitted job when there are some idle resources"
url: "https://github.com/kubernetes-sigs/kueue/issues/1243"
state: open
author: "KunWuLuan"
author_association: MEMBER
created: 2023-10-23T12:16:54Z
updated: 2024-09-11T17:49:30Z
closed: null
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["alculquicondor", "KunWuLuan", "mimowo", "tenzen-y", "trasc"]
mentioned: ["andrewsykim", "vicentefb"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 14
---

# Issue #1243: Support assign more resources to Partial Admitted job when there are some idle resources

## Description

**What would you like to be added**:
If there is no pending workloads in ClusterQueue, a partial admitted workload can get more resource by a reclaiming schedule.

**Why is this needed**:
For example, two workloads are running in cluster. Both of them have 2 pods and each pod uses 1 GPU. When one of the workload completed, the other workload should have 4 GPUs to use.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-23T12:16:54Z · @KunWuLuan labels: added `kind/feature`

### 2023-10-23T12:17:44Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1775065617)

If needed, I can work on this issue. 👋 👋 👋

### 2023-10-23T12:30:03Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1775086080)

There main  issue , in my opinion , is that the changes in pod counts to the actual job is done in `RunWithPodSetsInfo`, pass this point, at least for batch/job to change the count we'll need to Stop and Restart the job.

Also just changing the counts in the Quota Reservation, without Eviction, can have implications to Admission Checks also.

### 2023-10-23T15:09:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1775424060)

I'm supportive, but please prepare a KEP. Note some work in this direction https://github.com/kubernetes-sigs/kueue/issues/1038

The tricky part is preventing this race condition:
1. The scheduler creates a snapshot and is admitting a new workload
2. The new partial admission with resize feature increases the size of the job.
3. Resources are over-committed.

### 2023-10-23T15:10:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1775425962)

cc @andrewsykim, as this relates to #77

- 2024-01-30T22:31:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1918015006)
- 2024-01-30T22:31:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-07T21:32:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1932973889)

/remove-lifecycle stale

- 2024-02-07T21:32:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-02-08T13:30:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-1934130577)

cc @andrewsykim @vicentefb

- 2024-05-08T13:58:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2100643164)
- 2024-05-08T13:58:31Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-06-07T14:38:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2154983018)
- 2024-06-07T14:38:34Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-06-12T12:03:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2162837651)

/remove-lifecycle stale

### 2024-06-12T12:04:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2162838264)

/remove-lifecycle rotten

- 2024-06-12T12:04:08Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2024-09-10T12:38:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2340614996)
- 2024-09-10T12:38:32Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-11T17:13:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2344248648)

/lifecycle frozen

I guess that this depends on https://github.com/kubernetes-sigs/kueue/issues/77.

- 2024-09-11T17:13:33Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2024-09-11T17:49:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1243#issuecomment-2344318392)

>I guess that this depends on https://github.com/kubernetes-sigs/kueue/issues/77.

It matches my understanding.

- 2024-09-24T11:06:41Z · @KunWuLuan referenced in PR [#2976](https://github.com/kubernetes-sigs/kueue/pull/2976)
- 2026-03-16T11:04:44Z · @tradeqvest referenced in issue [#9891](https://github.com/kubernetes-sigs/kueue/issues/9891)
