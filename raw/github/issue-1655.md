---
kind: issue
number: 1655
title: "Add high availability e2e tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1655"
state: closed
state_reason: not_planned
author: astefanutti
author_association: MEMBER
created: 2024-01-26T16:41:10Z
updated: 2026-04-23T13:26:45Z
closed: 2026-04-23T13:26:44Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: ["astefanutti"]
participants: ["astefanutti", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 20
---

# Issue #1655: Add high availability e2e tests

## Description

Add e2e tests that cover high-availability of Kueue webhooks and visibility extension API, as discussed in https://github.com/kubernetes-sigs/kueue/pull/1554#pullrequestreview-1818175088.

These tests should be as close as real-world use cases, and guarantee among other things:
* The results return by the visibility API is correctly served by all replicas (eventually)
* In case the current leading replica is terminated, reconciliation correctly fails over to the newly elected leader replica

## Timeline

### 2024-01-26T16:41:20Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-1912359241)

/assign

- 2024-01-26T16:41:23Z · @k8s-ci-robot assigned @astefanutti
- 2024-01-26T16:42:51Z · @astefanutti referenced in PR [#1554](https://github.com/kubernetes-sigs/kueue/pull/1554)
- 2024-04-25T17:14:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2077778767)
- 2024-04-25T17:14:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-01T11:46:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2088334420)

/remove-lifecycle stale

- 2024-05-01T11:46:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-07-30T12:44:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2258262543)
- 2024-07-30T12:44:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-07-30T14:48:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2258541008)

/remove-lifecycle stale

- 2024-07-30T14:48:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-10-28T15:35:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2441931752)
- 2024-10-28T15:35:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-28T15:57:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2441987258)

/remove-lifecycle stale

- 2024-10-28T15:57:27Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-26T16:55:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2614504393)
- 2025-01-26T16:55:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-27T06:27:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2614938215)

/remove-lifecycle stale

- 2025-01-27T06:27:15Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-27T07:01:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2833244204)
- 2025-04-27T07:01:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-27T08:17:13Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-2833297809)

/remove-lifecycle stale

- 2025-04-27T08:17:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-26T08:44:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-3121513875)
- 2025-07-26T08:44:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-25T08:51:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-3219390313)
- 2025-08-25T08:51:03Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-08-26T10:54:16Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-3223665474)

/remove-lifecycle rotten

- 2025-08-26T10:54:19Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-11-24T11:41:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-3570379792)
- 2025-11-24T11:41:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-24T11:50:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-3570416876)

/remove-lifecycle stale

- 2025-11-24T11:50:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-22T12:16:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-3940832013)
- 2026-02-22T12:16:18Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-03-24T12:57:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-4118042643)
- 2026-03-24T12:57:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-23T13:26:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-4304746462)
- 2026-04-23T13:26:44Z · @k8s-ci-robot closed this (not_planned)
- 2026-04-23T13:26:45Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1655#issuecomment-4304747201)
