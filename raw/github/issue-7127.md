---
kind: issue
number: 7127
title: "Mechanism to evaluate workloads or clusterqueues that are most likely to get preempted next"
url: "https://github.com/kubernetes-sigs/kueue/issues/7127"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-10-01T19:55:04Z
updated: 2026-02-28T21:17:44Z
closed: 2026-02-28T21:17:43Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: ["mwielgus", "varunsyal"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7127: Mechanism to evaluate workloads or clusterqueues that are most likely to get preempted next

## Description

**What would you like to be added**:
This topic is very vague and the issue is created more for tracking ideas. We need a way to evaluate preemption risk for workloads in a clusterQueue. There's 2 parts:
1. workloads that probably aren't at risk of preemption because they are within guarantees
2. ordering workloads bursting past guarantees with a higher risk of preemption when fairshare preemption occurs

Two ideas discussed so far:
1. Per cohort node, offer a percentile of where the workload's DRS value lands (understanding that the math isn't perfect and that there's more factors than DRS like workload size and priority)
2. Throwing different sized workloads across CQs and running a simulation to see preemption patterns

Any heuristic to reason about preemption risk or ordering is the goal.

**Why is this needed**:
Its difficult to reason about preemption risk in the burst space with fairsharing. We need something more than "if you're bursting you're at risk of preemption". 

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-10-01T19:55:05Z · @amy labels: added `kind/feature`

### 2025-10-01T19:55:23Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7127#issuecomment-3357914645)

cc/ @mwielgus @varunsyal

- 2025-12-30T20:15:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7127#issuecomment-3700434219)
- 2025-12-30T20:15:50Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-29T20:21:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7127#issuecomment-3820106342)
- 2026-01-29T20:21:38Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-28T21:17:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7127#issuecomment-3977876944)
- 2026-02-28T21:17:43Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-28T21:17:44Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7127#issuecomment-3977877198)
