---
kind: issue
number: 1438
title: "Log information about clusterqueue status during scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/1438"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-11T21:43:07Z
updated: 2024-01-02T18:49:45Z
closed: 2024-01-02T18:49:45Z
labels: ["kind/feature"]
milestone: null
assignees: ["alculquicondor"]
participants: ["achernevskii", "alculquicondor"]
mentioned: ["achernevskii"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1528]
reactions: 0
comments: 2
---

# Issue #1438: Log information about clusterqueue status during scheduling

## Description

**What would you like to be added**:

Include basic information such as number of active workloads and flavor/resource usage in the snapshot, at V(4)

**Why is this needed**:

For debugging purposes.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-12-11T21:43:07Z · @alculquicondor labels: added `kind/feature`

### 2023-12-11T21:43:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1438#issuecomment-1850936746)

/assign @achernevskii

- 2023-12-11T21:43:29Z · @k8s-ci-robot assigned @achernevskii
- 2023-12-11T21:43:50Z · @alculquicondor changed the title from "Log information about clusterqueue states during scheduling"

### 2023-12-12T19:09:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1438#issuecomment-1852647445)

/assign
/unassign @achernevskii

- 2023-12-12T19:09:22Z · @k8s-ci-robot unassigned @achernevskii
- 2023-12-12T19:09:23Z · @k8s-ci-robot assigned @alculquicondor
- 2023-12-28T20:01:38Z · @alculquicondor referenced in PR [#1528](https://github.com/kubernetes-sigs/kueue/pull/1528)
- 2024-01-02T18:49:45Z · @k8s-ci-robot closed this (completed)
