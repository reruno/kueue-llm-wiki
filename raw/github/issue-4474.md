---
kind: issue
number: 4474
title: "TAS: Add an algorithm that minimizes the fragmentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/4474"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-03-04T13:37:23Z
updated: 2025-03-18T14:04:07Z
closed: 2025-03-18T14:04:07Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: ["mimowo", "mwielgus", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #4474: TAS: Add an algorithm that minimizes the fragmentation

## Description

**What would you like to be added**:
A new TAS algorithm that assigns pods to domains that will completely minimize resource fragmentation.

Let's assume we have three nodes `x1`, `x2`, `x3` with 2, 1, and 1 GPUs.
We have two workloads:

`workloadA` - requires 2 pods with 1 GPU each, pods don't require heavy communication between each other
`workloadB` - requires 1 pod with 2 GPUs

We want to schedule `workloadA` first and later `workloadB`

Currently we schedule `workloadA` on the `x1` node as it's can fit the whole workload. As a result, `workloadB` cannot be scheduled.

The algorithm I propose would schedule `workloadA` on `x2` and `x3`. Then `workloadB` could be scheduled on the `x1` node. As a result we scheduled both workloads

**Why is this needed**:
Minimize resource fragmentation, improve cluster utilization

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-04T13:37:23Z · @PBundyra labels: added `kind/feature`

### 2025-03-04T13:37:35Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2697615905)

cc @mwielgus @mimowo

### 2025-03-04T13:58:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2697707180)

> E.g. if we wanted to schedule 2 pods with 1 GPU each on three nodes that can have 2, 1, 1 GPUs available, both of the available algorithms will choose the first node

Is this accurate? IIUC the new algorithm chooses the node with the least amount of free resources, meaning with 1 GPU, and both workloads will eat together nodes two and three.

### 2025-03-04T14:06:14Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2697740646)

> > E.g. if we wanted to schedule 2 pods with 1 GPU each on three nodes that can have 2, 1, 1 GPUs available, both of the available algorithms will choose the first node
> 
> Is this accurate? IIUC the new algorithm chooses the node with the least amount of free resources, meaning with 1 GPU, and both workloads will eat together nodes two and three.

I've clarified the description, now it should be more clear

### 2025-03-04T19:08:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2698651742)

I think the key point is whether or not we handle the workload as a gang.
The current algorithm recognizes a Workload as a gang, but as you described here, some cases want to handle it as not a gang.

I think both (current and new algorithms) are valuable. I'm wondering if we should add annotation to indicate if the TAS workload is a gang similar to kube-scheduler-plugins co-scheduler. Or we might be enough the cluster-scoped setting.

@PBundyra My first question is about use case. Which scope (cluster-scope, workload-scope, cq-scope) in your case?

### 2025-03-10T10:23:31Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2710091368)

> [@PBundyra](https://github.com/PBundyra) My first question is about use case. Which scope (cluster-scope, workload-scope, cq-scope) in your case?

My proposal is to introduce a new binary PodSet annotation `kueue.x-k8s.io/podset-unconstrained-topology`, that impacts the algorithm choice. At the same time, to simplify adoption of this annotation, I'd like to add a feature gate that would default this annotation's value to `true`. I'll add changes to the KEP describing that

- 2025-03-10T11:11:10Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)
- 2025-03-10T11:16:33Z · @PBundyra referenced in PR [#4542](https://github.com/kubernetes-sigs/kueue/pull/4542)

### 2025-03-10T11:16:48Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2710241340)

Changes are described here:
https://github.com/kubernetes-sigs/kueue/pull/4542

- 2025-03-11T20:19:10Z · @PBundyra referenced in PR [#4560](https://github.com/kubernetes-sigs/kueue/pull/4560)
- 2025-03-12T11:05:30Z · @PBundyra referenced in PR [#4565](https://github.com/kubernetes-sigs/kueue/pull/4565)
- 2025-03-12T12:47:28Z · @PBundyra referenced in PR [#4567](https://github.com/kubernetes-sigs/kueue/pull/4567)
- 2025-03-12T16:35:23Z · @PBundyra referenced in PR [#4576](https://github.com/kubernetes-sigs/kueue/pull/4576)

### 2025-03-18T14:04:06Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4474#issuecomment-2733378518)

The issue is addressed and the PRs are linked above

- 2025-03-18T14:04:07Z · @PBundyra closed this (completed)
