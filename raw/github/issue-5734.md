---
kind: issue
number: 5734
title: "MultiKueue: Support cluster colocation for Deployment"
url: "https://github.com/kubernetes-sigs/kueue/issues/5734"
state: open
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-24T06:15:43Z
updated: 2026-11-19T14:40:04Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: []
participants: ["amy", "mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #5734: MultiKueue: Support cluster colocation for Deployment

## Description

**What would you like to be added**:

I would like to schedule all Deployment Pods to the same cluster as the StatefulSet.

**Why is this needed**:

The current Deployment MultiKueue implementations depend on the Plain Pods as opposed to the Pod Group, which means any Pods could be potentially scheduled to any cluster.

This is obviously a limitation for MultiKueue deployment support.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-24T06:15:45Z · @tenzen-y labels: added `kind/feature`

### 2025-06-24T06:16:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-2998961331)

cc @mimowo

- 2025-07-09T11:57:14Z · @tenzen-y referenced in issue [#3802](https://github.com/kubernetes-sigs/kueue/issues/3802)
- 2025-10-13T20:47:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3399026552)
- 2025-10-13T20:47:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-12T20:57:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3523902620)
- 2025-11-12T20:57:12Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-12T21:38:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3648228765)
- 2025-12-12T21:38:28Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-12T21:38:30Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3648229443)

### 2025-12-15T19:24:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3657227594)

/reopen 
/remove-lifecycle rotten

- 2025-12-15T19:24:19Z · @k8s-ci-robot reopened this
- 2025-12-15T19:24:20Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3657228075)
- 2025-12-15T19:24:21Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-12-19T08:27:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-3674079887)

/area multikueue
/priority important-longterm

- 2025-12-19T08:27:23Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T09:45:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-4088945315)
- 2026-03-19T09:45:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:50:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-4088972962)

/remove-lifecycle stale

- 2026-03-19T09:51:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-08T07:02:12Z · @mimowo referenced in PR [#6475](https://github.com/kubernetes-sigs/kueue/pull/6475)
- 2026-06-17T10:13:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-4728641033)
- 2026-06-17T10:13:35Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-17T17:23:25Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-4733374164)

/remove-lifecycle stale

- 2026-06-17T17:23:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-10-20T13:50:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-6292432357)
- 2026-10-20T13:50:23Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-19T14:40:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5734#issuecomment-7012331189)
- 2026-11-19T14:40:03Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
