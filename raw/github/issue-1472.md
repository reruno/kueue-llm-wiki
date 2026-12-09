---
kind: issue
number: 1472
title: "Add an environment dependencies policy"
url: "https://github.com/kubernetes-sigs/kueue/issues/1472"
state: closed
state_reason: completed
author: psschwei
author_association: MEMBER
created: 2023-12-15T21:25:09Z
updated: 2026-10-07T10:24:54Z
closed: 2026-10-07T10:24:54Z
labels: ["kind/feature", "good first issue", "help wanted", "sig/release"]
milestone: null
assignees: ["OMNARAYANYU"]
participants: ["Not-Dhananjay-Mishra", "OMNARAYANYU", "psschwei", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [15684]
reactions: 0
comments: 11
---

# Issue #1472: Add an environment dependencies policy

## Description

`#SecuritySlam`

**What would you like to be added**:

A environment dependencies policy doc

**Why is this needed**:

It is a component of the OSSF Security Insights spec (and shows up in CLOMonitor), so adding this doc would boost the project's score.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] environment dependencies policy doc
- [ ] updated SECURITY-INSIGHTS.yml file to include the [relevant section](https://github.com/ossf/security-insights-spec/blob/418f76807d79386262b67a871cfc9281db9c1436/examples/security-insights-sample.yml#L157-L166)

## Timeline

- 2023-12-15T21:25:09Z · @psschwei labels: added `kind/feature`

### 2023-12-15T21:25:16Z · @psschwei commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-1858508135)

/sig release

- 2023-12-15T21:25:18Z · @k8s-ci-robot labels: added `sig/release`
- 2024-03-14T22:07:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-1998561838)
- 2024-03-14T22:07:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-14T22:54:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-1998611836)

/remove-lifecycle stale

- 2024-03-14T22:54:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-06-12T23:13:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2164043791)
- 2024-06-12T23:13:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-14T16:27:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2168365996)

/remove-lifecycle stale

- 2024-06-14T16:27:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-09-12T16:49:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2346789591)
- 2024-09-12T16:49:34Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-13T10:57:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2348657448)

/remove-lifecycle stale

- 2024-09-13T10:57:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-09-13T10:57:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2348657857)

/good-first-issue

- 2024-09-13T10:58:00Z · @k8s-ci-robot (bot): @tenzen-y: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2348657919)
- 2024-09-13T10:58:00Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-02-18T03:41:00Z · @OMNARAYANYU commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-2664535996)

/assign

- 2025-02-18T03:41:02Z · @k8s-ci-robot assigned @OMNARAYANYU

### 2026-04-24T14:54:58Z · @Not-Dhananjay-Mishra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1472#issuecomment-4314100842)

Hello @tenzen-y, can I work on this? If it still needed to be added.

- 2026-09-17T00:59:18Z · @Narwhal-fish referenced in PR [#15684](https://github.com/kubernetes-sigs/kueue/pull/15684)
- 2026-10-07T10:24:54Z · @kubernetes-prow closed this (completed)
