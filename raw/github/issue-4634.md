---
kind: issue
number: 4634
title: "TAS: add perf test for scheduling with TAS"
url: "https://github.com/kubernetes-sigs/kueue/issues/4634"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-03-17T08:24:14Z
updated: 2026-02-04T22:04:33Z
closed: 2026-02-04T22:04:33Z
labels: ["kind/feature"]
milestone: null
assignees: ["ASverdlov"]
participants: ["ASverdlov", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8917]
reactions: 1
comments: 10
---

# Issue #4634: TAS: add perf test for scheduling with TAS

## Description

**What would you like to be added**:

A performance test for scheduling. 

It could be a folder in separate `test/performance/tas` next to `test/performance/scheduler` with a dedicated CI job.

One approach is to make it analogous to https://github.com/kubernetes-sigs/kueue/tree/main/test/performance/scheduler. The difference is that it will need to have nodes grouped into topology. I would like to have 3 levels: nodes, racks, blocks.

The number of each domains is parametrized, eg. 2 blocks, each block has 10 racks, each rack is 64 nodes. This gives 64*10*2=1280 nodes by default. However, the parameters can be yet tuned and discussed as we see the running times.

**Why is this needed**:

To collect data about performance of TAS. This can drive decisions about future performance improvements.

This was suggested in https://github.com/kubernetes-sigs/kueue/pull/4591#discussion_r1998155126

## Timeline

- 2025-03-17T08:24:14Z · @mimowo labels: added `kind/feature`

### 2025-03-17T08:24:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-2728560425)

cc @tenzen-y @PBundyra

- 2025-03-17T08:25:10Z · @mimowo referenced in PR [#4591](https://github.com/kubernetes-sigs/kueue/pull/4591)

### 2025-03-17T09:03:59Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-2728674219)

I like this a lot. Maybe we could also assigns workloads randomly to the nodes, to test some of the functionalities? Ideally, workloads sizes should be selected based on some configurable distribution, to favor both very small and hero jobs

- 2025-03-17T09:24:11Z · @mimowo referenced in PR [#4636](https://github.com/kubernetes-sigs/kueue/pull/4636)
- 2025-06-15T09:39:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-2973620376)
- 2025-06-15T09:39:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-16T13:35:22Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-2976689579)

/remove-lifecycle stale

- 2025-06-16T13:35:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-14T14:25:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-3289588955)
- 2025-09-14T14:25:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-15T02:03:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-3290225000)

/remove-lifecycle stale

- 2025-09-15T02:03:28Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-14T02:14:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-3650067118)
- 2025-12-14T02:14:11Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-16T08:42:47Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-3659420562)

/remove-lifecycle-stale

### 2026-01-13T17:00:14Z · @ASverdlov commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-3745420506)

/remove-lifecycle stale

- 2026-01-13T17:00:17Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-01-13T17:03:49Z · @ASverdlov commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4634#issuecomment-3745437044)

I'd like to work on this
/assign

Maybe we can extend the `test/performance/scheduler` to handle TAS test cases as well? Otherwise, seems like there'll be lots of code duplication.

Let me try to come up with something working, and we can iterate from there.

- 2026-01-13T17:03:52Z · @k8s-ci-robot assigned @ASverdlov
- 2026-01-30T16:52:05Z · @ASverdlov referenced in PR [#8917](https://github.com/kubernetes-sigs/kueue/pull/8917)
- 2026-02-04T22:04:33Z · @k8s-ci-robot closed this (completed)
