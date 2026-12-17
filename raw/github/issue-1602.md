---
kind: issue
number: 1602
title: "Support Kubeflow Pipelines"
url: "https://github.com/kubernetes-sigs/kueue/issues/1602"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-01-17T17:45:17Z
updated: 2026-12-16T20:10:34Z
closed: 2026-12-16T20:10:33Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y", "terrytangyuan"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 8
comments: 25
---

# Issue #1602: Support Kubeflow Pipelines

## Description

**What would you like to be added**:
I would like to support the ML pipeline toolkit, [Kubeflow Pipelines](https://github.com/kubeflow/pipelines).

**Why is this needed**:
The Kubeflow Pipelines is the production-grade MLOps pipeline that is widely known and used in many productions.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.
The Kueflow Pipelines internally uses the Argo workflow's Emissary Executor. So, although we may be able to support the kubeflow pipelines once we resolve #74, we need to investigate whether or not we need to implement some features/controllers for this integration.

## Timeline

- 2024-01-17T17:45:17Z · @tenzen-y labels: added `kind/feature`

### 2024-02-18T04:25:56Z · @terrytangyuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-1950958434)

This would be cool.

- 2024-05-18T04:43:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2118638191)
- 2024-05-18T04:43:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-20T17:17:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2120868644)

/remove-lifecycle stale

- 2024-05-20T17:17:04Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-08-18T18:11:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2295345738)
- 2024-08-18T18:11:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-19T07:04:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2295814476)

/remove-lifecycle stale

- 2024-08-19T07:04:10Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-11-17T07:24:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2480985574)
- 2024-11-17T07:24:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-27T14:52:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2504078040)

/remove-lifecycle stale

- 2024-11-27T14:52:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-02-25T15:42:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2682426263)
- 2025-02-25T15:42:20Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-25T15:52:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2682467527)

/remove-lifecycle stale

- 2025-02-25T15:52:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-05-26T16:01:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2910176979)
- 2025-05-26T16:02:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-26T16:03:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-2910179878)

/remove-lifecycle stale

- 2025-05-26T16:03:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-24T16:22:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-3218218131)
- 2025-08-24T16:23:01Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-26T11:00:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-3223687516)

/remove-lifecycle stale

- 2025-08-26T11:00:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-24T11:41:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-3570379863)
- 2025-11-24T11:41:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-24T11:50:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-3570414866)

/remove-lifecycle stale

- 2025-11-24T11:50:15Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-02-22T12:16:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-3940831998)
- 2026-02-22T12:16:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-03-24T12:57:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-4118042586)
- 2026-03-24T12:57:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-04-23T13:26:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-4304746373)
- 2026-04-23T13:26:44Z · @k8s-ci-robot closed this (not_planned)
- 2026-04-23T13:26:45Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-4304747200)

### 2026-05-07T14:17:15Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-4397914212)

/reopen
/remove-lifecycle rotten

- 2026-05-07T14:17:21Z · @k8s-ci-robot reopened this
- 2026-05-07T14:17:23Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-4397915267)
- 2026-05-07T14:17:24Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-10-17T19:29:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-6239579554)
- 2026-10-17T19:29:15Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-16T20:07:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-6927821219)
- 2026-11-16T20:07:57Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-16T20:10:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-7784202861)
- 2026-12-16T20:10:33Z · @kubernetes-prow closed this (not_planned)
- 2026-12-16T20:10:34Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1602#issuecomment-7784207269)
