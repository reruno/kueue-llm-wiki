---
kind: issue
number: 5862
title: "[TAS] Evict Workload after Kueue fails to find a replacement for a failed Node"
url: "https://github.com/kubernetes-sigs/kueue/issues/5862"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-07-03T09:01:18Z
updated: 2025-07-04T13:33:26Z
closed: 2025-07-04T13:33:26Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5861]
reactions: 0
comments: 0
---

# Issue #5862: [TAS] Evict Workload after Kueue fails to find a replacement for a failed Node

## Description

**What would you like to be added**:
A feature that would evict Workload once Kueue cannot find a replacement for a failed Node

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-03T09:01:20Z · @PBundyra labels: added `kind/feature`
- 2025-07-03T09:01:34Z · @PBundyra referenced in PR [#5861](https://github.com/kubernetes-sigs/kueue/pull/5861)
- 2025-07-04T13:33:26Z · @k8s-ci-robot closed this (completed)
