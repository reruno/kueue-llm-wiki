---
kind: issue
number: 7749
title: "Documentation for reclaimWithinCohort for Fair Sharing is misleading"
url: "https://github.com/kubernetes-sigs/kueue/issues/7749"
state: closed
state_reason: completed
author: pajakd
author_association: MEMBER
created: 2025-11-19T08:03:39Z
updated: 2026-05-25T10:13:18Z
closed: 2026-05-25T10:13:18Z
labels: ["kind/documentation"]
milestone: null
assignees: ["sivaramsingana"]
participants: ["mimowo", "pajakd", "sivaramsingana", "tenzen-y"]
mentioned: ["pajakd", "sivaramsingana"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11570]
reactions: 0
comments: 7
---

# Issue #7749: Documentation for reclaimWithinCohort for Fair Sharing is misleading

## Description

**What would you like to be cleaned**:
https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#preemption under "reclaimWithinCohort" we write: `Any: if the pending Workload fits within the nominal quota of its ClusterQueue, preempt any Workload in the cohort, irrespective of priority.`

This is not correct in Fair Sharing because "canPreemptWhileBorrowing" allows to preempt even if the workload does not fit within the nominal quota.

https://github.com/kubernetes-sigs/kueue/blob/3e422174db7c555ba4e9a5dbe17b3391744420cc/pkg/scheduler/flavorassigner/flavorassigner.go#L948-L959

**Why is this needed**:

## Timeline

- 2025-11-19T08:03:40Z · @pajakd labels: added `kind/cleanup`
- 2026-02-17T08:14:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-3912991652)
- 2026-02-17T08:14:12Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-17T08:20:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-3913016816)

/remove-lifecycle stale

- 2026-02-17T08:20:27Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-07T09:13:46Z · @sivaramsingana commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-4197859703)

Hi , I would like to help fix the misleading `reclaimWithinCohort`. Could you suggest replacement paragraphs for the `reclaimWithinCohort`

### 2026-04-07T09:37:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-4198015276)

cc @pajakd

### 2026-04-10T10:18:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-4222804187)

/remove-kind cleanup
/kind documentation

- 2026-04-10T10:18:19Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/cleanup`

### 2026-05-22T13:09:31Z · @pajakd commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-4518940336)

@sivaramsingana I'm so sorry for the delay. In this comment https://github.com/kubernetes-sigs/kueue/blob/baa1679761ad81ae9b21ccd36e48e334d91575da/apis/kueue/v1beta2/clusterqueue_types.go#L517-L536 there is a correct description of these possible values. I would suggest just aligning what we have on the website with that comment.

- 2026-05-24T06:02:45Z · @sivaramsingana referenced in PR [#11570](https://github.com/kubernetes-sigs/kueue/pull/11570)

### 2026-05-24T06:11:36Z · @sivaramsingana commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7749#issuecomment-4527573854)

/assign

- 2026-05-24T06:11:39Z · @k8s-ci-robot assigned @sivaramsingana
- 2026-05-25T10:13:18Z · @k8s-ci-robot closed this (completed)
