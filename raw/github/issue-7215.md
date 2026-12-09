---
kind: issue
number: 7215
title: "Add validation to make release process more robust"
url: "https://github.com/kubernetes-sigs/kueue/issues/7215"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-10-09T09:02:24Z
updated: 2026-08-04T18:56:31Z
closed: 2026-08-04T18:56:31Z
labels: ["kind/feature", "priority/important-longterm", "area/release"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["gabesaba", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13786]
reactions: 3
comments: 9
---

# Issue #7215: Add validation to make release process more robust

## Description

**What would you like to be added**:

Validation on the format of the GIT_TAG during the release process. In particular to make sure it starts with "v" for the `make artifacts` step, but potentially other steps too.

**Why is this needed**:

To fail early on typos that cause: https://github.com/kubernetes-sigs/kueue/issues/7210

## Timeline

- 2025-10-09T09:02:25Z · @mimowo labels: added `kind/feature`

### 2025-10-09T09:02:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-3384876131)

cc @gabesaba @tenzen-y

- 2025-10-09T09:03:24Z · @mimowo referenced in issue [#7210](https://github.com/kubernetes-sigs/kueue/issues/7210)
- 2025-10-10T07:26:34Z · @usernameisnull referenced in PR [#7221](https://github.com/kubernetes-sigs/kueue/pull/7221)

### 2025-12-19T10:46:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-3674573219)

/priority important-longterm

- 2025-12-19T10:46:41Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T11:47:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-4089571429)
- 2026-03-19T11:47:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T12:40:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-4089859840)

/remove-lifecycle stale

- 2026-03-19T12:40:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-06-17T13:16:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-4730606909)
- 2026-06-17T13:16:35Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-17T13:35:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-5003833072)
- 2026-07-17T13:35:50Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-07-19T06:51:29Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-5014762964)

/remove-lifecycle rotten

- 2026-07-19T06:51:32Z · @kubernetes-prow labels: removed `lifecycle/rotten`

### 2026-07-29T01:25:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-5111662825)

/area release

- 2026-07-29T01:25:40Z · @kubernetes-prow labels: added `area/release`

### 2026-07-29T01:25:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7215#issuecomment-5111663580)

/remove-lifecycle rotten

- 2026-07-29T01:26:23Z · @mimowo referenced in issue [#12763](https://github.com/kubernetes-sigs/kueue/issues/12763)
- 2026-08-04T04:33:41Z · @YQ-Wang referenced in PR [#13786](https://github.com/kubernetes-sigs/kueue/pull/13786)
- 2026-08-04T18:56:31Z · @kubernetes-prow closed this (completed)
