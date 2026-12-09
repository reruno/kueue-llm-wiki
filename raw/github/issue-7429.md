---
kind: issue
number: 7429
title: "MultiKueue: support mutating the priority class for workloads managed by MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/7429"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-29T15:19:40Z
updated: 2026-01-15T17:53:15Z
closed: 2026-01-15T17:53:13Z
labels: ["kind/feature", "priority/important-soon", "area/multikueue"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7429: MultiKueue: support mutating the priority class for workloads managed by MultiKueue

## Description

**What would you like to be added**:

Recently we introduced this feature https://github.com/kubernetes-sigs/kueue/pull/7289. 

However, I expect this is not working well currently as explained here: https://github.com/kubernetes-sigs/kueue/pull/7289#discussion_r2435152853

Also, for MultiKueue we need to solve another prerequisite issue: https://github.com/kubernetes-sigs/kueue/issues/7350

**Why is this needed**:

To allow the functionality of mutating the workload priority also when MultiKueue is used.

## Timeline

- 2025-10-29T15:19:41Z · @mimowo labels: added `kind/feature`

### 2025-10-29T15:19:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7429#issuecomment-3462190038)

cc @mwysokin @mwielgus @mbobrovskyi

- 2025-10-29T15:20:12Z · @mimowo referenced in issue [#7350](https://github.com/kubernetes-sigs/kueue/issues/7350)
- 2025-12-01T12:19:24Z · @mimowo referenced in issue [#8019](https://github.com/kubernetes-sigs/kueue/issues/8019)

### 2025-12-19T08:21:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7429#issuecomment-3674058578)

/area multikueue
/priority important-soon

- 2025-12-19T08:21:10Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-soon`

### 2026-01-07T14:04:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7429#issuecomment-3719042649)

/assign

- 2026-01-07T14:04:21Z · @k8s-ci-robot assigned @mbobrovskyi
- 2026-01-08T08:45:50Z · @mbobrovskyi referenced in PR [#8464](https://github.com/kubernetes-sigs/kueue/pull/8464)

### 2026-01-15T17:53:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7429#issuecomment-3756145970)

/close
This seems completed by https://github.com/kubernetes-sigs/kueue/pull/8464. I'm not totally sure there might be some issues due to inconsistent Job and Workload priority on the worker, but apparently @mbobrovskyi tested and this works well. Let's open dedicated issues if we detect bugs related to that. The feature as such is done.

- 2026-01-15T17:53:13Z · @k8s-ci-robot closed this (completed)
- 2026-01-15T17:53:14Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7429#issuecomment-3756146622)
