---
kind: issue
number: 68
title: "Add integration tests for core controllers independent of the scheduler"
url: "https://github.com/kubernetes-sigs/kueue/issues/68"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T22:01:50Z
updated: 2022-03-15T20:21:56Z
closed: 2022-03-15T20:21:56Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #68: Add integration tests for core controllers independent of the scheduler

## Description

Just to focus on the event handlers and status updates.
Keeping them independent of the scheduler should allow us to not depend on a specific queuing policy.
The test itself can do the assignments.

/kind cleanup

## Timeline

- 2022-02-24T22:01:51Z · @k8s-ci-robot labels: added `kind/cleanup`

### 2022-02-24T22:01:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/68#issuecomment-1050307944)

/priority important-longterm

- 2022-02-24T22:02:00Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2022-02-24T22:16:38Z · @alculquicondor referenced in PR [#57](https://github.com/kubernetes-sigs/kueue/pull/57)
- 2022-02-25T19:59:10Z · @alculquicondor referenced in PR [#71](https://github.com/kubernetes-sigs/kueue/pull/71)

### 2022-02-25T21:24:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/68#issuecomment-1051281913)

/assign

- 2022-02-25T21:24:43Z · @k8s-ci-robot assigned @alculquicondor
- 2022-02-28T20:09:59Z · @alculquicondor referenced in PR [#81](https://github.com/kubernetes-sigs/kueue/pull/81)
- 2022-03-14T20:54:58Z · @ArangoGutierrez referenced in PR [#98](https://github.com/kubernetes-sigs/kueue/pull/98)

### 2022-03-15T20:21:56Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/68#issuecomment-1068432066)

I assume this is done as a high-level issue to create integration test suites for each controller. If we want more tests, we should have specific issues describing what is missing to test.

- 2022-03-15T20:21:56Z · @ahg-g closed this (completed)
