---
kind: issue
number: 1272
title: "Add support for RayCluster"
url: "https://github.com/kubernetes-sigs/kueue/issues/1272"
state: closed
state_reason: completed
author: andrewsykim
author_association: MEMBER
created: 2023-10-26T17:15:53Z
updated: 2024-01-26T18:50:41Z
closed: 2024-01-26T18:50:41Z
labels: ["kind/feature"]
milestone: null
assignees: ["andrewsykim"]
participants: ["alculquicondor", "andrewsykim", "kerthcet", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "kerthcet", "vicentefb"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1520, 2, 1607]
reactions: 0
comments: 9
---

# Issue #1272: Add support for RayCluster

## Description

**What would you like to be added**:

Support RayCluster as a queue-able workload in Kueue (much like RayJob).

**Why is this needed**:

Currently Kueue supports RayJob which works great when managing ray jobs that run on ephemeral ray clusters. However, there are many use-cases and existing workloads that depend on long-lived RayClusters. Being able to account for these RayClusters with Kueue would greatly improve integration of Kueue with Ray.

**Completion requirements**:

This probably needs a KEP, but very roughly the requirements would be:
* Kueue should only account for ray worker nodes in ClusterQueue quotas (we may account for head nodes later)
* Scaling of worker nodes should be blocked on quota reservations
* Evicting or pre-empting RayClusters involves scaling worker groups to 0

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-26T17:15:54Z · @andrewsykim labels: added `kind/feature`

### 2023-10-26T17:16:50Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1781525707)

@alculquicondor initial thoughts on this? I can try to put together a KEP if this idea doesn't sound crazy :)

### 2023-10-27T07:03:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1782404253)

Hi, in my opinion an easy way to do this is to have Ray create "Kueueble" pods for the workers.

### 2023-10-27T13:17:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1782902796)

It sounds reasonable to me to add support for RayCluster.
The additional thing to take into consideration is to make sure RayJobs are not doubly queued once RayCluster is also queueable.

cc @kerthcet as one of the primary users of Ray+Kueue

### 2023-10-27T17:39:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1783280489)

+1

I think that supporting long-living resources would be worth it.

### 2023-11-07T08:08:46Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1798001873)

Make sense to me, several points here:
- RayCluster is somehow similar to RayJob because RayJob reuses `rayClusterSpec`, so the code should be reuse.
- RayCluster doesn't support `suspend` semantics, so it behaves as long-lived resources, right? Then we can't guarantee the resource utilization if the cluster is empty of jobs.

> make sure RayJobs are not doubly queued once RayCluster is also queueable.

I think we can tell this via the `clusterSelector` field.

### 2023-11-10T16:33:36Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1806051711)

/assign

- 2023-11-10T16:33:38Z · @k8s-ci-robot assigned @andrewsykim
- 2023-11-21T18:51:40Z · @andrewsykim referenced in kuberay-project/kuberay issue [#1667](https://github.com/kuberay-project/kuberay/issues/1667)

### 2023-12-13T18:11:48Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1854474731)

Do we still want a KEP for this? I think with the new suspend API (https://github.com/ray-project/kuberay/issues/1667), the implementation should be very straight forward.

### 2023-12-13T18:26:25Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1854496434)

Historically, we haven't written KEPs for integrations.

FWIIW, the implementation should be quite similar to that of Job, whereas the implementation for RayJob will change a little to be more similar to Job. Note that if a user is queuing a RayJob, its RayCluster shouldn't be doubly queued.

### 2023-12-13T18:39:26Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1272#issuecomment-1854513538)

FYI @vicentefb who is working on the feature now

- 2023-12-27T05:27:35Z · @vicentefb referenced in PR [#1520](https://github.com/kubernetes-sigs/kueue/pull/1520)
- 2024-01-03T20:28:08Z · @vicentefb referenced in vicentefb/kueue PR [#2](https://github.com/vicentefb/kueue/pull/2)
- 2024-01-18T05:25:53Z · @vicentefb referenced in PR [#1607](https://github.com/kubernetes-sigs/kueue/pull/1607)
- 2024-01-26T18:50:41Z · @k8s-ci-robot closed this (completed)
