---
kind: issue
number: 6911
title: "TAS: drop using the \"tas\" label in indexer"
url: "https://github.com/kubernetes-sigs/kueue/issues/6911"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-18T12:41:50Z
updated: 2026-01-27T12:49:53Z
closed: 2026-01-27T12:49:53Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "PBundyra"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8770]
reactions: 1
comments: 5
---

# Issue #6911: TAS: drop using the "tas" label in indexer

## Description

**What would you like to be cleaned**:

Drop this code: https://github.com/kubernetes-sigs/kueue/pull/6895/files#diff-0a6000cd4794821c10f043f050933b9525918a74538f347966e63ca8ee8a0082R41-R43 
in TAS indexer. 

This code was added to make sure there is no disruptions when upgrading Kueue 0.13 to 0.14. Otherwise TAS workloads which were running in the implicit mode could be treated as non-TAS.

For the newly created workloads now TAS in the implicit mode will inject the "unconstrained" annotation which is used by the indexer to determine if TAS pod or not.

This is needed only in the migration phase. Once all workloads are created with Kueue 0.14+ we can drop it. I think we can drop it in 0.16.

**Why is this needed**:

To cleanup migration code.

## Timeline

- 2025-09-18T12:41:51Z · @mimowo labels: added `kind/cleanup`

### 2025-09-18T12:41:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6911#issuecomment-3307246260)

cc @tenzen-y @PBundyra

- 2025-09-18T12:42:11Z · @mimowo referenced in PR [#6895](https://github.com/kubernetes-sigs/kueue/pull/6895)
- 2025-09-20T19:20:04Z · @alex-petrov-vt referenced in PR [#6930](https://github.com/kubernetes-sigs/kueue/pull/6930)

### 2025-09-22T02:48:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6911#issuecomment-3316585933)

> This is needed only in the migration phase. Once all workloads are created with Kueue 0.14+ we can drop it. I think we can drop it in 0.16.

Are you saying that we can only do this issue in 0.16?

### 2025-09-22T07:42:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6911#issuecomment-3317390170)

> Are you saying that we can only do this issue in 0.16?

Yes, at least 0.16.

- 2025-12-21T08:32:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6911#issuecomment-3678592593)
- 2025-12-21T08:32:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-22T12:34:48Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6911#issuecomment-3681928551)

/remove-lifecycle stale

- 2025-12-22T12:34:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-23T19:05:11Z · @tenzen-y referenced in PR [#8770](https://github.com/kubernetes-sigs/kueue/pull/8770)
- 2026-01-27T12:49:54Z · @k8s-ci-robot closed this (completed)
