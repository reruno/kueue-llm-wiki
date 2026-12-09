---
kind: issue
number: 4105
title: "Clarify resources reserved by workload, when workload skipped"
url: "https://github.com/kubernetes-sigs/kueue/issues/4105"
state: closed
state_reason: not_planned
author: gabesaba
author_association: MEMBER
created: 2025-01-30T13:53:53Z
updated: 2025-11-28T17:07:28Z
closed: 2025-11-28T17:07:27Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "Horiodino", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 8
---

# Issue #4105: Clarify resources reserved by workload, when workload skipped

## Description

**What would you like to be cleaned**:
A workload which fits, or fits after preemption, may be skipped in a scheduling cycle for the following reasons:
1. it no longer fits after processing another workload
1. no preemption targets were found
1. preemption targets were found, but a workload processed earlier chose some of the same targets

Clarify in which scenarios we should reserve resources, and how much. Currently, we only reserve in scenario 2 (see code), but not in scenarios 1 and 3
https://github.com/kubernetes-sigs/kueue/blob/198d276002b12066b19601da9a0a7ca8ae4879b3/pkg/scheduler/scheduler.go#L227-L234

**Why is this needed**:
Current logic is inconsistent.

## Timeline

- 2025-01-30T13:53:54Z · @gabesaba labels: added `kind/cleanup`
- 2025-02-03T14:20:09Z · @gabesaba referenced in issue [#4135](https://github.com/kubernetes-sigs/kueue/issues/4135)

### 2025-03-02T07:06:40Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-2692593421)

How about introducing a `reserved` state for resources, ensuring that even if a workload is skipped, its intended resources are temporarily blocked? If the workload ultimately fails or terminates, the reservation would be cleared, releasing the resources for others. However, we should handle this carefully to ensure that failing or terminating workloads don't leave resources stuck in a reserved state."

### 2025-03-28T11:23:43Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-2761083699)

Related issue: #4809

- 2025-03-28T11:35:20Z · @gabesaba referenced in PR [#4813](https://github.com/kubernetes-sigs/kueue/pull/4813)
- 2025-06-26T12:21:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-3008299444)
- 2025-06-26T12:21:51Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-01T14:48:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-3024365536)

/remove-lifecycle stale

- 2025-07-01T14:48:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-29T15:44:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-3347743357)
- 2025-09-29T15:44:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-29T16:33:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-3462606925)
- 2025-10-29T16:33:05Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-11-28T17:07:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-3589961476)
- 2025-11-28T17:07:27Z · @k8s-ci-robot closed this (not_planned)
- 2025-11-28T17:07:28Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4105#issuecomment-3589961654)
