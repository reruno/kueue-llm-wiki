---
kind: issue
number: 4886
title: "Add a verify step to confirm alpha-enabled manifests can generate"
url: "https://github.com/kubernetes-sigs/kueue/issues/4886"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-04-07T12:27:22Z
updated: 2026-04-20T11:49:53Z
closed: 2026-04-20T11:49:53Z
labels: ["kind/feature"]
milestone: null
assignees: ["ShaanveerS"]
participants: ["mimowo", "ShaanveerS", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10606]
reactions: 0
comments: 9
---

# Issue #4886: Add a verify step to confirm alpha-enabled manifests can generate

## Description

**What would you like to be added**:

Some verification step that the alpha-enabled manifests generate.

**Why is this needed**:

This was discovered late during the release process when attempting to generate the release artifacts. See https://github.com/kubernetes-sigs/kueue/pull/4885 for more details.

## Timeline

- 2025-04-07T12:27:22Z · @mimowo labels: added `kind/feature`

### 2025-04-07T12:27:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-2783166741)

cc @tenzen-y @mbobrovskyi @mszadkow

- 2025-04-07T12:27:51Z · @mimowo referenced in PR [#4885](https://github.com/kubernetes-sigs/kueue/pull/4885)
- 2025-07-06T13:00:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3041447107)
- 2025-07-06T13:00:46Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-08T15:06:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3049328898)

/remove-lifecycle stale

- 2025-07-08T15:06:51Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-06T15:46:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3372402620)
- 2025-10-06T15:46:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-06T15:59:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3372473997)

/remove-lifecycle stale

- 2025-10-06T16:00:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-04T16:12:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3708215387)
- 2026-01-04T16:12:13Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-03T16:20:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3842291545)
- 2026-02-03T16:20:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-02-03T16:45:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-3842430121)

/remove-lifecycle rotten

- 2026-02-03T16:45:45Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-04-20T07:18:55Z · @ShaanveerS commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4886#issuecomment-4278598680)

/assign

- 2026-04-20T07:18:57Z · @k8s-ci-robot assigned @ShaanveerS
- 2026-04-20T09:26:35Z · @ShaanveerS referenced in PR [#10606](https://github.com/kubernetes-sigs/kueue/pull/10606)
- 2026-04-20T11:49:54Z · @k8s-ci-robot closed this (completed)
- 2026-04-27T09:10:06Z · @ShaanveerS referenced in kubernetes/org issue [#6326](https://github.com/kubernetes/org/issues/6326)
