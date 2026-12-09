---
kind: issue
number: 189
title: "Pending event should include information of which resource didn't have enough quota"
url: "https://github.com/kubernetes-sigs/kueue/issues/189"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-04-08T13:42:02Z
updated: 2022-05-04T02:45:32Z
closed: 2022-05-04T02:45:32Z
labels: ["kind/feature", "priority/important-soon", "kind/ux", "kind/productionization"]
milestone: null
assignees: ["kerthcet"]
participants: ["ahg-g", "alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [224]
reactions: 0
comments: 3
---

# Issue #189: Pending event should include information of which resource didn't have enough quota

## Description

**What would you like to be added**:

The current message says "Workload didn't fit in the remaining quota" with no indication of which resource doesn't fit, which flavors were tried, which ones are under `min` (this is possible because there is no preemption).

**Why is this needed**:

Improves UX and allows users and administrators to understand which quotas might need to be revisited.

## Timeline

- 2022-04-08T13:42:02Z · @alculquicondor labels: added `kind/feature`

### 2022-04-08T20:43:26Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/189#issuecomment-1093348604)

We should also breakdown the reason by flavor, which may not fit because of:
1. no quota
2. untolerated taint 
3. non-matching affinity.

### 2022-04-13T02:01:51Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/189#issuecomment-1097473455)

/kind ux

- 2022-04-13T02:01:53Z · @k8s-ci-robot labels: added `kind/ux`
- 2022-04-13T02:18:06Z · @ahg-g labels: added `priority/important-soon`

### 2022-04-14T08:57:49Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/189#issuecomment-1098884691)

/assign

- 2022-04-14T08:57:50Z · @k8s-ci-robot assigned @kerthcet
- 2022-04-15T14:31:16Z · @ahg-g labels: added `kind/productionization`
- 2022-04-15T14:38:25Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-04-17T17:25:52Z · @kerthcet referenced in PR [#224](https://github.com/kubernetes-sigs/kueue/pull/224)
- 2022-05-04T02:45:32Z · @k8s-ci-robot closed this (completed)
