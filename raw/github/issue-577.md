---
kind: issue
number: 577
title: "Support for MPIJob scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/577"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-02-16T08:45:02Z
updated: 2023-02-16T09:18:43Z
closed: 2023-02-16T09:18:43Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #577: Support for MPIJob scheduling

## Description

**What would you like to be added**:

Support for scheduling of MPIJob, controller by the MPI-operator (https://github.com/kubeflow/mpi-operator).

The decision for the integration to be part of the Kueue project was discussed here: https://github.com/kubeflow/mpi-operator/issues/505 and here: https://github.com/kubeflow/mpi-operator/pull/521#discussion_r1101481114.

**Why is this needed**:

Users of the MPI operator would like to use Kueue without a need for refactoring. Also, the integration with MPI operator will be the first for Kueue so will pave the way for integrations with other frameworks.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-16T08:45:02Z · @mimowo labels: added `kind/feature`

### 2023-02-16T08:45:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/577#issuecomment-1432718848)

/assign

- 2023-02-16T08:45:18Z · @k8s-ci-robot assigned @mimowo

### 2023-02-16T09:14:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/577#issuecomment-1432760724)

@mimowo Should we use #65?

- 2023-02-16T09:16:02Z · @mimowo referenced in PR [#578](https://github.com/kubernetes-sigs/kueue/pull/578)

### 2023-02-16T09:18:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/577#issuecomment-1432766467)

Deduplicating as there is already https://github.com/kubernetes-sigs/kueue/issues/65, @tenzen-y thanks for pointing this out.

- 2023-02-16T09:18:43Z · @mimowo closed this (completed)
