---
kind: issue
number: 5567
title: "Manage dependency versions list in a single place"
url: "https://github.com/kubernetes-sigs/kueue/issues/5567"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-09T10:55:44Z
updated: 2025-06-09T12:22:31Z
closed: 2025-06-09T12:22:31Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5569]
reactions: 2
comments: 3
---

# Issue #5567: Manage dependency versions list in a single place

## Description

**What would you like to be cleaned**:

Move all dependencies list of dependencies to the head of https://github.com/kubernetes-sigs/kueue/blob/ab9936ac3c2459e2b19fbebf1be7e26407bbb4bd/Makefile-deps.mk

**Why is this needed**:

Currently, we are managing Go project-related dependency versions in some places (Makefile-test.mk / Makefile-deps.mk). However, it would be better to manage those a single place to mitigate duplicated declarations in multiple places.

## Timeline

- 2025-06-09T10:55:45Z · @tenzen-y labels: added `kind/cleanup`

### 2025-06-09T10:56:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5567#issuecomment-2955444469)

cc @mbobrovskyi @mimowo

- 2025-06-09T10:56:23Z · @tenzen-y referenced in PR [#5552](https://github.com/kubernetes-sigs/kueue/pull/5552)
- 2025-06-09T11:30:23Z · @mbobrovskyi referenced in PR [#5569](https://github.com/kubernetes-sigs/kueue/pull/5569)

### 2025-06-09T11:33:03Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5567#issuecomment-2955527014)

/assign

- 2025-06-09T11:33:05Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-06-09T11:33:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5567#issuecomment-2955528880)

sgtm

- 2025-06-09T12:22:31Z · @k8s-ci-robot closed this (completed)
