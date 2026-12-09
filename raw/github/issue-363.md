---
kind: issue
number: 363
title: "Add allocatePolicy to workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/363"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-08-31T02:47:48Z
updated: 2024-06-26T03:24:39Z
closed: 2024-06-26T03:24:38Z
labels: ["kind/feature", "priority/important-longterm", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #363: Add allocatePolicy to workload

## Description

**What would you like to be added**:

Currently the workloads behave as all-or-nothing strategy in scheduling, but each podSet in workloads maybe independent, 
if we add a new allocatePolicy(the name is TBD) like bestEffort, we can schedule the podSets as much as possible rather than
block the whole workload.

**Why is this needed**:
Fine-gained scheduling.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-31T02:47:48Z · @kerthcet labels: added `kind/feature`

### 2022-08-31T02:49:24Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1232388677)

This maybe an immature proposal, for discussion.
/priority important-longterm

- 2022-08-31T02:49:25Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2022-08-31T18:08:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1233256068)

Do you have any specific applications in mind that could benefit from this? Maybe Spark or Ray?

- 2022-11-29T19:02:13Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1331153196)
- 2022-11-29T19:02:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-11-30T02:39:30Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1331572207)

/remove-lifecycle stale

- 2022-11-30T02:39:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-02-28T03:21:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1447513802)
- 2023-02-28T03:21:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-02-28T06:44:08Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1447666983)

/remove-lifecycle stale

- 2023-02-28T06:44:09Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2023-05-29T07:36:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1566693902)
- 2023-05-29T07:36:22Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2023-06-28T08:18:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1610973526)
- 2023-06-28T08:18:02Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2023-06-28T09:18:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1611060526)

### 2023-06-28T12:54:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-1611348131)

/lifecycle frozen

- 2023-06-28T12:54:38Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/rotten`

### 2024-06-25T21:04:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-2189967333)

Should we close this as a duplicate for elastic jobs?

### 2024-06-26T03:24:34Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-2190475663)

/close

- 2024-06-26T03:24:38Z · @k8s-ci-robot (bot): @kerthcet: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/363#issuecomment-2190475714)
- 2024-06-26T03:24:38Z · @k8s-ci-robot closed this (completed)
