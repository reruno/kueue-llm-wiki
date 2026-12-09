---
kind: issue
number: 2972
title: "[kueuectl] Show DURATION column with the Job runtime to complete"
url: "https://github.com/kubernetes-sigs/kueue/issues/2972"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-04T09:18:28Z
updated: 2024-09-04T15:54:55Z
closed: 2024-09-04T15:54:55Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwielgus", "mwysokin", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2977]
reactions: 1
comments: 2
---

# Issue #2972: [kueuectl] Show DURATION column with the Job runtime to complete

## Description

**What would you like to be added**:

A new `DURATION` column in the `kueuectl list workload`. The value is computed from the last admission timestamp to 
completion timestamp for finished jobs. For running jobs we can compute as the time from the last admission timestamp to now. The column is empty for Pending workloads.

**Why is this needed**:

To inform the user about the actual runtime of a Job. 
Currently only age is available which tells the time from creation to now.

## Timeline

- 2024-09-04T09:18:28Z · @mimowo labels: added `kind/feature`

### 2024-09-04T09:18:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2972#issuecomment-2328345229)

/cc @mwielgus @mwysokin @trasc @mbobrovskyi

### 2024-09-04T09:28:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2972#issuecomment-2328367654)

/assign

- 2024-09-04T09:28:56Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-04T10:52:43Z · @mbobrovskyi referenced in PR [#2977](https://github.com/kubernetes-sigs/kueue/pull/2977)
- 2024-09-04T15:54:55Z · @k8s-ci-robot closed this (completed)
