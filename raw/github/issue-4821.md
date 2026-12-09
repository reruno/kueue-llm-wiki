---
kind: issue
number: 4821
title: "Simply and Assert More in E2E Metrics Test"
url: "https://github.com/kubernetes-sigs/kueue/issues/4821"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-03-28T15:43:50Z
updated: 2026-05-23T13:40:48Z
closed: 2026-05-23T13:40:48Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "mbobrovskyi", "tenzen-y"]
mentioned: ["mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #4821: Simply and Assert More in E2E Metrics Test

## Description

**What would you like to be cleaned**:
test/e2e/singlecluster/metrics_test.go

- [ ] A metric assertion started failing in #4813. This should have been caught by an earlier assertion, seeing whether a workload was admitted or skipped. Add such assertions, and make sure that they properly catch such a change.
- [ ] Simplify this test suite. See https://github.com/kubernetes-sigs/kueue/pull/4813#issuecomment-2761650349

**Why is this needed**:

## Timeline

- 2025-03-28T15:43:50Z · @gabesaba labels: added `kind/cleanup`
- 2025-03-28T15:43:56Z · @gabesaba referenced in PR [#4813](https://github.com/kubernetes-sigs/kueue/pull/4813)
- 2025-06-26T16:25:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3009059801)
- 2025-06-26T16:25:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-26T16:28:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3009066204)

/remove-lifecycle stale

- 2025-06-26T16:28:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-24T16:48:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3329838837)
- 2025-09-24T16:48:56Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-25T11:14:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3333458001)

/remove-lifecycle stale

- 2025-09-25T11:14:38Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-24T12:05:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3689608687)
- 2025-12-24T12:05:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-24T12:13:42Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3689636777)

/remove-lifecycle stale

- 2025-12-24T12:13:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-24T12:13:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-3689637502)

/cc @mykysha

- 2026-02-25T16:58:17Z · @gabesaba referenced in PR [#9485](https://github.com/kubernetes-sigs/kueue/pull/9485)
- 2026-03-24T12:59:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-4118054330)
- 2026-03-24T12:59:26Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-23T13:28:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-4304762371)
- 2026-04-23T13:28:40Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-05-23T13:40:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-4525525928)
- 2026-05-23T13:40:48Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4821#issuecomment-4525526187)
- 2026-05-23T13:40:48Z · @k8s-ci-robot closed this (not_planned)
