---
kind: issue
number: 6006
title: "Controller pods reediness check succeed while there is no leader"
url: "https://github.com/kubernetes-sigs/kueue/issues/6006"
state: closed
state_reason: not_planned
author: gbenhaim
author_association: NONE
created: 2025-07-17T07:26:04Z
updated: 2026-06-12T18:09:25Z
closed: 2026-06-12T18:09:24Z
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gbenhaim", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #6006: Controller pods reediness check succeed while there is no leader

## Description

Not sure if it's a bug, just wanted to hear other people opinions.

**What happened**:

When leader election is enabled, as long as the controllers haven't decided on a leader, resource are not being reconciled. 

**What you expected to happen**:

On one hand, controllers are eventually consistent and delays in reconciling resources are expected.
On the other hand, if for some reason the controllers can't agree on a leader because of  a bug (and it's not something that will get resolved in a timely manner), it is valid to consider the controller as not ready.

**How to reproduce it (as minimally and precisely as possible)**:

Deploy the kueue controller with leader election enabled with high values for `LeaseDuration`, `RenewDeadline`, `RetryPeriod`, such as:

```go
LeaseDuration: v1.Duration{Duration: 137 * time.Second},
RenewDeadline: v1.Duration{Duration: 107 * time.Second},
RetryPeriod:   v1.Duration{Duration: 26 * time.Second},
```
* Those high values are required for gracefully handle API unavailability for at most minute, something that can happen in large cluster while ETCD is performing fragmentation.

## Timeline

- 2025-07-17T07:26:06Z · @gbenhaim labels: added `kind/bug`

### 2025-07-17T07:26:18Z · @gbenhaim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-3082920910)

cc @kannon92

- 2025-07-17T07:26:40Z · @gbenhaim referenced in openshift/kueue-operator PR [#441](https://github.com/openshift/kueue-operator/pull/441)

### 2025-07-17T11:41:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-3083736697)

ref: https://github.com/openshift/kueue-operator/pull/441#discussion_r2207285597

- 2025-10-15T12:03:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-3406066030)
- 2025-10-15T12:03:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-15T13:04:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-3406357545)

/remove-lifecycle stale

- 2025-10-15T13:04:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-13T14:01:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-3744501223)
- 2026-01-13T14:01:45Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-13T16:55:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-3745393698)

/remove-lifecycle stale

- 2026-01-13T16:55:06Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-13T17:09:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-4238247393)
- 2026-04-13T17:09:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-13T17:19:17Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-4443566765)
- 2026-05-13T17:19:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-12T18:09:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-4693992459)
- 2026-06-12T18:09:24Z · @k8s-ci-robot closed this (not_planned)
- 2026-06-12T18:09:25Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6006#issuecomment-4693993130)
