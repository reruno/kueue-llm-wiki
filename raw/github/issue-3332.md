---
kind: issue
number: 3332
title: "[kjobctl] Support slurm-like -t option based on max-execution-time"
url: "https://github.com/kubernetes-sigs/kueue/issues/3332"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-10-28T09:17:13Z
updated: 2024-10-31T06:15:34Z
closed: 2024-10-31T06:15:34Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3321]
reactions: 1
comments: 3
---

# Issue #3332: [kjobctl] Support slurm-like -t option based on max-execution-time

## Description

**What would you like to be added**:

Support slurm-like -t option based on max-execution time.

This is follow up to https://github.com/kubernetes-sigs/kueue/issues/3125.

**Why is this needed**:

To support slurm-like timeout in kjobctl.

## Timeline

- 2024-10-28T09:17:13Z · @mimowo labels: added `kind/feature`

### 2024-10-28T09:18:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3332#issuecomment-2441003367)

/cc @tenzen-y @mbobrovskyi

- 2024-10-28T09:18:29Z · @mbobrovskyi referenced in PR [#3321](https://github.com/kubernetes-sigs/kueue/pull/3321)

### 2024-10-28T09:44:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3332#issuecomment-2441079122)

cc @mwysokin

### 2024-10-28T09:49:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3332#issuecomment-2441090316)

/assign

- 2024-10-28T09:49:02Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-31T06:15:34Z · @k8s-ci-robot closed this (completed)
