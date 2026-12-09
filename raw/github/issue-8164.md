---
kind: issue
number: 8164
title: "website: setup dead links checker"
url: "https://github.com/kubernetes-sigs/kueue/issues/8164"
state: closed
state_reason: completed
author: alexandear
author_association: MEMBER
created: 2025-12-10T11:29:55Z
updated: 2026-02-12T19:30:02Z
closed: 2026-02-12T19:30:02Z
labels: ["good first issue", "help wanted", "kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["yashnib"]
participants: ["alexandear", "kannon92", "mimowo", "yashnib"]
mentioned: ["yashnib"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8879]
reactions: 2
comments: 5
---

# Issue #8164: website: setup dead links checker

## Description

**What would you like to be cleaned**:

Set up an automated dead-link checker for the website documentation and integrate it into the CI/CD pipeline.

**Why is this needed**:

To prevent regressions like https://github.com/kubernetes-sigs/kueue/issues/7285, where multiple dead links appeared on the website.

## Timeline

- 2025-12-10T11:29:56Z · @alexandear labels: added `kind/cleanup`

### 2025-12-10T13:12:26Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8164#issuecomment-3637031396)

/help
/good-first-issue

- 2025-12-10T13:12:29Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/8164#issuecomment-3637031581)
- 2025-12-10T13:12:29Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-12-14T03:14:57Z · @yashnib commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8164#issuecomment-3650130822)

Hi, I can implement a CI dead-link checker for the website. Please assign this to me. Thanks!

### 2025-12-14T03:56:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8164#issuecomment-3650168063)

/assign @yashnib

- 2025-12-14T03:56:35Z · @k8s-ci-robot assigned @yashnib

### 2025-12-19T09:38:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8164#issuecomment-3674306698)

/priority important-longterm

- 2025-12-19T09:38:20Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-12T20:29:16Z · @yashnib referenced in PR [#8555](https://github.com/kubernetes-sigs/kueue/pull/8555)
- 2026-01-29T22:59:09Z · @yashnib referenced in PR [#8878](https://github.com/kubernetes-sigs/kueue/pull/8878)
- 2026-01-30T00:23:52Z · @yashnib referenced in PR [#8879](https://github.com/kubernetes-sigs/kueue/pull/8879)
- 2026-02-12T19:30:02Z · @k8s-ci-robot closed this (completed)
- 2026-03-17T12:04:38Z · @alexandear referenced in kubernetes/org issue [#6218](https://github.com/kubernetes/org/issues/6218)
