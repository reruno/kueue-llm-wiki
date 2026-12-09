---
kind: issue
number: 5439
title: "TAS: Two-level JobSet scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/5439"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-06-02T10:31:51Z
updated: 2025-07-08T20:14:19Z
closed: 2025-06-12T13:42:58Z
labels: ["kind/feature"]
milestone: null
assignees: ["lchrzaszcz"]
participants: ["kerthcet", "lchrzaszcz", "mimowo", "tenzen-y"]
mentioned: ["lchrzaszcz"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5353]
reactions: 0
comments: 8
---

# Issue #5439: TAS: Two-level JobSet scheduling

## Description

**What would you like to be added**:
A possibility to define topology for each Job in ReplicatedJob to co-locate the whole ReplicatedJob in one domain and each Job in that ReplicatedJob in lower-level domain within that domain.

In more generic terms - an API to define required sub PodSet topology and allow for two-level scheduling for the whole PodSet and lower-level topology domain for each chunk within that PodSet.

An example is a JobSet in which user can define topology for all Jobs resulting from a single ReplicatedJob. We want to allow user to define topology for each such Job and possibly co-locate all such Jobs in higher-level topology.

**Why is this needed**:
Currently Topology-Aware Scheduling considers the whole PodSet as a single unit for which Kueue looks for a matching domain. For JobSet PodSet covers all pods resulting from the whole ReplicatedJob. However, there are use-cases in which user would like to co-locate each Job in a lower-level domains and co-locate all those Jobs in higher-level domain.

Additionally, user would like to define a topology only for each Job without any expectations for a topology of the whole ReplicatedJob.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-02T10:31:52Z · @lchrzaszcz labels: added `kind/feature`

### 2025-06-02T10:50:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2930018613)

/retitle TAS: Two-level JobSet scheduling

- 2025-06-02T10:50:56Z · @k8s-ci-robot changed the title from "Two-level JobSet scheduling"
- 2025-06-02T10:58:32Z · @lchrzaszcz referenced in PR [#5353](https://github.com/kubernetes-sigs/kueue/pull/5353)
- 2025-06-02T14:22:39Z · @lchrzaszcz referenced in PR [#5449](https://github.com/kubernetes-sigs/kueue/pull/5449)

### 2025-06-02T14:26:07Z · @lchrzaszcz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2930984145)

TAS KEP update to reflect two-level scheduling and podset chunk topology: https://github.com/kubernetes-sigs/kueue/pull/5449

- 2025-06-03T11:58:42Z · @lchrzaszcz referenced in PR [#5469](https://github.com/kubernetes-sigs/kueue/pull/5469)
- 2025-06-09T12:30:43Z · @lchrzaszcz referenced in PR [#5578](https://github.com/kubernetes-sigs/kueue/pull/5578)
- 2025-06-10T11:05:21Z · @lchrzaszcz referenced in PR [#5596](https://github.com/kubernetes-sigs/kueue/pull/5596)
- 2025-06-10T14:18:14Z · @lchrzaszcz referenced in PR [#5582](https://github.com/kubernetes-sigs/kueue/pull/5582)
- 2025-06-12T13:42:58Z · @k8s-ci-robot closed this (completed)
- 2025-06-16T13:17:46Z · @lchrzaszcz referenced in PR [#5662](https://github.com/kubernetes-sigs/kueue/pull/5662)

### 2025-06-16T15:55:13Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2977180854)

One quick question: can this solve the https://github.com/kubernetes-sigs/kueue/pull/3941? E.g. co-locate the master and worker jobs in pytorchjob.
Thanks!

### 2025-06-16T15:58:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2977191252)

I'll read the KEP in detail later.

### 2025-06-17T07:44:07Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2979293907)

This focused on podSet chunks, not between multi-podsets.

### 2025-06-17T07:47:34Z · @lchrzaszcz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2979303156)

I will be looking into cross-podsets scheduling in few following weeks. I'll do it mostly for LeaderWorkerSet though, but I think the underlying mechanism will be universal, so probably it'll be easy to add pytorchjob support afterwards.

### 2025-06-17T07:50:47Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-2979312580)

Thanks @lchrzaszcz for your response, I think leaderworkerset pytorchjob are just two different workload types, the mechanism should be universal to them all I believe. Glad to jump into the discussion.

- 2025-06-18T15:14:56Z · @lchrzaszcz referenced in PR [#5683](https://github.com/kubernetes-sigs/kueue/pull/5683)
- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)
- 2025-06-23T13:02:23Z · @lchrzaszcz referenced in PR [#5723](https://github.com/kubernetes-sigs/kueue/pull/5723)
- 2025-06-23T13:44:34Z · @lchrzaszcz referenced in PR [#5725](https://github.com/kubernetes-sigs/kueue/pull/5725)

### 2025-07-08T20:14:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5439#issuecomment-3050184332)

/assign @lchrzaszcz

- 2025-07-08T20:14:19Z · @k8s-ci-robot assigned @lchrzaszcz
- 2025-07-11T07:33:56Z · @lchrzaszcz referenced in kubernetes/org issue [#5696](https://github.com/kubernetes/org/issues/5696)
