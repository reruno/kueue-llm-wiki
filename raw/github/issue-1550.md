---
kind: issue
number: 1550
title: "Support for canceling reservation and eviccting workloads in other queues from the same cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/1550"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2024-01-05T19:23:45Z
updated: 2026-01-02T13:33:19Z
closed: 2026-01-02T13:33:18Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 17
---

# Issue #1550: Support for canceling reservation and eviccting workloads in other queues from the same cohort

## Description

**What would you like to be added**:
I would like to support other queues from the same cohort in the [`mechanism to stop a ClusterQueue`](https://github.com/kubernetes-sigs/kueue/tree/ed81667f0554345cfc5c956a28b8ad62564bcc81/keps/1284-cluster-queue-stop) (KEP-1284)

**Why is this needed**:
In static computing environments, we often restart nodes without autoscaling due to maintenance or hardware/os disruptions.
In such situations, I want to evict the jobs, borrowing resources from the same cohort.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-05T19:23:45Z · @tenzen-y labels: added `kind/feature`
- 2024-04-04T20:07:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2038115341)
- 2024-04-04T20:07:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-04-05T03:41:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2038806823)

/remove-lifecycle stale

- 2024-04-05T03:41:37Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-07-04T04:27:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2208096844)
- 2024-07-04T04:27:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-07-08T15:42:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2214478873)

/remove-lifecycle stale

- 2024-07-08T15:43:00Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-10-06T15:49:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2395485840)
- 2024-10-06T15:49:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-08T17:16:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2400417829)

/remove-lifecycle stale

- 2024-10-08T17:16:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-06T17:35:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2573586757)
- 2025-01-06T17:35:05Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-06T20:07:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2573834633)

/remove-lifecycle stale

- 2025-01-06T20:07:29Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-06T20:21:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2781634219)
- 2025-04-06T20:21:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-06T21:10:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2855992424)
- 2025-05-06T21:10:21Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-05-06T21:30:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-2856053332)

/remove-lifecycle rotten

- 2025-05-06T21:30:57Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-08-04T22:10:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-3152544575)
- 2025-08-04T22:10:38Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-05T11:18:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-3154780479)

/remove-lifecycle stale

- 2025-08-05T11:18:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-03T12:14:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-3480226982)
- 2025-11-03T12:14:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-03T13:03:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-3606756379)
- 2025-12-03T13:03:30Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-02T13:33:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-3705333666)
- 2026-01-02T13:33:18Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-02T13:33:19Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1550#issuecomment-3705333809)
