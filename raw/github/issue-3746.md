---
kind: issue
number: 3746
title: "Add sanity e2e tests for the Kueue metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/3746"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-05T14:43:35Z
updated: 2025-01-30T07:01:23Z
closed: 2025-01-30T07:01:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mykysha"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "mykysha"]
mentioned: ["kpostoffice", "mbobrovskyi", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3881]
reactions: 0
comments: 5
---

# Issue #3746: Add sanity e2e tests for the Kueue metrics

## Description

**What would you like to be cleaned**:

Add sanity e2e tests to make sure the metrics endpoint returns Kueue metrics.

**Why is this needed**:

Currently, the metrics.Register() call can be removed from main.go, and all tests pass. This could have caused the bug in this PR: https://github.com/kubernetes-sigs/kueue/pull/3673/files#diff-64a1e0bd9f87bdadd12179b8e48ace63c6aa3ace3f7694375a8a0dd0e566e25dL133

## Timeline

- 2024-12-05T14:43:35Z · @mimowo labels: added `kind/cleanup`
- 2024-12-05T14:43:49Z · @mimowo referenced in PR [#3673](https://github.com/kubernetes-sigs/kueue/pull/3673)

### 2024-12-05T14:44:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3746#issuecomment-2520516497)

cc @KPostOffice @mbobrovskyi

### 2024-12-06T08:47:00Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3746#issuecomment-2522532985)

/assign @mykysha

- 2024-12-06T08:47:04Z · @k8s-ci-robot (bot): @mbobrovskyi: GitHub didn't allow me to assign the following users: mykysha. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented o… · [link](https://github.com/kubernetes-sigs/kueue/issues/3746#issuecomment-2522533072)

### 2024-12-06T16:41:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3746#issuecomment-2523705513)

It could be worth adding securing metrics in this test.

### 2024-12-09T10:06:31Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3746#issuecomment-2527475197)

/assign

- 2024-12-09T10:06:34Z · @k8s-ci-robot assigned @mykysha
- 2024-12-18T12:57:18Z · @mykysha referenced in PR [#3881](https://github.com/kubernetes-sigs/kueue/pull/3881)
- 2025-01-16T13:19:38Z · @mykysha referenced in PR [#3988](https://github.com/kubernetes-sigs/kueue/pull/3988)
- 2025-01-30T07:01:23Z · @k8s-ci-robot closed this (completed)
