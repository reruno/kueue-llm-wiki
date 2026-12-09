---
kind: issue
number: 1283
title: "Do not consider priorities when sorting workloads from different ClusterQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/1283"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-27T20:10:06Z
updated: 2025-02-13T08:13:03Z
closed: 2024-01-17T21:09:58Z
labels: ["kind/feature"]
milestone: null
assignees: ["yaroslava-serdiuk"]
participants: ["alculquicondor", "kannon92", "mimowo", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["alculquicondor", "gabesaba", "mwielgus", "mwysokin", "tenzen-y", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1597]
reactions: 0
comments: 12
---

# Issue #1283: Do not consider priorities when sorting workloads from different ClusterQueues

## Description

**What would you like to be added**:

Use priorities to sort workloads within a ClusterQueue, but ignore the priorities when sorting the heads of multiple cluster queues within a cohort.

The design needs to avoid the race condition presented here https://github.com/kubernetes-sigs/kueue/pull/1024

**Why is this needed**:

In organizations where teams do not know each other, they might be incentivized to use higher priorities to always be ahead of the rest. Ignoring priorities across ClusterQueues would remove this incentive, while allowing users to use priorities within their ClusterQueue.

Maybe this calls for a setting in a new Cohort object.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-27T20:10:06Z · @alculquicondor labels: added `kind/feature`
- 2023-10-27T20:20:17Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)

### 2023-11-20T09:36:29Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1818623144)

/assign

- 2023-11-20T09:36:32Z · @k8s-ci-robot assigned @yaroslava-serdiuk

### 2023-11-30T13:43:18Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1833809552)

Having that StrictFIFO is actually a priority queueing, I couldn't reproduce the bug that was described in https://github.com/kubernetes-sigs/kueue/pull/1024. Maybe there was no bug but actually not desired behavior when low priority workload was admitted and it was preempted just in the next scheduling cycle and we wanted to avoid such scenario and schedule higher priority workload in the first place? 

Anyway, my understanding is that we want to have the priority sorting in the scheduling loop as optional (enabled by default), so feature gate could be a solution here.

### 2023-11-30T15:20:40Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1833986537)

IIRC, the case was like this:
![image](https://github.com/kubernetes-sigs/kueue/assets/1299064/1ad41b9e-b9eb-48a1-8327-b1cbec4f0916)

The important bit here is that the job X can fit by borrowing. But borrowing workloads are sorted last https://github.com/kubernetes-sigs/kueue/blob/8431cbd69a14882f2c465be6c56e006494093be2/pkg/scheduler/scheduler.go#L496-L501

But you are right, priorities shouldn't really matter, just the timing.

However, I think this was solved by #1039. Before that, the only option was to give jobs in Team-A-Standard a higher priority.

If we can prove that a higher priority is no longer necessary (through an integration test that does the above), then we can proceed with optionally disabling priority checks in the cohort.

### 2023-11-30T18:53:11Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1834370396)

The example above has some problems
but we can implement this much simpler case

![image](https://github.com/kubernetes-sigs/kueue/assets/1299064/3d8ebcd1-5a4a-4938-93c9-7d51e2d3db85)

workload `#4` shouldn't be blocked.

- 2023-12-04T13:53:11Z · @yaroslava-serdiuk referenced in PR [#1399](https://github.com/kubernetes-sigs/kueue/pull/1399)
- 2023-12-05T13:07:50Z · @yaroslava-serdiuk referenced in PR [#1406](https://github.com/kubernetes-sigs/kueue/pull/1406)

### 2023-12-05T13:17:34Z · @yaroslava-serdiuk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1840776227)

I've added a test cases that you described https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1834370396 in https://github.com/kubernetes-sigs/kueue/pull/1399 and it turns out that the pending workload is still blocking borrowing. Note, that priorities doesn't matter here, I putted the highest priority for borrowing workload. The reason is that the pending workload has "Preempt" FlavorAssignmentMode and has no borrowing, so in sorting it goes before any workload that requires borrowing and since it considered as Preempt, scheduler accounts for its resources in the cohort. 

It's definitely a bug, however it's not related to disabling priority feature. So I've added a feature gate to a separate PR https://github.com/kubernetes-sigs/kueue/pull/1406 and will look further how to fix this bug.

### 2023-12-05T15:53:21Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1841071485)

For completeness when investigating a solution: in the following case, workload `#3` should be blocked, because `#2` (of size 2) is waiting to use its nominal quota.

![image](https://github.com/kubernetes-sigs/kueue/assets/1299064/7d3bcceb-eaf7-440e-ba56-0d39ce7acb47)

See this comment:

https://github.com/kubernetes-sigs/kueue/blob/e75090ab7ade6b55349768de8f3dff3c9becfaa4/pkg/scheduler/flavorassigner/flavorassigner.go#L201-L204

I think a potential solution could be to change this logic https://github.com/kubernetes-sigs/kueue/blob/e75090ab7ade6b55349768de8f3dff3c9becfaa4/pkg/scheduler/scheduler.go#L190 to only "use" (or block) up to the nominal quota.

### 2023-12-12T14:41:53Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1852169868)

Probably adding minimum from `workload resources` and `clusterQueue nominal resources that are left` [here](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L205) will help

### 2024-01-15T17:09:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1892534225)

@yaroslava-serdiuk @alculquicondor I think this is almost done.

I guess that leaving task is adding docs for featureGate, `PrioritySortingWithinCohort`?
https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/installation/_index.md#change-the-feature-gates-configuration

### 2024-01-15T18:14:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-1892607607)

yes, we should document this feature.

- 2024-01-16T14:47:43Z · @mimowo referenced in issue [#1587](https://github.com/kubernetes-sigs/kueue/issues/1587)
- 2024-01-17T10:00:38Z · @yaroslava-serdiuk referenced in PR [#1597](https://github.com/kubernetes-sigs/kueue/pull/1597)
- 2024-01-17T21:09:59Z · @k8s-ci-robot closed this (completed)

### 2025-02-12T21:28:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-2654882104)

@tenzen-y @yaroslava-serdiuk 

This feature is beta since 0.6. Any major issues with promoting this as GA?

### 2025-02-13T08:06:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-2655807374)

cc @mwielgus to keep me honest here, but IIRC this feature-gate is introduced as a tactical measure to allow users to set it to `false` for deployments where admins are concern about abusing priorities for scheduling (before introduction of fair sharing). Since the introduction of fair sharing the need to disable the feature should be gone, and we can make it GA. 

However, I would like to first notify some of our users and make sure they adopt fair sharing before this feature-gate is graduated (removed). So I propose to GA it in 0.12.

cc @gabesaba @mwysokin

### 2025-02-13T08:13:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1283#issuecomment-2655821367)

> cc [@mwielgus](https://github.com/mwielgus) to keep me honest here, but IIRC this feature-gate is introduced as a tactical measure to allow users to set it to `false` for deployments where admins are concern about abusing priorities for scheduling (before introduction of fair sharing). Since the introduction of fair sharing the need to disable the feature should be gone, and we can make it GA.
> 
> However, I would like to first notify some of our users and make sure they adopt fair sharing before this feature-gate is graduated (removed). So I propose to GA it in 0.12.
> 
> cc [@gabesaba](https://github.com/gabesaba) [@mwysokin](https://github.com/mwysokin)

+1

- 2026-02-16T08:30:07Z · @tenzen-y referenced in PR [#9259](https://github.com/kubernetes-sigs/kueue/pull/9259)
- 2026-11-02T12:56:36Z · @JanKaczmarski referenced in PR [#18179](https://github.com/kubernetes-sigs/kueue/pull/18179)
