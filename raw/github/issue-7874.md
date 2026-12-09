---
kind: issue
number: 7874
title: "Document the fair sharing scheduling and preemption algorithm for hierarchical cohorts"
url: "https://github.com/kubernetes-sigs/kueue/issues/7874"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-25T10:13:19Z
updated: 2026-11-30T08:55:09Z
closed: 2026-11-30T08:55:09Z
labels: ["priority/important-longterm", "kind/documentation"]
milestone: null
assignees: ["YevheniiOrlovEngineering"]
participants: ["mimowo", "monabil08", "tenzen-y", "YevheniiOrlovEngineering"]
mentioned: ["amy", "mimowo", "mwysokin", "pajakd", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [18655]
reactions: 2
comments: 8
---

# Issue #7874: Document the fair sharing scheduling and preemption algorithm for hierarchical cohorts

## Description

I would like to document the non-trivial algorithms for hierarchical cohorts in the context of fair sharing:
- the scheduling tournament approach https://github.com/kubernetes-sigs/kueue/blob/cc8ac4b53ce740271a7c374692e7209db1b86886/pkg/scheduler/fair_sharing_iterator.go
- the preemption alomst LCA-based approach: https://github.com/kubernetes-sigs/kueue/blob/cc8ac4b53ce740271a7c374692e7209db1b86886/pkg/scheduler/preemption/fairsharing/ordering.go

## Timeline

### 2025-11-25T10:13:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-3574852271)

/kind documentation
cc @pajakd @tenzen-y @amy @mwysokin

- 2025-11-25T10:13:43Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-12-19T09:53:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-3674354836)

/priority important-longterm

- 2025-12-19T09:53:44Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-01-18T13:19:30Z · @monabil08 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-3765285178)

@mimowo can I take a stab at this one? As I was just working on setting up kueue and hit the limitation

- 2026-04-18T14:19:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-4273876173)
- 2026-04-18T14:19:55Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-20T05:47:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-4278171998)

/remove-lifecycle stale

- 2026-04-20T05:47:16Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-19T06:15:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-5014672094)
- 2026-07-19T06:15:50Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T21:28:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-6241364012)
- 2026-10-17T21:28:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-11-11T17:33:56Z · @YevheniiOrlovEngineering commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7874#issuecomment-6802807878)

/assign
/remove-lifecycle rotten

- 2026-11-11T17:33:59Z · @kubernetes-prow assigned @YevheniiOrlovEngineering
- 2026-11-11T17:33:59Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-11-12T09:33:03Z · @YevheniiOrlovEngineering referenced in PR [#18655](https://github.com/kubernetes-sigs/kueue/pull/18655)
- 2026-11-30T08:55:10Z · @kubernetes-prow closed this (completed)
- 2026-12-05T11:37:05Z · @YevheniiOrlovEngineering referenced in kubernetes/org issue [#6879](https://github.com/kubernetes/org/issues/6879)
