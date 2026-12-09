---
kind: issue
number: 4047
title: "RFE: kueue-viz: Add namespaces filters in kueue-viz frontend"
url: "https://github.com/kubernetes-sigs/kueue/issues/4047"
state: closed
state_reason: not_planned
author: akram
author_association: MEMBER
created: 2025-01-24T03:31:34Z
updated: 2025-06-25T02:05:53Z
closed: 2025-06-25T02:05:52Z
labels: ["kind/feature", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #4047: RFE: kueue-viz: Add namespaces filters in kueue-viz frontend

## Description

**What would you like to be added**:
Currently, kueue-viz ui does not allow to filter information based on namespaces for namespaced objects (local queues and workloads). It can be required to filter information based on a selected namespace or selected namespaces.

**Why is this needed**:

As the current version of kueue backed has cluster wide permissions, there could be an important number of local queues or workloads to display. Use of filters will reduce the amount of displayed information and improve readability.

**Completion requirements**:
With the current state of the backend (cluster wide), it can be a just sufficient solution to do client side filtering in the UI and open another issue for when the backend refactoring RFE has been decided.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-01-24T03:31:34Z · @akram labels: added `kind/feature`

### 2025-01-24T11:33:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4047#issuecomment-2612307626)

/kind dashboard

- 2025-01-24T11:33:34Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-04-24T12:34:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4047#issuecomment-2827457446)
- 2025-04-24T12:34:16Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-24T12:39:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4047#issuecomment-2906812084)
- 2025-05-24T12:39:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-25T02:05:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4047#issuecomment-3002356026)
- 2025-06-25T02:05:52Z · @k8s-ci-robot closed this (not_planned)
- 2025-06-25T02:05:53Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4047#issuecomment-3002356356)
