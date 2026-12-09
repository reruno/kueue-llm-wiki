---
kind: issue
number: 1636
title: "Add unit tests for pod group when there are errors on pod cleanup"
url: "https://github.com/kubernetes-sigs/kueue/issues/1636"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-01-24T09:15:47Z
updated: 2024-02-16T10:26:54Z
closed: 2024-02-16T10:26:53Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["alculquicondor", "kaisoz", "mimowo"]
mentioned: ["alculquicondor", "kaisoz", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1721]
reactions: 0
comments: 4
---

# Issue #1636: Add unit tests for pod group when there are errors on pod cleanup

## Description

**What would you like to be cleaned**:

I would like to add unit tests demonstrating the handling of errors works properly in case of errors:
- https://github.com/kubernetes-sigs/kueue/blob/44adc22853fce5daf7f898a6bb3a17ccfb0a37bf/pkg/controller/jobs/pod/pod_controller.go#L757
- https://github.com/kubernetes-sigs/kueue/blob/44adc22853fce5daf7f898a6bb3a17ccfb0a37bf/pkg/controller/jobs/pod/pod_controller.go#L765

**Why is this needed**:

This is a follow up to https://github.com/kubernetes-sigs/kueue/pull/1623, needed to verify the lines for handling errors are needed, and work properly, preventing regressions in case of changes in this code.

More context here: https://github.com/kubernetes-sigs/kueue/pull/1623/files#r1463629651

## Timeline

- 2024-01-24T09:15:47Z · @mimowo labels: added `kind/cleanup`

### 2024-01-24T09:15:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1636#issuecomment-1907706642)

/cc @alculquicondor

### 2024-01-25T10:03:35Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1636#issuecomment-1909800404)

/assign 

I think I can use this to learn more about the project. @alculquicondor please let me know if you don't find this one suitable for me 😊

- 2024-01-25T10:03:38Z · @k8s-ci-robot assigned @kaisoz

### 2024-01-25T15:35:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1636#issuecomment-1910453169)

If @mimowo is willing to assist, yes

### 2024-01-25T15:36:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1636#issuecomment-1910455637)

> If @mimowo is willing to assist, yes

sure thing, @kaisoz  let stay in touch on slack if you have some questions or get blocked

- 2024-02-12T15:52:46Z · @kaisoz referenced in PR [#1721](https://github.com/kubernetes-sigs/kueue/pull/1721)
- 2024-02-16T10:26:54Z · @k8s-ci-robot closed this (completed)
