---
kind: issue
number: 6958
title: "Follow-up for drop of the QueueVisibility feature"
url: "https://github.com/kubernetes-sigs/kueue/issues/6958"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-23T11:48:39Z
updated: 2025-09-24T13:20:55Z
closed: 2025-09-24T07:42:24Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["tenzen-y", "yankay"]
mentioned: ["mbobrovskyi", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6978, 6985]
reactions: 0
comments: 3
---

# Issue #6958: Follow-up for drop of the QueueVisibility feature

## Description

**What would you like to be cleaned**:
We should clean up of QueueVisibility config validation codes: https://github.com/kubernetes-sigs/kueue/blob/b7cd74b0424928f1da26ae150abf1c0ca7e27902/pkg/config/validation.go#L165

**Why is this needed**:

We forgot to clean up those in https://github.com/kubernetes-sigs/kueue/pull/6631

## Timeline

- 2025-09-23T11:48:40Z · @tenzen-y labels: added `kind/cleanup`

### 2025-09-23T11:49:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6958#issuecomment-3323669256)

cc @vladikkuzn @mbobrovskyi

- 2025-09-24T04:47:28Z · @yankay referenced in PR [#6978](https://github.com/kubernetes-sigs/kueue/pull/6978)
- 2025-09-24T07:42:24Z · @k8s-ci-robot closed this (completed)

### 2025-09-24T09:37:44Z · @yankay commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6958#issuecomment-3327459241)

Ref https://github.com/kubernetes-sigs/kueue/pull/6978#pullrequestreview-3261170524, There are docs that need to be dropped or change .

- 2025-09-24T09:48:14Z · @yankay referenced in PR [#6985](https://github.com/kubernetes-sigs/kueue/pull/6985)

### 2025-09-24T13:20:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6958#issuecomment-3328409174)

> Ref [#6978 (review)](https://github.com/kubernetes-sigs/kueue/pull/6978#pullrequestreview-3261170524), There are docs that need to be dropped or change .

Thank you!
