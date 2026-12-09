---
kind: issue
number: 6896
title: "Add unit test coverage for preservePreviousMessage changes"
url: "https://github.com/kubernetes-sigs/kueue/issues/6896"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-09-17T17:13:48Z
updated: 2025-09-18T14:32:27Z
closed: 2025-09-18T14:32:26Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["ichekrygin"]
participants: ["amy", "ichekrygin", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 6
---

# Issue #6896: Add unit test coverage for preservePreviousMessage changes

## Description

**What would you like to be cleaned**:
Add unit test coverage for preservePreviousMessage changes

Context: https://github.com/kubernetes-sigs/kueue/pull/6819/files#r2355510227

**Why is this needed**:
Verify that we fixed the bug that a workload going repeatedly via the preemption and re-admission cycle would accumulate the
"Previously" prefix in the condition message, eg: "Previously: Previously: Previously: Preempted to accommodate a workload ..."

## Timeline

- 2025-09-17T17:13:49Z · @amy labels: added `kind/cleanup`

### 2025-09-17T17:17:42Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6896#issuecomment-3303906599)

/good-first-issue

- 2025-09-17T17:17:44Z · @k8s-ci-robot (bot): @amy: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any code… · [link](https://github.com/kubernetes-sigs/kueue/issues/6896#issuecomment-3303906706)
- 2025-09-17T17:17:45Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-09-17T18:32:15Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6896#issuecomment-3304131527)

/assign

- 2025-09-17T18:32:17Z · @k8s-ci-robot assigned @ichekrygin

### 2025-09-18T14:11:26Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6896#issuecomment-3307688678)

Fixed via #6903

### 2025-09-18T14:32:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6896#issuecomment-3307804201)

/close

- 2025-09-18T14:32:26Z · @k8s-ci-robot closed this (completed)
- 2025-09-18T14:32:27Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6896#issuecomment-3307805331)
