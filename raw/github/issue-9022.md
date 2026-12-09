---
kind: issue
number: 9022
title: "Eliminate the global state RayJob reconciler"
url: "https://github.com/kubernetes-sigs/kueue/issues/9022"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-06T08:44:35Z
updated: 2026-05-20T15:31:51Z
closed: 2026-05-20T15:31:51Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["hiboyang", "kaisoz", "mimowo", "tenzen-y"]
mentioned: ["hiboyang", "kaisoz", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [11355]
reactions: 0
comments: 13
---

# Issue #9022: Eliminate the global state RayJob reconciler

## Description

**What would you like to be cleaned**:

The current WIP PR https://github.com/kubernetes-sigs/kueue/pull/8341 is introducing the global state, following the pattern for TrainJob, but we should fix it going forward also for TrainJob: https://github.com/kubernetes-sigs/kueue/issues/9021

**Why is this needed**:

To avoid non-obvious failures in MultiKueue integration tests, motivation as for https://github.com/kubernetes-sigs/kueue/issues/9021

## Timeline

- 2026-02-06T08:44:37Z · @mimowo labels: added `kind/cleanup`
- 2026-02-06T08:45:13Z · @mimowo referenced in PR [#8341](https://github.com/kubernetes-sigs/kueue/pull/8341)

### 2026-02-06T20:33:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3862440816)

@hiboyang would you maybe find cycles to take the issue as you have already all the context? At the technical level I'm considering two options:
1. extend the PodSets interface
2. store the client inside the reconciler instance and allow to retrieve it via [JobReconcilerInterface](https://github.com/kubernetes-sigs/kueue/blob/c203cb5e688cfdd90a81ec660fc26bf170040391/pkg/controller/jobframework/integrationmanager.go#L50-L53). 

I think it makes sense to go for (2.) because it already has `SetupWithManager` and the lifetime of "client" is the same as "manager". Also, we will then have the client available in all functions, not just "PodSets" for free, wdyt?

### 2026-02-08T07:03:55Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3866347093)

Sounds good, I will work on this, will take a look at [JobReconcilerInterface](https://github.com/kubernetes-sigs/kueue/blob/c203cb5e688cfdd90a81ec660fc26bf170040391/pkg/controller/jobframework/integrationmanager.go#L50-L53). Thanks for the pointer!

### 2026-02-09T06:27:08Z · @hiboyang commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3869624968)

@mimowo I am looking at [JobReconcilerInterface](https://github.com/kubernetes-sigs/kueue/blob/c203cb5e688cfdd90a81ec660fc26bf170040391/pkg/controller/jobframework/integrationmanager.go#L50-L53), it is possible to pass a "client" to the reconciler by extending `SetupWithManager` method, but we still need some way to pass the "client" to `GenericJob.PodSets(ctx context.Context)`, which does not have reference to the reconciler.

How do you like the idea to create another interface like `GenericJobV2` (could be other name), `GenericJobV2` extends `GenericJob` with an extra method `FetchPodSets(ctx context.Context, c client.Client)`. RayJob will implement `GenericJobV2`. This will not break backward compatibility.

Or add a new interface (similar like other single method interface like `JobWithPodLabelSelector`):
```
type JobWithFetchPodSets interface {
	FetchPodSets(ctx context.Context, c client.Client) ([]kueue.PodSet, error)
}
```

### 2026-02-09T11:21:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3871130854)

I think `JobWithFetchPodSets` is an unnecessary complication. 

I'm ok with extending the PodSets interface for 0.17, unless maybe @tenzen-y has a better idea. Or maybe @kaisoz who work on TrainJob which also have the global state issue.

### 2026-02-09T19:19:55Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3873424840)

Sorry I have no context for this issue. Could you point the root cause the reason why eliminating RayJob reconciller? Does that mean that you want to follow the similar pattern with LWS / StatefulSet?

### 2026-02-09T19:25:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3873443310)

Not the reconciler as such, just the global state: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/jobs/trainjob/trainjob_controller.go#L87

### 2026-02-11T09:25:01Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3883236767)

Looked at this again, and I think extending the PodSet interface is actually also is consistent with what we already do here: https://github.com/kubernetes-sigs/kueue/blob/b228c433eb904202c28ad8dcab1509ad380e86a1/pkg/controller/jobframework/interface.go#L99

So, I'm ok with that. I don't see a need for `JobWithFetchPodSets`

### 2026-02-11T17:31:33Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3885888273)

Cool, you mean add `GenericJobV2` to extend `GenericJob`, like following?
```
type GenericJobV2 interface {
    GenericJob
    FetchPodSets(ctx context.Context, c client.Client) ([]kueue.PodSet, error)
}
```

### 2026-02-11T17:50:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3885984285)

I meant to just change the existing interface, having two functions `PodSets` and `FetchPodSets` is not needed, I think

### 2026-02-11T18:31:59Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-3886199684)

Sounds good, let me just change the existing interface.

- 2026-05-12T19:03:37Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-4433807572)
- 2026-05-12T19:03:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-12T22:13:30Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-4435241468)

/remove-lifecycle stale

- 2026-05-12T22:13:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-05-19T06:59:31Z · @mimowo referenced in PR [#11310](https://github.com/kubernetes-sigs/kueue/pull/11310)

### 2026-05-19T10:44:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9022#issuecomment-4486947409)

/assign @kaisoz 
As I synced with Tomas on slack and he is going to follow up on this work for TrainJob: https://github.com/kubernetes-sigs/kueue/pull/11310

- 2026-05-19T10:44:27Z · @k8s-ci-robot assigned @kaisoz
- 2026-05-20T15:06:08Z · @kaisoz referenced in PR [#11355](https://github.com/kubernetes-sigs/kueue/pull/11355)
- 2026-05-20T15:31:51Z · @k8s-ci-robot closed this (completed)
- 2026-09-29T13:14:14Z · @henry3260 referenced in PR [#16345](https://github.com/kubernetes-sigs/kueue/pull/16345)
