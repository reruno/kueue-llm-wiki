---
kind: issue
number: 2593
title: "Please explain the reason why Priority is mutable but PriorityClassName is not mutable"
url: "https://github.com/kubernetes-sigs/kueue/issues/2593"
state: closed
state_reason: not_planned
author: sharanm
author_association: NONE
created: 2024-07-12T11:23:20Z
updated: 2024-12-13T17:26:11Z
closed: 2024-12-13T17:26:09Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "sharanm"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #2593: Please explain the reason why Priority is mutable but PriorityClassName is not mutable

## Description

https://kueue.sigs.k8s.io/docs/concepts/workload_priority_class/#workloads-priority-values-are-always-mutable

Does this mean that given a workload we would be able to change its priority by setting priority tag to any random integer ? 

Shouldn't we instead let user update priorityClassName tag in that speicific workload and fetch value of that className ?

In workload, did not quite follow the need to have an priority tag if we already have priorityClassName tag.

## Timeline

### 2024-07-16T16:32:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2593#issuecomment-2231359142)

You can read the design doc for some motivation https://github.com/kubernetes-sigs/kueue/tree/main/keps/973-workload-priority

- 2024-10-14T16:42:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2593#issuecomment-2411758926)
- 2024-10-14T16:42:28Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-11-13T16:52:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2593#issuecomment-2474187075)
- 2024-11-13T16:52:05Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-12-13T17:26:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/2593#issuecomment-2541916910)
- 2024-12-13T17:26:09Z · @k8s-ci-robot closed this (not_planned)
- 2024-12-13T17:26:10Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/2593#issuecomment-2541917069)
