---
kind: issue
number: 783
title: "[RayJob] Add support for partial admission."
url: "https://github.com/kubernetes-sigs/kueue/issues/783"
state: closed
state_reason: not_planned
author: trasc
author_association: MEMBER
created: 2023-05-19T08:36:26Z
updated: 2024-06-23T17:31:03Z
closed: 2024-06-23T17:31:00Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "tenzen-y", "trasc"]
mentioned: ["andrewsykim", "astefanutti", "binl233", "kerthcet", "tenzen-y", "vicentefb"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #783: [RayJob] Add support for partial admission.

## Description

**What would you like to be added**:

Add support for partial admission for RayJobs. Check #420 and https://github.com/kubernetes-sigs/kueue/pull/667/files#r1198519116 for detail.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-05-19T08:36:26Z · @trasc labels: added `kind/feature`
- 2023-05-19T09:03:59Z · @trasc referenced in PR [#667](https://github.com/kubernetes-sigs/kueue/pull/667)

### 2023-05-19T13:52:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1554609146)

FYI, we don't need a new KEP, but you can add the details to the existing one.

- 2023-05-25T13:31:51Z · @trasc referenced in PR [#763](https://github.com/kubernetes-sigs/kueue/pull/763)
- 2023-06-07T06:40:36Z · @trasc referenced in PR [#771](https://github.com/kubernetes-sigs/kueue/pull/771)
- 2023-06-13T06:51:05Z · @trasc referenced in PR [#847](https://github.com/kubernetes-sigs/kueue/pull/847)

### 2023-07-19T02:57:11Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1641309281)

Hi all, what's left here, our team is interested with the integration with rayJob ?

### 2023-07-19T07:30:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1641565091)

IIRC, we don't support partial admission on RayJob, now.
So, we need to implement `minPodsCount` and then modify functions for RayJob  based on `minPodCount` like this:

https://github.com/kubernetes-sigs/kueue/blob/f215a43a7be9b3c2788e00ec03c130b8fbc053b5/pkg/controller/jobs/job/job_controller.go#L279-L286

https://github.com/kubernetes-sigs/kueue/blob/f215a43a7be9b3c2788e00ec03c130b8fbc053b5/pkg/controller/jobs/job/job_controller.go#L199-L208

### 2023-07-19T08:48:54Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1641685777)

Thanks @tenzen-y for the feedbacks. cc @BinL233

### 2023-07-19T14:48:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1642235689)

@kerthcet can you share how heterogeneous your Ray jobs are?

I wonder if we can simplify support for partial admission by restricting it to one podset. Otherwise it's an NP problem.

### 2023-07-20T06:55:38Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1643375984)

We're still exploring this, but we found the rayCluster's autoscaling is complex, and maybe that's out of the scope of kueue but related to cluster-autoscaler. It's recommended by the ray community as 1 pod(raynode) : 1 node. 

Some phenomenons like when we don't have enough resources for autoscaling, the rayjob will hang forever, although part of its tasks finished, the resources will not be reclaimed. Then I think kueue can do little here ..

- 2024-01-24T23:10:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1909075128)
- 2024-01-24T23:10:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-25T16:11:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1910525268)

/remove-lifecycle stale

- 2024-01-25T16:11:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-01-25T16:18:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-1910538298)

cc @astefanutti @vicentefb @andrewsykim in case you have interest on this.

Partial admission is different from elastic in that, during admission, Kueue decides to give a smaller size to the RayJob and the job runs like this until it completes.

- 2024-04-24T16:58:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-2075423891)
- 2024-04-24T16:58:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-24T17:09:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-2130013934)
- 2024-05-24T17:09:17Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-06-23T17:30:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-2185214820)
- 2024-06-23T17:31:01Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/783#issuecomment-2185214869)
- 2024-06-23T17:31:01Z · @k8s-ci-robot closed this (not_planned)
