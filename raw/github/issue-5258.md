---
kind: issue
number: 5258
title: "Implement PyTorchJob E2E tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/5258"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-05-15T15:34:09Z
updated: 2025-06-24T12:56:30Z
closed: 2025-06-24T12:56:30Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["kannon92", "mimowo", "tenzen-y", "vladikkuzn"]
mentioned: ["mimowo", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5675]
reactions: 1
comments: 5
---

# Issue #5258: Implement PyTorchJob E2E tests

## Description

**What would you like to be cleaned**:

We would like to implement PyTorchJob E2E tests.

**Why is this needed**:

As we discussed in the below PR thread, we want to cover all KF integration test cases by PyTorchJob. The PyTorchJob integration has actually all verification checks in UTs and integration test levels.

https://github.com/kubernetes-sigs/kueue/pull/4613#discussion_r2086671836

## Timeline

- 2025-05-15T15:34:10Z · @tenzen-y labels: added `kind/cleanup`
- 2025-05-15T15:34:28Z · @tenzen-y referenced in PR [#4613](https://github.com/kubernetes-sigs/kueue/pull/4613)

### 2025-05-15T15:34:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5258#issuecomment-2884264897)

cc @mimowo @vladikkuzn

### 2025-05-15T15:48:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5258#issuecomment-2884308077)

/retitle Implement PyTorchJob E2E tests

Reading this I think we already have integration tests for PyTorch and you want e2e tests now.

- 2025-05-15T15:48:09Z · @k8s-ci-robot changed the title from "Implement PyTorchJob integraion E2E tests"

### 2025-05-15T15:48:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5258#issuecomment-2884310141)

At least I see https://github.com/kubernetes-sigs/kueue/tree/main/test/integration/singlecluster/controller/jobs/pytorchjob?

### 2025-05-15T15:52:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5258#issuecomment-2884321983)

> /retitle Implement PyTorchJob E2E tests
> 
> Reading this I think we already have integration tests for PyTorch and you want e2e tests now.

Ah, right. I wanted to say about E2E test, thanks

### 2025-05-15T17:20:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5258#issuecomment-2884548925)

/assign @vladikkuzn 
tentatively as this is a follow up

- 2025-05-15T17:20:55Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-06-17T14:25:01Z · @vladikkuzn referenced in PR [#5675](https://github.com/kubernetes-sigs/kueue/pull/5675)
- 2025-06-24T12:56:30Z · @k8s-ci-robot closed this (completed)
- 2025-07-24T19:49:47Z · @vladikkuzn referenced in kubernetes/org issue [#5731](https://github.com/kubernetes/org/issues/5731)
