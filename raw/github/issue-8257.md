---
kind: issue
number: 8257
title: "TAS: better algorithm for comacting TopologyAssignment to support workloads 150k nodes"
url: "https://github.com/kubernetes-sigs/kueue/issues/8257"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-16T10:02:04Z
updated: 2026-07-20T17:44:15Z
closed: 2026-07-20T17:44:15Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["ShaanveerS"]
participants: ["amy", "mimowo", "olekzabl", "ShaanveerS"]
mentioned: ["amy", "mimowo", "mwysokin", "olekzabl", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11579]
reactions: 0
comments: 10
---

# Issue #8257: TAS: better algorithm for comacting TopologyAssignment to support workloads 150k nodes

## Description

**What would you like to be added**:

I would like to add a better algorithm which is node-pool aware.

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/7544 as the introduced API allows for it already.

The idea is to group nodes which have the common prefix. Let's consider node names on GKE:
`gke-$clusterName-$nodepoolName-$nodePoolHash-$hash`
So in this setup currently we create one group of nodes with the common prefix `gke-$clusterName-`. We can do better by creating multiple groups (slices), each with common  `gke-$clusterName-$nodepoolName-$nodePoolHash-`

This optimization would also benefit other know cloud providers as they use similar naming patterns. 

**Why is this needed**:

To support workloads up to 150k nodes.

## Timeline

- 2025-12-16T10:02:05Z · @mimowo labels: added `kind/feature`

### 2025-12-16T10:02:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-3659735512)

cc @olekzabl @mwysokin @tenzen-y

### 2025-12-19T09:35:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-3674297127)

/priority important-longterm

- 2025-12-19T09:35:28Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T09:45:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4088945625)
- 2026-03-19T09:45:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:53:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4088983676)

/remove-lifecycle stale

- 2026-03-19T09:53:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-05-20T10:53:22Z · @ShaanveerS commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4497613511)

/assign

- 2026-05-20T10:53:25Z · @k8s-ci-robot assigned @ShaanveerS
- 2026-05-25T05:19:23Z · @ShaanveerS referenced in PR [#11579](https://github.com/kubernetes-sigs/kueue/pull/11579)
- 2026-05-29T23:42:15Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)

### 2026-06-16T17:34:13Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4721521359)

@mimowo Node prefix is kind of weird as a convention. Can you do something that groups labels instead?

### 2026-06-16T18:32:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4722058919)

This issue is not about changing the convention just growing the number of supported nodes within the convention. 

So your question is valid but I think something already designed. The motivation for using node names are two fold
1. uniqueness ensured, no need for extra validations across cluster
2. They are already ootb on every cloud, requiring a new label to indicate a node would cause friction for adoption of TAS

### 2026-06-16T22:07:28Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4724044186)

@mimowo specifically, I need label support within the algorithm. (we dont denote topology via node name like this) So the mechanism needs to have a swappable entrypoint for labels vs. node name when it parses topology

### 2026-06-16T22:52:43Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4724286453)

@amy In my eyes, this issue is _only_ about _byte-packing_ the (JSON) representation of a TopologyAssignment.
Node names appear in TopologyAssignments, and take plenty bytes, leading to scalability bottlenecks.
So it's beneficial to extract common prefixes, to be able to pack more nodes within a single etcd entry (1.5 MiB limit).

Extracting these prefixes has _nothing to do_ with the actual topology.
We make _no assumptions_ how "sharing a name prefix" relates to being "topologically close".

So I don't see how labels would plug into this story.

Also, note that `Topology` already supports defining topology in terms of arbitrarily chosen Node labels.
Is there some extra functionality you'd need?

### 2026-06-16T23:00:02Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8257#issuecomment-4724322628)

@olekzabl ah ok. Thanks for the clarification. I misinterpreted this as something more fundamental about the TAS algorithm changing based off node names. Removing my hold.

- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)
- 2026-07-20T17:44:15Z · @kubernetes-prow closed this (completed)
