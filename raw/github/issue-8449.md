---
kind: issue
number: 8449
title: "[TAS] Count resource usage of non-TAS Pods in event-driven manner"
url: "https://github.com/kubernetes-sigs/kueue/issues/8449"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2026-01-07T13:00:43Z
updated: 2026-01-20T09:02:58Z
closed: 2026-01-20T09:02:58Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba", "mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8484]
reactions: 0
comments: 10
---

# Issue #8449: [TAS] Count resource usage of non-TAS Pods in event-driven manner

## Description

**What would you like to be added**:
To make scheduling decision in TAS as accurate as possible, Kueue needs information about how much available resources are on nodes in the cluster. Currently, on every scheduling cycle Kueue lists all Nodes and Pods in the cluster and counts how much resources are left after subtracting resources used by running Pods. I'd like to have an alternative approach which would count Pods' usage based on events instead. Then every scheduling cycle could just copy the results.

This requires creating:
1) In Kueue cache, mapping from a Node to it's allocatable/consumed resources
2) A separate controller that would update this mapping based on events   

As the first step we could just count non-TAS Pods, but later I'd like to make this more unified and count both non-TAS and TAS Pods

**Why is this needed**:
At scale, this process can take around 90% of the total time spent on scheduling in Kueue and leads to insufficient throughput. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-07T13:00:44Z · @PBundyra labels: added `kind/feature`

### 2026-01-07T13:00:50Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3718763201)

/assign

- 2026-01-07T13:00:52Z · @k8s-ci-robot assigned @PBundyra

### 2026-01-07T13:12:44Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3718805178)

/kind bug

- 2026-01-07T13:12:46Z · @k8s-ci-robot labels: added `kind/bug`

### 2026-01-07T13:13:11Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3718808256)

/remove-kind feature

- 2026-01-07T13:13:14Z · @k8s-ci-robot labels: added `priority/important-soon`; removed `kind/feature`

### 2026-01-07T13:13:32Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3718810070)

/priority important-soon

### 2026-01-08T01:46:26Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3721549666)

/assign

- 2026-01-08T01:46:29Z · @k8s-ci-robot assigned @gabesaba

### 2026-01-08T08:35:00Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3722794250)

/unassign

- 2026-01-08T08:35:02Z · @k8s-ci-robot unassigned @PBundyra

### 2026-01-08T21:22:17Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3725861242)

<img width="4500" height="1828" alt="Image" src="https://github.com/user-attachments/assets/f02d402e-9aef-4573-94d9-df31df291c5c" />

### 2026-01-08T21:33:37Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3725934428)

The risk of the proposal in issue description is the complexity of computing the cached value accurately, as it can change based on on 1) pod 2) node 3) resource flavor 4) topology changes. I think that doing an incremental update on pod changes, and full rebuild of cache on any other change (with appropriate event filters) would the least risky.

Alternative option: avoid a copy, and use a pointer to the pods in the informer cache. This approach risks of memory corruption if any of our calculations on the pod ends up mutating the pod.

I don't love either of these options. I will try to come up with a third.

### 2026-01-08T22:36:30Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3726131781)

Variant of option 1, but simpler/safer: only cache pod to {node, usage} mapping. We only watch pod events. Use this for calculating non-tas usage during snapshot (where previously we would list all pods here).

- 2026-01-09T03:19:11Z · @gabesaba referenced in PR [#8484](https://github.com/kubernetes-sigs/kueue/pull/8484)

### 2026-01-09T09:53:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8449#issuecomment-3728161558)

> The risk of the proposal in issue description is the complexity of computing the cached value accurately, as it can change based on on 1) pod 2) node 3) resource flavor 4) topology changes. I think that doing an incremental update on pod changes, and full rebuild of cache on any other change (with appropriate event filters) would the least risky.

The risk attribution does not seem accurate, we can move the discussion to the thread: https://github.com/kubernetes-sigs/kueue/pull/8484#discussion_r2675539399

- 2026-01-19T11:12:25Z · @gabesaba referenced in PR [#8656](https://github.com/kubernetes-sigs/kueue/pull/8656)
- 2026-01-20T09:02:58Z · @k8s-ci-robot closed this (completed)
- 2026-02-18T10:51:54Z · @j-skiba referenced in issue [#9337](https://github.com/kubernetes-sigs/kueue/issues/9337)
