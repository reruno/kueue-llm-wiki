---
kind: issue
number: 4960
title: "[Cohort] Reconcile Skipped when FairSharing Weight Updated"
url: "https://github.com/kubernetes-sigs/kueue/issues/4960"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-04-14T14:11:34Z
updated: 2025-04-14T15:27:09Z
closed: 2025-04-14T15:27:09Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["gabesaba"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4963]
reactions: 0
comments: 0
---

# Issue #4960: [Cohort] Reconcile Skipped when FairSharing Weight Updated

## Description

**What happened**:
When updating FairSharing weight, we filter out Cohort updates that are only updating the FairSharing weight

https://github.com/kubernetes-sigs/kueue/blob/ebe37a32cd69f1e2d4215562716f35751ac03a4c/pkg/controller/core/cohort_controller.go#L113-L117

- Kueue version: 0.11.3

## Timeline

- 2025-04-14T14:11:34Z · @gabesaba labels: added `kind/bug`
- 2025-04-14T15:01:35Z · @gabesaba referenced in PR [#4963](https://github.com/kubernetes-sigs/kueue/pull/4963)
- 2025-04-14T15:27:09Z · @k8s-ci-robot closed this (completed)
