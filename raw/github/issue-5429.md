---
kind: issue
number: 5429
title: "Support KubeRay RayService as a Kueue workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/5429"
state: closed
state_reason: completed
author: andrewsykim
author_association: MEMBER
created: 2025-05-30T20:39:50Z
updated: 2025-07-07T18:02:40Z
closed: 2025-07-07T18:02:40Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["andrewsykim", "kimminw00", "mimowo", "weizhaowz"]
mentioned: ["weizhaowz"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 7
---

# Issue #5429: Support KubeRay RayService as a Kueue workload

## Description

**What would you like to be added**:

Today Kueue supports `RayJob` and `RayCluster` as a supported workload but does not support RayService. I've heard feedback from some KubeRay users asking for RayService support. Similar to RayCluster support, we should support RayService as a kueue-able workload but without autoscaling support.  

**Why is this needed**:

RayService is the only KubeRay resource not supported by Kueue. We should support it for full feature parity with KubeRay.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-30T20:39:51Z · @andrewsykim labels: added `kind/feature`

### 2025-06-04T02:05:02Z · @kimminw00 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-2938068774)

+1
Advanced scheduling features like `Topology Aware Scheduling` (TAS) and `All-or-Nothing with Ready Pods` is essential in production-grade inference workloads.

### 2025-06-10T16:48:25Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-2959975256)

@weizhaowz do you have cycles to implement this?

### 2025-06-10T17:30:42Z · @weizhaowz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-2960083080)

> [@weizhaowz](https://github.com/weizhaowz) do you have cycles to implement this?

Yes, I can do it.

- 2025-06-17T03:45:25Z · @weizhaowz referenced in PR [#5664](https://github.com/kubernetes-sigs/kueue/pull/5664)

### 2025-06-26T09:05:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-3007755008)

Thank you folks for driving that!

### 2025-07-07T17:53:05Z · @weizhaowz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-3046066168)

Initially I tried add RayService controller, webhook and multikueue-adapter in [pr](https://github.com/kubernetes-sigs/kueue/pull/5664), but in testing, I found the the RayCluster created for the RayService cannot be updated as the RayCluster is managed by its own controller, so KubeRay cannot provision the RayCluster. Therefore, we decide to let Kueue manage RayService through RayCluster, and this [pr](https://github.com/kubernetes-sigs/kueue/pull/5822) contains details

### 2025-07-07T18:02:35Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-3046089429)

Thanks @weizhaowz 

/close

- 2025-07-07T18:02:40Z · @k8s-ci-robot (bot): @andrewsykim: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5429#issuecomment-3046089656)
- 2025-07-07T18:02:40Z · @k8s-ci-robot closed this (completed)
- 2025-07-08T21:31:32Z · @andrewsykim referenced in kuberay-project/kuberay issue [#3841](https://github.com/kuberay-project/kuberay/issues/3841)
