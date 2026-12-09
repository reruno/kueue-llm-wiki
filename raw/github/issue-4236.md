---
kind: issue
number: 4236
title: "Prepare PartialAdmission for graduation to GA"
url: "https://github.com/kubernetes-sigs/kueue/issues/4236"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2025-02-12T09:11:25Z
updated: 2026-06-24T11:55:25Z
closed: 2026-06-24T11:55:24Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dgrove-oss", "mbobrovskyi", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["dgrove-oss", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #4236: Prepare PartialAdmission for graduation to GA

## Description

**What would you like to be added**:

Prepare Partial Admission for graduation to GA. We can keep it in Beta for another releases, but we need to drive it towards graduation. If all is done we can graduate the feature to GA.

In particular, 
- I would like to extend the coverage and API for all supported built-in Jobs. Note that currently it is only supported for batch Jobs.
- Solve the outstanding problem of interaction with reclaimable pods: https://github.com/kubernetes-sigs/kueue/issues/3141

For reference the KEP: https://github.com/kubernetes-sigs/kueue/tree/main/keps/420-partial-admission

**Why is this needed**:

- to simplify code, currently we need to maintain two paths in code depending on the feature enablement
- to make Kueue graduation process more trusted, keeping features in Beta for 6 or more releases does not make a good impression (it is beta since 0.5) (lead by the question in https://github.com/kubernetes-sigs/kueue/issues/4236)
- to provide the functionality for all Job types (not just batch Job)
- to provide the functionality to users in a reliable way

**Completion requirements**:

I would like to revisit the KEP and start with its update. Unfortunately currently it does not mention any requirements.

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-12T09:11:25Z · @mimowo labels: added `kind/feature`

### 2025-02-12T09:12:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2653075814)

cc @tenzen-y @mwielgus @mwysokin

### 2025-02-12T09:37:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2653134881)

cc @dgrove-oss

### 2025-02-12T13:16:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2653684412)

+1

### 2025-02-12T20:48:21Z · @dgrove-oss commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2654810821)

An implementation for AppWrapper would be similar to what we would do for #4237. Once it is implemented for a critical mass of other kinds it makes sense to implement for AppWrapper too.

### 2025-02-20T08:18:35Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2670765745)

/assign

- 2025-02-20T08:18:38Z · @k8s-ci-robot assigned @mszadkow
- 2025-05-21T08:26:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2897066374)
- 2025-05-21T08:26:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-21T08:38:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2897103391)

/remove-lifecycle stale

- 2025-05-21T08:38:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-05-21T08:47:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-2897128790)

/remove-lifecycle stale

- 2025-08-19T09:10:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-3199909889)
- 2025-08-19T09:10:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-19T09:16:05Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-3199930035)

/remove-lifecycle stale

- 2025-08-19T09:16:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-10-27T09:07:07Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-3450190697)

/unassign

- 2025-10-27T09:07:09Z · @k8s-ci-robot unassigned @mszadkow
- 2026-01-25T09:28:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-3796268680)
- 2026-01-25T09:28:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-25T10:22:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-3796396975)

/remove-lifecycle stale

- 2026-01-25T10:22:54Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-25T10:58:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-4319265017)
- 2026-04-25T10:58:41Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-25T11:17:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-4533824220)
- 2026-05-25T11:17:47Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-24T11:55:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-4789012636)
- 2026-06-24T11:55:24Z · @kubernetes-prow closed this (not_planned)
- 2026-06-24T11:55:25Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4236#issuecomment-4789013836)
