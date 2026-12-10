---
kind: issue
number: 5322
title: "[TAS] Investigate if `domain.id` for type `leafDomain` can have the full path to the root instead of hostname only"
url: "https://github.com/kubernetes-sigs/kueue/issues/5322"
state: open
author: "PBundyra"
author_association: MEMBER
created: 2025-05-23T12:00:16Z
updated: 2026-12-10T11:09:56Z
closed: null
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gabesaba", "PBundyra", "tenzen-y", "tomsen02"]
mentioned: ["gabesaba", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #5322: [TAS] Investigate if `domain.id` for type `leafDomain` can have the full path to the root instead of hostname only

## Description

**What would you like to be cleaned**:
If the lowest level of topology is node's hostname we have a special logic that changes leaf's domain.id into hostname instead of full path to the root like for other domains https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/tas_flavor_snapshot.go#L147-L149

Investigate if this is indeed needed, or could be cleaned-up so we have more consistency

If cleaned-up add util function that `HasPrefix` that takes two `TopologyDomainID` as input and use it `belongsToRequiredDomain` function
**Why is this needed**:

## Timeline

- 2025-05-23T12:00:18Z · @PBundyra labels: added `kind/cleanup`

### 2025-05-23T12:00:28Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-2904195285)

cc @mimowo @gabesaba

- 2025-05-23T12:01:04Z · @PBundyra referenced in PR [#5287](https://github.com/kubernetes-sigs/kueue/pull/5287)

### 2025-05-23T14:36:27Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-2904642434)

I support this

- 2025-08-21T15:26:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-3211100263)
- 2025-08-21T15:26:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-21T15:29:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-3211107346)

+1

/remove-lifecycle stale

- 2025-08-21T15:29:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-19T15:55:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-3553460742)
- 2025-11-19T15:55:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-19T16:11:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-3675633332)
- 2025-12-19T16:11:37Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-12-22T12:34:02Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-3681926356)

/remove-lifecycle rotten

- 2025-12-22T12:34:04Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-03-22T13:28:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-4106261368)
- 2026-03-22T13:28:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-21T14:05:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-4289165706)
- 2026-04-21T14:05:40Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-23T02:40:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-4301383393)

/remove-lifecycle rotten

- 2026-04-23T02:40:32Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-08-12T10:00:23Z · @tomsen02 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-5265209738)

I found a correctness case on current main while investigating this issue.

During TAS node replacement, `belongsToRequiredDomain` uses a raw string-prefix comparison. When the required domain is `b1,rack-a`, a sibling leaf such as `b1,rack-ab,x3` is incorrectly accepted. This can move a replacement Pod outside the required rack.

I have a regression test that fails without a component-boundary-aware comparison and passes with a `TopologyDomainID` `HasPrefix` helper.

I would like to work on this focused comparison fix and its tests. I do not plan to change the representation of all leaf domain IDs in the same PR.

AI disclosure: I used an AI coding assistant to help trace the code path and develop the reproduction, and I verified the behavior and tests locally.

- 2026-08-12T10:04:55Z · @tomsen02 referenced in PR [#14292](https://github.com/kubernetes-sigs/kueue/pull/14292)
- 2026-11-10T10:08:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-6764603283)
- 2026-11-10T10:08:51Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-12-10T11:09:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5322#issuecomment-7584004542)
- 2026-12-10T11:09:55Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
