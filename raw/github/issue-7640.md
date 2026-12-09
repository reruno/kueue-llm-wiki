---
kind: issue
number: 7640
title: "Add performance tests for v1beta2 TopologyAssignment encoding"
url: "https://github.com/kubernetes-sigs/kueue/issues/7640"
state: closed
state_reason: completed
author: olekzabl
author_association: MEMBER
created: 2025-11-13T12:41:11Z
updated: 2025-11-26T17:30:46Z
closed: 2025-11-26T17:30:46Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["olekzabl"]
participants: ["olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7821]
reactions: 0
comments: 1
---

# Issue #7640: Add performance tests for v1beta2 TopologyAssignment encoding

## Description

**What would you like to be cleaned**:

#7544 adds `V1Beta2From()` to convert "internal" representation of a TopologyAssignment to the "public" v1beta2 format, aiming at fitting more nodes within a single etcd entry.

Ideally I'd like to have "performance" tests for this, of 2 kinds:

- verifying that, at least for the most popular node naming schemes, we can fit 60k nodes
- verifying that the conversion itself does not take too much time (a Golang benchmark)

**Why is this needed**:

This will have some value right away, plus it will become helpful once we consider switching to more sophisticated encoding approaches (i.e. using multiple TopologyAssignmentSlices).

## Timeline

- 2025-11-13T12:41:12Z · @olekzabl labels: added `kind/cleanup`
- 2025-11-13T12:41:43Z · @olekzabl referenced in PR [#7544](https://github.com/kubernetes-sigs/kueue/pull/7544)

### 2025-11-20T22:29:22Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7640#issuecomment-3560390350)

/assign

- 2025-11-20T22:29:25Z · @k8s-ci-robot assigned @olekzabl
- 2025-11-24T00:16:45Z · @olekzabl referenced in PR [#7821](https://github.com/kubernetes-sigs/kueue/pull/7821)
- 2025-11-26T17:30:47Z · @k8s-ci-robot closed this (completed)
