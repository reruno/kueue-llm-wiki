---
kind: issue
number: 4549
title: "TAS: add test cases for multiple podsets to TestFindTopologyAssignment"
url: "https://github.com/kubernetes-sigs/kueue/issues/4549"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-11T07:41:24Z
updated: 2025-08-13T13:27:12Z
closed: 2025-08-13T13:27:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Horiodino"]
participants: ["Horiodino", "mimowo", "PBundyra"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4710]
reactions: 0
comments: 4
---

# Issue #4549: TAS: add test cases for multiple podsets to TestFindTopologyAssignment

## Description

**What would you like to be cleaned**:

Extend the tests in TestFindTopologyAssignment (in pkg/cache/tas_cache_test.go) with multiple pod sets.

**Why is this needed**:

To cover full logic of the exposed function `FindTopologyAssignment` at this level of tests. The case of multiple podsets is currently covered by scheduler_test.go, but it is a higher level test. 

This was discussed in the thread: https://github.com/kubernetes-sigs/kueue/pull/4200#discussion_r1950941580

## Timeline

- 2025-03-11T07:41:24Z · @mimowo labels: added `kind/cleanup`

### 2025-03-11T07:42:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4549#issuecomment-2713006729)

cc @tenzen-y @PBundyra

### 2025-03-17T12:33:20Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4549#issuecomment-2729326438)

/assign

- 2025-03-17T12:33:23Z · @k8s-ci-robot assigned @Horiodino
- 2025-03-20T11:36:33Z · @Horiodino referenced in PR [#4710](https://github.com/kubernetes-sigs/kueue/pull/4710)
- 2025-06-15T12:39:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4549#issuecomment-2973777840)
- 2025-06-15T12:39:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T13:35:57Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4549#issuecomment-2976691763)

/remove-lifecycle stale

- 2025-06-16T13:35:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-13T13:27:12Z · @k8s-ci-robot closed this (completed)
