---
kind: issue
number: 3372
title: "TAS: support all Job CRDs (including Pods)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3372"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-30T08:05:45Z
updated: 2024-11-05T15:20:21Z
closed: 2024-11-05T15:20:20Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 7
---

# Issue #3372: TAS: support all Job CRDs (including Pods)

## Description

**What would you like to be added**:

Add support for all Job CRDs. Currently we have Job and JobSet covered.

This consists two parts:
- computation of the TopologyRequest as in [here](https://github.com/kubernetes-sigs/kueue/blob/1e6d6cc6ae5124bd0317adf34724656bdbe7a812/pkg/controller/jobs/jobset/jobset_controller.go#L124)
-  validation as in [here](https://github.com/kubernetes-sigs/kueue/blob/1e6d6cc6ae5124bd0317adf34724656bdbe7a812/pkg/controller/jobs/jobset/jobset_webhook.go#L135)

The above should be unit tested (new TestPodSets function per CRD).
I suggest one PR per CRD so that we can release at any point, even if not all are done.

**Why is this needed**:

This is part of https://github.com/kubernetes-sigs/kueue/issues/2724 which can be easily separated as another task.
To support TAS for all Job CRDs, it is a point of the plan in the [spreadsheet](https://docs.google.com/spreadsheets/d/1MXCjKZtAfqBTb61bJo46u7jIUqRIlu1NrYj1L8Xz-UU/)

## Timeline

- 2024-10-30T08:05:45Z · @mimowo labels: added `kind/feature`

### 2024-10-30T08:05:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2446113962)

/assign @mbobrovskyi 
cc @PBundyra @tenzen-y

- 2024-10-30T08:06:00Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-30T11:37:20Z · @mbobrovskyi referenced in PR [#3376](https://github.com/kubernetes-sigs/kueue/pull/3376)
- 2024-10-30T12:44:03Z · @mbobrovskyi referenced in PR [#3378](https://github.com/kubernetes-sigs/kueue/pull/3378)
- 2024-10-30T13:43:23Z · @mbobrovskyi referenced in PR [#3379](https://github.com/kubernetes-sigs/kueue/pull/3379)

### 2024-10-30T19:56:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2448244708)

> /assign @mbobrovskyi cc @PBundyra @tenzen-y

+1
We can just move all Job support to the Alpha stage in the KEP.

- 2024-10-31T06:14:56Z · @mbobrovskyi referenced in PR [#3386](https://github.com/kubernetes-sigs/kueue/pull/3386)

### 2024-10-31T07:10:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2449174375)

I have also synced with @mbobrovskyi we will add a basic integration test per integration. From Job creation to create workload assignment

- 2024-10-31T09:47:02Z · @mbobrovskyi referenced in PR [#3392](https://github.com/kubernetes-sigs/kueue/pull/3392)
- 2024-10-31T15:20:39Z · @mbobrovskyi referenced in PR [#3402](https://github.com/kubernetes-sigs/kueue/pull/3402)
- 2024-10-31T15:53:28Z · @k8s-ci-robot closed this (completed)

### 2024-10-31T15:54:26Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2450232615)

/reopen

Oops. Added fixes by mistake on https://github.com/kubernetes-sigs/kueue/pull/3402.

- 2024-10-31T15:54:31Z · @k8s-ci-robot reopened this
- 2024-10-31T15:54:32Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2450232849)
- 2024-10-31T17:28:52Z · @mbobrovskyi referenced in PR [#3403](https://github.com/kubernetes-sigs/kueue/pull/3403)
- 2024-11-01T07:31:12Z · @mbobrovskyi referenced in PR [#3409](https://github.com/kubernetes-sigs/kueue/pull/3409)
- 2024-11-01T13:35:52Z · @mbobrovskyi referenced in PR [#3414](https://github.com/kubernetes-sigs/kueue/pull/3414)
- 2024-11-04T04:19:55Z · @mbobrovskyi referenced in PR [#3410](https://github.com/kubernetes-sigs/kueue/pull/3410)
- 2024-11-04T16:58:35Z · @mbobrovskyi referenced in PR [#3438](https://github.com/kubernetes-sigs/kueue/pull/3438)

### 2024-11-05T15:20:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2457454745)

/close
Up to my knowledge we have all CRDs covered

- 2024-11-05T15:20:20Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3372#issuecomment-2457454983)
- 2024-11-05T15:20:20Z · @k8s-ci-robot closed this (completed)
