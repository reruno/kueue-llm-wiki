---
kind: issue
number: 297
title: "Support kubeflow operator"
url: "https://github.com/kubernetes-sigs/kueue/issues/297"
state: closed
state_reason: completed
author: xiaoxubeii
author_association: NONE
created: 2022-07-14T00:28:08Z
updated: 2023-10-16T16:16:28Z
closed: 2023-10-16T15:10:05Z
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "kerthcet", "tenzen-y", "xiaoxubeii"]
mentioned: ["alculquicondor", "kerthcet", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1183]
reactions: 4
comments: 12
---

# Issue #297: Support kubeflow operator

## Description

**What would you like to be added**:
Support kubeflow training operator.

**Why is this needed**:
It is to track the status of kueue to support kubeflow training operator.

- [ ] https://github.com/kubeflow/common/pull/196 
- [x] #65

## Timeline

- 2022-07-14T00:28:08Z · @xiaoxubeii labels: added `kind/feature`

### 2022-07-14T13:14:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1184434705)

Note that MPIJob latest version is not currently part of the training-operator https://github.com/kubeflow/training-operator/issues/1479

- 2022-10-12T13:21:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1276166440)
- 2022-10-12T13:21:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-10-12T15:29:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1276367774)

/lifecycle frozen

- 2022-10-12T15:29:51Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
- 2023-03-20T12:05:59Z · @tenzen-y referenced in issue [#652](https://github.com/kubernetes-sigs/kueue/issues/652)

### 2023-03-20T13:21:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1476224078)

This is currently blocked on https://github.com/kubeflow/common/pull/196

- 2023-03-29T15:35:04Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-07-05T19:10:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1622321059)

/assign

- 2023-07-05T19:10:21Z · @k8s-ci-robot assigned @tenzen-y
- 2023-07-11T15:20:44Z · @tenzen-y referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)
- 2023-07-18T06:47:38Z · @tenzen-y referenced in PR [#995](https://github.com/kubernetes-sigs/kueue/pull/995)

### 2023-07-19T07:09:04Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1641535811)

As a first step, I opened a PR to add the PyTorchJob support, and then I will add the following framework support:

- TFJob
- MXJob
- XGboostJob
- PaddleJob

Also, I'm on the fence if we should support MPIJob v1 hosted only on kubeflow/training-operator (currently, MPIJob v2 hosted only on kubeflow/mpi-operator)

Regarding MPIJob v1 wdyt? @alculquicondor @mimowo @kerthcet @trasc

### 2023-07-19T14:26:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1642192402)

I'm ok leaving it out if it's not trivial to support 2 API versions. I think the CRD objects themselves are not compatible.

### 2023-07-19T15:25:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1642300340)

> I think the CRD objects themselves are not compatible.

Right.

> I'm ok leaving it out if it's not trivial to support 2 API versions.

We can not support v1 and v2 API by a single controller: https://github.com/kubernetes-sigs/kueue/tree/a103723023aa6c5a63cc8c1248fd38d8640d7003/pkg/controller/jobs/mpijob.

However, once we implement a separate controller for v1 like https://github.com/kubernetes-sigs/kueue/blob/3589969054023cb8b584a4639f4b9dec8c371a67/pkg/controller/jobs/kubeflow/jobs/pytorchjob/pytorchjob_controller.go, we can support v1.

### 2023-07-19T15:26:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1642302014)

Anyway, I think MPIJob v1 is a lower priority since we already support MPIJob v2.

### 2023-07-20T03:13:45Z · @kerthcet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1643040355)

+1 to defer the work unless we receive strong demands.

### 2023-07-20T05:02:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1643193037)

> +1 to defer the work unless we receive strong demands.

I agree.

### 2023-08-16T20:15:11Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/297#issuecomment-1681213140)

Tasks:

- [x] PyTorchJob: https://github.com/kubernetes-sigs/kueue/pull/995
- [x] TFJob: https://github.com/kubernetes-sigs/kueue/pull/1068
- [x] XGBoostJob: https://github.com/kubernetes-sigs/kueue/pull/1114
- [x] MXJob: https://github.com/kubernetes-sigs/kueue/pull/1183
- [x] PaddleJob: https://github.com/kubernetes-sigs/kueue/pull/1142

- 2023-08-17T19:25:15Z · @tenzen-y referenced in PR [#1068](https://github.com/kubernetes-sigs/kueue/pull/1068)
- 2023-09-12T19:42:41Z · @tenzen-y referenced in PR [#1114](https://github.com/kubernetes-sigs/kueue/pull/1114)
- 2023-09-21T03:18:55Z · @tenzen-y referenced in PR [#1142](https://github.com/kubernetes-sigs/kueue/pull/1142)
- 2023-10-09T09:09:27Z · @tenzen-y referenced in PR [#1183](https://github.com/kubernetes-sigs/kueue/pull/1183)
- 2023-10-16T15:10:05Z · @k8s-ci-robot closed this (completed)
