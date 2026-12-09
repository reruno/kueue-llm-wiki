---
kind: issue
number: 630
title: "Add a new page for the troubleshooting to the documentation"
url: "https://github.com/kubernetes-sigs/kueue/issues/630"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-03-14T14:21:06Z
updated: 2024-05-21T20:28:43Z
closed: 2024-05-21T20:28:41Z
labels: ["kind/feature", "lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["moficodes"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #630: Add a new page for the troubleshooting to the documentation

## Description

**What would you like to be added**:
Add a "Troubleshooting" page to the documentation.

**Why is this needed**:
We have two different active conditions:

1. `clusterQueueStatus.conditions.type==active` means that all flavors exist in the cluster, and the CQ can admit new workloads. 
2. `localQueueStatus.conditions.type==active`  means that a related CQ exists in the cluster, and the Q can submit new workloads to CQs.

Maybe, those conditions are confusing to users. So it might be better to add a guide about the two different "active" conditions.

Followup: https://github.com/kubernetes-sigs/kueue/pull/623#discussion_r1135563814

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-14T14:21:06Z · @tenzen-y labels: added `kind/feature`

### 2023-03-14T14:21:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1468193368)

/kind documentation

- 2023-03-14T14:21:22Z · @k8s-ci-robot labels: added `kind/documentation`
- 2023-03-14T14:21:59Z · @tenzen-y referenced in PR [#623](https://github.com/kubernetes-sigs/kueue/pull/623)

### 2023-03-14T14:25:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1468200536)

And in general: we need to give some guidance of what to check when a workload is not admitted

### 2023-03-14T14:27:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1468203643)

> And in general: we need to give some guidance of what to check when a workload is not admitted

agree.

- 2023-06-12T15:17:59Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1587553563)
- 2023-06-12T15:18:00Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-06-13T12:07:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1589174998)

/remove-lifecycle stale

- 2023-06-13T12:07:21Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-01-22T11:34:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1903815755)
- 2024-01-22T11:34:02Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-22T14:11:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-1904086319)

/remove-lifecycle stale

cc @moficodes

- 2024-01-22T14:11:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-21T15:09:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-2068078598)
- 2024-04-21T15:09:55Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-21T15:27:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-2122890603)
- 2024-05-21T15:27:27Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-05-21T20:28:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-2123388988)

/close

I implemented most of this in #2185 and #1889

- 2024-05-21T20:28:41Z · @k8s-ci-robot closed this (completed)
- 2024-05-21T20:28:42Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/630#issuecomment-2123389096)
