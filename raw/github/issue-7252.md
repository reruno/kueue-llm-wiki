---
kind: issue
number: 7252
title: "Introduce a scheduling category for workloads with more permanent failures"
url: "https://github.com/kubernetes-sigs/kueue/issues/7252"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-10-13T22:42:55Z
updated: 2026-12-22T04:53:36Z
closed: 2026-12-22T04:53:35Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["amy"]
participants: ["amy", "gabesaba"]
mentioned: ["amy", "gabesaba", "hiboyang"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #7252: Introduce a scheduling category for workloads with more permanent failures

## Description

**What would you like to be added**:

Kueue currently has 2 categories of workloads: admissible, inadmissible
Similar to the k8s scheduler, we should introduce 3 categories of workloads: admissible, backoff, inadmissible

Where the 3rd category of failure handles workloads with more permanent failure categories. Ex: capacity exceeds cohort size, resource doesn't exist. This category should not be retried unless there's config change. 

Context:
- https://github.com/kubernetes-sigs/kueue/pull/7157#issuecomment-3367116538
- https://github.com/kubernetes-sigs/kueue/pull/7157#issuecomment-3376286386

**Why is this needed**:
Scheduling optimization to prevent retries of workloads that won't be admissible anytime soon.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-10-13T22:42:56Z · @amy labels: added `kind/feature`
- 2025-10-13T22:43:39Z · @amy changed the title from "Introduce a queue for workloads with more permanent failures"

### 2025-10-13T22:44:19Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-3399296712)

cc/ @gabesaba @hiboyang

### 2025-10-28T18:00:15Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-3457793152)

/assign

- 2025-10-28T18:00:18Z · @k8s-ci-robot assigned @amy
- 2026-01-26T18:45:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-3801146502)
- 2026-01-26T18:45:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-27T08:23:51Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-3803796604)

/remove-lifecycle stale

- 2026-01-27T08:23:54Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-02-17T10:21:20Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-3913688581)

@amy are you still working on this? We may also take inspiration from k8s core scheduler's queueing-hint: https://kubernetes.io/blog/2024/12/12/scheduler-queueinghint/

### 2026-02-18T06:11:36Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-3918933682)

@gabesaba yeah I'll have some time in the upcoming weeks. But if someone else wanted to pick it up, feel free. Will take a look at the link.

- 2026-05-19T06:47:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-4485123973)
- 2026-05-19T06:47:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-19T14:01:13Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-4488527539)

/lifecycle frozen

- 2026-05-19T14:02:16Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2026-07-18T04:55:12Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-5009973340)

/remove-lifecycle frozen

- 2026-07-18T04:55:14Z · @kubernetes-prow labels: removed `lifecycle/frozen`
- 2026-10-23T03:21:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-6356587364)
- 2026-10-23T03:21:26Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-22T04:02:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-7073946168)
- 2026-11-22T04:02:59Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-11-22T04:03:00Z · @kubernetes-prow labels: added `lifecycle/rotten`
- 2026-12-22T04:53:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-7937604523)
- 2026-12-22T04:53:35Z · @kubernetes-prow closed this (not_planned)
- 2026-12-22T04:53:36Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7252#issuecomment-7937606927)
