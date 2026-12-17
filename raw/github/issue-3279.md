---
kind: issue
number: 3279
title: "MVP support for arbitrary resizing a StatefulSet (investigate if feasible)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3279"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-21T14:44:21Z
updated: 2025-06-03T08:17:37Z
closed: 2025-06-03T08:17:35Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "mbobrovskyi", "mwielgus", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #3279: MVP support for arbitrary resizing a StatefulSet (investigate if feasible)

## Description

**What would you like to be added**:

Investigate if we can achieve resizing of a stateful set based on PodGroups.

In the MVP approach it is ok to recreate the entire PodGroup.

This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/2717.

Long-term we may want to support smooth resizes, but it probably will require https://github.com/kubernetes-sigs/kueue/issues/77.

**Why is this needed**:

To support use-cases for resizing StatefulSets.

## Timeline

- 2024-10-21T14:44:21Z · @mimowo labels: added `kind/feature`

### 2024-10-21T14:45:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2426898927)

/cc @mwielgus @vladikkuzn @mbobrovskyi @alculquicondor

- 2024-11-06T08:01:04Z · @mimowo referenced in issue [#3352](https://github.com/kubernetes-sigs/kueue/issues/3352)

### 2024-11-06T18:03:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2460444249)

/assign

- 2024-11-06T18:03:40Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-07T19:31:28Z · @mbobrovskyi referenced in PR [#3487](https://github.com/kubernetes-sigs/kueue/pull/3487)

### 2024-11-15T11:07:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2478576763)

The very MVP of scaling-down and up via 0 is covered already with https://github.com/kubernetes-sigs/kueue/pull/3487. Keeping this open to investigate arbitrary scaling x->y, where x<y or x>y.

### 2024-11-15T11:08:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2478577840)

/retitle MVP support for arbitrary resizing a StatefulSet (investigate if feasible)

- 2024-11-15T11:08:23Z · @k8s-ci-robot changed the title from "MVP support for resizing a StatefulSet (investigate if feasible)"
- 2024-11-28T14:12:49Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2024-12-30T15:34:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2565632357)

/assign

- 2024-12-30T15:34:58Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-30T15:35:18Z · @mbobrovskyi referenced in PR [#3520](https://github.com/kubernetes-sigs/kueue/pull/3520)
- 2025-01-09T14:12:49Z · @mbobrovskyi referenced in PR [#3951](https://github.com/kubernetes-sigs/kueue/pull/3951)
- 2025-03-30T16:27:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2764635718)
- 2025-03-30T16:27:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-29T17:06:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2839615027)
- 2025-04-29T17:06:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-05-01T06:50:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2844213746)

/remove-lifecycle rotten

- 2025-05-01T06:50:23Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-06-03T08:17:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2934074953)

At the moment of opening the issue I didn't have  any use-cases, but thought it might be an nice addition. However, I think making it work is complex.

We can re-open if there is some interest in the community, let us know in that case.

For now closing to avoid distractions.

/close

- 2025-06-03T08:17:35Z · @k8s-ci-robot closed this (completed)
- 2025-06-03T08:17:36Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2934075236)
- 2026-07-29T19:18:54Z · @Vaishnav88sk referenced in issue [#13641](https://github.com/kubernetes-sigs/kueue/issues/13641)
- 2026-09-17T21:10:31Z · @KR-Ravindra referenced in PR [#15698](https://github.com/kubernetes-sigs/kueue/pull/15698)
- 2026-12-05T17:45:50Z · @henry3260 referenced in issue [#20452](https://github.com/kubernetes-sigs/kueue/issues/20452)
- 2026-12-17T10:07:41Z · @ymygogogo referenced in PR [#21330](https://github.com/kubernetes-sigs/kueue/pull/21330)
