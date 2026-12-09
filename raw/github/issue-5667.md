---
kind: issue
number: 5667
title: "kueueviz supports Hierarchical Cohorts"
url: "https://github.com/kubernetes-sigs/kueue/issues/5667"
state: closed
state_reason: completed
author: "utam0k"
author_association: MEMBER
created: 2025-06-17T06:25:55Z
updated: 2026-03-09T20:05:15Z
closed: 2026-03-09T20:05:15Z
labels: ["area/dashboard"]
milestone: null
assignees: ["utam0k", "samzong"]
participants: ["akram", "mimowo", "samzong", "tenzen-y", "utam0k"]
mentioned: ["akram", "kannon92", "mimowo", "utam0k"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9725]
reactions: 2
comments: 11
---

# Issue #5667: kueueviz supports Hierarchical Cohorts

## Description

Kueueviz shows cohorts, but it's flat. It'd be better to show the hierarchy. If it'll need the design docs, please tell me 🙏

## Timeline

### 2025-06-17T06:26:28Z · @utam0k commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-2979099241)

/cc @mimowo

### 2025-06-17T06:45:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-2979139558)

cc @akram @kannon92 wdyt? 

I think maybe we don't need full design,  but some quick mockups would be helpful for discussion

### 2025-06-17T06:51:18Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-2979152279)

@utam0k that would be a great addition especially now that `CohortTree` is a feature. A quick mockup would be enough to start the discussion, agreed 👍🏼

### 2025-06-17T06:55:15Z · @utam0k commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-2979161029)

/assign

- 2025-06-17T06:55:17Z · @k8s-ci-robot assigned @utam0k

### 2025-06-20T08:07:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-2990203718)

/kind dashboard

- 2025-06-20T08:07:21Z · @k8s-ci-robot labels: added `area/dashboard`
- 2025-08-02T15:24:10Z · @kannon92 referenced in issue [#6346](https://github.com/kubernetes-sigs/kueue/issues/6346)
- 2025-09-18T08:53:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-3306341883)
- 2025-09-18T08:53:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-18T09:01:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-3306367843)

/remove-lifecycle stale

- 2025-09-18T09:01:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-17T09:40:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-3664514671)
- 2025-12-17T09:40:10Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-17T09:46:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-3664538281)

/remove-lifecycle stale

- 2025-12-17T09:46:17Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-03-06T15:53:41Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-4012545701)

/assign I can take it.

### 2026-03-06T15:55:04Z · @samzong commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5667#issuecomment-4012552985)

/assign

- 2026-03-06T15:55:07Z · @k8s-ci-robot assigned @samzong
- 2026-03-06T18:25:48Z · @samzong referenced in PR [#9725](https://github.com/kubernetes-sigs/kueue/pull/9725)
- 2026-03-09T20:05:15Z · @k8s-ci-robot closed this (completed)
