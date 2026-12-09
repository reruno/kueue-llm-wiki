---
kind: issue
number: 4550
title: "TAS: investigate consolidating the PodSetResources and TASPodSetRequests types"
url: "https://github.com/kubernetes-sigs/kueue/issues/4550"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-03-11T07:49:17Z
updated: 2026-11-16T10:20:06Z
closed: 2026-11-16T10:20:05Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #4550: TAS: investigate consolidating the PodSetResources and TASPodSetRequests types

## Description

**What would you like to be cleaned**:

It might be possible to arrive with only one type which represents the requests for regular quota and TAS.

Sounds reasonable, but I'm not entirely sure how easy / small the task is. Initially, I introduced the new `TASPodSetRequests` type to avoid refactoring the pre-existing code, which might have some gotchas here and there. Such a refactoring might be desired in the long run. 

**Why is this needed**:

To simplify the code. This was proposed and discussed in https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1950788801.

## Timeline

- 2025-03-11T07:49:17Z · @mimowo labels: added `kind/cleanup`

### 2025-03-11T07:49:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-2713028630)

cc @PBundyra

- 2025-06-09T08:50:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-2955113269)
- 2025-06-09T08:50:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-09T11:02:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-2955459153)

/remove-lifecycle stale

- 2025-06-09T11:02:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-07T11:24:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-3263705280)
- 2025-09-07T11:24:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-08T09:24:27Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-3265391058)

/remove-lifecycle stale

- 2025-09-08T09:24:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-07T09:49:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-3621869140)
- 2025-12-07T09:49:34Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-08T12:47:32Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-3626774502)

/remove-lifecycle stale

- 2025-12-08T12:47:34Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-03-08T13:33:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-4019066480)
- 2026-03-08T13:33:44Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-07T13:47:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-4199440938)
- 2026-04-07T13:47:24Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-08T16:57:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-4207978774)

/remove-lifecycle rotten

- 2026-04-08T16:57:06Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-07-07T17:52:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-4906900576)
- 2026-07-07T17:53:00Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T10:17:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-6232728378)
- 2026-10-17T10:18:00Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T10:19:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-6913684774)
- 2026-11-16T10:20:05Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T10:20:06Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4550#issuecomment-6913687805)
