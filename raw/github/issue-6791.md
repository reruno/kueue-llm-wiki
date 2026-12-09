---
kind: issue
number: 6791
title: "Introduce a Guage metric to track the current number of \"Running\" workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/6791"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-11T09:20:37Z
updated: 2026-11-27T13:58:57Z
closed: 2026-11-27T13:58:57Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["jimangel", "helayoty"]
participants: ["helayoty", "jimangel", "mimowo"]
mentioned: ["helayoty", "michalzylinski", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6905, 9626, 19005]
reactions: 0
comments: 15
---

# Issue #6791: Introduce a Guage metric to track the current number of "Running" workloads

## Description

**What would you like to be added**:

Add a guage metric to track the current number of workloads with "PodsReady" - running and making progress.

**Why is this needed**:

To inform users how many workloads are actually making progress. Just "admitted" is not necessarily reflecting that.

## Timeline

- 2025-09-11T09:20:38Z · @mimowo labels: added `kind/feature`

### 2025-09-11T09:20:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3279422250)

cc @mwysokin

### 2025-09-11T09:21:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3279423760)

@MichalZylinski

### 2025-09-11T15:47:09Z · @helayoty commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3281532770)

/assign @helayoty

- 2025-09-11T15:47:10Z · @k8s-ci-robot assigned @helayoty
- 2025-09-17T23:24:46Z · @helayoty referenced in PR [#6905](https://github.com/kubernetes-sigs/kueue/pull/6905)
- 2025-12-10T16:21:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3637898971)
- 2025-12-10T16:21:37Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-09T17:17:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3729863948)
- 2026-01-09T17:17:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-08T18:09:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3867783252)
- 2026-02-08T18:10:02Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-08T18:10:03Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3867783395)

### 2026-02-09T10:32:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3870856349)

/reopen

### 2026-02-09T10:32:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3870857090)

/remove-lifecycle rotten

- 2026-02-09T10:32:59Z · @k8s-ci-robot reopened this
- 2026-02-09T10:33:00Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3870857449)
- 2026-02-09T10:33:01Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-02-17T21:25:36Z · @jimangel commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-3917164454)

/assign

- 2026-02-17T21:25:38Z · @k8s-ci-robot assigned @jimangel
- 2026-03-02T13:59:22Z · @jimangel referenced in PR [#9626](https://github.com/kubernetes-sigs/kueue/pull/9626)
- 2026-05-18T21:38:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-4482483530)
- 2026-05-18T21:38:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-18T23:16:42Z · @jimangel commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-4483063881)

/remove-lifecycle stale

Had to refactor/rebase for metrics changes; will push PR changes tonight / tomorrow after testing.

- 2026-05-18T23:16:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-10-18T12:32:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-6249952521)
- 2026-10-18T12:32:21Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-17T13:14:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6791#issuecomment-6949098355)
- 2026-11-17T13:15:02Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-17T20:37:14Z · @MichalZylinski referenced in PR [#19005](https://github.com/kubernetes-sigs/kueue/pull/19005)
- 2026-11-27T13:58:59Z · @kubernetes-prow closed this (completed)
