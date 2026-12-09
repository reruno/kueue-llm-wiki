---
kind: issue
number: 3886
title: "Supported job frameworks with TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/3886"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2024-12-19T06:46:37Z
updated: 2025-03-20T12:18:26Z
closed: 2025-03-20T12:18:22Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["andrewsykim", "kerthcet", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["andrewsykim", "mimowo", "mwysokin", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 10
---

# Issue #3886: Supported job frameworks with TAS

## Description

**What would you like to be cleaned**:

What's the current supported job frameworks with TAS, batch job etc., it will be great to list them under https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/.

**Why is this needed**:

## Timeline

- 2024-12-19T06:46:37Z · @kerthcet labels: added `kind/cleanup`
- 2024-12-19T06:48:37Z · @kerthcet changed the title from "Support jobs with TAS"

### 2024-12-19T06:50:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2552916089)

Good idea! We could also elaborate a bit more on how to use it for Pod Groups with rank-based ordering.
cc @mwysokin @PBundyra

### 2024-12-19T06:56:04Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2552923313)

Can you give a short summary about the job framework support right now? @mimowo

### 2024-12-19T07:05:33Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2552934882)

Sure, the baseline TAS is supported in all Jobs which call `jobframework.PodSetTopologyRequest`: https://github.com/search?q=repo%3Akubernetes-sigs%2Fkueue+jobframework.PodSetTopologyRequest&type=code. AFAIK this are all workloads: Job, JobSet, Kubeflow, Ray, Pod Groups.

The rank-based ordering is an enhancement on top of that available for Jobs which call this function with the label indexing the pods, such as [here](https://github.com/kubernetes-sigs/kueue/blob/f98a2f99d49e0ffcd8c8c7515e1328ffd398f1c9/pkg/controller/jobs/kubeflow/kubeflowjob/kubeflowjob_controller.go#L108) for Kubeflow. To make rank-based ordering for PodGroups we introduced a dedicated label called "pod-group-pod-index". Moreover, for more flexibility we have "pod-group-pod-index-label" which indicates another third-party label which might be indexing the pods. 

I think RayJob and RayCluster currently don't support rank-based ordering, but it might be an omission.

### 2024-12-19T07:06:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2552936141)

cc @andrewsykim are the pods created by RayJob or RayCluster indexed by a label or annotation?

### 2024-12-19T08:17:39Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2553041880)

Thanks, we mostly want to try this with Kubeflow jobs.

### 2024-12-20T00:43:07Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2556027216)

> cc @andrewsykim are the pods created by RayJob or RayCluster indexed by a label or annotation?

No, is this required for TAS?

### 2024-12-20T08:08:05Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2556485644)

> 
> No, is this required for TAS?
> 

It is not required to use TAS in general. However if pods are indexed, TAS will place neighbouring pods next to each other if properly configured

- 2025-03-20T08:57:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2739638489)
- 2025-03-20T08:57:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-20T12:18:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2740271263)

This is described in https://kueue.sigs.k8s.io/docs/overview/#job-integrated-features

/close

- 2025-03-20T12:18:22Z · @k8s-ci-robot closed this (completed)
- 2025-03-20T12:18:25Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3886#issuecomment-2740271569)
