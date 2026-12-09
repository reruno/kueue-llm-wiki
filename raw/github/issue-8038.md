---
kind: issue
number: 8038
title: "[TAS] Add documentation for two-level scheduling TAS with examples of JobSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/8038"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-12-02T11:35:53Z
updated: 2026-07-27T08:34:12Z
closed: 2026-07-27T08:34:12Z
labels: ["priority/important-soon", "kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kshalot", "mimowo", "PBundyra"]
mentioned: ["kshalot"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13030]
reactions: 0
comments: 8
---

# Issue #8038: [TAS] Add documentation for two-level scheduling TAS with examples of JobSet

## Description

**What would you like to be cleaned**:
Test manually how two-level scheduling for JobSet works and add documentation. Particularly cover 3 scenarios, when Jobset uses:
- just `podset` TAS annotations
- just `podset-slice` TAS annotations
- both `podset` and `podset-slice` annotations

**Why is this needed**:

## Timeline

- 2025-12-02T11:35:54Z · @PBundyra labels: added `kind/cleanup`
- 2025-12-08T11:04:49Z · @mimowo referenced in issue [#6251](https://github.com/kubernetes-sigs/kueue/issues/6251)

### 2025-12-11T10:07:15Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-3641185530)

cc @kshalot

### 2025-12-11T10:47:34Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-3641334983)

/assign

- 2025-12-11T10:47:36Z · @k8s-ci-robot assigned @kshalot

### 2025-12-19T09:42:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-3674318138)

/priority important-soon

- 2025-12-19T09:42:05Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2025-12-19T09:46:19Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-3674330361)

/unassign

- 2025-12-19T09:46:22Z · @k8s-ci-robot unassigned @kshalot
- 2026-03-19T10:46:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-4089249927)
- 2026-03-19T10:46:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T10:50:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-4089274197)

/remove-lifecycle stale

- 2026-03-19T10:50:14Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-17T11:14:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-4729308645)
- 2026-06-17T11:14:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-14T11:26:12Z · @vic-comm referenced in PR [#13030](https://github.com/kubernetes-sigs/kueue/pull/13030)
- 2026-07-17T11:33:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8038#issuecomment-5002817182)
- 2026-07-17T11:33:49Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-27T08:34:12Z · @kubernetes-prow closed this (completed)
