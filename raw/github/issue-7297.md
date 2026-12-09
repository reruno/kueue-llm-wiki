---
kind: issue
number: 7297
title: "Simplify TAS-related validation based on the pattern in Kubeflow"
url: "https://github.com/kubernetes-sigs/kueue/issues/7297"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-16T13:00:00Z
updated: 2026-05-11T08:30:07Z
closed: 2026-05-11T08:30:07Z
labels: ["lifecycle/stale", "kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["kaisoz"]
participants: ["kaisoz", "mimowo"]
mentioned: ["kaisoz", "kshalot"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10966]
reactions: 0
comments: 6
---

# Issue #7297: Simplify TAS-related validation based on the pattern in Kubeflow

## Description

**What would you like to be cleaned**:

We have rather complex validation steps for TAS, see here: https://github.com/kubernetes-sigs/kueue/blob/a02abfed9173e74dcf5fc074e68d8d0cb7e6a09f/pkg/controller/jobs/jobset/jobset_webhook.go#L142-L168

I think the major issue was to know the validation path per PodSet, but with the recent changes in https://github.com/kubernetes-sigs/kueue/pull/7061 we can now follow this much simpler pattern:
https://github.com/kubernetes-sigs/kueue/pull/7249/files#diff-5e480b6f7a8d2f0786c69430f298412c1045bdda45790b865c7be63e55b1441cR145-R162

or at least investigate that deeper.

**Why is this needed**:

To simplify the validation code.

## Timeline

- 2025-10-16T13:00:02Z · @mimowo labels: added `kind/cleanup`

### 2025-10-16T13:00:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7297#issuecomment-3410786340)

cc @kshalot , @kaisoz

- 2025-10-16T13:00:42Z · @mimowo referenced in PR [#7249](https://github.com/kubernetes-sigs/kueue/pull/7249)
- 2026-01-14T13:12:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7297#issuecomment-3749510209)
- 2026-01-14T13:12:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-14T13:29:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7297#issuecomment-3749575218)

/remove-lifecycle stale

- 2026-01-14T13:29:47Z · @k8s-ci-robot labels: added `priority/important-longterm`; removed `lifecycle/stale`

### 2026-01-14T13:29:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7297#issuecomment-3749575778)

/priority important-longterm

- 2026-04-14T14:21:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7297#issuecomment-4244632425)
- 2026-04-14T14:21:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-24T20:41:02Z · @kaisoz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7297#issuecomment-4316229535)

/assign 

I can do this one ☺️

- 2026-04-24T20:41:04Z · @k8s-ci-robot assigned @kaisoz
- 2026-05-05T15:54:10Z · @kaisoz referenced in PR [#10966](https://github.com/kubernetes-sigs/kueue/pull/10966)
- 2026-05-11T08:30:07Z · @k8s-ci-robot closed this (completed)
