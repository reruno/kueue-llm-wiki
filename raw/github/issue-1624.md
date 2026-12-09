---
kind: issue
number: 1624
title: "Support for VerticalPodAutoScaler"
url: "https://github.com/kubernetes-sigs/kueue/issues/1624"
state: closed
state_reason: not_planned
author: "woehrl01"
author_association: CONTRIBUTOR
created: 2024-01-22T07:54:22Z
updated: 2024-06-20T08:39:02Z
closed: 2024-06-20T08:39:00Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["woehrl01"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1624: Support for VerticalPodAutoScaler

## Description

**What would you like to be added**:

Kueue should be able to take a VPA matching the Job/CronJob into account for calculating the workload size.

**Why is this needed**:

Using the VerticalPodAutoscaler in combination with Kueue does not work properly in that sense, because the VPA is modifying the scheduled pod, but not the workload object, thus not taking the full possibility of "requests" into account. Having that integration would allow to schedule more workloads/or less on the underlying cluster.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-22T07:54:22Z · @woehrl01 labels: added `kind/feature`
- 2024-04-21T08:04:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1624#issuecomment-2067950606)
- 2024-04-21T08:05:00Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-21T08:20:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1624#issuecomment-2122045757)
- 2024-05-21T08:20:26Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-06-20T08:38:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1624#issuecomment-2180134307)
- 2024-06-20T08:39:00Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1624#issuecomment-2180134431)
- 2024-06-20T08:39:00Z · @k8s-ci-robot closed this (not_planned)
