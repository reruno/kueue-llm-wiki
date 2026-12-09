---
kind: issue
number: 3840
title: "MultiKueue should not keep regular workloads in its cache"
url: "https://github.com/kubernetes-sigs/kueue/issues/3840"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2024-12-13T15:01:38Z
updated: 2025-11-22T08:04:22Z
closed: 2025-11-22T08:04:22Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["Horiodino", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #3840: MultiKueue should not keep regular workloads in its cache

## Description

**What happened**:

MultiKueue keeps regular worklaods in its cache currently which is the source of https://github.com/kubernetes-sigs/kueue/issues/3818

**What you expected to happen**:

Regular workloads are no kept in MultiKueue cache.

**How to reproduce it (as minimally and precisely as possible)**:

Create workloads not managed by Kueue, observe they are present in the cache with debugger, or with extra logging.

**Anything else we need to know?**:

https://github.com/kubernetes-sigs/kueue/pull/3835 is quick fix, check the comment

## Timeline

- 2024-12-13T15:01:38Z · @mimowo labels: added `kind/bug`
- 2025-01-18T16:53:28Z · @k8s-ci-robot assigned @Horiodino
- 2025-01-23T08:31:20Z · @k8s-ci-robot unassigned @Horiodino
- 2025-04-23T09:21:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-2823639490)
- 2025-04-23T09:21:29Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-23T09:30:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-2903847893)
- 2025-05-23T09:30:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-24T23:05:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3002111107)
- 2025-06-24T23:05:55Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-24T23:05:56Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3002111246)

### 2025-06-25T05:52:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3003424813)

/reopen

- 2025-06-25T05:52:28Z · @k8s-ci-robot reopened this
- 2025-06-25T05:52:29Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3003424951)

### 2025-06-25T05:52:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3003425225)

/remove-lifecycle rotten

- 2025-06-25T05:52:40Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-09-23T06:36:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3322619329)
- 2025-09-23T06:36:54Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-23T07:34:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3435547122)
- 2025-10-23T07:34:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-22T08:04:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3566016620)
- 2025-11-22T08:04:22Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3840#issuecomment-3566016918)
- 2025-11-22T08:04:22Z · @k8s-ci-robot closed this (not_planned)
