---
kind: issue
number: 4255
title: "[TAS] Remove the TASProfileMostFreeCapacity FG or replace with API configuration"
url: "https://github.com/kubernetes-sigs/kueue/issues/4255"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-02-13T16:46:49Z
updated: 2026-01-29T15:14:21Z
closed: 2026-01-29T15:14:05Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 8
---

# Issue #4255: [TAS] Remove the TASProfileMostFreeCapacity FG or replace with API configuration

## Description

**What would you like to be added**:
Since we introduced `BestFit` algorithm to TAS, we decided to deprecate `MostFreeCapacity`/`LeastFreeCapacity' algorithms, see (KEP)[https://github.com/kubernetes-sigs/kueue/pull/4542/files]
This involves:
- removing deprecated feature gates,
- cleaning up unit tests in `tas_cache_test.go`
- cleaning up `tas_flavor_snapshot.go`

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-13T16:46:49Z · @PBundyra labels: added `kind/feature`
- 2025-05-14T17:32:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-2881016577)
- 2025-05-14T17:32:26Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-15T10:53:34Z · @PBundyra changed the title from "[TAS] Remove `LeastAllocatedTAS` feature gate"

### 2025-05-15T10:55:32Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-2883402149)

/remove-lifecycle stale

- 2025-05-15T10:55:34Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-07-28T09:49:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-3126436461)

/retitle [TAS] Remove the TASProfileMostFreeCapacity FG or replace with API configuration

Since the mode MostFreeCapacity is gone anyway in 0.13: https://github.com/kubernetes-sigs/kueue/pull/5536

- 2025-07-28T09:49:27Z · @k8s-ci-robot changed the title from "[TAS] Remove `MostFreeCapacity`/`LeastFreeCapacity` algorithms"
- 2025-10-26T09:50:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-3448294091)
- 2025-10-26T09:50:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-26T11:05:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-3448423290)

/remove-lifecycle stale

- 2025-10-26T11:05:31Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-24T11:16:39Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-3794485627)
- 2026-01-24T11:16:42Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-29T15:14:00Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-3818324854)

/close
Lets handle as part of https://github.com/kubernetes-sigs/kueue/issues/8855

- 2026-01-29T15:14:05Z · @k8s-ci-robot closed this (completed)
- 2026-01-29T15:14:06Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4255#issuecomment-3818325365)
