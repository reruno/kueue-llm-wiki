---
kind: issue
number: 8501
title: "Implement UTs for WorkloadReconciler predicate functions"
url: "https://github.com/kubernetes-sigs/kueue/issues/8501"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-09T15:08:16Z
updated: 2026-06-08T19:09:54Z
closed: 2026-06-08T19:09:53Z
labels: ["kind/cleanup", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: ["gabesaba", "mimowo", "singularity23x0"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #8501: Implement UTs for WorkloadReconciler predicate functions

## Description

**What would you like to be cleaned**:

I'd propose implementing UTs for the WorkloadReconciler predicate functions (`Create`, `Update`, ...).

https://github.com/kubernetes-sigs/kueue/blob/b7fdcd4e636c5cc15dd85289e75efa66f60a70a9/pkg/controller/core/workload_controller.go#L805

https://github.com/kubernetes-sigs/kueue/blob/b7fdcd4e636c5cc15dd85289e75efa66f60a70a9/pkg/controller/core/workload_controller.go#L839

https://github.com/kubernetes-sigs/kueue/blob/b7fdcd4e636c5cc15dd85289e75efa66f60a70a9/pkg/controller/core/workload_controller.go#L873

https://github.com/kubernetes-sigs/kueue/blob/b7fdcd4e636c5cc15dd85289e75efa66f60a70a9/pkg/controller/core/workload_controller.go#L1007

**Why is this needed**:

The WorkloadReconciler predicates are very complicated, but we have no UT. So, I believe that adding UTs stabilizes the workload controller.

## Timeline

- 2026-01-09T15:08:18Z · @tenzen-y labels: added `kind/cleanup`

### 2026-01-09T15:08:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-3729305350)

cc @mimowo @gabesaba

### 2026-01-09T15:14:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-3729329529)

cc @Singularity23x0 who is currently working on the related refactoring as https://github.com/kubernetes-sigs/kueue/issues/5310

Generally the idea is to reduce the amount of code in the event handlers and move the logic to Reconcile.

### 2026-01-09T15:20:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-3729357821)

> cc [@Singularity23x0](https://github.com/Singularity23x0) who is currently working on the related refactoring as [#5310](https://github.com/kubernetes-sigs/kueue/issues/5310)
> 
> Generally the idea is to reduce the amount of code in the event handlers and move the logic to Reconcile.

Thank you for sharing that. I guess that we still have predicates even after moving some logic to reconcilers.
Or do @mimowo you assume that we completely remove WorkloadReconciler predicates?

### 2026-01-09T16:26:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-3729679782)

We will still have some code there for sure, but maybe adding the tests now (before refactoring) will mean the need to rewrite them. I think improving the integration tests before the refactoring would be particularly useful to ensure nothing breaks in the process.

### 2026-01-09T16:48:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-3729768868)

> We will still have some code there for sure, but maybe adding the tests now (before refactoring) will mean the need to rewrite them. I think improving the integration tests before the refactoring would be particularly useful to ensure nothing breaks in the process.

I don't request to add UTs before refactoring. We can work on that after predicates refacotring for sure.

- 2026-04-09T17:25:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-4216170528)
- 2026-04-09T17:25:31Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-09T18:21:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-4413319626)
- 2026-05-09T18:21:45Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-08T19:09:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-4652506224)
- 2026-06-08T19:09:53Z · @k8s-ci-robot closed this (not_planned)
- 2026-06-08T19:09:54Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8501#issuecomment-4652507071)
