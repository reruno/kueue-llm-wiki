---
kind: issue
number: 6517
title: "Priodic Jobs for s390x and ppc64le are failing"
url: "https://github.com/kubernetes-sigs/kueue/issues/6517"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-11T07:53:18Z
updated: 2025-08-13T09:17:50Z
closed: 2025-08-13T09:17:50Z
labels: ["kind/bug", "priority/important-soon", "triage/accepted"]
milestone: null
assignees: []
participants: ["Deepali1999", "kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["deepali1999", "kannon92", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #6517: Priodic Jobs for s390x and ppc64le are failing

## Description

**What happened**:

The Jobs are failing: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-build-s390x-ppc64le-main

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-main/1954796352214929408

**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:

They were enabled by the PR: https://github.com/kubernetes/test-infra/pull/35175

## Timeline

- 2025-08-11T07:53:19Z · @mimowo labels: added `kind/bug`
- 2025-08-11T07:53:52Z · @mimowo referenced in kubernetes/test-infra PR [#35175](https://github.com/kubernetes/test-infra/pull/35175)

### 2025-08-11T07:54:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3173640977)

cc @Deepali1999 @kannon92 @mbobrovskyi ptal

### 2025-08-11T08:01:36Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3173665018)

Why we have this test?

### 2025-08-11T08:05:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3173675525)

IIUC this was the preparatory step for https://github.com/kubernetes-sigs/kueue/issues/5166#issuecomment-2865199715 which aims to move the custom architectures only to nightly and release builds, thus offloading the presubmit builds. 

Wdyt? In any case if this is not ready I'm ok to revert temporarily.

- 2025-08-11T08:08:16Z · @mimowo referenced in issue [#5166](https://github.com/kubernetes-sigs/kueue/issues/5166)

### 2025-08-11T08:20:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3173720890)

> Wdyt? In any case if this is not ready I'm ok to revert temporarily.

Ah, I got. Instead of building for each commit, we can test periodically.

- 2025-08-11T08:47:47Z · @Deepali1999 referenced in kubernetes/test-infra PR [#35296](https://github.com/kubernetes/test-infra/pull/35296)

### 2025-08-11T08:51:18Z · @Deepali1999 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3173808839)

@mbobrovskyi I have raised this PR https://github.com/kubernetes/test-infra/pull/35296 to address job failure.

#### Root Cause
The periodic job environment doesn't have Docker buildx driver enabled, which is required for multi-platform builds (`linux/s390x,linux/ppc64le`).

#### Solution
For Temporary fix removed the 'ppc64le' arch from the job till the multi arch builds are enabled.

### 2025-08-11T13:08:13Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3174756268)

/triage accepted
/priority important-soon

- 2025-08-11T13:08:15Z · @k8s-ci-robot labels: added `triage/accepted`, `priority/important-soon`

### 2025-08-13T07:15:01Z · @Deepali1999 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3182465415)

Jobs are Completed Successfully.

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-main/1955521135508459520
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-release-0-12/1955521135600734208
https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-release-0-13/1955521135693008896

PR reference: https://github.com/kubernetes/test-infra/pull/35296

### 2025-08-13T09:17:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3182911981)

> Jobs are Completed Successfully.
> 
> https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-main/1955521135508459520 https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-release-0-12/1955521135600734208 https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-build-s390x-ppc64le-release-0-13/1955521135693008896
> 
> PR reference: [kubernetes/test-infra#35296](https://github.com/kubernetes/test-infra/pull/35296)

Thank you for checking those.
Let us close this one so far.
/close

- 2025-08-13T09:17:50Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6517#issuecomment-3182912414)
- 2025-08-13T09:17:50Z · @k8s-ci-robot closed this (completed)
