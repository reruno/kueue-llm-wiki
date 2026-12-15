---
kind: issue
number: 9876
title: "Support guaranteed minimum runtime before fair sharing preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/9876"
state: closed
state_reason: not_planned
author: "mukund-wayve"
author_association: CONTRIBUTOR
created: 2026-03-14T21:31:39Z
updated: 2026-10-17T10:54:04Z
closed: 2026-10-17T10:54:04Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mukund-wayve"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #9876: Support guaranteed minimum runtime before fair sharing preemption

## Description

**What would you like to be added**:

A minAdmitDuration configuration option for fair sharing that prevents recently admitted workloads from being preempted by workloads in other ClusterQueues. Workloads admitted less than minAdmitDuration ago would be excluded from cross-CQ preemption candidates.

**Why is this needed**:

When the owner ClusterQueue wants its nominal quota back, the scheduler may preempt workloads before they have had enough time to make meaningful progress. There is currently no way to guarantee a minimum runtime for workloads against cross-CQ fair sharing preemption.

A configurable minimum admit duration would ensure all workloads make at least some progress before becoming eligible for fair sharing preemption.

This is complementary to [#8522](https://github.com/kubernetes-sigs/kueue/issues/8522), which addresses time-based preemption protection within a single ClusterQueue. This issue covers the cross-ClusterQueue case during fair sharing rebalancing.

User Story

As a cluster administrator, I want to configure a minimum duration that workloads must be admitted before they can be preempted by fair sharing, so that workloads borrowing resources from other ClusterQueues are guaranteed enough time to make meaningful progress.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-14T21:31:40Z · @mukund-wayve labels: added `kind/feature`
- 2026-03-15T12:27:47Z · @mukund-wayve referenced in PR [#9877](https://github.com/kubernetes-sigs/kueue/pull/9877)
- 2026-04-01T10:54:01Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-05-29T16:03:17Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-06-12T22:20:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9876#issuecomment-4695883660)
- 2026-06-12T22:20:20Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-05T17:23:51Z · @michael-pryor referenced in PR [#12791](https://github.com/kubernetes-sigs/kueue/pull/12791)
- 2026-07-12T22:49:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9876#issuecomment-4953086781)
- 2026-07-12T22:49:32Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)
- 2026-08-14T16:18:00Z · @sohankunkerkar referenced in PR [#8646](https://github.com/kubernetes-sigs/kueue/pull/8646)
- 2026-10-17T10:53:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9876#issuecomment-6233052223)
- 2026-10-17T10:54:04Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9876#issuecomment-6233053261)
- 2026-10-17T10:54:04Z · @kubernetes-prow closed this (not_planned)
- 2026-12-15T09:53:05Z · @Nilsachy referenced in PR [#20701](https://github.com/kubernetes-sigs/kueue/pull/20701)
