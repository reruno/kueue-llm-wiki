---
kind: issue
number: 1284
title: "A mechanism to stop a ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1284"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-27T20:14:26Z
updated: 2023-12-06T10:12:37Z
closed: 2023-12-06T10:12:37Z
labels: ["kind/feature"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton", "trasc", "yaroslava-serdiuk"]
mentioned: ["yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1299]
reactions: 0
comments: 5
---

# Issue #1284: A mechanism to stop a ClusterQueue

## Description

**What would you like to be added**:

A setting in a ClusterQueue for an administrator to pause new admissions and/or stop all running jobs.

**Why is this needed**:

This is a common admin journey to control usage from a user.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-27T20:14:26Z · @alculquicondor labels: added `kind/feature`
- 2023-10-27T20:20:17Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)

### 2023-10-30T06:47:37Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1284#issuecomment-1784576288)

/assign

- 2023-10-30T06:47:38Z · @k8s-ci-robot assigned @trasc
- 2023-10-30T09:39:17Z · @trasc referenced in PR [#1288](https://github.com/kubernetes-sigs/kueue/pull/1288)

### 2023-10-30T15:28:36Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1284#issuecomment-1785466740)

#1299 contains the implementation for the first proposal (no tests)

### 2023-10-31T06:28:12Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1284#issuecomment-1786529935)

/unassign

- 2023-10-31T06:28:14Z · @k8s-ci-robot unassigned @trasc

### 2023-10-31T19:03:42Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1284#issuecomment-1787839750)

/assign

- 2023-10-31T19:04:36Z · @k8s-ci-robot assigned @yaroslava-serdiuk

### 2023-11-15T14:00:18Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1284#issuecomment-1812587411)

/assign
/unassign @yaroslava-serdiuk

- 2023-11-15T14:00:20Z · @k8s-ci-robot unassigned @yaroslava-serdiuk
- 2023-11-15T14:00:21Z · @k8s-ci-robot assigned @stuton
- 2023-11-21T13:46:23Z · @stuton referenced in epam/kubernetes-kueue PR [#7](https://github.com/epam/kubernetes-kueue/pull/7)
- 2023-11-24T11:27:36Z · @trasc referenced in PR [#1299](https://github.com/kubernetes-sigs/kueue/pull/1299)
- 2023-12-06T10:12:38Z · @k8s-ci-robot closed this (completed)
