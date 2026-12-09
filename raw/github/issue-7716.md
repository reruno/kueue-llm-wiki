---
kind: issue
number: 7716
title: "MultiKueue: support generating MultiKueueCluster from ClusterProfile"
url: "https://github.com/kubernetes-sigs/kueue/issues/7716"
state: open
author: "hdp617"
author_association: CONTRIBUTOR
created: 2025-11-17T18:25:28Z
updated: 2026-07-13T16:05:36Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["andrewseif", "hdp617", "mimowo", "yashnib"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 5
---

# Issue #7716: MultiKueue: support generating MultiKueueCluster from ClusterProfile

## Description

**What would you like to be added**:
This is a follow up enhancement for #6714 as discussed [here](https://github.com/kubernetes-sigs/kueue/pull/6786#discussion_r2528480646). We want to automate cluster management by autogenerating MultiKueueCluster objects from ClusterProfile objects. Alternatively, we can also use ClusterProfile as the standardized representation of a cluster.

**Why is this needed**:
Usability - this simplifies cluster management by removing the need to manually create MultiKueueCluster objects and reference ClusterProfile objects.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-17T18:25:30Z · @hdp617 labels: added `kind/feature`
- 2025-11-17T19:02:13Z · @hdp617 referenced in PR [#6786](https://github.com/kubernetes-sigs/kueue/pull/6786)
- 2025-11-20T14:09:05Z · @hdp617 referenced in PR [#7570](https://github.com/kubernetes-sigs/kueue/pull/7570)
- 2025-12-10T08:52:38Z · @mimowo referenced in issue [#8156](https://github.com/kubernetes-sigs/kueue/issues/8156)

### 2025-12-19T08:20:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-3674057859)

/area multikueue
/priority important-longterm

- 2025-12-19T08:20:57Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`

### 2026-01-23T05:27:21Z · @yashnib commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-3788349382)

Hi! I’d be happy to work on this enhancement.

I’ll take a look at the current behavior and see how we can extend it in the way described here. Let me know if there’s any context or constraints I should be aware of.

### 2026-03-15T15:15:41Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-4063204448)

is there any updates on this? 😄

- 2026-06-13T15:27:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-4698947638)
- 2026-06-13T15:27:21Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-13T16:05:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7716#issuecomment-4959992504)
- 2026-07-13T16:05:35Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
