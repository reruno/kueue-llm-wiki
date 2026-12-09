---
kind: issue
number: 6609
title: "Remove deprecated QueueAnnotation  from `pkg/constants`  & its usages"
url: "https://github.com/kubernetes-sigs/kueue/issues/6609"
state: closed
state_reason: completed
author: "Horiodino"
author_association: CONTRIBUTOR
created: 2025-08-18T13:13:16Z
updated: 2025-11-16T13:56:54Z
closed: 2025-11-16T13:56:53Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["Horiodino", "mbobrovskyi", "tenzen-y"]
mentioned: ["horiodino"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #6609: Remove deprecated QueueAnnotation  from `pkg/constants`  & its usages

## Description

**What would you like to be cleaned**:
The constant `constants.QueueAnnotation` is still present and used in the codebase (e.g. in the RayCluster controller test at [https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/jobs/raycluster/raycluster\_controller\_test.go#L262](https://github.com/kubernetes-sigs/kueue/blob/main/test/integration/singlecluster/controller/jobs/raycluster/raycluster_controller_test.go#L262)). This annotation is deprecated and should be removed completely from `pkg/controller/constants/constants.go`.

**Why is this needed**:
Since `QueueAnnotation` is deprecated and `QueueLabel` is already being used in its place, keeping the annotation in the codebase is unnecessary and may cause confusion. It should be removed entirely to ensure only the supported QueueLabel is used  in future.

## Timeline

- 2025-08-18T13:13:17Z · @Horiodino labels: added `kind/cleanup`

### 2025-08-18T13:13:45Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3196800305)

/assign

- 2025-08-18T13:13:47Z · @k8s-ci-robot assigned @Horiodino

### 2025-08-18T13:21:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3196846491)

We must not remove the annotations. We will remove that when we graduate API version.

### 2025-08-18T13:21:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3196847771)

/unassign @Horiodino

- 2025-08-18T13:21:17Z · @k8s-ci-robot unassigned @Horiodino
- 2025-11-16T13:26:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3538754258)
- 2025-11-16T13:26:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-16T13:56:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3538780940)

I think we can close it, since it was already removed.

### 2025-11-16T13:56:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3538781031)

/close

- 2025-11-16T13:56:53Z · @k8s-ci-robot closed this (completed)
- 2025-11-16T13:56:54Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6609#issuecomment-3538781093)
