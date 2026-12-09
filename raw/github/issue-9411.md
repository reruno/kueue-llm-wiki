---
kind: issue
number: 9411
title: "Elastic JobSet support"
url: "https://github.com/kubernetes-sigs/kueue/issues/9411"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2026-02-23T08:14:37Z
updated: 2026-07-24T22:23:13Z
closed: 2026-07-24T22:23:13Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["andreyvelich", "aniket2405", "kannon92", "mimowo"]
mentioned: ["kaisoz", "kannon92", "mimowo", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 3
comments: 8
---

# Issue #9411: Elastic JobSet support

## Description

**What would you like to be added**:

Support for Elastic JobSet using the https://github.com/kubernetes-sigs/kueue/issues/77 mechanism

**Why is this needed**:

To support Elastic JobSet, currently being worked on in the main controller: https://github.com/kubernetes-sigs/jobset/issues/463, see [KEP](https://github.com/kubernetes-sigs/jobset/pull/1147)

**Completion requirements**

As soon as the support is available in JobSet (might be prior to release of JobSet) we can start testing the Elastic Jobs. 

For the regular Elastic JobSet the framework we already have should be generic enough to handle them without code changes (or minimal). See how we added support for RayCluster: https://github.com/kubernetes-sigs/kueue/pull/6662/changes. 

However the TAS support may need a bit more work / testing in case of index conflicts. It seems those will be unavoidable so we need some recovery mechanisms.

## Timeline

- 2026-02-23T08:14:39Z · @mimowo labels: added `kind/feature`
- 2026-02-23T08:16:00Z · @mimowo referenced in kubernetes-sigs/jobset issue [#463](https://github.com/kubernetes-sigs/jobset/issues/463)

### 2026-02-23T08:16:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-3943279985)

cc @kannon92 @sohankunkerkar

- 2026-02-23T08:21:55Z · @mimowo referenced in kubernetes-sigs/jobset PR [#1147](https://github.com/kubernetes-sigs/jobset/pull/1147)

### 2026-02-23T09:56:49Z · @aniket2405 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-3943743296)

Thanks for raising this, @mimowo 
I'd be happy to help with this as well along with the open Elastic JobSet support.

### 2026-02-24T20:18:33Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-3954496696)

Thank you for creating this @mimowo!
Do we need separate issue/changes in Kueue to support Elastic TrainJobs?

Once we introduce mutability for JobSet scaling fields, we plan to extend this functionality to TrainJob to ensure compatibility with [Elastic PyTorchJob](https://docs.pytorch.org/docs/stable/distributed.elastic.html) in Training Operator v1: https://github.com/kubeflow/trainer/issues/2903.
Also, potentially support of [Elastic Horovod](https://horovod.readthedocs.io/en/latest/elastic_include.html) via MPI-based Trainer Runtimes.

Given this, would we also need updates in Kueue’s TrainJob controller to properly handle these changes?

cc @kaisoz

### 2026-02-24T20:32:41Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-3954562908)

I think we would need work for TrainJob also.

https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs#design-details

This is the KEP that is starting to allow Kueue to support dynamic jobs.

- 2026-03-16T11:04:44Z · @tradeqvest referenced in issue [#9891](https://github.com/kubernetes-sigs/kueue/issues/9891)
- 2026-05-25T21:25:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-4537337264)
- 2026-05-25T21:25:45Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-10T17:01:07Z · @aniket2405 referenced in kubeflow/trainer issue [#2903](https://github.com/kubeflow/trainer/issues/2903)
- 2026-06-24T22:05:16Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-4794055469)
- 2026-06-24T22:05:18Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-07-24T22:23:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-5075031552)
- 2026-07-24T22:23:13Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/9411#issuecomment-5075032365)
- 2026-07-24T22:23:13Z · @kubernetes-prow closed this (not_planned)
