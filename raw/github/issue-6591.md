---
kind: issue
number: 6591
title: "Remove unused ctx parameter in  core: initializeAdmissionFsStatus"
url: "https://github.com/kubernetes-sigs/kueue/issues/6591"
state: closed
state_reason: completed
author: "Horiodino"
author_association: CONTRIBUTOR
created: 2025-08-15T09:32:19Z
updated: 2025-08-15T11:35:08Z
closed: 2025-08-15T11:35:08Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["Horiodino"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6592]
reactions: 0
comments: 0
---

# Issue #6591: Remove unused ctx parameter in  core: initializeAdmissionFsStatus

## Description

**What would you like to be cleaned**:

The `ctx` parameter in `localqueue_controller.go` (around line 262) appears to be unused and should be removed.

**Why is this needed**:

helps keep the codebase clean and maintainable.

Reference: [https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/localqueue\_controller.go#L262](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/localqueue_controller.go#L262)

## Timeline

- 2025-08-15T09:32:20Z · @Horiodino labels: added `kind/cleanup`
- 2025-08-15T09:33:39Z · @Horiodino referenced in PR [#6592](https://github.com/kubernetes-sigs/kueue/pull/6592)
- 2025-08-15T11:35:08Z · @k8s-ci-robot closed this (completed)
