---
kind: issue
number: 1656
title: "Pod Groups: Driver contains information about remaining Pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/1656"
state: closed
state_reason: not_planned
author: alculquicondor
author_association: MEMBER
created: 2024-01-26T17:49:55Z
updated: 2025-07-05T15:56:46Z
closed: 2025-07-05T15:56:45Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #1656: Pod Groups: Driver contains information about remaining Pods

## Description

**What would you like to be added**:

https://github.com/kubernetes-sigs/kueue/tree/main/keps/976-plain-pods#story-3

Queue a pod group using information about workers provided by a driver Pod.

**Why is this needed**:

In some frameworks, like Spark, worker Pods are created by a driver Pod. So we might not have the shape of a worker Pod until the driver runs.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-26T17:49:55Z · @alculquicondor labels: added `kind/feature`
- 2024-01-26T17:50:14Z · @alculquicondor referenced in issue [#976](https://github.com/kubernetes-sigs/kueue/issues/976)
- 2024-04-25T18:15:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2077882372)
- 2024-04-25T18:15:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-29T11:39:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2082494844)

/remove-lifecycle stale

- 2024-04-29T11:39:48Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-07-28T12:11:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2254496722)
- 2024-07-28T12:11:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-01T07:20:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2262231778)

/remove-lifecycle stale

- 2024-08-01T07:20:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-10-30T07:51:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2446093640)
- 2024-10-30T07:51:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-30T20:00:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2448252364)

/remove-lifecycle stale

- 2024-10-30T20:00:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-28T20:10:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2619961940)
- 2025-01-28T20:10:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-01-30T09:58:32Z · @everpeace referenced in PR [#4102](https://github.com/kubernetes-sigs/kueue/pull/4102)
- 2025-01-30T10:04:28Z · @everpeace referenced in issue [#4098](https://github.com/kubernetes-sigs/kueue/issues/4098)

### 2025-02-05T13:21:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2636841946)

/remove-lifecycle stale

- 2025-02-05T13:21:47Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-09T12:06:49Z · @everpeace referenced in kubeflow/spark-operator PR [#2387](https://github.com/kubeflow/spark-operator/pull/2387)
- 2025-05-06T14:19:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2854756326)
- 2025-05-06T14:19:19Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-06-05T15:13:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-2944942537)
- 2025-06-05T15:13:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-07-05T15:56:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-3039231084)
- 2025-07-05T15:56:45Z · @k8s-ci-robot closed this (not_planned)
- 2025-07-05T15:56:46Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1656#issuecomment-3039231150)
