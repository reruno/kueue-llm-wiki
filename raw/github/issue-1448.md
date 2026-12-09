---
kind: issue
number: 1448
title: "Increase the number of reconcilers for the Pod integration"
url: "https://github.com/kubernetes-sigs/kueue/issues/1448"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-12T20:59:47Z
updated: 2024-03-11T22:18:37Z
closed: 2024-03-11T22:18:36Z
labels: ["kind/feature"]
milestone: null
assignees: ["achernevskii"]
participants: ["achernevskii", "alculquicondor", "tenzen-y"]
mentioned: ["achernevskii"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1589]
reactions: 1
comments: 5
---

# Issue #1448: Increase the number of reconcilers for the Pod integration

## Description

**What would you like to be added**:

 Increase the number of reconcilers to 5, just like we do for Jobs.

The main restriction would be that currently we use Pod {namespace, name} as the keys for the reconciler. This means that a Pod group could be reconciled in parallel when multiple Pods in the group are updated. These reconciler could stumble upon each other.

We need to introduce a custom Pod handler so that we can utilize the name of the group as they key, to avoid parallel reconciliation of the same group.

**Why is this needed**:

By having one worker for the Pod reconciler, it can become a bottleneck when there are multiple pod groups sent at the same time.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-12T20:59:47Z · @alculquicondor labels: added `kind/feature`

### 2023-12-12T20:59:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1448#issuecomment-1852803614)

/assign @achernevskii

- 2023-12-12T20:59:57Z · @k8s-ci-robot assigned @achernevskii
- 2024-03-11T21:24:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1448#issuecomment-1989470831)
- 2024-03-11T21:24:14Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-03-11T22:00:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1448#issuecomment-1989520219)

/remove-lifecycle stale

- 2024-03-11T22:00:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-03-11T22:18:32Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1448#issuecomment-1989544168)

Fixed in #1502 and #1589

/close

- 2024-03-11T22:18:36Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1448#issuecomment-1989544250)
- 2024-03-11T22:18:36Z · @k8s-ci-robot closed this (completed)
- 2024-03-11T22:18:47Z · @alculquicondor referenced in PR [#1589](https://github.com/kubernetes-sigs/kueue/pull/1589)
