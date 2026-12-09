---
kind: issue
number: 7025
title: "[Hierarchical Cohorts] Consider Borrowing Level during scheduling after assignments"
url: "https://github.com/kubernetes-sigs/kueue/issues/7025"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-09-26T15:45:41Z
updated: 2026-01-07T23:17:35Z
closed: 2026-01-07T23:17:34Z
labels: ["lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: []
participants: ["amy", "gabesaba"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #7025: [Hierarchical Cohorts] Consider Borrowing Level during scheduling after assignments

## Description

**What would you like to be cleaned**:
Follow-up to https://github.com/kubernetes-sigs/kueue/pull/7024. This number should be used during sorting in scheduling cycle, in addition to by FlavorAssignment

**Why is this needed**:
Better sorting of workloads (for non-FairSharing?)

## Timeline

- 2025-09-26T15:45:43Z · @gabesaba labels: added `kind/cleanup`

### 2025-09-26T19:16:15Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7025#issuecomment-3340146479)

/cc

- 2025-09-29T10:18:24Z · @gabesaba referenced in PR [#7041](https://github.com/kubernetes-sigs/kueue/pull/7041)
- 2025-12-25T19:24:10Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7025#issuecomment-3691688122)
- 2025-12-25T19:24:13Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-07T23:17:28Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7025#issuecomment-3721235063)

We already do this: https://github.com/kubernetes-sigs/kueue/blob/f0b9b15eb437e2c8e9c2919e19e259f01152e142/pkg/scheduler/scheduler.go#L733-L738

/close

- 2026-01-07T23:17:34Z · @k8s-ci-robot closed this (completed)
- 2026-01-07T23:17:35Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7025#issuecomment-3721235297)
