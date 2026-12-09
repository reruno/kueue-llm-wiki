---
kind: issue
number: 4115
title: "Create an integration test for AdmissionRequest creation error."
url: "https://github.com/kubernetes-sigs/kueue/issues/4115"
state: closed
state_reason: not_planned
author: mbobrovskyi
author_association: MEMBER
created: 2025-01-31T14:51:55Z
updated: 2026-03-28T07:41:00Z
closed: 2026-03-28T07:40:59Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 10
---

# Issue #4115: Create an integration test for AdmissionRequest creation error.

## Description

**What would you like to be cleaned**:
As follow-up for https://github.com/kubernetes-sigs/kueue/pull/4114#issuecomment-2627162596 I would like to create an integration level test for AdmissionRequest creation error.

**Why is this needed**:
We are currently testing it with unit tests only. To ensure that the error handling for AdmissionRequest creation works perfectly fine it would be great to have integration level test.

## Timeline

- 2025-01-31T14:51:55Z · @mbobrovskyi labels: added `kind/cleanup`
- 2025-01-31T15:03:05Z · @mbobrovskyi referenced in PR [#4114](https://github.com/kubernetes-sigs/kueue/pull/4114)
- 2025-05-01T15:41:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-2845095400)
- 2025-05-01T15:41:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-01T18:12:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-2845395717)

/remove-lifecycle stale

- 2025-05-01T18:12:05Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-30T18:23:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-3137398290)
- 2025-07-30T18:23:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-30T18:28:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-3137415444)

/remove-lifecycle stale

- 2025-07-30T18:28:36Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-10-28T19:10:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-3458079960)
- 2025-10-28T19:10:04Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-29T06:29:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-3460038527)

/remove-lifecycle stale

- 2025-10-29T06:29:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-27T06:47:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-3803414003)
- 2026-01-27T06:47:44Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-02-26T07:04:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-3964543038)
- 2026-02-26T07:04:02Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-03-28T07:40:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-4147543135)
- 2026-03-28T07:40:59Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-28T07:41:00Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4115#issuecomment-4147543262)
