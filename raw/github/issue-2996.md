---
kind: issue
number: 2996
title: "Unexport access to Cohorts and ClusterQueues maps in hierarchy.Manager"
url: "https://github.com/kubernetes-sigs/kueue/issues/2996"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-09-05T13:38:16Z
updated: 2025-03-03T12:19:17Z
closed: 2025-03-03T12:19:17Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["nasedil"]
participants: ["gabesaba", "nasedil", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4460]
reactions: 0
comments: 6
---

# Issue #2996: Unexport access to Cohorts and ClusterQueues maps in hierarchy.Manager

## Description

**What would you like to be cleaned**:
https://github.com/kubernetes-sigs/kueue/blob/be27bb83d087783d7a227e2068bb874110ac9580/pkg/hierarchy/manager.go#L22-L23

**Why is this needed**:
Current requires callers to avoid modifying this map, outside of using the Manager's add/delete methods. See https://github.com/kubernetes-sigs/kueue/pull/2971#discussion_r1745385475

## Timeline

- 2024-09-05T13:38:16Z · @gabesaba labels: added `kind/cleanup`
- 2024-09-05T13:38:57Z · @gabesaba referenced in PR [#2971](https://github.com/kubernetes-sigs/kueue/pull/2971)

### 2024-09-05T14:04:29Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2996#issuecomment-2331774053)

/assign

- 2024-09-05T14:04:31Z · @k8s-ci-robot assigned @gabesaba
- 2024-12-04T14:34:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2996#issuecomment-2517615332)
- 2024-12-04T14:34:20Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-01-03T15:05:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2996#issuecomment-2569367187)
- 2025-01-03T15:05:06Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-01-03T18:28:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2996#issuecomment-2569647758)

/remove-lifecycle rotten

- 2025-01-03T18:28:17Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-02-03T14:21:19Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2996#issuecomment-2631139981)

/unassign

- 2025-02-03T14:21:22Z · @k8s-ci-robot unassigned @gabesaba

### 2025-02-25T13:39:30Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2996#issuecomment-2682014972)

/assign

- 2025-02-25T13:39:33Z · @k8s-ci-robot assigned @nasedil
- 2025-03-03T10:39:56Z · @nasedil referenced in PR [#4460](https://github.com/kubernetes-sigs/kueue/pull/4460)
- 2025-03-03T12:19:18Z · @k8s-ci-robot closed this (completed)
