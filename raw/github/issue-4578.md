---
kind: issue
number: 4578
title: "Use a framework independant name for the the backend environment variable in kueue-viz"
url: "https://github.com/kubernetes-sigs/kueue/issues/4578"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-03-12T17:23:47Z
updated: 2025-11-08T07:55:10Z
closed: 2025-11-08T07:55:09Z
labels: ["kind/cleanup", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #4578: Use a framework independant name for the the backend environment variable in kueue-viz

## Description

**What would you like to be cleaned**:
Right now, kueue-viz frontend supports 2 env vars to specify the url of the backend:
- REACT_APP_WEBSOCKET_URL
- VITE_WEBSOCKET_URL

It should be better to have a framework agnostic variable like: `KUEUE_VIZ_BACKEND_WEBSOCKET_URL`

**Why is this needed**:
It should be better to have a framework agnostic variable like: `KUEUE_VIZ_BACKEND_WEBSOCKET_URL`

## Timeline

- 2025-03-12T17:23:47Z · @akram labels: added `kind/cleanup`
- 2025-03-12T17:24:58Z · @akram referenced in PR [#4562](https://github.com/kubernetes-sigs/kueue/pull/4562)

### 2025-03-12T19:50:02Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-2718938018)

/kind dashboard

- 2025-03-12T19:50:04Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-06-10T20:01:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-2960442082)
- 2025-06-10T20:01:18Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-11T06:28:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-2961406861)

/remove-lifecycle stale

- 2025-06-11T06:28:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-09T06:37:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-3269095808)
- 2025-09-09T06:37:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-09T07:18:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-3384473103)
- 2025-10-09T07:18:27Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-08T07:55:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-3506122357)
- 2025-11-08T07:55:09Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-08T07:55:10Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4578#issuecomment-3506122417)
