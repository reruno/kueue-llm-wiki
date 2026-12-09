---
kind: issue
number: 5250
title: "Default Kueue deployment should be HA"
url: "https://github.com/kubernetes-sigs/kueue/issues/5250"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-05-14T17:35:57Z
updated: 2025-09-28T17:58:14Z
closed: 2025-09-28T17:58:13Z
labels: ["lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "mwysokin", "tenzen-y"]
mentioned: ["mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #5250: Default Kueue deployment should be HA

## Description

ref: https://github.com/kubernetes-sigs/kueue/issues/5244#issuecomment-2880687077

It seems that the recommendation is to deploy Kueue in HA but our defaults do not do this.

Can we change the default for Kueue to be HA?

## Timeline

- 2025-05-15T15:46:26Z · @tenzen-y referenced in issue [#5244](https://github.com/kubernetes-sigs/kueue/issues/5244)

### 2025-05-15T15:56:08Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-2884331967)

I would rather first try to increase user awareness by documentation. Maybe 2 replicas is good for prod usage, but if a user wants to just toy with Kueue then it might be easier to have one pod. 

EDIT: but I'm open to the possibility if there is enough of the interest. 

cc @mwielgus @mwysokin

### 2025-05-15T16:00:24Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-2884343506)

> I would rather first try to increase user awareness by documentation. Maybe 2 replicas is good for prod usage, but if a user wants to just toy with Kueue then it might be easier to have one pod.

I have the same opinion. Practically, productionization is an optional thing. However, I don't have a strong opinion.
Although, kueue-contrller-manager is a memory eater.

### 2025-05-15T16:11:17Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-2884372978)

I like elastic's approach where there's basically a log line printed during startup saying that development mode is on and ES runs with a single replica and the recommendation for the prod mode is to enable multiple replicas to reach HA. Maybe we could do something similar?

ES has an explicit Dev mode which needs to be disabled to enable some of the feature. We probably don't need to go as far but still maybe a log line and a doc entry should be enough?

### 2025-05-15T16:38:49Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-2884445553)

> I would rather first try to increase user awareness by documentation. Maybe 2 replicas is good for prod usage, but if a user wants to just toy with Kueue then it might be easier to have one pod.

In my experience, people will deploy charts/installation from upstream and assume it is ready for prod usage unless otherwise told. 

In fact, GKE installs from the repo so I would think this is the recommended approach to deploy Kueue for prod.

https://cloud.google.com/kubernetes-engine/docs/tutorials/kueue-intro

- 2025-08-13T17:24:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-3184810669)
- 2025-08-13T17:24:51Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-09-12T17:25:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-3286256806)
- 2025-09-12T17:25:38Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-09-28T17:58:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-3344008741)

/close

I don't think this is really necessary.

- 2025-09-28T17:58:13Z · @k8s-ci-robot closed this (completed)
- 2025-09-28T17:58:14Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5250#issuecomment-3344008824)
