---
kind: issue
number: 3069
title: "Document ways to avoid users submitting workloads without any requests"
url: "https://github.com/kubernetes-sigs/kueue/issues/3069"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-09-16T14:08:00Z
updated: 2026-02-12T12:30:03Z
closed: 2026-02-12T12:30:03Z
labels: ["good first issue", "help wanted", "kind/documentation"]
milestone: null
assignees: []
participants: ["amitmaurya07", "kannon92", "mbobrovskyi", "TapanManu", "tenzen-y"]
mentioned: ["amitmaurya07", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8110]
reactions: 3
comments: 9
---

# Issue #3069: Document ways to avoid users submitting workloads without any requests

## Description

**What would you like to be added**:
We should add a doc to explain how to use ValidationAdmissionPolicy to optionally forbid users from submitting workloads without any requests. 

[This page](https://kueue.sigs.k8s.io/docs/tasks/manage/enforce_job_management/setup_job_admission_policy/) should be updated to mention how one can use VAP to enforce workloads having requests.

**Why is this needed**:

Kueue tracks resource requests by the requests field in the PodTemplate. If one submits a workload without any requests specified, kueue will not report any resources used by this workload.

It would be worth mentioning this in the docs and provide an example to forbid this.
**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-16T14:08:00Z · @kannon92 labels: added `kind/feature`

### 2024-09-16T14:08:15Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2353033563)

/remove-kind feature
/kind docs
/help
/good-first-issue

- 2024-09-16T14:08:17Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2353033656)
- 2024-09-16T14:08:17Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`; removed `kind/feature`
- 2024-09-16T14:08:18Z · @k8s-ci-robot (bot): @kannon92: The label(s) `kind/docs` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2353033694)

### 2024-09-17T13:25:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2355791299)

/kind documentation

- 2024-09-17T13:25:12Z · @k8s-ci-robot labels: added `kind/documentation`

### 2024-10-07T03:31:28Z · @amitmaurya07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2395824109)

Hi, I would like to work on this issue. Could you please assign this issue to me?

### 2024-10-07T05:54:04Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2395967181)

/assign @amitmaurya07

- 2024-10-07T05:54:06Z · @k8s-ci-robot assigned @amitmaurya07

### 2025-03-14T14:07:47Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-2724812052)

/unassign @amitmaurya07 

Please feel free to assign yourself if you are working on this.

- 2025-03-14T14:07:49Z · @k8s-ci-robot unassigned @amitmaurya07

### 2025-11-30T13:28:57Z · @TapanManu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-3592552211)

Hi @kannon92, I would like to work on this issue. However, the URL linked in the description appears to be broken/inaccessible (I am getting a 404/Permission Denied error). Could you please update it or provide the correct context? Thanks!

### 2025-11-30T17:47:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3069#issuecomment-3592948966)

Updated the link.

- 2025-12-07T13:12:20Z · @TapanManu referenced in PR [#8110](https://github.com/kubernetes-sigs/kueue/pull/8110)
- 2026-02-12T12:30:03Z · @k8s-ci-robot closed this (completed)
