---
kind: issue
number: 162
title: "Do workload.NewInfo once when inserting updating"
url: "https://github.com/kubernetes-sigs/kueue/issues/162"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-29T18:37:55Z
updated: 2022-08-08T03:47:04Z
closed: 2022-08-08T03:46:18Z
labels: ["good first issue", "help wanted", "lifecycle/stale", "kind/cleanup"]
milestone: null
assignees: ["nayihz"]
participants: ["ahg-g", "alculquicondor", "denkensk", "kerthcet", "nayihz"]
mentioned: ["denkensk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #162: Do workload.NewInfo once when inserting updating

## Description

**What would you like to be cleaned**:

When we are inserting into Queues and ClusterQueues, we are calling `NewInfo` twice (once for Queue and once for ClusterQueue), which is wasteful.

Maybe we can call `NewInfo` in the manager and always insert `workload.Info` objects in the Queue and ClusterQueue.

Unless we want to store other information, such as last scheduling attempt? cc @denkensk
Then we need a better solution

**Why is this needed**:

The peformance of the event handlers is key to keep the cache up to date.

## Timeline

- 2022-03-29T18:37:56Z · @alculquicondor labels: added `kind/cleanup`

### 2022-03-30T07:08:14Z · @denkensk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1082708176)

I also found that we repeatedly call `NewInfo` in `ClusterQueue` and `Queue` when `addOrUpdateWorkload`.  :)

> Unless we want to store other information, such as last scheduling attempt

Yes. will add last scheduling attempt timestamp. Can you provide a function to sync some old info to the new workload info if we want to call `NewInfo` in manager ？like check if exist and partly deep copy?

### 2022-03-30T13:56:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1083173120)

We could add some "recalculate" method in Info that doesn't touch queueing data

### 2022-05-04T04:59:46Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1116930073)

/good-first-issue
/help

- 2022-05-04T04:59:47Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any co… · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1116930086)
- 2022-05-04T04:59:48Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`
- 2022-05-04T14:05:57Z · @alculquicondor referenced in issue [#231](https://github.com/kubernetes-sigs/kueue/issues/231)
- 2022-05-05T18:14:14Z · @alculquicondor referenced in PR [#245](https://github.com/kubernetes-sigs/kueue/pull/245)

### 2022-05-10T03:31:59Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1121847947)

I would like to work on it.
/assign

- 2022-05-10T03:32:00Z · @k8s-ci-robot assigned @nayihz
- 2022-05-10T14:03:41Z · @nayihz referenced in PR [#257](https://github.com/kubernetes-sigs/kueue/pull/257)
- 2022-08-08T03:41:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1207627457)
- 2022-08-08T03:41:10Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-08-08T03:46:09Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1207629356)

/close

- 2022-08-08T03:46:18Z · @k8s-ci-robot closed this (completed)
- 2022-08-08T03:46:19Z · @k8s-ci-robot (bot): @kerthcet: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1207629432)

### 2022-08-08T03:47:03Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/162#issuecomment-1207629692)

As we merged https://github.com/kubernetes-sigs/kueue/pull/257.
