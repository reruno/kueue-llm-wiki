---
kind: issue
number: 1234
title: "Avoid use of Consistently in Kubeflow tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1234"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-20T20:09:30Z
updated: 2023-10-30T10:48:10Z
closed: 2023-10-30T10:48:10Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "tenzen-y"]
mentioned: ["stuton"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1255]
reactions: 1
comments: 3
---

# Issue #1234: Avoid use of Consistently in Kubeflow tests

## Description

**What would you like to be cleaned**:

The Kubeflow tests (MPI and others) have 5 uses of `Consistently`. We should remove them if they don't provide much value.

**Why is this needed**:

A somewhat busy wait in integration tests can increase the runtime of the tests and usually add meaningful coverage. We should avoid them as much as possible.

## Timeline

- 2023-10-20T20:09:30Z · @alculquicondor labels: added `kind/cleanup`
- 2023-10-20T20:10:06Z · @alculquicondor referenced in PR [#1191](https://github.com/kubernetes-sigs/kueue/pull/1191)

### 2023-10-20T20:10:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1234#issuecomment-1773335244)

@stuton can you take this one?

### 2023-10-20T20:16:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1234#issuecomment-1773341190)

And also, we should strictly verify conditions. Please see details: https://github.com/kubernetes-sigs/kueue/pull/1191#discussion_r1367415961

### 2023-10-23T09:55:29Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1234#issuecomment-1774833040)

/assign

- 2023-10-23T09:55:31Z · @k8s-ci-robot assigned @stuton
- 2023-10-25T10:37:10Z · @stuton referenced in PR [#1255](https://github.com/kubernetes-sigs/kueue/pull/1255)
- 2023-10-30T10:48:10Z · @k8s-ci-robot closed this (completed)
