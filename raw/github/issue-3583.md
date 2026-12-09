---
kind: issue
number: 3583
title: "[Hierarchical Cohorts] Preemption only fetches candidates of ClusterQueue's parent Cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/3583"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-11-18T15:35:16Z
updated: 2024-12-02T13:49:00Z
closed: 2024-12-02T13:49:00Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["gabesaba"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3691]
reactions: 1
comments: 1
---

# Issue #3583: [Hierarchical Cohorts] Preemption only fetches candidates of ClusterQueue's parent Cohort

## Description

**What happened**:
We need to traverse entire Cohort tree for preemption candidates, not just the ClusterQueues in the preempting ClusterQueue's parent Cohort

https://github.com/kubernetes-sigs/kueue/blob/94d829235a701d464b67f3f107d88bd178abfadb/pkg/scheduler/preemption/preemption.go#L516

## Timeline

- 2024-11-18T15:35:16Z · @gabesaba labels: added `kind/bug`

### 2024-11-18T15:35:30Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3583#issuecomment-2483397329)

cc @mimowo

- 2024-11-29T14:31:11Z · @gabesaba referenced in PR [#3691](https://github.com/kubernetes-sigs/kueue/pull/3691)
- 2024-12-02T13:49:00Z · @k8s-ci-robot closed this (completed)
