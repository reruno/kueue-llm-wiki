---
kind: issue
number: 3884
title: "Support Kubeflow TrainJob (v2)"
url: "https://github.com/kubernetes-sigs/kueue/issues/3884"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-12-18T15:28:30Z
updated: 2025-09-16T19:50:38Z
closed: 2025-09-16T19:50:28Z
labels: ["kind/feature"]
milestone: null
assignees: ["kaisoz"]
participants: ["amy", "andreyvelich", "kaisoz", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["andreyvelich", "kaisoz", "kannon92", "mimowo", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 5
comments: 16
---

# Issue #3884: Support Kubeflow TrainJob (v2)

## Description

**What would you like to be added**:
I would like to support the Kubeflow [TrainJob](https://github.com/kubeflow/training-operator/tree/69094e16309382d929606f8c5ce9a9d8c00308b1/docs/proposals/2170-kubeflow-training-v2), which is Kubeflow TrainingOperator v2.

The new TrainJob AP relies on the JobSet API, but we should not enqueue the entire TrainJob or JobSet since the TrainJob uses the JobSet `DependOn` feature, which has some Kueue collaboration problems, as we mentioned [there](https://github.com/andreyvelich/jobset/blob/ea622a6d6ba8cfd876a7d662da2e141c977ecddc/keps/672-serial-job-execution/README.md#risks-and-mitigations)

Hence, in the short term, the TrainJob queueing should rely on the Kueue batch/v1 Job integration to mitigate and avoid the problems once the TrainJob is submitted. This concept is similar to Deployment integration, which depends on the Pod integration. 

Additionally, we might be able to extend the JobSet integration so that the JobSet with dependsOn will be enqueued by batch/v1 Job integration to avoid the long-term unused computing resources lock.

**Why is this needed**:
Currently, we are supporting the Kubeflow v1 APIs, but the v1 APIs will be stopped support within the next year.
We will probably completely stop the v1 support in the next 2 or 3 Training Operator releases.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-18T15:28:30Z · @tenzen-y labels: added `kind/feature`

### 2024-12-18T15:29:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2551620586)

cc: @andreyvelich @mimowo @kannon92

### 2024-12-18T15:35:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2551637050)

@mwielgus @mwysokin

### 2024-12-19T16:59:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2555106446)

> Hence, in the short term, the TrainJob queueing should rely on the Kueue batch/v1 Job integration to mitigate and avoid the problems once the TrainJob is submitted. This concept is similar to Deployment integration, which depends on the Pod integration.

TrainJob -> JobSet -> (Job A + JobB)

I think you'd want to explore integration with JobSet before you started with jobs.

What exactly is the end state of integration? Do we want DependsOn or are we fine with support via JobSet? 

If we want to support DependsOn I think Kubeflow community should focus on implementing that in JobSet. Whatever we add we will have to support. So "Short Term" features would end up being long term features as we can't really drop support once customers use it.

### 2024-12-21T00:37:50Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2557918214)

> If we want to support DependsOn I think Kubeflow community should focus on implementing that in JobSet. Whatever we add we will have to support. So "Short Term" features would end up being long term features as we can't really drop support once customers use it.

I did not indicate that we aim to implement `DependsOn` in the Kubeflow repository, we will implement the `DependsOn` in the JobSet side, first.
The motivation for using batch/v1 Job Kueue integration is https://github.com/andreyvelich/jobset/blob/ea622a6d6ba8cfd876a7d662da2e141c977ecddc/keps/672-serial-job-execution/README.md#risks-and-mitigations.

Even if Kubeflow uses the JobSet `DependsOn`, we should implement the TrainJob integration as the Kueue batch/v1 Job depending integration in the 1st step since there is no way to enqueue the JobSet step by step.
In the long term, we need to consider how we can separately enqueue each ReplicatedJob as we mentioned in the JobSet `DependsOn` KEP.

After Kueue supports the separate admission Job, the TrainJob Kueue integration will be implemented as JobSet depending integration.

- 2025-03-21T00:59:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2741978843)
- 2025-03-21T00:59:09Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-21T11:49:29Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2743139229)

/remove-lifecycle stale

- 2025-03-21T11:49:30Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-06-03T13:34:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2935280438)

@andreyvelich @tenzen-y is there any idea of timeline when this can be implemented?

I know of some people that are interested in using the finetuning functionality with Kueue so it would be worth prioritizing this effort if possible.

### 2025-06-04T05:38:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2938636844)

> [@andreyvelich](https://github.com/andreyvelich) [@tenzen-y](https://github.com/tenzen-y) is there any idea of timeline when this can be implemented?
> 
> I know of some people that are interested in using the finetuning functionality with Kueue so it would be worth prioritizing this effort if possible.

Before we start natively supporting TrainJob in Kueue, we want to bump JobSet API version to Beta or GA to avoid multi API versions supporting.
Additionally, users can now enqueue TrainJob via Kueue JobSet integration, as Kueue supports limited integration.

@kannon92 Do you see any lack of Kueue features for TrainJob via JobSet Kueue integration?

### 2025-06-04T17:34:22Z · @andreyvelich commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2940848077)

>Additionally, users can now enqueue TrainJob via Kueue JobSet integration, as Kueue supports limited integration.

@tenzen-y Given that we have `suspend` and `managedBy` API on the TrainJob side, we still require integration with Kueue Job framework, isn't?
Also, TrainJob handles some custom orchestration of Kubernetes resources (e.g. MPI Plugin).

Additionally, TrainJob might introduce different state machine compare to JobSet, which needs to be integrated with Kueue and MultiKueue.

### 2025-06-09T11:17:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2955492728)

> > Additionally, users can now enqueue TrainJob via Kueue JobSet integration, as Kueue supports limited integration.
> 
> [@tenzen-y](https://github.com/tenzen-y) Given that we have `suspend` and `managedBy` API on the TrainJob side, we still require integration with Kueue Job framework, isn't? Also, TrainJob handles some custom orchestration of Kubernetes resources (e.g. MPI Plugin).
> 
> Additionally, TrainJob might introduce different state machine compare to JobSet, which needs to be integrated with Kueue and MultiKueue.

Yes, we are still eager to natively support TrainJob in Kueue since the JobSet integration is not able to MPI TrainJob, as you said. However, before doing that, KF and JobSet community should mature the APIs.

### 2025-06-09T13:20:01Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2955776824)

Shall we search for contributors to support TrainJob within Kueue after we make the 2.0 release ?
Given that many customers will migrate from Training Operator V1 to V2, I feel like the integration with Kueue is a high priority.

- 2025-06-23T10:58:14Z · @tenzen-y referenced in issue [#5719](https://github.com/kubernetes-sigs/kueue/issues/5719)

### 2025-06-23T11:01:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-2995971330)

As we discussed with @tenzen-y, @andreyvelich, and @mimowo in KubeCon Tokyo, we decided to support TrainJob v1alpha1, which means we will just drop older API versions from Kueue once a more mature API like v1alpha2 / v1beta1 API.

Additionally, the better management of the `dependsOn` feature is out of scope for this initial TrainJob support. We should appropriately handle it in the future Kueue release.

- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-08-10T03:04:04Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-3172325694)

/assign kaisoz

(Just correlating the issues. I see that @kaisoz has volunteered here: https://github.com/kubernetes-sigs/kueue/issues/5719#issuecomment-3035560865
And this issue is 0.14.0 release candidate.)

- 2025-08-10T03:04:06Z · @k8s-ci-robot assigned @kaisoz
- 2025-08-17T22:34:18Z · @kaisoz referenced in PR [#6597](https://github.com/kubernetes-sigs/kueue/pull/6597)

### 2025-09-16T19:50:24Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-3300139379)

With https://github.com/kubernetes-sigs/kueue/pull/6597 merging, I think we can call this done.

/close

- 2025-09-16T19:50:28Z · @k8s-ci-robot closed this (completed)
- 2025-09-16T19:50:29Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-3300139576)

### 2025-09-16T19:50:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3884#issuecomment-3300140025)

Please feel free to reopen if you want to track the follows up here.

- 2026-08-26T19:17:15Z · @tenzen-y referenced in issue [#14722](https://github.com/kubernetes-sigs/kueue/issues/14722)
