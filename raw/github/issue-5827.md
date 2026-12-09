---
kind: issue
number: 5827
title: "[AFS] Order candidates for preemption within the same ClusterQueue based on LQ's resource usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/5827"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-07-01T09:54:45Z
updated: 2025-07-04T14:57:30Z
closed: 2025-07-04T14:57:30Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: ["mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5632]
reactions: 0
comments: 2
---

# Issue #5827: [AFS] Order candidates for preemption within the same ClusterQueue based on LQ's resource usage

## Description

**What would you like to be added**:
Order candidates for preemption within the same ClusterQueue based on LQ's resource usage 

**Why is this needed**:
Feature requested after gathering initial feedback. This makes it more complete as well

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] KEP update
- [ ] Code changes
- [ ] Doc changes

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-01T09:54:46Z · @PBundyra labels: added `kind/feature`

### 2025-07-01T09:54:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5827#issuecomment-3023096761)

KEP update: https://github.com/kubernetes-sigs/kueue/pull/5817

- 2025-07-01T09:56:26Z · @PBundyra referenced in PR [#5632](https://github.com/kubernetes-sigs/kueue/pull/5632)

### 2025-07-04T10:42:52Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5827#issuecomment-3035517449)

/cc @mwysokin

- 2025-07-04T14:57:30Z · @k8s-ci-robot closed this (completed)
