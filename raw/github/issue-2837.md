---
kind: issue
number: 2837
title: "[Discussion] Enhance/optimise current implementation of processing newly added Job Frameworks."
url: "https://github.com/kubernetes-sigs/kueue/issues/2837"
state: closed
state_reason: not_planned
author: "ChristianZaccaria"
author_association: CONTRIBUTOR
created: 2024-08-15T11:00:44Z
updated: 2026-02-20T09:27:18Z
closed: 2026-02-20T09:27:17Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["Horiodino"]
participants: ["ChristianZaccaria", "Horiodino", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7511]
reactions: 0
comments: 15
---

# Issue #2837: [Discussion] Enhance/optimise current implementation of processing newly added Job Frameworks.

## Description

This is a follow-up issue to [PR #2574: Start JobFramework controller and webhook on new CRDs availability](https://github.com/kubernetes-sigs/kueue/pull/2574). 

**What would you like to be added**:
Enhance/optimise current design and implementation of https://github.com/kubernetes-sigs/kueue/pull/2574 

**Why is this needed**:
- Current implementation works as expected, however, it could be enhanced with:
  - Enhance current design and implementation of [PR: Start JobFramework controller and webhook on new CRDs availability](https://github.com/kubernetes-sigs/kueue/pull/2574). As part of this issue, we would want to further discuss on other more optimal alternatives to the functionality in place. Please find in [this thread](https://github.com/kubernetes-sigs/kueue/pull/2574#discussion_r1687586765) the main points of discussion.
  - Only start `waitForAPI()` once the CRD is registered (wait either by controller or watcher on CRD type).
  - Watching CRDs directly with `apiextensions`. Once we discover a new CRD, then we start waiting for the restmapper to be filled.
  - One go-routine for all frameworks as opposed to one per framework.
  - Include integration tests aligned with enhanced implementation.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-15T11:00:44Z · @ChristianZaccaria labels: added `kind/feature`
- 2024-08-15T11:39:11Z · @ChristianZaccaria changed the title from "Enhance/optimise current implementation of processing newly added Job Frameworks."
- 2024-09-09T13:00:08Z · @tenzen-y referenced in issue [#3014](https://github.com/kubernetes-sigs/kueue/issues/3014)

### 2024-09-09T13:06:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-2338077095)

Just a little bit of motivation, this will allow us:
- reduce the amount of logging for not installed CRDs
- shorten the time for the API to be ready - currently due to the exponential backoff the detection of API is likely to take 2min (max period). if we start active polling after the CRD is installed the REST mapper will be detected quickly.

I think an integration test can be added even to the current mechanism, so I think it makes sense to keep https://github.com/kubernetes-sigs/kueue/issues/3015 open

- 2024-09-10T09:40:17Z · @mimowo referenced in PR [#2574](https://github.com/kubernetes-sigs/kueue/pull/2574)
- 2024-10-11T16:35:01Z · @mimowo referenced in PR [#3209](https://github.com/kubernetes-sigs/kueue/pull/3209)
- 2024-10-11T16:47:50Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-02T08:50:18Z · @mbobrovskyi unassigned @mbobrovskyi

### 2025-01-23T16:02:52Z · @Horiodino commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-2610218418)

/assign  I’ve reviewed the issue and have a clear overview. I will start working on it,will propose some additional things once  i start code on it.

### 2025-01-24T17:59:48Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-2613098225)

/assign

- 2025-01-24T17:59:51Z · @k8s-ci-robot assigned @Horiodino
- 2025-01-25T15:51:03Z · @Horiodino referenced in PR [#4059](https://github.com/kubernetes-sigs/kueue/pull/4059)
- 2025-04-24T18:34:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-2828540120)
- 2025-04-24T18:34:16Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-24T18:45:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-2906972921)
- 2025-05-24T18:45:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-25T03:05:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3002685891)
- 2025-06-25T03:05:53Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-25T03:05:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3002686741)

### 2025-06-25T05:55:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3003432111)

/reopen
/remove-lifecycle rotten

- 2025-06-25T05:55:42Z · @k8s-ci-robot reopened this
- 2025-06-25T05:55:43Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3003432238)
- 2025-06-25T05:55:43Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-09-23T06:36:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3322619396)
- 2025-09-23T06:36:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-23T06:48:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3322644434)

/remove-lifecycle stale

- 2025-09-23T06:48:51Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-03T19:19:42Z · @Horiodino referenced in PR [#7511](https://github.com/kubernetes-sigs/kueue/pull/7511)
- 2025-12-22T07:43:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3680870101)
- 2025-12-22T07:43:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-21T08:33:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3776807467)
- 2026-01-21T08:33:36Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-20T09:27:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3932638533)
- 2026-02-20T09:27:17Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-20T09:27:18Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2837#issuecomment-3932638965)
