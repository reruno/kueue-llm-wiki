---
kind: issue
number: 6574
title: "HC x LendingLimit: Add scheduler test case"
url: "https://github.com/kubernetes-sigs/kueue/issues/6574"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-13T15:14:50Z
updated: 2026-02-16T15:20:03Z
closed: 2026-02-16T15:20:03Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["ikchifo"]
participants: ["ikchifo", "tenzen-y"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9136]
reactions: 1
comments: 6
---

# Issue #6574: HC x LendingLimit: Add scheduler test case

## Description

**What would you like to be cleaned**:
I would like to add a scheduler UnitTest cases (https://github.com/kubernetes-sigs/kueue/blob/37e444fcf4d27834436077123552112018a287fb/pkg/scheduler/scheduler_test.go#L78) to verify if a Cohort (HC) lendingLimit could be effective when a Cohort borrows resources from other Cohorts.

**Why is this needed**:

The HC lendingLimit (`.resourceGroups[*].lendingLimit`) will be considered when cohort borrow resources from other cohorts. However, at first glance, we don't have a case to verify the behavior.

We should guarantee and check the HC x LendingLimit behaviors in tests.

## Timeline

- 2025-08-13T15:14:52Z · @tenzen-y labels: added `kind/cleanup`

### 2025-08-13T15:15:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6574#issuecomment-3184345780)

@mimowo @gabesaba Please let me know if you remember already implementing those test cases.

- 2025-11-11T15:39:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6574#issuecomment-3517505400)
- 2025-11-11T15:39:10Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-11T19:58:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6574#issuecomment-3518544925)

/remove-lifecycle stale

- 2025-11-11T19:58:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-09T20:41:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6574#issuecomment-3873736390)
- 2026-02-09T20:41:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-09T20:43:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6574#issuecomment-3873746188)

/remove-lifecycle stale

- 2026-02-09T20:43:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-02-12T02:54:59Z · @ikchifo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6574#issuecomment-3888385459)

/assign

- 2026-02-12T02:55:02Z · @k8s-ci-robot assigned @ikchifo
- 2026-02-12T03:12:03Z · @ikchifo referenced in PR [#9136](https://github.com/kubernetes-sigs/kueue/pull/9136)
- 2026-02-16T15:20:03Z · @k8s-ci-robot closed this (completed)
