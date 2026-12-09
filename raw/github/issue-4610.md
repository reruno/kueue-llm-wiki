---
kind: issue
number: 4610
title: "Terminology around preemptor vs preempting inconsistent"
url: "https://github.com/kubernetes-sigs/kueue/issues/4610"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-03-14T10:17:01Z
updated: 2025-12-10T23:15:38Z
closed: 2025-12-10T23:15:38Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 8
---

# Issue #4610: Terminology around preemptor vs preempting inconsistent

## Description

**What would you like to be cleaned**:
We use preemptor and preempting interchangeably. Let's decide on one and update everywhere

**Why is this needed**:

## Timeline

- 2025-03-14T10:17:01Z · @gabesaba labels: added `kind/cleanup`

### 2025-03-14T10:21:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-2724254379)

Is this correct? AFAIK, 

- preemptor is a workload who preempts other workloads
- preemptee is a workload who preemptor preempts (as alternative for victim)
- preempting is a phenomenon which is preemption

- 2025-06-12T11:16:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-2966217217)
- 2025-06-12T11:16:18Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-12T12:03:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-3065139301)
- 2025-07-12T12:03:50Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-07-13T21:54:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-3067322075)

/remove-lifecycle rotten

- 2025-07-13T21:54:23Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-10-11T22:27:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-3393703757)
- 2025-10-11T22:27:44Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-10T22:36:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-3514188811)
- 2025-11-10T22:36:08Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-10T23:15:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-3639336269)
- 2025-12-10T23:15:38Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4610#issuecomment-3639336446)
- 2025-12-10T23:15:38Z · @k8s-ci-robot closed this (not_planned)
