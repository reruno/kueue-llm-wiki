---
kind: issue
number: 6724
title: "Specify the go version entirely within the Kueue repository"
url: "https://github.com/kubernetes-sigs/kueue/issues/6724"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-04T11:10:51Z
updated: 2025-09-05T08:13:27Z
closed: 2025-09-05T08:13:27Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6725, 35472]
reactions: 0
comments: 7
---

# Issue #6724: Specify the go version entirely within the Kueue repository

## Description

**What would you like to be cleaned**:

I would like to encapsulate the version of golang used for testing Kueue in the Kueue repo.

We applied similar approach for bumping Kubernetes version under https://github.com/kubernetes-sigs/kueue/issues/4729

**Why is this needed**:

To prevent bumping it "blindly" without running Kueue tests in the test-infra.

This was a source of issues are required revert here: https://github.com/kubernetes/test-infra/pull/35437

## Timeline

- 2025-09-04T11:10:52Z · @mimowo labels: added `kind/cleanup`

### 2025-09-04T11:11:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3253184038)

cc @tenzen-y @mbobrovskyi

- 2025-09-04T11:13:05Z · @mimowo referenced in kubernetes/test-infra PR [#35467](https://github.com/kubernetes/test-infra/pull/35467)

### 2025-09-04T11:18:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3253211129)

We still need to update `public.ecr.aws/docker/library/golang` in `test-infra` since it’s a container image. However, I think we can move the `BUILDER_IMAGE` environment variable to the `kueue` repository.

- 2025-09-04T11:33:59Z · @mbobrovskyi referenced in PR [#6725](https://github.com/kubernetes-sigs/kueue/pull/6725)

### 2025-09-04T12:10:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3253392593)

> We still need to update `public.ecr.aws/docker/library/golang` in `test-infra` since it’s a container image. However, I think we can move the `BUILDER_IMAGE` environment variable to the `kueue` repository.

Hmm, I see, what about replacing the container image with a generic one as for some tests, and only use the golang image inside to run tests?

- 2025-09-04T14:53:19Z · @k8s-ci-robot closed this (completed)

### 2025-09-04T14:54:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3254116008)

/reopen
it does not seem done, we probably also need some changes in test-infra

- 2025-09-04T14:54:55Z · @k8s-ci-robot reopened this
- 2025-09-04T14:54:56Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3254116328)

### 2025-09-04T14:55:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3254117020)

let me know if I'm missing something @mbobrovskyi

### 2025-09-04T19:56:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6724#issuecomment-3255387281)

Yes, you're right. We need to update test-infra as well.

- 2025-09-04T20:09:46Z · @mbobrovskyi referenced in kubernetes/test-infra PR [#35472](https://github.com/kubernetes/test-infra/pull/35472)
- 2025-09-05T08:13:27Z · @k8s-ci-robot closed this (completed)
- 2026-11-02T08:36:46Z · @vladikkuzn referenced in issue [#18158](https://github.com/kubernetes-sigs/kueue/issues/18158)
