---
kind: issue
number: 6803
title: "Move AllAtOnce MultiKueue dispatcher to a dedicated controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/6803"
state: open
author: mimowo
author_association: MEMBER
created: 2025-09-12T09:42:02Z
updated: 2026-11-16T16:05:59Z
closed: null
labels: ["kind/cleanup", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["andrewseif"]
participants: ["andrewseif", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [10937]
reactions: 1
comments: 8
---

# Issue #6803: Move AllAtOnce MultiKueue dispatcher to a dedicated controller

## Description

**What would you like to be cleaned**:

To move the code of the AllAtOnce MK dispatcher to a dedicated controller, similarly as done for the incremental dispatcher in https://github.com/kubernetes-sigs/kueue/pull/6601

**Why is this needed**:

To decouple responsibility of MultiKueue dispatcher, and the core MultiKueue controllers.

This is a follow up suggested in https://github.com/kubernetes-sigs/kueue/issues/6179#issuecomment-3283450927

## Timeline

- 2025-09-12T09:42:03Z · @mimowo labels: added `kind/cleanup`
- 2025-09-12T09:42:19Z · @mimowo referenced in issue [#6179](https://github.com/kubernetes-sigs/kueue/issues/6179)
- 2025-12-11T10:33:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-3641285706)
- 2025-12-11T10:33:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-11T10:35:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-3641293909)

/remove-lifecycle stale

- 2025-12-11T10:35:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-19T08:23:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-3674066130)

/area multikueue
/priority important-longterm

- 2025-12-19T08:23:24Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T08:44:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-4088641038)
- 2026-03-19T08:44:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:00:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-4088715896)

/remove-lifecycle stale

- 2026-03-19T09:00:29Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-05-04T08:51:27Z · @andrewseif commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-4369514504)

I would like to work on this issue 😄 

/assign

- 2026-05-04T08:51:30Z · @k8s-ci-robot assigned @andrewseif
- 2026-05-04T22:17:48Z · @andrewseif referenced in PR [#10937](https://github.com/kubernetes-sigs/kueue/pull/10937)
- 2026-10-17T15:25:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-6235720071)
- 2026-10-17T15:25:17Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-16T16:05:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6803#issuecomment-6921757971)
- 2026-11-16T16:05:58Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
