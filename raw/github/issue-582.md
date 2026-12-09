---
kind: issue
number: 582
title: "Preemption based on resource flavor order"
url: "https://github.com/kubernetes-sigs/kueue/issues/582"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2023-02-17T17:18:38Z
updated: 2023-10-11T06:29:20Z
closed: 2023-10-09T08:42:39Z
labels: ["kind/feature"]
milestone: null
assignees: ["KunWuLuan"]
participants: ["ahg-g", "alculquicondor", "KunWuLuan"]
mentioned: ["kunwuluan"]
issue_type: null
parent: null
sub_issues: []
closed_by: [810, 849]
reactions: 0
comments: 8
---

# Issue #582: Preemption based on resource flavor order

## Description

**What would you like to be added**:

The order of ResourceFlavors within a ClusterQueue represents preference of consumption.

Consider the case where a CQ has two RFs, standard then spot; and consider a group of low priority jobs coming in first consuming all standard quota, then a higher priority job is submitted; although the high priority job could start using the spot quota, I would like it to preempt the lower priority jobs so it can consume resources from the preferred RF (standard).

A similar scenario happens with borrowing: if CQ2 is borrowing resources from CQ1 from higher order RF, I want new jobs submitted to CQ1 to reclaim borrowed resources to fit in the preferred RF.

This behavior can be added as a knob on the CQ.

**Why is this needed**:

Allows setting up CQs in way that ensures stronger guarantees on their nominal quota.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-17T17:18:38Z · @ahg-g labels: added `kind/feature`

### 2023-02-17T18:30:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1435075227)

Related to #312

- 2023-03-15T15:59:24Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-04-20T10:06:29Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1516065583)

/assign

- 2023-04-20T10:06:31Z · @k8s-ci-robot assigned @KunWuLuan
- 2023-04-27T02:33:42Z · @KunWuLuan referenced in PR [#730](https://github.com/kubernetes-sigs/kueue/pull/730)
- 2023-05-25T06:28:43Z · @KunWuLuan referenced in PR [#810](https://github.com/kubernetes-sigs/kueue/pull/810)
- 2023-06-12T09:55:34Z · @KunWuLuan referenced in PR [#844](https://github.com/kubernetes-sigs/kueue/pull/844)
- 2023-06-13T10:01:30Z · @KunWuLuan referenced in PR [#849](https://github.com/kubernetes-sigs/kueue/pull/849)
- 2023-07-12T17:39:50Z · @alculquicondor referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)
- 2023-07-19T10:13:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1641812519)
- 2023-07-19T10:13:03Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-07-19T11:10:09Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1641886542)

/remove-lifecycle stale

- 2023-07-19T11:10:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-09-08T14:32:18Z · @k8s-ci-robot closed this (completed)

### 2023-09-08T14:35:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1711775056)

/reopen
Implementation is still under review.

- 2023-09-08T14:35:41Z · @k8s-ci-robot reopened this
- 2023-09-08T14:35:42Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1711775162)
- 2023-10-09T08:42:39Z · @k8s-ci-robot closed this (completed)

### 2023-10-10T15:26:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1755687374)

@KunWuLuan can you work on the documentation for this feature?

### 2023-10-11T06:29:19Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/582#issuecomment-1756900660)

sure

- 2023-10-19T11:40:04Z · @KunWuLuan referenced in PR [#1226](https://github.com/kubernetes-sigs/kueue/pull/1226)
