---
kind: issue
number: 8965
title: "Add label filters for TAS e2e tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/8965"
state: closed
state_reason: not_planned
author: "j-skiba"
author_association: MEMBER
created: 2026-02-03T14:55:47Z
updated: 2026-11-17T09:07:00Z
closed: 2026-10-17T10:53:58Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["laxmi-333"]
participants: ["j-skiba", "laxmi-333"]
mentioned: ["j-skiba"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 7
---

# Issue #8965: Add label filters for TAS e2e tests

## Description

**What would you like to be cleaned**:

It would be nice to have label filters for tas e2e tests like here - https://github.com/kubernetes-sigs/kueue/pull/8005 too. It takes a lot of time to setup the cluster for these tests.

**Why is this needed**:

Quicker cluster setup time when running specific suites of TAS e2e tests

## Timeline

- 2026-02-03T14:55:48Z · @j-skiba labels: added `kind/cleanup`

### 2026-03-14T11:03:47Z · @laxmi-333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-4060287559)

Hi @j-skiba, I would like to work on this issue.

### 2026-03-14T11:07:10Z · @laxmi-333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-4060291542)

/assign

- 2026-03-14T11:07:13Z · @k8s-ci-robot assigned @laxmi-333
- 2026-03-26T16:42:28Z · @laxmi-333 referenced in PR [#10123](https://github.com/kubernetes-sigs/kueue/pull/10123)
- 2026-06-12T11:09:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-4690624078)
- 2026-06-12T11:09:20Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-07-12T11:40:30Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-4951038552)
- 2026-07-12T11:40:32Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-10-17T10:53:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-6233051519)
- 2026-10-17T10:53:58Z · @kubernetes-prow closed this (not_planned)
- 2026-10-17T10:53:59Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-6233052405)

### 2026-11-17T09:06:58Z · @laxmi-333 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8965#issuecomment-6943624581)

/remove-lifecycle rotten

- 2026-11-17T09:07:00Z · @kubernetes-prow labels: removed `lifecycle/rotten`
