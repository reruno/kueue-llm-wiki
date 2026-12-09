---
kind: issue
number: 5516
title: "Consolidate kueueviz backend Go module to root one"
url: "https://github.com/kubernetes-sigs/kueue/issues/5516"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-05T11:06:28Z
updated: 2026-06-07T05:49:52Z
closed: 2026-06-07T05:49:51Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #5516: Consolidate kueueviz backend Go module to root one

## Description

**What would you like to be cleaned**:

I would like to consolidate kueueviz backend Go module (https://github.com/kubernetes-sigs/kueue/blob/main/cmd/kueueviz/backend/go.mod) into the root one (https://github.com/kubernetes-sigs/kueue/blob/main/go.mod).

**Why is this needed**:

Historically, kueueviz started as an experimental project. So, we have dedicated Go module separate from the root one. However, it was promoted to non-experimental project recently.

So we should consolidate it to the root one to enforce the same library version across all components.

xref: https://github.com/kubernetes-sigs/kueue/pull/5242#discussion_r2126353917

## Timeline

- 2025-06-05T11:06:29Z · @tenzen-y labels: added `kind/cleanup`

### 2025-06-05T11:06:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-2943750100)

cc @mimowo

- 2025-06-05T11:06:58Z · @tenzen-y referenced in PR [#5242](https://github.com/kubernetes-sigs/kueue/pull/5242)

### 2025-06-05T11:14:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-2943775944)

is this a well established practice in projects?

when someone wants to import kueue as a dependency at compile time, and does not use KueueViz, does it mean importing a bigger blob of dependencies?

Maybe, we should consider then exposing kueue API package separately, similarly as k8s exposes k8s-api.

- 2025-06-09T11:20:15Z · @tenzen-y changed the title from "Consolidated kueueviz backend Go module to root one"

### 2025-06-09T11:25:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-2955511385)

> is this a well established practice in projects?
> 
> when someone wants to import kueue as a dependency at compile time, and does not use KueueViz, does it mean importing a bigger blob of dependencies?
> 
> Maybe, we should consider then exposing kueue API package separately, similarly as k8s exposes k8s-api.

That makes sense. I can support the idea.
However, I would like to handle it as a separate one since that's a downstream issue.

The current problem for this issue is double management dependencies version between the root module and kueueviz. 
Actually we have kube related libraries in 2 places (`go.mod` and `cmd/kueueviz/backend/go.mod)`)

- 2025-09-07T12:24:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-3263738507)
- 2025-09-07T12:24:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-07T13:55:47Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-3263794750)

/remove-lifecycle stale

- 2025-09-07T13:55:49Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-06T14:43:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-3620492233)
- 2025-12-06T14:43:31Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-05T15:24:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-3710881685)
- 2026-01-05T15:24:14Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-08T03:52:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-3721764548)

/remove-lifecycle rotten

- 2026-01-08T03:52:13Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-08T03:58:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-4203714832)
- 2026-04-08T03:58:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-08T04:55:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-4403459417)
- 2026-05-08T04:55:45Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-07T05:49:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-4641576919)
- 2026-06-07T05:49:51Z · @k8s-ci-robot closed this (not_planned)
- 2026-06-07T05:49:52Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5516#issuecomment-4641577059)
