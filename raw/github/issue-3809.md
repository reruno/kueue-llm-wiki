---
kind: issue
number: 3809
title: "Add validation to `config.waitForPodsReady`"
url: "https://github.com/kubernetes-sigs/kueue/issues/3809"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-12-11T10:31:55Z
updated: 2025-09-08T16:59:30Z
closed: 2025-09-08T16:59:30Z
labels: ["kind/feature", "good first issue", "help wanted"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6755]
reactions: 0
comments: 11
---

# Issue #3809: Add validation to `config.waitForPodsReady`

## Description

**What would you like to be added**:
Add validation for WaitForPodsReady that asserts `timeout`, `blockAdmission` and `requeuingStrategy` are defined only if `enable` is set to True

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-11T10:31:55Z · @PBundyra labels: added `kind/feature`

### 2024-12-11T10:40:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2535486772)

Hm, not sure about that. What about the use case that an admin has the feature configured and just wants to disable it temporarily and reenable quickly with the same config.

### 2024-12-11T13:07:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2535943996)

We already checked the waitForPodsReady only when the waitForPodsReady is enabled here: https://github.com/kubernetes-sigs/kueue/blob/d85a79b81c906d1d17197f8d560ba11d018223ac/pkg/config/validation.go#L118-L120

So, I was not sure this validation motivation.

### 2024-12-11T14:06:00Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2536081870)

Do we give any feedback to a user in case they configured the rest of the fields, but forgot to switch the `enable` field?

### 2024-12-11T14:20:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2536134127)

I don't think we do, maybe we could leave some useful log or use a warning.

### 2024-12-11T14:23:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2536141754)

> maybe we could leave some useful log or use a warning.

+1

- 2025-03-11T14:40:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2714579457)
- 2025-03-11T14:40:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-12T14:44:37Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2718138252)

/remove-lifecycle stale

- 2025-03-12T14:44:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-10T15:01:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2959605068)
- 2025-06-10T15:01:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-12T08:20:59Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2965611923)

/remove-lifecycle stale

- 2025-06-12T08:21:01Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`; removed `lifecycle/stale`

### 2025-06-12T08:21:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2965614607)

/good-first-issue

- 2025-06-12T08:21:58Z · @k8s-ci-robot (bot): @PBundyra: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/3809#issuecomment-2965614701)
- 2025-09-08T13:23:50Z · @Saumya40-codes referenced in PR [#6755](https://github.com/kubernetes-sigs/kueue/pull/6755)
- 2025-09-08T16:59:30Z · @k8s-ci-robot closed this (completed)
