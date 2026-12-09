---
kind: issue
number: 4429
title: "Create an e2e customconfig test that tests WaitForPodsReady"
url: "https://github.com/kubernetes-sigs/kueue/issues/4429"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-02-27T10:23:55Z
updated: 2025-04-17T09:27:11Z
closed: 2025-04-17T09:27:11Z
labels: ["kind/feature"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha", "PBundyra", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4594]
reactions: 1
comments: 3
---

# Issue #4429: Create an e2e customconfig test that tests WaitForPodsReady

## Description

**What would you like to be added**:
An e2e tests with falls under the `customconfigs/` directory that would test `WaitForPodsReady` feature. We already have integration tests for WaitForPodsReady but they don't run job controller, so it would be nice to have some scenarios with job controller covered. 

Scenarios:
- `.timeout` is surpassed before all pods reach readiness - the workload is evicted, and requeued
- during runtime a pod fails, and `.recoveryTimeout` is surpassed - the workload is evicted and requeued
- during runtime a pod fails, and the recovery pod is scheduled before `.recoveryTimeout` is surpassed - the workload continues to run 

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Code changes

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-27T10:23:55Z · @PBundyra labels: added `kind/feature`

### 2025-02-27T10:24:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4429#issuecomment-2687522123)

+1, waitForPodsReady is quite an important feature for our users for failure recovery. I think it deserves at least a baseline e2e test

### 2025-03-05T11:25:42Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4429#issuecomment-2700640268)

/assign

- 2025-03-05T11:25:44Z · @k8s-ci-robot assigned @mykysha

### 2025-03-07T20:21:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4429#issuecomment-2707346930)

+1

- 2025-03-13T15:09:01Z · @mykysha referenced in PR [#4594](https://github.com/kubernetes-sigs/kueue/pull/4594)
- 2025-04-17T09:27:11Z · @k8s-ci-robot closed this (completed)
