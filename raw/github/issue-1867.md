---
kind: issue
number: 1867
title: "Rework implementation for multiple admissions per cycle"
url: "https://github.com/kubernetes-sigs/kueue/issues/1867"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-18T19:31:42Z
updated: 2024-08-13T14:30:43Z
closed: 2024-08-13T14:30:42Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["gabesaba"]
participants: ["alculquicondor", "gabesaba"]
mentioned: ["yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 7
---

# Issue #1867: Rework implementation for multiple admissions per cycle

## Description

**What would you like to be cleaned**:

Re-design the logic that allows multiple admissions to happen per cycle without incurring in over admission.

I think a simpler approach would be along the lines of modifying the snapshot (add admitted workloads and remove preempted workloads within the cycle) and checking if the incoming workload still fits. There is a special case for workloads needing preemption where there are no candidates for preemption. I think we can add a smaller fake workload that reserves space for the workload without going beyond the nominal quotas.

**Why is this needed**:

The current logic has been reworked multiple times with various pros and cons.

- #1866
- #1399
- #1024
- #805
- #475

Now it's very hard to follow.

## Timeline

- 2024-03-18T19:31:42Z · @alculquicondor labels: added `kind/cleanup`
- 2024-03-18T19:32:21Z · @alculquicondor referenced in PR [#1866](https://github.com/kubernetes-sigs/kueue/pull/1866)

### 2024-03-18T19:32:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2004762180)

cc @yaroslava-serdiuk

- 2024-06-16T20:03:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2171833027)
- 2024-06-16T20:03:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-06-25T20:47:53Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2189940604)

/remove-lifecycle stale

- 2024-06-25T20:47:54Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-07-16T10:38:21Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2230575081)

/cc

- 2024-07-19T13:39:30Z · @gabesaba referenced in PR [#2641](https://github.com/kubernetes-sigs/kueue/pull/2641)

### 2024-07-19T13:39:43Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2239208067)

/assign

- 2024-07-19T13:39:44Z · @k8s-ci-robot assigned @gabesaba

### 2024-08-13T14:30:38Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2286405680)

in #2641, we enhance and simplify multiple preemption logic, by using the snapshot to account for usage. After promotion to beta in 0.9, we can delete the old code in 0.10

/close

- 2024-08-13T14:30:42Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1867#issuecomment-2286405855)
- 2024-08-13T14:30:42Z · @k8s-ci-robot closed this (completed)
