---
kind: issue
number: 8204
title: "Add integration test to make sure finished workloads are not considered by scheduler after restart"
url: "https://github.com/kubernetes-sigs/kueue/issues/8204"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-12T10:41:06Z
updated: 2025-12-12T11:12:12Z
closed: 2025-12-12T11:12:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8205]
reactions: 0
comments: 2
---

# Issue #8204: Add integration test to make sure finished workloads are not considered by scheduler after restart

## Description

**What would you like to be cleaned**:

Add an integration test for the restart scenario fixed in https://github.com/kubernetes-sigs/kueue/pull/8186

**Why is this needed**:

To make sure we don't have regression in the future.

## Timeline

- 2025-12-12T10:41:07Z · @mimowo labels: added `kind/cleanup`

### 2025-12-12T10:41:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8204#issuecomment-3645938008)

/assign @mbobrovskyi 
as I know synced with Mike and he is already looking into it

- 2025-12-12T10:41:37Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-12-12T10:42:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8204#issuecomment-3645944058)

/assign

- 2025-12-12T10:43:51Z · @mbobrovskyi referenced in PR [#8205](https://github.com/kubernetes-sigs/kueue/pull/8205)
- 2025-12-12T11:12:13Z · @k8s-ci-robot closed this (completed)
