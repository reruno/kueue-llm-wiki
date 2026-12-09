---
kind: issue
number: 62
title: "Replace borrowing ceiling with weight"
url: "https://github.com/kubernetes-sigs/kueue/issues/62"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T16:34:19Z
updated: 2024-02-09T18:16:40Z
closed: 2024-02-09T18:16:38Z
labels: ["kind/feature", "priority/important-longterm", "lifecycle/frozen", "kind/grand-feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor"]
mentioned: ["denkensk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #62: Replace borrowing ceiling with weight

## Description

bit.ly/kueue-apis defined a weight to dynamically set a borrowing ceiling for each Capacity, based on the total resources in the Cohort and the capacities that have pending workloads.

We need to implement such behavior and remove the ceiling.
The weights and unused resources should lead to a dynamic ceiling that is calculated in every scheduling cycle. The exact semantics of this calculation are not fully understood.
In a given scheduling cycle, which capacities are considered for splitting the unused resources? Only the ones with pending jobs? What about the ones that are already borrowing but have no more pending jobs? What is considered unused resources once some resources have already being borrowed?

There are probably a few interpretations to these questions that lead to slightly different results. We need to explore them and pick one that sounds more reasonable or is based on existing systems.

## Timeline

### 2022-02-24T16:34:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1050039904)

/kind feature
/size L
/priority important-longterm

- 2022-02-24T16:34:36Z · @k8s-ci-robot labels: added `kind/feature`, `priority/important-longterm`
- 2022-02-24T16:38:51Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-04-15T14:19:15Z · @ahg-g labels: added `kind/grand-feature`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-14T14:46:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1184539648)
- 2022-07-14T14:46:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-14T16:07:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1184626586)

/lifecycle frozen

- 2022-07-14T16:07:09Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2022-09-06T20:09:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1238601139)

Alternatively, the weights could be added to the namespace, so that fairness can be evaluated for the cluster by tenant, rather than per ClusterQueue.

This calls for a proper design doc.

- 2022-09-06T20:10:51Z · @alculquicondor referenced in issue [#360](https://github.com/kubernetes-sigs/kueue/issues/360)

### 2022-09-06T20:12:35Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1238603647)

> Alternatively, the weights could be added to the namespace, so that fairness can be evaluated for the cluster by tenant, rather than per ClusterQueue.

Where would those weights be stored? I think setting a weight per namespace is probably going to be difficult to maintain, there will be way more namespaces than CQs

### 2022-11-17T20:13:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1319147957)

From @denkensk in https://github.com/kubernetes-sigs/kueue/pull/410/files#r998066062:

> I think we can probably add some algorithms in the future to ensure that there is fairness between the cluster queues？ Even we don't violate the min，but maybe can not preempt the workloads which are all coming from the same CQ？Maybe you know, we always do not want to hurt some single user too much, even though he borrowed someone else's resources.

- 2022-11-17T20:14:24Z · @alculquicondor referenced in PR [#410](https://github.com/kubernetes-sigs/kueue/pull/410)
- 2023-08-09T12:09:39Z · @alculquicondor referenced in PR [#963](https://github.com/kubernetes-sigs/kueue/pull/963)
- 2024-01-31T17:48:21Z · @alculquicondor referenced in issue [#1677](https://github.com/kubernetes-sigs/kueue/issues/1677)

### 2024-02-09T18:16:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1936396411)

/close
in favor of #1714

- 2024-02-09T18:16:38Z · @k8s-ci-robot closed this (completed)
- 2024-02-09T18:16:39Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/62#issuecomment-1936396497)
