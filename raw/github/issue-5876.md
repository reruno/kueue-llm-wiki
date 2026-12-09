---
kind: issue
number: 5876
title: "[AFS] Extend integration tests for sorting candidates for preemption based on LQ's usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/5876"
state: closed
state_reason: not_planned
author: "PBundyra"
author_association: MEMBER
created: 2025-07-04T13:37:25Z
updated: 2026-06-07T12:56:51Z
closed: 2026-06-07T12:56:51Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "mwysokin", "PBundyra"]
mentioned: ["mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 12
---

# Issue #5876: [AFS] Extend integration tests for sorting candidates for preemption based on LQ's usage

## Description

**What would you like to be cleaned**:
Add more tests for sorting candidates for preemption based on LQ's usage, with AFS

**Why is this needed**:

## Timeline

- 2025-07-04T13:37:26Z · @PBundyra labels: added `kind/cleanup`

### 2025-07-04T13:37:31Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3036309558)

/assign

- 2025-07-04T13:37:33Z · @k8s-ci-robot assigned @PBundyra

### 2025-07-04T13:43:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3036325734)

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/5632.

- 2025-07-04T14:07:05Z · @mimowo referenced in PR [#5632](https://github.com/kubernetes-sigs/kueue/pull/5632)

### 2025-07-09T10:01:36Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3051974045)

@mimowo @PBundyra Since you merged the PR last week shall we close the issue?

### 2025-07-09T10:32:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3052113316)

This issue was opened because the merged implementation didn't contain the expected tests. We merged without them as Patryk was starting.vacation

- 2025-10-07T10:48:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3376337241)
- 2025-10-07T10:48:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-07T10:52:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3376353202)

/remove-lifecycle stale

- 2025-10-07T10:52:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-05T11:24:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3710031304)
- 2026-01-05T11:24:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-08T10:27:51Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-3723215716)

/remove-lifecycle stale

- 2026-01-08T10:27:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-08T11:05:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-4205782908)
- 2026-04-08T11:05:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-08T12:02:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-4406247234)
- 2026-05-08T12:02:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-07T12:56:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-4642736980)
- 2026-06-07T12:56:51Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5876#issuecomment-4642737143)
- 2026-06-07T12:56:51Z · @k8s-ci-robot closed this (not_planned)
