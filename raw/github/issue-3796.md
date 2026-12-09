---
kind: issue
number: 3796
title: "Introduce sanity e2e tests for the dashboard"
url: "https://github.com/kubernetes-sigs/kueue/issues/3796"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-10T15:15:39Z
updated: 2025-05-14T11:21:20Z
closed: 2025-05-14T11:21:20Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["akram", "mbobrovskyi", "mimowo"]
mentioned: ["akram", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4596, 5245]
reactions: 0
comments: 8
---

# Issue #3796: Introduce sanity e2e tests for the dashboard

## Description

**What would you like to be added**:

e2e sanity tests for the dashboard

**Why is this needed**:

With the recent addition of dependabot [PR](https://github.com/kubernetes-sigs/kueue/pull/3780), and the following upgrades the dashboard is broken apparently after upgrade of react to 19.

It would be great to have some sort of "sanity" validation for the project. We can have a dedicated CI job for that, as we have for tas and multikueue features.

## Timeline

- 2024-12-10T15:15:39Z · @mimowo labels: added `kind/feature`

### 2024-12-10T15:16:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2531982036)

cc @mbobrovskyi @akram

### 2024-12-11T18:29:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2536816967)

/assign

- 2024-12-11T18:29:56Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-12-17T14:32:09Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2548620041)

/unassign

Sorry, I don't have capacity to work on it for now.

- 2024-12-17T14:32:13Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2025-01-02T14:11:46Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2567835222)

back from PTO, I will put that on my bucket.

- 2025-02-09T17:06:42Z · @mbobrovskyi referenced in PR [#4183](https://github.com/kubernetes-sigs/kueue/pull/4183)
- 2025-04-02T15:49:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2773020986)
- 2025-04-02T15:49:23Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-03T08:52:52Z · @akram referenced in PR [#4596](https://github.com/kubernetes-sigs/kueue/pull/4596)

### 2025-04-03T09:22:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2775039555)

/remove-lifecycle stale

- 2025-04-03T09:23:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-04-03T09:26:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2775056659)

I believe the work is almost done, with the e2e tests under `cmd/kueueviz/frontend/cypress/e2e`.

Before we close I would yet prefer to move the tests under `test/e2e/kueueviz` for consistency with the placement of other e2e tests for the CI jobs.

### 2025-04-03T09:27:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3796#issuecomment-2775059662)

For reference, the tests were added in https://github.com/kubernetes-sigs/kueue/pull/4596.

- 2025-04-17T09:02:22Z · @mimowo referenced in issue [#940](https://github.com/kubernetes-sigs/kueue/issues/940)
- 2025-05-14T06:35:59Z · @akram referenced in PR [#5245](https://github.com/kubernetes-sigs/kueue/pull/5245)
- 2025-05-14T11:21:21Z · @k8s-ci-robot closed this (completed)
