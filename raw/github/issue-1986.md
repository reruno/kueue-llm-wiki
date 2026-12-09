---
kind: issue
number: 1986
title: "Use quantity library and optional types once 1.28 reaches EoL"
url: "https://github.com/kubernetes-sigs/kueue/issues/1986"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2024-04-16T07:55:23Z
updated: 2025-12-02T12:25:51Z
closed: 2025-12-02T12:19:04Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 18
---

# Issue #1986: Use quantity library and optional types once 1.28 reaches EoL

## Description

**What would you like to be cleaned**:

1. We can remove the validation functions implemented for `ClusterQueue`  in fields with `resource.Quantity` type.
2. Additionally, we can shorten some rules that use the macro `has()` to check an optional field exists.

**Why is this needed**:

1. Since Kubernetes 1.29, we can use [Kubernetes quantity library](https://kubernetes.io/docs/reference/using-api/cel/#kubernetes-quantity-library) to validate fields of `resource.Quantity` type. 
2. Likewise, we can rewrite some rules to make them more concise using [CEL optional types](https://pkg.go.dev/github.com/google/cel-go@v0.17.4/cel#OptionalTypes).

Discussion: 
- https://github.com/kubernetes-sigs/kueue/pull/1972#discussion_r1565962705
- https://github.com/kubernetes-sigs/kueue/pull/2008#discussion_r1576665882

## Timeline

- 2024-04-16T07:55:23Z · @IrvingMg labels: added `kind/cleanup`
- 2024-04-25T09:22:44Z · @IrvingMg referenced in PR [#2008](https://github.com/kubernetes-sigs/kueue/pull/2008)
- 2024-04-29T14:21:59Z · @IrvingMg changed the title from "Use quantity library once 1.28 reaches EoL"
- 2024-07-28T15:14:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2254552326)
- 2024-07-28T15:14:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-07-29T05:13:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2254960499)

/remove-lifecycle stale

- 2024-07-29T05:13:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-10-27T05:25:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2439852443)
- 2024-10-27T05:25:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-10-27T05:53:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2439865831)

/remove-lifecycle stale

- 2024-10-27T05:53:46Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-25T06:46:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2613813600)
- 2025-01-25T06:46:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-01-27T07:53:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2615050603)

/remove-lifecycle stale
I would prefer to wait another release until 1.29 is EOL to give some buffer for users to migrate. 

Also, I would like to understand the consequences on the older versions - would the non-supported validation syntax break the API operations, or the API-server would just ignore the non-supported validations?

- 2025-01-27T07:53:43Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-04-27T08:01:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2833282973)
- 2025-04-27T08:01:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-04-27T08:16:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-2833297335)

/remove-lifecycle stale

- 2025-04-27T08:16:56Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-07-26T08:44:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3121513870)
- 2025-07-26T08:44:53Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-08-25T08:51:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3219390278)
- 2025-08-25T08:51:02Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-08-25T09:02:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3219430754)

/remove-lifecycle rotten

- 2025-08-25T09:02:58Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-11-23T09:33:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3567697968)
- 2025-11-23T09:33:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-11-24T07:17:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3569249691)

/remove-lifecycle stale

- 2025-11-24T07:18:01Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-01T09:34:07Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3595507548)

/assign

- 2025-12-01T09:34:10Z · @k8s-ci-robot assigned @IrvingMg

### 2025-12-02T10:38:13Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3601361332)

After making some updates and running tests, neither Point 1 nor Point 2 from this issue can be implemented due to CEL cost-budget constraints in Kubernetes. See https://kubernetes.io/docs/reference/using-api/cel/#resource-constraints.

1. CEL Quantity Library for Resource Validations
The use of the quantity() function is too expensive. This is discussed in https://github.com/kubernetes/kubernetes/issues/132370, where some workarounds are proposed, but I believe they are not worth it for Kueue, as they would introduce temporary workarounds into the API. It is better to keep the current validations in Go code instead.

2. Optional Types for Simplifying CEL Rules
Even though the syntax is cleaner when using optional types, they are also expensive and easily exceed the CEL cost budget. Setting maxItems limits as recommended does not help. For example, adding a maxItems=16 constraint to the Conditions array in WorkloadStatus in v1beta1 did not help.

CEL cost-budget limitations have appeared before in related tasks such as #1972 and #2008. There are also further discussions here: https://github.com/kubernetes/kubernetes/issues/121162.

Therefore, I suggest closing this issue because, given the current CEL budget limitations, I don’t think it is possible to make any meaningful improvements.

### 2025-12-02T12:18:59Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3601756287)

/close

- 2025-12-02T12:19:04Z · @k8s-ci-robot closed this (completed)
- 2025-12-02T12:19:05Z · @k8s-ci-robot (bot): @IrvingMg: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3601756729)

### 2025-12-02T12:25:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1986#issuecomment-3601781560)

> After making some updates and running tests, neither Point 1 nor Point 2 from this issue can be implemented due to CEL cost-budget constraints in Kubernetes. See https://kubernetes.io/docs/reference/using-api/cel/#resource-constraints.
> 
> 1. CEL Quantity Library for Resource Validations
>    The use of the quantity() function is too expensive. This is discussed in [quantity() cel cost is too high kubernetes/kubernetes#132370](https://github.com/kubernetes/kubernetes/issues/132370), where some workarounds are proposed, but I believe they are not worth it for Kueue, as they would introduce temporary workarounds into the API. It is better to keep the current validations in Go code instead.
> 2. Optional Types for Simplifying CEL Rules
>    Even though the syntax is cleaner when using optional types, they are also expensive and easily exceed the CEL cost budget. Setting maxItems limits as recommended does not help. For example, adding a maxItems=16 constraint to the Conditions array in WorkloadStatus in v1beta1 did not help.
> 
> CEL cost-budget limitations have appeared before in related tasks such as [#1972](https://github.com/kubernetes-sigs/kueue/pull/1972) and [#2008](https://github.com/kubernetes-sigs/kueue/pull/2008). There are also further discussions here: [kubernetes/kubernetes#121162](https://github.com/kubernetes/kubernetes/issues/121162).
> 
> Therefore, I suggest closing this issue because, given the current CEL budget limitations, I don’t think it is possible to make any meaningful improvements.

SGTM, thank you for investigating that 👍
