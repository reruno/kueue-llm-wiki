---
kind: issue
number: 8571
title: "Remove Pod finalizer (`kueue.x-k8s.io/managed`) cleanup processes in v0.20.0"
url: "https://github.com/kubernetes-sigs/kueue/issues/8571"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-13T18:07:31Z
updated: 2026-08-18T12:37:10Z
closed: 2026-08-18T12:37:10Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13316]
reactions: 1
comments: 10
---

# Issue #8571: Remove Pod finalizer (`kueue.x-k8s.io/managed`) cleanup processes in v0.20.0

## Description

**What would you like to be cleaned**:
We would like to remove Pod finalizer (`kueue.x-k8s.io/managed`) cleanup mechanism in the following parts:

- https://github.com/kubernetes-sigs/kueue/blob/d57032b4987a61b06f1c90eed36de4ed2919a66a/pkg/controller/jobs/leaderworkerset/leaderworkerset_pod_reconciler.go#L86-L100
- https://github.com/kubernetes-sigs/kueue/blob/d57032b4987a61b06f1c90eed36de4ed2919a66a/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L135-L139

**Why is this needed**:
Kueue no longer add finalizer to Pod after https://github.com/kubernetes-sigs/kueue/pull/8530, but we left such mechanism for better migration period.

## Timeline

- 2026-01-13T18:07:32Z · @tenzen-y labels: added `kind/cleanup`

### 2026-01-13T18:07:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-3745695011)

cc @mbobrovskyi @mimowo

- 2026-01-13T18:08:04Z · @tenzen-y referenced in PR [#8530](https://github.com/kubernetes-sigs/kueue/pull/8530)

### 2026-01-13T18:16:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-3745727242)

For safety we may need not be able to remove the code in 0.18 because serving workloads are expected to be long running. So, some users may expect the old LWS pods to be running for a couple of Kueue upgrades. So, I think for 0.18 we may revisit two options:
1. wait 2x more time until 0.20
2. modify the code to unconditionally remove the finalizers, and drop in 0.20

wdyt?

### 2026-01-13T18:23:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-3745753824)

> modify the code to unconditionally remove the finalizers, and drop in 0.20

I'm fine with this automated approach only if there are no disruptions when kueue removes finalizers from running Pods.

Basically, postponing deletion to v0.20 sounds better to me.

### 2026-01-13T18:35:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-3745797928)

Ok lets update the commentary in the code. I think we can just say to drop the code and refer to the issue number in the TODO, so that we dont need to synchronize the version number.

### 2026-01-13T18:35:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-3745798006)

Ok lets update the commentary in the code. I think we can just say to drop the code and refer to the issue number in the TODO, so that we dont need to synchronize the version number.

- 2026-01-13T18:43:17Z · @mbobrovskyi referenced in PR [#8575](https://github.com/kubernetes-sigs/kueue/pull/8575)
- 2026-01-14T10:48:56Z · @mbobrovskyi referenced in PR [#8581](https://github.com/kubernetes-sigs/kueue/pull/8581)

### 2026-01-14T13:30:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-3749578909)

/priority important-longterm

- 2026-01-14T13:30:46Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-17T10:57:56Z · @tenzen-y changed the title from "Remove Pod finalizer (`kueue.x-k8s.io/managed`) cleanup processes in v0.18.0"
- 2026-04-17T11:03:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-4267460686)
- 2026-04-17T11:03:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-17T11:44:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-4267688914)

/remove-lifecycle stale

- 2026-04-17T11:44:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-16T12:10:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-4991655279)
- 2026-07-16T12:10:46Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-16T12:46:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8571#issuecomment-4992022217)

/remove-lifecycle stale

- 2026-07-16T12:46:55Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-07-22T07:50:03Z · @YQ-Wang referenced in PR [#13316](https://github.com/kubernetes-sigs/kueue/pull/13316)
- 2026-08-18T12:37:10Z · @kubernetes-prow closed this (completed)
