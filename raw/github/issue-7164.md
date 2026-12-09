---
kind: issue
number: 7164
title: "Auto-manage KAL version and avoid hardcoded golangci-lint version"
url: "https://github.com/kubernetes-sigs/kueue/issues/7164"
state: open
author: "tenzen-y"
author_association: MEMBER
created: 2025-10-03T14:09:32Z
updated: 2026-05-15T11:44:19Z
closed: null
labels: ["kind/cleanup", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["JoelSpeed", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["everettraven", "joelspeed", "kannon92", "mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #7164: Auto-manage KAL version and avoid hardcoded golangci-lint version

## Description

**What would you like to be cleaned**:

As we discussed in https://github.com/kubernetes-sigs/kueue/pull/7017#discussion_r2390209677, I would like to investigate way in the following 2 aspects for KAL:

1. Manage KAL version by dependabot: https://github.com/kubernetes-sigs/kueue/blob/4c6c8c248ef62de4fe54e841bfa363b7877c6073/hack/kal-linter/.custom-gcl.yaml#L6
2. Avoid hardcoded golangci-lint version for KAL for automated golangci-lint version management: https://github.com/kubernetes-sigs/kueue/blob/4c6c8c248ef62de4fe54e841bfa363b7877c6073/hack/kal-linter/.custom-gcl.yaml#L1

**Why is this needed**:
We should rely on dependabot or an automation mechanism to manage third-party tools so that we can better handle the supply chain.

## Timeline

- 2025-10-03T14:09:33Z · @tenzen-y labels: added `kind/cleanup`

### 2025-10-03T14:10:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-3365834765)

cc @mbobrovskyi @mimowo @kannon92

### 2025-10-03T14:40:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-3365972761)

sgtm, thank you for raising

### 2025-12-19T10:47:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-3674575449)

/priority important-longterm

- 2025-12-19T10:47:26Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-14T20:57:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-3751685679)

cc @JoelSpeed @everettraven 

Is it possible to use something like dependabot to manage this for us?

### 2026-01-15T11:05:12Z · @JoelSpeed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-3754197255)

If you were to switch to the [plugin style mode](https://github.com/kubernetes-sigs/kube-api-linter?tab=readme-ov-file#golangci-lint-plugin) that K/K uses, then you manage the version of both golangci-lint and KAL from the go.mod, in which case, I suspect dependabot would be perfectly happy to oblige in keeping it up to date

https://github.com/kubernetes/kubernetes/blob/0ba578f91f5de11776152b55bac37491d9848ef3/hack/tools/golangci-lint/go.mod#L7

- 2026-04-15T11:36:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-4251647868)
- 2026-04-15T11:36:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-15T11:44:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7164#issuecomment-4459456813)
- 2026-05-15T11:44:19Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-18T23:27:01Z · @chethanuk referenced in chethanuk/kueue PR [#4](https://github.com/chethanuk/kueue/pull/4)
- 2026-11-19T06:46:53Z · @chethanuk referenced in PR [#19118](https://github.com/kubernetes-sigs/kueue/pull/19118)
