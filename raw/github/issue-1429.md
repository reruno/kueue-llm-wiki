---
kind: issue
number: 1429
title: "Stop supporting kubeflow/mxjob integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/1429"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-12-08T15:40:24Z
updated: 2025-03-17T16:26:23Z
closed: 2025-03-17T16:26:21Z
labels: ["kind/cleanup", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y", "terrytangyuan"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #1429: Stop supporting kubeflow/mxjob integration

## Description

**What would you like to be cleaned**:
We should stop supporting the kubeflow/mxjob integration.

**Why is this needed**:
Due to Apache MXNet having been archived, the kubeflow community plans to remove MXJob from the training-operator.

https://github.com/kubeflow/training-operator/pull/1953

## Timeline

- 2023-12-08T15:40:24Z · @tenzen-y labels: added `kind/cleanup`

### 2023-12-08T15:41:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-1847404146)

We need to watch #1953, and then we can decide when we stop supporting this integration.

### 2023-12-21T02:24:08Z · @terrytangyuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-1865386007)

Yes, I don't have any concerns about dropping Apache MXNet support.

- 2024-03-20T03:04:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-2008594954)
- 2024-03-20T03:04:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-20T16:32:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-2010003267)

/lifecycle frozen.

Kubeflow Community decided to remove MXJob after 1 minor release.
So, we can remove the kubefow/mxjob integration after it.

### 2024-03-20T16:32:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-2010003749)

/lifecycle frozen

- 2024-03-20T16:32:58Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
- 2025-01-28T06:40:56Z · @mbobrovskyi referenced in PR [#4066](https://github.com/kubernetes-sigs/kueue/pull/4066)
- 2025-03-17T16:13:19Z · @mimowo referenced in issue [#4659](https://github.com/kubernetes-sigs/kueue/issues/4659)

### 2025-03-17T16:22:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-2730123644)

@tenzen-y 

With https://github.com/kubernetes-sigs/kueue/pull/4077, is there any reason to keep this doc open?

### 2025-03-17T16:26:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-2730136805)

>  doc open?

i assume "issue" open, I don't think there is, closing
/close

- 2025-03-17T16:26:21Z · @k8s-ci-robot closed this (completed)
- 2025-03-17T16:26:22Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1429#issuecomment-2730137046)
- 2025-03-27T23:43:37Z · @kannon92 referenced in openshift/kueue-operator PR [#72](https://github.com/openshift/kueue-operator/pull/72)
- 2026-06-25T14:58:49Z · @mimowo referenced in issue [#11273](https://github.com/kubernetes-sigs/kueue/issues/11273)
