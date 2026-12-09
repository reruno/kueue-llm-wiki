---
kind: issue
number: 8653
title: "Requeue relevant inadmissible workloads after a non-TAS workload finishes"
url: "https://github.com/kubernetes-sigs/kueue/issues/8653"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-01-19T09:50:57Z
updated: 2026-08-03T18:41:19Z
closed: 2026-08-03T18:41:19Z
labels: ["kind/bug", "priority/important-longterm"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["gabesaba", "mimowo", "sohankunkerkar"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8709]
reactions: 0
comments: 5
---

# Issue #8653: Requeue relevant inadmissible workloads after a non-TAS workload finishes

## Description

**What happened**:
After a non-TAS workload finishes, we don't trigger workloads to be moved from unscheduable queue. This can result in starvation of workload.

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
See integration tests defined in #8484. When QueueInadmissibleWorkloads is removed, the tests fail

**Anything else we need to know?**:
We decided not to fix in #8484 - see comments https://github.com/kubernetes-sigs/kueue/pull/8484#discussion_r2698841024 and https://github.com/kubernetes-sigs/kueue/pull/8484#discussion_r2698987153

**Environment**:
- Kueue version: 0.15.2

## Timeline

- 2026-01-19T09:50:58Z · @gabesaba labels: added `kind/bug`
- 2026-01-19T09:51:28Z · @gabesaba referenced in PR [#8484](https://github.com/kubernetes-sigs/kueue/pull/8484)

### 2026-01-19T16:24:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8653#issuecomment-3769199427)

/priority important-longterm

- 2026-01-19T16:24:15Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-20T20:53:58Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8653#issuecomment-3774897581)

/assign

- 2026-01-20T20:54:01Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-01-20T21:43:53Z · @sohankunkerkar referenced in PR [#8709](https://github.com/kubernetes-sigs/kueue/pull/8709)
- 2026-04-20T21:52:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8653#issuecomment-4284520673)
- 2026-04-20T21:52:37Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-20T22:07:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8653#issuecomment-4503030600)
- 2026-05-20T22:07:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-05-27T14:45:59Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8653#issuecomment-4555622236)

/remove-lifecycle rotten

- 2026-05-27T14:46:02Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-07-31T06:30:44Z · @amy referenced in issue [#13695](https://github.com/kubernetes-sigs/kueue/issues/13695)
- 2026-08-03T04:36:41Z · @amy referenced in issue [#13733](https://github.com/kubernetes-sigs/kueue/issues/13733)
- 2026-08-03T18:41:19Z · @kubernetes-prow closed this (completed)
