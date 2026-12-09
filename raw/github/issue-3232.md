---
kind: issue
number: 3232
title: "MVP support for serving workloads running as LeaderWorkerSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/3232"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-15T06:50:04Z
updated: 2025-03-10T08:11:04Z
closed: 2025-03-10T08:11:02Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mbobrovskyi", "mimowo", "mwielgus", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4023]
reactions: 1
comments: 13
---

# Issue #3232: MVP support for serving workloads running as LeaderWorkerSet

## Description

**What would you like to be added**:

MVP support for LeaderWorkerSet in Kueue. It does not need to be ideal, but we want to have some support to unblock users and collect users' feedback. 

The idea is to base the support on StatefulSets, so the integration would also use Pod Groups, similarly as for regular StatefulSets. Each LeaderWorkerGroup creates a new Pod Group. I a single pod group we will have:

- Leader pod, controller by Leader’s STS
- Worker pods, controller by unique, dedicated STS

The size of the group will be taken from LeaderWorkerSet.Spec.LeaderWorkerTemplate.Size and increased by 1 (to include the leader).

This is a follow up to https://github.com/kubernetes-sigs/kueue/issues/2717.

**Why is this needed**:

We want to support serving primitives in Kueue as there is an increasing demand among users to run clusters mixing AI training and inference who want to manage the expensive GPU resources.

[LeaderWorkerSet](https://github.com/kubernetes-sigs/lws) is a new serving API which is gaining popularity as a primitive to host AI/ML inference.

## Timeline

- 2024-10-15T06:50:04Z · @mimowo labels: added `kind/feature`

### 2024-10-15T06:50:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2413035837)

/assign @vladikkuzn

- 2024-10-15T06:50:15Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-10-15T06:50:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2413036058)

/cc @mwielgus @tenzen-y

- 2024-10-15T06:50:34Z · @mimowo referenced in issue [#2717](https://github.com/kubernetes-sigs/kueue/issues/2717)
- 2024-10-15T06:51:37Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-11-12T13:44:42Z · @vladikkuzn referenced in PR [#3515](https://github.com/kubernetes-sigs/kueue/pull/3515)
- 2024-11-20T08:12:49Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)

### 2024-12-02T11:13:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2511247180)

I synced with @mbobrovskyi and @vladikkuzn on the feature and it seems complex, so I propose to have a KEP for it, and go via the Alpha phase so that we can update the implementation in the future easily.

### 2025-01-16T15:27:35Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2596027715)

The already identified follow ups needed after https://github.com/kubernetes-sigs/kueue/pull/3515:
- support for resizing the LWS group by group  (potentially the same PR, but might be follow up) [already done in the main PR]
- support for the default StartupPolicy=LeaderReady
- support for TAS with rank-based ordering (with e2e tests)
- https://github.com/kubernetes-sigs/kueue/issues/4000

- 2025-01-20T17:53:52Z · @mbobrovskyi referenced in PR [#4023](https://github.com/kubernetes-sigs/kueue/pull/4023)
- 2025-01-28T15:19:26Z · @k8s-ci-robot closed this (completed)

### 2025-01-28T15:22:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2619313252)

/reopen
to finalize the integration with TAS

- 2025-01-28T15:22:25Z · @k8s-ci-robot reopened this
- 2025-01-28T15:22:26Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2619313483)

### 2025-01-28T15:24:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2619318530)

Also, I would like to have e2e test for scaling the LWS when Startup policy is Leader ready (default).

### 2025-02-04T10:10:42Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2633440570)

/unassign @vladikkuzn 
/assign

- 2025-02-04T10:10:44Z · @k8s-ci-robot unassigned @vladikkuzn
- 2025-02-04T10:10:45Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-02-04T11:48:26Z · @mbobrovskyi referenced in PR [#4146](https://github.com/kubernetes-sigs/kueue/pull/4146)
- 2025-02-12T15:05:14Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)
- 2025-02-12T16:42:11Z · @mbobrovskyi referenced in PR [#4250](https://github.com/kubernetes-sigs/kueue/pull/4250)

### 2025-02-12T18:01:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2654472292)

@mbobrovskyi @mimowo Will you finalize MultiKueue and TAS support within this MVP issue?

- 2025-02-17T10:22:41Z · @mbobrovskyi referenced in PR [#4283](https://github.com/kubernetes-sigs/kueue/pull/4283)

### 2025-03-08T15:56:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2708366657)

What outstanding items do we have for this ticket?

### 2025-03-10T08:10:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2709741464)

I think we can close it, AFAIK the only outstanding work for now is the support of rank-based ordering in TAS for groups.
However, I would  not call it MVP any longer: https://github.com/kubernetes-sigs/kueue/issues/4531

### 2025-03-10T08:10:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2709742137)

/close
Thank you @mbobrovskyi for the implementation!

- 2025-03-10T08:11:02Z · @k8s-ci-robot closed this (completed)
- 2025-03-10T08:11:03Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3232#issuecomment-2709742299)
- 2025-03-10T08:11:16Z · @mimowo referenced in issue [#4531](https://github.com/kubernetes-sigs/kueue/issues/4531)
