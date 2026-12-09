---
kind: issue
number: 3530
title: "Rename the reason for Evicted condition for deactivated workloads: WorkloadInactive -> Deactivated"
url: "https://github.com/kubernetes-sigs/kueue/issues/3530"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-14T08:42:57Z
updated: 2024-11-21T12:04:56Z
closed: 2024-11-21T12:04:56Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: ["mbobrovskyi", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3593]
reactions: 2
comments: 3
---

# Issue #3530: Rename the reason for Evicted condition for deactivated workloads: WorkloadInactive -> Deactivated

## Description

**What would you like to be added**:

Rename the reason InactiveWorkload -> Deactivated. 

[Here](https://github.com/kubernetes-sigs/kueue/blob/b6f39107bdb783c16c0bb17e54fba2f0831e2bbf/apis/kueue/v1beta1/workload_types.go#L517) is the definition.

Deprecate but continue supporting the old one for backwards- compatibility. We need a couple of releases or v1beta2 to drop the old one.

**Why is this needed**:

- the "Workload" is redundant. Other reasons don't contain it, see [here](https://github.com/kubernetes-sigs/kueue/blob/b6f39107bdb783c16c0bb17e54fba2f0831e2bbf/apis/kueue/v1beta1/workload_types.go#L519-L541).
- this is a reason for Evicted=True, so Deactivated reads better
- by analogy to Reactivated

## Timeline

- 2024-11-14T08:42:57Z · @mimowo labels: added `kind/feature`

### 2024-11-14T08:43:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3530#issuecomment-2475736876)

cc @PBundyra @mbobrovskyi @tenzen-y

### 2024-11-14T09:01:32Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3530#issuecomment-2475775010)

SGTM

### 2024-11-19T13:57:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3530#issuecomment-2485795151)

/assign

- 2024-11-19T13:57:56Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-19T15:49:57Z · @mbobrovskyi referenced in PR [#3593](https://github.com/kubernetes-sigs/kueue/pull/3593)
- 2024-11-21T12:04:56Z · @k8s-ci-robot closed this (completed)
