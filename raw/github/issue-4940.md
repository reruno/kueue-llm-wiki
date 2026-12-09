---
kind: issue
number: 4940
title: "Consider dropping IsManagingObjectsOwner as it seems redundant"
url: "https://github.com/kubernetes-sigs/kueue/issues/4940"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-11T17:42:28Z
updated: 2025-04-16T15:27:12Z
closed: 2025-04-16T15:27:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5011]
reactions: 1
comments: 2
---

# Issue #4940: Consider dropping IsManagingObjectsOwner as it seems redundant

## Description

**What would you like to be cleaned**:

Consider dropping IsManagingObjectsOwner as it seems redundant. 

**Why is this needed**:

To simplify code. All Jobs implement it just by checking GVK.

It was discussed a little bit on https://github.com/kubernetes-sigs/kueue/pull/4808#discussion_r2039537827

## Timeline

- 2025-04-11T17:42:28Z · @mimowo labels: added `kind/cleanup`

### 2025-04-11T17:42:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4940#issuecomment-2797626299)

cc @mbobrovskyi

- 2025-04-11T17:44:41Z · @mimowo referenced in PR [#4808](https://github.com/kubernetes-sigs/kueue/pull/4808)
- 2025-04-16T14:59:14Z · @mbobrovskyi referenced in PR [#5011](https://github.com/kubernetes-sigs/kueue/pull/5011)

### 2025-04-16T14:59:34Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4940#issuecomment-2809867060)

/assign

- 2025-04-16T14:59:36Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-04-16T15:27:12Z · @k8s-ci-robot closed this (completed)
