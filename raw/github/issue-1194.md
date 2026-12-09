---
kind: issue
number: 1194
title: "[dep] Updated `k8s.io/autoscaler/cluster-autoscaler` version to a stable one."
url: "https://github.com/kubernetes-sigs/kueue/issues/1194"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-11T07:37:52Z
updated: 2024-05-13T13:05:59Z
closed: 2024-05-13T13:05:57Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["tenzen-y", "trasc"]
mentioned: ["tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #1194: [dep] Updated `k8s.io/autoscaler/cluster-autoscaler` version to a stable one.

## Description

**What would you like to be cleaned**:

Use a released version of `k8s.io/autoscaler/cluster-autoscaler` containing https://github.com/kubernetes/autoscaler/commit/5155725a28189cd1b65f001fcdf90699f5cde909

**Why is this needed**:

Have clean dependencies.

## Timeline

- 2023-10-11T07:37:52Z · @trasc labels: added `kind/cleanup`
- 2023-10-11T09:29:07Z · @trasc referenced in PR [#1154](https://github.com/kubernetes-sigs/kueue/pull/1154)
- 2024-01-30T03:14:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-1915998137)
- 2024-01-30T03:14:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-30T13:00:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-1916795754)

/remove-lifecycle stale

@trasc Since released the new cluster-autoscaler with PriviosningRequest API, we can do this, right?

- 2024-01-30T13:00:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-02-12T07:03:41Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-1938145952)

@tenzen-y Indeed the the code we need is now part of a github release [1.29.0](https://github.com/kubernetes/autoscaler/releases/tag/cluster-autoscaler-1.29.0) but unfortunately the release is tagged with `cluster-autoscaler-1.29.0` instead of `cluster-autoscaler/v1.29.0` and it cannot be referenced from go.mod.

### 2024-02-12T13:20:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-1938669123)

> @tenzen-y Indeed the the code we need is now part of a github release [1.29.0](https://github.com/kubernetes/autoscaler/releases/tag/cluster-autoscaler-1.29.0) but unfortunately the release is tagged with `cluster-autoscaler-1.29.0` instead of `cluster-autoscaler/v1.29.0` and it cannot be referenced from go.mod.

@trasc Yea, that makes sense. Indeed, I'm working on new tag format `k8s.io/autoscaler/cluster-autoscaler/apis` in https://github.com/kubernetes/autoscaler/pull/6315#issuecomment-1893441957.

- 2024-05-12T14:15:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-2106261746)
- 2024-05-12T14:15:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-13T13:04:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-2107526547)

/remove-lifecycle stale

- 2024-05-13T13:04:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-05-13T13:05:53Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-2107529221)

This is replaced with #1896 
/close

- 2024-05-13T13:05:57Z · @k8s-ci-robot closed this (completed)
- 2024-05-13T13:05:58Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1194#issuecomment-2107529437)
