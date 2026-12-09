---
kind: issue
number: 3741
title: "MultiKueue tests fail on the release branches"
url: "https://github.com/kubernetes-sigs/kueue/issues/3741"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-05T08:47:37Z
updated: 2024-12-05T15:05:19Z
closed: 2024-12-05T15:05:16Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["irvingmg", "kannon92", "mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #3741: MultiKueue tests fail on the release branches

## Description

**What happened**:

The e2e tests for MultiKueue fail on the release branches: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-multikueue-e2e-release-0-9, and https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-multikueue-e2e-release-0-8

**What you expected to happen**:

No failures on the release branches

**How to reproduce it (as minimally and precisely as possible)**:

CI

**Anything else we need to know?**:

The release-blocking tests have been recently added.

## Timeline

- 2024-12-05T08:47:37Z · @mimowo labels: added `kind/bug`

### 2024-12-05T08:47:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2519645583)

/assign @mbobrovskyi 
cc @kannon92

- 2024-12-05T08:47:57Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-12-05T09:55:08Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2519804673)

@IrvingMg is https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-multikueue-e2e-release-0-9/1864585975066267648 related to https://github.com/kubernetes-sigs/kueue/issues/3664?

UPDATED: Yeah, looks like the same issue.

### 2024-12-05T10:22:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2519877576)

@mszadkow PTAL https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-multikueue-e2e-release-0-8/1864585975003353088

### 2024-12-05T10:25:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2519885842)

is this already fixed with https://github.com/kubernetes-sigs/kueue/pull/3743 and https://github.com/kubernetes-sigs/kueue/pull/3742? I so, then we can close

### 2024-12-05T10:25:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2519886720)

I think https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-multikueue-e2e-release-0-8/1864585975003353088 another issue.

### 2024-12-05T10:32:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2519918228)

ok, please investigate then

### 2024-12-05T12:21:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2520172198)

OK. This test on release-0.8 branch is not working with 1.31.

### 2024-12-05T12:35:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2520202076)

The JobManagedBy was disabled on 1.31, so we have two choices: enable it in the kind config, and enable `MultiKueueBatchJobWithManagedBy`. Or keep it disabled, and also disable `MultiKueueBatchJobWithManagedBy`. These features (in k8s and kueue) need to be enabled in sync basically.

### 2024-12-05T12:36:15Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2520204179)

but if there is no quick fix I don't think we need to worry too much, once we release 0.10 we can drop that testing suite I believe, we are not planning to release 0.8.5 (I hope) cc @kannon92

### 2024-12-05T15:03:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2520565147)

@mbobrovskyi  are we now done after https://github.com/kubernetes-sigs/kueue/pull/3745?

### 2024-12-05T15:05:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2520570235)

/close

Due to https://github.com/kubernetes-sigs/kueue/pull/3745 merged.

- 2024-12-05T15:05:16Z · @k8s-ci-robot closed this (completed)
- 2024-12-05T15:05:17Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3741#issuecomment-2520570458)
