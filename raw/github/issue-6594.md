---
kind: issue
number: 6594
title: "Augument Kueue scheduling logs to validate guarantee violations"
url: "https://github.com/kubernetes-sigs/kueue/issues/6594"
state: closed
state_reason: not_planned
author: amy
author_association: MEMBER
created: 2025-08-15T23:51:59Z
updated: 2026-01-23T17:39:44Z
closed: 2026-01-23T17:39:44Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "tenzen-y"]
mentioned: ["amy"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #6594: Augument Kueue scheduling logs to validate guarantee violations

## Description

**What would you like to be cleaned**:
This is definitely a broad issue that needs to be broken down. More generally, we need better logging to understand whats happening during Kueue scheduling and to catch bugs related to guarantee violations. Creating this issue for tracking.

**Why is this needed**:
We probably have issues with fairsharing scheduling but its hard to validate. More generally, as we incorporate things like hierarchical fairsharing, TAS, admission fairsharing, etc its even more important to understand exactly what decisions are being made in the scheduling logic. While repro via testing is useful, we should also be able to catch it via walking through logs.

For instance, taking a look at this issue: https://github.com/kubernetes-sigs/kueue/issues/6577
Its difficult to reason about whats happening to cause the issue.

## Timeline

- 2025-08-15T23:52:01Z · @amy labels: added `kind/cleanup`

### 2025-08-26T16:01:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6594#issuecomment-3224811073)

@amy Was this satisfied by https://github.com/kubernetes-sigs/kueue/pull/6656?

### 2025-08-26T16:21:00Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6594#issuecomment-3224883983)

I think its a broader issue I should break up / be more specific about. I don't mind closing this until I come up with something more specific.

- 2025-11-24T16:46:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6594#issuecomment-3571756039)
- 2025-11-24T16:46:22Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-24T17:07:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6594#issuecomment-3690258595)
- 2025-12-24T17:07:11Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-23T17:39:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/6594#issuecomment-3791450385)
- 2026-01-23T17:39:44Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/6594#issuecomment-3791450748)
- 2026-01-23T17:39:44Z · @k8s-ci-robot closed this (not_planned)
