---
kind: issue
number: 6957
title: "TAS: support hotwap for LeaderWorkerSet (PodSet Group)"
url: "https://github.com/kubernetes-sigs/kueue/issues/6957"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-23T11:44:25Z
updated: 2026-10-29T21:01:39Z
closed: 2026-10-29T21:01:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["Narwhal-fish"]
participants: ["mimowo", "Narwhal-fish", "pajakd", "tenzen-y"]
mentioned: ["mimowo", "pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [17515]
reactions: 1
comments: 12
---

# Issue #6957: TAS: support hotwap for LeaderWorkerSet (PodSet Group)

## Description

**What happened**:

As we discussed in https://github.com/kubernetes-sigs/kueue/pull/6942#issuecomment-3323479054, the combination of TAS hotswap and LeaderWorkerSet (PodSet Group) probably doesn't work correctly.

**What you expected to happen**:

The TAS hotswap fully support every Topology representation mechanism including PodSet Group.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-09-23T11:44:26Z · @tenzen-y labels: added `kind/bug`
- 2025-09-23T11:44:51Z · @tenzen-y referenced in PR [#6942](https://github.com/kubernetes-sigs/kueue/pull/6942)

### 2025-09-23T11:45:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3323657227)

cc @pajakd @mimowo @PBundyra

### 2025-09-23T11:48:59Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3323668884)

The reason I think it is not supported is that in this call https://github.com/kubernetes-sigs/kueue/blob/b7cd74b0424928f1da26ae150abf1c0ca7e27902/pkg/cache/scheduler/tas_flavor_snapshot.go#L517C37-L517C59
we pass nil as the argument `leaderTasPodSetRequests`

### 2025-09-23T11:53:10Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3323682144)

And we don't have a mechanism to search for node replacement "in sync" for both leader and the workers that might have been co-located in the failed node.

### 2025-09-23T13:29:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3324032288)

> The reason I think it is not supported is that in this call https://github.com/kubernetes-sigs/kueue/blob/b7cd74b0424928f1da26ae150abf1c0ca7e27902/pkg/cache/scheduler/tas_flavor_snapshot.go#L517C37-L517C59
we pass nil as the argument leaderTasPodSetRequests

> And we don't have a mechanism to search for node replacement "in sync" for both leader and the workers that might have been co-located in the failed node.

Thank you for expanding that.
So, if we want to support this feature, we need to implement any mechanism to tas_flavor_snapthot, right? I guess that we might need to refactor data structure a bit to corresponding to leader and worker.

As your expectation, will it take a longer time to implement that?
If yes, we might need to mention the limitation for Hotswap and LeaderWorkerSet in documentations for v0.14.0 release.

- 2025-12-22T13:44:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3682143222)
- 2025-12-22T13:44:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-21T14:33:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3778452269)
- 2026-01-21T14:33:39Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-21T15:54:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-3779091800)

/remove-lifecycle rotten

- 2026-01-21T15:54:12Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-21T16:06:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-4290038764)
- 2026-04-21T16:06:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-21T16:11:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-4290070447)

/remove-lifecycle stale

- 2026-04-21T16:11:37Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-20T16:48:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-5024781443)
- 2026-07-20T16:48:54Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-18T00:29:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-6243730174)
- 2026-10-18T00:29:04Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-10-20T05:02:26Z · @Narwhal-fish commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6957#issuecomment-6283789356)

/remove-lifecycle rotten
/assign

- 2026-10-20T05:02:29Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-10-20T05:02:29Z · @kubernetes-prow assigned @Narwhal-fish
- 2026-10-20T19:49:15Z · @Narwhal-fish referenced in PR [#17515](https://github.com/kubernetes-sigs/kueue/pull/17515)
- 2026-10-29T21:01:39Z · @kubernetes-prow closed this (completed)
