---
kind: issue
number: 3469
title: "Remove our custom defaulter when controller-runtime fix is released"
url: "https://github.com/kubernetes-sigs/kueue/issues/3469"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-06T08:45:00Z
updated: 2025-03-25T15:02:43Z
closed: 2025-03-25T15:02:43Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4784]
reactions: 2
comments: 4
---

# Issue #3469: Remove our custom defaulter when controller-runtime fix is released

## Description

**What would you like to be cleaned**:

We have a custom defaulter in Kueue registered via `pkg/controller/jobframework/webhook/builder.go ` to workaround a bug in controller-runtime which was dropping unknown fields in webhooks.

For that we need to await until the fix https://github.com/kubernetes-sigs/controller-runtime/pull/2982 is released in controller-runtime, probably 0.20.

**Why is this needed**:

To cleanup Kueue code, and use a fix which allows to also remove fields in Kueue's webhooks (if we need it).

## Timeline

- 2024-11-06T08:45:00Z · @mimowo labels: added `kind/cleanup`

### 2024-11-06T08:45:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3469#issuecomment-2459020550)

cc @tenzen-y @mbobrovskyi

- 2024-11-06T08:45:55Z · @mimowo referenced in issue [#3137](https://github.com/kubernetes-sigs/kueue/issues/3137)
- 2024-11-06T08:47:34Z · @mimowo referenced in PR [#3315](https://github.com/kubernetes-sigs/kueue/pull/3315)
- 2024-11-07T09:01:22Z · @mimowo referenced in issue [#3174](https://github.com/kubernetes-sigs/kueue/issues/3174)
- 2025-02-04T08:56:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3469#issuecomment-2633262368)
- 2025-02-04T08:56:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-04T23:03:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3469#issuecomment-2635259110)

/remove-lifecycle stale

- 2025-02-04T23:03:08Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-25T09:37:28Z · @mbobrovskyi referenced in PR [#4784](https://github.com/kubernetes-sigs/kueue/pull/4784)

### 2025-03-25T09:38:34Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3469#issuecomment-2750657293)

/assign

- 2025-03-25T09:38:37Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-25T15:02:44Z · @k8s-ci-robot closed this (completed)
