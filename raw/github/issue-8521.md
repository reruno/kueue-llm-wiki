---
kind: issue
number: 8521
title: "LWS: Use client interceptor instead of bypassing veirifications"
url: "https://github.com/kubernetes-sigs/kueue/issues/8521"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-10T07:03:13Z
updated: 2026-03-03T14:19:23Z
closed: 2026-03-03T14:19:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["dpanshug"]
participants: ["dpanshug", "mbobrovskyi", "tenzen-y"]
mentioned: ["dpanshug", "j-skiba", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8525, 9654]
reactions: 1
comments: 17
---

# Issue #8521: LWS: Use client interceptor instead of bypassing veirifications

## Description

**What would you like to be cleaned**:

This is a follow-up of https://github.com/kubernetes-sigs/kueue/pull/8508/changes#r2678382388

I'd propose following the fake client interceptor pattern in LWD pod reconciler UTs in the following:

https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobs/leaderworkerset/leaderworkerset_pod_reconciler_test.go#L153-L158

https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go#L669-L672

This is one of interceptor pattern example:
https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobframework/reconciler_test.go#L870-L877

**Why is this needed**:

Better test verifications.

## Timeline

- 2026-01-10T07:03:14Z · @tenzen-y labels: added `kind/cleanup`
- 2026-01-10T07:03:25Z · @tenzen-y referenced in PR [#8508](https://github.com/kubernetes-sigs/kueue/pull/8508)

### 2026-01-10T07:03:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3731972535)

@j-skiba

### 2026-01-10T16:24:23Z · @dpanshug commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3733163596)

Hi @tenzen-y, I'd like to work on this. I can replace the conditional error checks with client interceptors similar to what's used in `jobframework/reconciler_test.go`. 

Can you assign this to me? Thanks!

- 2026-01-11T01:41:14Z · @tenzen-y changed the title from "LWS: Use client intercepter instead of bypassing veirifications"

### 2026-01-11T01:42:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3733812251)

> Hi [@tenzen-y](https://github.com/tenzen-y), I'd like to work on this. I can replace the conditional error checks with client interceptors similar to what's used in `jobframework/reconciler_test.go`.
> 
> Can you assign this to me? Thanks!

Thank you for your interest in this issue.
Feel free to assign you to this issue with `/assign`.

### 2026-01-11T07:12:10Z · @dpanshug commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3734151960)

/assign

- 2026-01-11T07:12:12Z · @k8s-ci-robot assigned @dpanshug
- 2026-01-11T14:03:50Z · @dpanshug referenced in PR [#8525](https://github.com/kubernetes-sigs/kueue/pull/8525)

### 2026-01-12T04:58:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3736884488)

I think it would be better to compare the PodList here instead of handling the NotFound error. If the Pod is not found, we’ll just get an empty list, so there’s no need for an interceptor at all.

### 2026-01-12T05:03:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3736894082)

> I think it would be better to compare the PodList here instead of handling the NotFound error. If the Pod is not found, we’ll just get an empty list, so there’s no need for an interceptor at all.

As a Kubernetes control-plane PoV, it would be better to avoid the LIST operation as much as possible.
Especially Pods. In case of having thousands and 10s thousands of nodes in a large ML cluster, the kube-apiserver and etcd are bottlenecks in general.

### 2026-01-12T05:15:57Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3736922160)

> As a Kubernetes control-plane PoV, it would be better to avoid the LIST operation as much as possible.
Especially Pods. In case of having thousands and 10s thousands of nodes in a large ML cluster, the kube-apiserver and etcd are bottlenecks in general.

I mean on unit tests.

### 2026-01-12T06:34:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3737077700)

> > As a Kubernetes control-plane PoV, it would be better to avoid the LIST operation as much as possible.
> Especially Pods. In case of having thousands and 10s thousands of nodes in a large ML cluster, the kube-apiserver and etcd are bottlenecks in general.
> 
> I mean on unit tests.

I'm ok with that, then 👍

### 2026-01-12T16:53:45Z · @dpanshug commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3739525914)

Hi @mbobrovskyi @tenzen-y, what do you think about using `client.IgnoreNotFound()` pattern here instead of List? It's more concise and consistent with how [statefulset_reconciler_test.go](https://github.com/dpanshug/kueue/blob/fix/lws-client-interceptor/pkg/controller/jobs/statefulset/statefulset_reconciler_test.go#L294-L299) handles the same scenario. Or do you think List approach would be better?

### 2026-01-12T17:28:44Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3739674966)

> Hi [@mbobrovskyi](https://github.com/mbobrovskyi) [@tenzen-y](https://github.com/tenzen-y), what do you think about using `client.IgnoreNotFound()` pattern here instead of List? It's more concise and consistent with how [statefulset_reconciler_test.go](https://github.com/dpanshug/kueue/blob/fix/lws-client-interceptor/pkg/controller/jobs/statefulset/statefulset_reconciler_test.go#L294-L299) handles the same scenario. Or do you think List approach would be better?

Yes, this approach works for me as well.

### 2026-01-12T19:09:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3740079597)

> Hi [@mbobrovskyi](https://github.com/mbobrovskyi) [@tenzen-y](https://github.com/tenzen-y), what do you think about using `client.IgnoreNotFound()` pattern here instead of List? It's more concise and consistent with how [statefulset_reconciler_test.go](https://github.com/dpanshug/kueue/blob/fix/lws-client-interceptor/pkg/controller/jobs/statefulset/statefulset_reconciler_test.go#L294-L299) handles the same scenario. Or do you think List approach would be better?

I still urge you to add an interceptor or use List. If we keep using the GET operation during UTs, we should prove if the incoming errors are caused by specific GET errors.

- 2026-01-15T15:13:40Z · @k8s-ci-robot closed this (completed)

### 2026-01-15T16:14:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3755642828)

/reopen
We haven't yet addressed LWS reconciler: https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go#L669-L672

- 2026-01-15T16:14:46Z · @k8s-ci-robot reopened this
- 2026-01-15T16:14:47Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3755643358)

### 2026-01-15T16:15:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3755645308)

@dpanshug would you mind to address remaining one as I described above?

### 2026-01-15T16:40:11Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3755785708)

> /reopen We haven't yet addressed LWS reconciler:
> 
> [kueue/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go](https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go#L669-L672)
> 
> Lines 669 to 672 in [6daefef](/kubernetes-sigs/kueue/commit/6daefefb76cc7b5de60342a95d7694d15f0e9cb6)
> 
>  if !errors.IsNotFound(err) { 
>  	t.Fatalf("Could not get LeaderWorkerSet after reconcile: %v", err) 
>  } 
>  gotLeaderWorkerSet = nil

Do we need to update this? We have only one LWS, and after reconciliation there can still be only one. That’s why I don’t think we need to update it.

### 2026-01-16T11:20:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3759579512)

> > /reopen We haven't yet addressed LWS reconciler:
> > [kueue/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go](https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go#L669-L672)
> > Lines 669 to 672 in [6daefef](/kubernetes-sigs/kueue/commit/6daefefb76cc7b5de60342a95d7694d15f0e9cb6)
> > if !errors.IsNotFound(err) {
> > t.Fatalf("Could not get LeaderWorkerSet after reconcile: %v", err)
> > }
> > gotLeaderWorkerSet = nil
> 
> Do we need to update this? We have only one LWS, and after reconciliation there can still be only one. That’s why I don’t think we need to update it.

As much as possible, we should eliminate hidden preconditions while testing. In this case, you are assuming LWS exists only one. So, I think we should verify https://github.com/kubernetes-sigs/kueue/blob/6daefefb76cc7b5de60342a95d7694d15f0e9cb6/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler_test.go#L669-L672 as well.

- 2026-03-03T13:22:53Z · @dpanshug referenced in PR [#9654](https://github.com/kubernetes-sigs/kueue/pull/9654)

### 2026-03-03T13:23:56Z · @dpanshug commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8521#issuecomment-3991068863)

@mbobrovskyi @tenzen-y I've addressed the remanining part here #9654, please review

- 2026-03-03T14:19:24Z · @k8s-ci-robot closed this (completed)
