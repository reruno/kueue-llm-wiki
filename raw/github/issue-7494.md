---
kind: issue
number: 7494
title: "Better support for LeaderWorkerSet in Balanced TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/7494"
state: closed
state_reason: completed
author: pajakd
author_association: MEMBER
created: 2025-11-03T07:26:47Z
updated: 2026-05-18T13:06:01Z
closed: 2026-05-18T13:06:00Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: ["ShaanveerS"]
participants: ["mimowo", "pajakd", "ShaanveerS", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [11136]
reactions: 0
comments: 5
---

# Issue #7494: Better support for LeaderWorkerSet in Balanced TAS

## Description

**What would you like to be cleaned**:
In Balanced Placement algorithm in TAS, there is only basic support for LeaderWorkerSet. The threshold value calculation and pruning logic leaves space for leader on each node, which is suboptimal. 
https://github.com/kubernetes-sigs/kueue/pull/6851#discussion_r2481622745

Also, consider making the pruning reversible to enable fallback to BestFit at later stages of the Balanced algorithm.

**Why is this needed**:
It would result in more balanced placement for LWS.

## Timeline

- 2025-11-03T07:26:48Z · @pajakd labels: added `kind/cleanup`
- 2025-11-03T07:57:52Z · @pajakd referenced in PR [#6851](https://github.com/kubernetes-sigs/kueue/pull/6851)

### 2025-12-19T10:38:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7494#issuecomment-3674550405)

/priority important-longterm

- 2025-12-19T10:39:00Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T11:47:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7494#issuecomment-4089571224)
- 2026-03-19T11:47:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T12:16:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7494#issuecomment-4273622123)
- 2026-04-18T12:16:57Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T05:46:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7494#issuecomment-4278170356)

/remove-lifecycle rotten

- 2026-04-20T05:46:54Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-05-04T04:56:08Z · @ShaanveerS commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7494#issuecomment-4368365286)

/assign

- 2026-05-04T04:56:10Z · @k8s-ci-robot assigned @ShaanveerS
- 2026-05-05T09:05:46Z · @ShaanveerS referenced in PR [#10948](https://github.com/kubernetes-sigs/kueue/pull/10948)
- 2026-05-12T06:07:57Z · @ShaanveerS referenced in PR [#11136](https://github.com/kubernetes-sigs/kueue/pull/11136)
- 2026-05-18T13:06:01Z · @k8s-ci-robot closed this (completed)
