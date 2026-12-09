---
kind: issue
number: 7809
title: "Use ReserveQuotaAt/AdmittedAt instead of ReserveQuota/Admitted in unit tests."
url: "https://github.com/kubernetes-sigs/kueue/issues/7809"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-11-21T12:02:30Z
updated: 2025-12-29T09:14:37Z
closed: 2025-12-29T09:14:37Z
labels: ["good first issue", "help wanted", "kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["andrewseif", "mbobrovskyi", "mimowo", "rockygeekz"]
mentioned: ["andrewseif", "important-longterm", "improtant-longterm", "mbobrovskyi", "mimowo", "rockygeekz"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8397]
reactions: 0
comments: 10
---

# Issue #7809: Use ReserveQuotaAt/AdmittedAt instead of ReserveQuota/Admitted in unit tests.

## Description

/good-first-issue

**What would you like to be cleaned**:

We already had a lot of issues with like https://github.com/kubernetes-sigs/kueue/issues/7803. The problem is that many tests are still using the old ReserveQuota and Admitted wrappers instead of ReserveQuotaAt and AdmittedAt.

**Why is this needed**:

It helps eliminate flaky unit tests.

## Timeline

- 2025-11-21T12:02:31Z · @mbobrovskyi labels: added `kind/cleanup`
- 2025-11-21T12:02:32Z · @k8s-ci-robot (bot): @mbobrovskyi: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there… · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3562722067)
- 2025-11-21T12:02:33Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-11-21T12:08:01Z · @rockygeekz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3562739402)

Hi @mbobrovskyi ,

I’d like to work on this issue and can take care of replacing ReserveQuota/Admitted with ReserveQuotaAt/AdmittedAt in the unit tests. Could you please assign this issue to me?

Thank you!

### 2025-11-21T12:14:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3562766759)

/assign @rockygeekz

- 2025-11-21T12:14:52Z · @k8s-ci-robot assigned @rockygeekz

### 2025-12-19T10:03:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3674393567)

/priority @improtant-longterm
/unassign @rockygeekz 
since this has been 1month without update.

- 2025-12-19T10:03:25Z · @k8s-ci-robot (bot): @mimowo: The label(s) `priority/@improtant-longterm` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3674393757)
- 2025-12-19T10:03:25Z · @k8s-ci-robot unassigned @rockygeekz

### 2025-12-19T10:09:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3674421792)

/priority @important-longterm

- 2025-12-19T10:10:00Z · @k8s-ci-robot (bot): @mimowo: The label(s) `priority/@important-longterm` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3674422036)

### 2025-12-19T10:12:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3674433370)

/priority important-longterm

- 2025-12-19T10:12:40Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2025-12-21T15:22:08Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3678886948)

Hi @mimowo 
I would like to work on this ticket since its unassigned 😃

### 2025-12-22T05:33:37Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7809#issuecomment-3680557686)

@andrewseif yes, please take a look at it.

- 2025-12-22T23:14:02Z · @andrewseif referenced in andrewseif/kueue PR [#1](https://github.com/andrewseif/kueue/pull/1)
- 2025-12-23T16:09:15Z · @andrewseif referenced in PR [#8397](https://github.com/kubernetes-sigs/kueue/pull/8397)
- 2025-12-29T09:14:37Z · @k8s-ci-robot closed this (completed)
