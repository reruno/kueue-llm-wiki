---
kind: issue
number: 6970
title: "Head of CQ Blocking Tracker"
url: "https://github.com/kubernetes-sigs/kueue/issues/6970"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-09-23T18:29:43Z
updated: 2026-03-16T15:58:42Z
closed: 2026-03-16T15:58:41Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy"]
mentioned: ["gabesaba", "ichekrygin", "mimowo", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #6970: Head of CQ Blocking Tracker

## Description

**What happened**:
This is not created with the intention of solving this overarching problem immediately. Its just one spot to collect scheduling problems we see within this category to assess down the line if we want a more fundamental scheduling algorithm change longer term.

1. Using pod workload type with gracePeriodTermination & prestop lifecycle hook configured. If you submit a bunch of workloads that collectively should all be admitted, and each need preemption, preemption becomes serialized & slow. Requiring manual mitigation. 
  - Scenario 1: CQ is filled with low priority workloads. Submit high priority workloads to preempt them. 
  - Scenario 2: Submit workloads to 1 CQ reclaiming guarantees that all need preemption in burst space. 
  - Issue tracking: https://github.com/kubernetes-sigs/kueue/issues/6143
 
2. There's 2 same priority workloads. 1 inadmissible workload is submitted first. It can block the second admissible workload despite same priority.
  - Issue tracking: https://github.com/kubernetes-sigs/kueue/issues/6929
  - https://github.com/kubernetes-sigs/kueue/issues/7301

**What you expected to happen**:
The head workload shouldn't block admissible workloads from being admitted.

---

If more scheduling problems float up under this category, please link the related issue here.

## Timeline

- 2025-09-23T18:29:44Z · @amy labels: added `kind/bug`

### 2025-09-23T19:45:11Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6970#issuecomment-3325319853)

> This is not created with the intention of solving this overarching problem immediately.

FYI @ichekrygin @gabesaba @mwysokin @mimowo

- 2025-09-23T19:47:27Z · @amy changed the title from "Head of CQ Blocking"
- 2026-01-15T15:25:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6970#issuecomment-3755403104)
- 2026-01-15T15:25:47Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-14T15:40:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6970#issuecomment-3902075904)
- 2026-02-14T15:40:09Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-16T15:58:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6970#issuecomment-4068744898)
- 2026-03-16T15:58:41Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-16T15:58:42Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6970#issuecomment-4068745844)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
