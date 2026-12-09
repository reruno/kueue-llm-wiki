---
kind: issue
number: 8712
title: "MultiKueue: Support Elastic RayJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/8712"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2026-01-21T07:24:14Z
updated: 2026-07-29T01:14:30Z
closed: 2026-07-16T12:10:50Z
labels: ["kind/feature", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["highpon"]
participants: ["hiboyang", "highpon", "mimowo", "olekzabl"]
mentioned: ["andrewsykim", "highpon", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #8712: MultiKueue: Support Elastic RayJob

## Description

**What would you like to be added**:

I would like to support elastic RayJob via MultiKueue. 

The main problem with the current approach of Workload a the RayCluster level is that we only create the instance of RayCluster on the worker cluster, thus:
1. there is no RayJob instance to create the RaySubmitterJob on the worker cluster

**Why is this needed**:

To run Elastic Ray Job via MultiKueue.

## Timeline

- 2026-01-21T07:24:14Z · @mimowo labels: added `kind/feature`

### 2026-01-21T07:24:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-3776560598)

/assign @highpon 
cc @yaroslava-serdiuk 
Who is already working on that

- 2026-01-21T07:24:39Z · @k8s-ci-robot assigned @highpon

### 2026-01-21T07:25:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-3776562323)

cc @andrewsykim

### 2026-01-21T10:06:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-3777231313)

related to https://github.com/kubernetes-sigs/kueue/issues/8201 , actually this is going the opposite way

- 2026-01-21T10:08:26Z · @mimowo referenced in issue [#8016](https://github.com/kubernetes-sigs/kueue/issues/8016)
- 2026-01-21T10:08:47Z · @yaroslava-serdiuk referenced in issue [#8201](https://github.com/kubernetes-sigs/kueue/issues/8201)

### 2026-01-21T17:08:35Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-3779767047)

Working on [PR 8341](https://github.com/kubernetes-sigs/kueue/pull/8341) related to this issue.

Previously we discussed to make RayCluster always top level and remove RayJob integration. Turned out that did not work with MultiQueue. In MultiQueue, we need to manage RayJob in Management Cluster, and copy it to Worker Cluster.

There are also other changes needed, see details in [PR 8341](https://github.com/kubernetes-sigs/kueue/pull/8341).

### 2026-02-16T10:49:34Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-3907766224)

/area multikueue

- 2026-02-16T10:49:37Z · @k8s-ci-robot labels: added `area/multikueue`
- 2026-05-04T20:59:57Z · @hiboyang referenced in PR [#10935](https://github.com/kubernetes-sigs/kueue/pull/10935)
- 2026-05-11T04:59:11Z · @JunchengMa referenced in issue [#11102](https://github.com/kubernetes-sigs/kueue/issues/11102)
- 2026-05-17T11:20:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-4470413628)
- 2026-05-17T11:20:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-16T12:01:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-4718492727)
- 2026-06-16T12:01:27Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-16T12:10:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-4991655463)
- 2026-07-16T12:10:50Z · @kubernetes-prow closed this (not_planned)
- 2026-07-16T12:10:51Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-4991656421)

### 2026-07-29T01:14:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8712#issuecomment-5111590001)

This is now being replaced by https://github.com/kubernetes-sigs/kueue/issues/13243

- 2026-07-29T01:15:04Z · @mimowo referenced in issue [#13243](https://github.com/kubernetes-sigs/kueue/issues/13243)
