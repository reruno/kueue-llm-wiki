---
kind: issue
number: 4051
title: "Fix kueue-viz frontend navigation to allow direct pages access"
url: "https://github.com/kubernetes-sigs/kueue/issues/4051"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T07:37:49Z
updated: 2025-12-20T14:10:12Z
closed: 2025-12-20T14:10:11Z
labels: ["kind/cleanup", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #4051: Fix kueue-viz frontend navigation to allow direct pages access

## Description

**What would you like to be cleaned**:

Currently, only the `/` page of kueue-viz can be access directly. This is routing problem in react application. There are different ways to fix that, one of them being to use a reverse proxy for proper url rewriting. But we want to avoid that to avoid having an additional component.

If there is a possibility to fix that using react routes that would be great. Or eventually, using `ingress` configuration.

**Why is this needed**:
That will improve user experience. Right now, if we try to access directly `/local-queues` we will get a 404 error.

## Timeline

- 2025-01-24T07:37:49Z · @akram labels: added `kind/cleanup`

### 2025-01-24T11:33:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-2612307089)

/kind dashboard

- 2025-01-24T11:33:15Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T11:33:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-2827297718)
- 2025-04-24T11:33:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-24T11:53:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-2827346714)

/remove-lifecycle stale

- 2025-04-24T11:53:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-23T12:03:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-3107596219)
- 2025-07-23T12:03:51Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-23T12:31:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-3107833555)

/remove-lifecycle stale

- 2025-07-23T12:31:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-21T13:07:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-3426545282)
- 2025-10-21T13:07:57Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-20T14:03:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-3558230727)
- 2025-11-20T14:03:18Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-20T14:10:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-3677850225)
- 2025-12-20T14:10:11Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-20T14:10:12Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4051#issuecomment-3677850281)
