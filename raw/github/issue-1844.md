---
kind: issue
number: 1844
title: "RayClusters managed by RayJobs stay in suspended state"
url: "https://github.com/kubernetes-sigs/kueue/issues/1844"
state: closed
state_reason: completed
author: astefanutti
author_association: MEMBER
created: 2024-03-14T17:34:00Z
updated: 2024-03-15T10:06:02Z
closed: 2024-03-15T10:06:02Z
labels: ["kind/bug"]
milestone: null
assignees: ["astefanutti"]
participants: ["astefanutti", "tenzen-y"]
mentioned: ["astefanutti", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1846]
reactions: 0
comments: 4
---

# Issue #1844: RayClusters managed by RayJobs stay in suspended state

## Description

**What happened**:

RayClusters that are created when RayJobs are admitted stay in suspended state, while they should be unsuspended and running. 

This has been first reported in https://github.com/kubernetes-sigs/kueue/pull/1802#issuecomment-1995580722.

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

1. Create a RayJob that can be admitted
2. Check the child RayCluster stays in suspended state

**Anything else we need to know?**:

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`): v0.6.0-rc.1-116-ga96927de-dirty

## Timeline

- 2024-03-14T17:34:00Z · @astefanutti labels: added `kind/bug`

### 2024-03-14T17:34:10Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1844#issuecomment-1997986602)

/assign

- 2024-03-14T17:34:11Z · @k8s-ci-robot assigned @astefanutti

### 2024-03-14T17:36:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1844#issuecomment-1997990577)

@astefanutti Is this related to https://github.com/kubernetes-sigs/kueue/issues/1829?

- 2024-03-14T17:47:32Z · @astefanutti referenced in PR [#1846](https://github.com/kubernetes-sigs/kueue/pull/1846)
- 2024-03-14T17:50:28Z · @astefanutti referenced in PR [#1802](https://github.com/kubernetes-sigs/kueue/pull/1802)

### 2024-03-14T18:50:02Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1844#issuecomment-1998108575)

@tenzen-y it doesn't look related at first glance. I'll try to look into it deeper when I have a moment.

### 2024-03-14T18:58:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1844#issuecomment-1998134819)

> it doesn't look related at first glance. I'll try to look into it deeper when I have a moment.

Thank you!

- 2024-03-15T10:06:02Z · @k8s-ci-robot closed this (completed)
