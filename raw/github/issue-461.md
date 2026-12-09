---
kind: issue
number: 461
title: "Add e2e tests for each release of Kubernetes that we support"
url: "https://github.com/kubernetes-sigs/kueue/issues/461"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2022-12-05T15:26:17Z
updated: 2022-12-06T14:45:53Z
closed: 2022-12-06T14:45:52Z
labels: ["kind/feature"]
milestone: null
assignees: ["kannon92"]
participants: ["alculquicondor", "kannon92"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #461: Add e2e tests for each release of Kubernetes that we support

## Description

**What would you like to be added**:

Now that we have e2e tests, we should run e2e test for each version of Kubernetes that we support. For this issue, let's target 1.23, 1.24 and 1.25.

**Why is this needed**:
This allows us to find out if we have breaking changes with the releases that we support.

**Completion requirements**:

We add prow e2e tests that run for each kubernetes release that we support.  

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-12-05T15:26:17Z · @kannon92 labels: added `kind/feature`

### 2022-12-05T15:37:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1337589826)

We shouldn't test 1.22, as it's no longer supported https://kubernetes.io/releases/
It might work, but we shouldn't commit to it.

### 2022-12-05T15:40:49Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1337594236)

> We shouldn't test 1.22, as it's no longer supported https://kubernetes.io/releases/ It might work, but we shouldn't commit to it.

Updated the ticket.

### 2022-12-05T20:34:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1338131149)

/assign @kannon92

- 2022-12-05T20:34:19Z · @k8s-ci-robot assigned @kannon92
- 2022-12-05T21:22:41Z · @kannon92 referenced in kubernetes/test-infra PR [#28181](https://github.com/kubernetes/test-infra/pull/28181)

### 2022-12-05T21:40:35Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1338212700)

https://github.com/kubernetes/test-infra/pull/28182 is the new PR for this.

### 2022-12-06T12:56:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1339280853)

I think the tests are working so I think we can call this done.

### 2022-12-06T14:45:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1339494176)

/close
awesome, thanks!

- 2022-12-06T14:45:53Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/461#issuecomment-1339494272)
- 2022-12-06T14:45:53Z · @k8s-ci-robot closed this (completed)
