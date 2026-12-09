---
kind: issue
number: 5331
title: "[Dashboard] kueueViz backend should have unit tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/5331"
state: closed
state_reason: not_planned
author: "kannon92"
author_association: MEMBER
created: 2025-05-23T16:33:55Z
updated: 2025-10-20T17:59:00Z
closed: 2025-10-20T17:58:59Z
labels: ["kind/feature", "lifecycle/rotten", "area/dashboard"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #5331: [Dashboard] kueueViz backend should have unit tests

## Description

**What would you like to be added**:

kueueViz backend has very little unit testing.

The project is mostly grab API using dynamic client. It would be worth mocking that out and unit testing the logic.

**Why is this needed**:

Unit test coverage is important.

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-23T16:33:56Z · @kannon92 labels: added `kind/feature`

### 2025-05-23T16:35:43Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5331#issuecomment-2905055765)

/kind dashboard

- 2025-05-23T16:35:45Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-08-03T17:53:12Z · @kannon92 referenced in issue [#6383](https://github.com/kubernetes-sigs/kueue/issues/6383)
- 2025-08-21T17:26:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5331#issuecomment-3211496014)
- 2025-08-21T17:27:00Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-20T17:38:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5331#issuecomment-3315132217)
- 2025-09-20T17:38:52Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-10-20T17:58:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5331#issuecomment-3423168555)
- 2025-10-20T17:58:59Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5331#issuecomment-3423168855)
- 2025-10-20T17:58:59Z · @k8s-ci-robot closed this (not_planned)
