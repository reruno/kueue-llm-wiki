---
kind: issue
number: 4329
title: "Kueue scheduler fragmentation optimization"
url: "https://github.com/kubernetes-sigs/kueue/issues/4329"
state: closed
state_reason: not_planned
author: "shaowei-su"
author_association: NONE
created: 2025-02-19T18:00:31Z
updated: 2025-07-24T20:18:55Z
closed: 2025-07-24T20:18:54Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["shaowei-su", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #4329: Kueue scheduler fragmentation optimization

## Description

**What would you like to be added**:
In the current Kueue implementation, each queue resources are simply added up (e.g total of 8 GPUs) without the awareness of the actual topology (e.g 1 * 8 vs 2 * 4). As a result, Kueue would admit workload that "admittable" but cannot be scheduled at runtime. This wrongly admitted workload would pending indefinitely until previously workloads free up the resources, while blocking any new workload that could have been running (e.g requesting single GPU) from running. As a result, the fragmentation issue would lead to low cluster allocation rate overall.

The suggested solution would be re-schedule if the fragmentation issue happens, and permit future workloads that immediately schedulable to be admitted.

**Why is this needed**:
Further improve the cluster allocation rate.

**Completion requirements**:
N/A

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-19T18:00:31Z · @shaowei-su labels: added `kind/feature`

### 2025-02-19T18:08:40Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669402698)

You might be intersted in TopologyAwareScheduling: https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/

Note that this feature is still alpha.

### 2025-02-19T18:17:44Z · @shaowei-su commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669423997)

Thanks @tenzen-y ! I'm not aware of this alpha feature, checking it out now.

### 2025-02-19T18:20:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669428977)

> Thanks [@tenzen-y](https://github.com/tenzen-y) ! I'm not aware of this alpha feature, checking it out now.

Does TAS satisfy your request?

### 2025-02-19T19:36:38Z · @shaowei-su commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669583859)

Hey @tenzen-y , I read through the docs - it looks like TAS is addressing the static cluster topology (racks, blocks etc..), but the challenge in this issue is mostly around runtime deployment topology (i.e how many available resources per node at the scheduling time). So I'm afraid TAS alone won't solve this issue, but please correct me if I'm wrong.

### 2025-02-19T19:38:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669588561)

> Hey [@tenzen-y](https://github.com/tenzen-y) , I read through the docs - it looks like TAS is addressing the static cluster topology (racks, blocks etc..), but the challenge in this issue is mostly around runtime deployment topology (i.e how many available resources per node at the scheduling time). So I'm afraid TAS alone won't solve this issue, but please correct me if I'm wrong.

In that case, you can use flat topology by `"kubernetes.io/hostname"`.

### 2025-02-19T19:42:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669595735)

> > Hey [@tenzen-y](https://github.com/tenzen-y) , I read through the docs - it looks like TAS is addressing the static cluster topology (racks, blocks etc..), but the challenge in this issue is mostly around runtime deployment topology (i.e how many available resources per node at the scheduling time). So I'm afraid TAS alone won't solve this issue, but please correct me if I'm wrong.
> 
> In that case, you can use flat topology by `"kubernetes.io/hostname"`.

If you specify "kubernetes.io/hostname" for topology, Kueue traverses all Node's allocatable resources, and packing Pods as much as possible to nodes (similar to kube-scheduler mostAllocated).

### 2025-02-19T20:38:04Z · @shaowei-su commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669708417)

Thanks, we'll test this out and keep this issue updated.

### 2025-02-19T21:10:50Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2669768087)

> Thanks, we'll test this out and keep this issue updated.

I would recommend using the main branch to confirm all features for TAS since only the main branch is guaranteed to support obviously "mostAllocated" scheduling. The older released versions do not support obviously "mostAllocated" scheduling.

- 2025-05-20T21:19:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-2895861032)
- 2025-05-20T21:19:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-24T20:04:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-3001714843)
- 2025-06-24T20:04:54Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-24T20:18:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-3114804063)
- 2025-07-24T20:18:54Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-24T20:18:55Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4329#issuecomment-3114804216)
