---
kind: issue
number: 4915
title: "MultiKueue: Support Scheduling of StatefulSet and LWS"
url: "https://github.com/kubernetes-sigs/kueue/issues/4915"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-09T08:42:18Z
updated: 2026-02-02T10:28:33Z
closed: 2026-02-02T10:28:33Z
labels: ["kind/feature", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow", "mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8670]
reactions: 0
comments: 10
---

# Issue #4915: MultiKueue: Support Scheduling of StatefulSet and LWS

## Description

**What would you like to be added**:

Support for scheduling StatefulSet and LWS with MultiKueue.

Ideally, we don't need to create any Pods on the management cluster, only on the workers. 

**Why is this needed**:

For delegation of serving workloads via MultiKueue.

## Timeline

- 2025-04-09T08:42:18Z · @mimowo labels: added `kind/feature`

### 2025-04-09T08:42:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-2788816915)

cc @mwielgus @mwysokin @mbobrovskyi @mszadkow

- 2025-04-09T15:13:36Z · @mbobrovskyi referenced in PR [#4918](https://github.com/kubernetes-sigs/kueue/pull/4918)

### 2025-04-09T17:44:49Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-2790495032)

/assign

- 2025-04-09T17:44:51Z · @k8s-ci-robot assigned @mszadkow
- 2025-07-08T18:21:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3049893507)
- 2025-07-08T18:21:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-08T18:27:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3049912130)

/remove-lifecycle stale

- 2025-07-08T18:27:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-06T18:46:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3373354372)
- 2025-10-06T18:46:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-27T09:07:24Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3450191723)

/unassign

- 2025-10-27T09:07:26Z · @k8s-ci-robot unassigned @mszadkow
- 2025-11-26T09:57:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3580530124)
- 2025-11-26T09:57:25Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-11-26T11:57:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3580978243)

/remove-lifecycle rotten

- 2025-11-26T11:57:44Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-19T08:10:34Z · @mimowo changed the title from "Support Scheduling of StatefulSet and LWS with MultiKueue"

### 2025-12-19T08:27:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3674081363)

/area multikueue
/priority important-soon

- 2025-12-19T08:27:52Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`

### 2026-01-14T09:32:00Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4915#issuecomment-3748623563)

/assign

- 2026-01-14T09:32:02Z · @k8s-ci-robot assigned @IrvingMg
- 2026-01-15T12:00:39Z · @IrvingMg referenced in PR [#8611](https://github.com/kubernetes-sigs/kueue/pull/8611)
- 2026-01-19T16:07:38Z · @IrvingMg referenced in PR [#8670](https://github.com/kubernetes-sigs/kueue/pull/8670)
- 2026-01-28T10:43:35Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-02-02T10:28:33Z · @k8s-ci-robot closed this (completed)
