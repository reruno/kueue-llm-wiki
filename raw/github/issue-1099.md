---
kind: issue
number: 1099
title: "Decouple the ClusterQueue snapshots queue from the CQ reconciler"
url: "https://github.com/kubernetes-sigs/kueue/issues/1099"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-09-08T09:06:23Z
updated: 2024-01-30T22:46:51Z
closed: 2024-01-30T22:46:49Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["lowang-bh"]
participants: ["alculquicondor", "lowang-bh", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "lowang-bh"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #1099: Decouple the ClusterQueue snapshots queue from the CQ reconciler

## Description

This is a follow up for the comment: https://github.com/kubernetes-sigs/kueue/pull/1069#discussion_r1319096989

**What would you like to be cleaned**:

Decouple the `snaphotsQueue` from the CQ reconciler.

**Why is this needed**:

To improve readability by not overloading the reconciler with responsibilities.

## Timeline

- 2023-09-08T09:06:23Z · @mimowo labels: added `kind/cleanup`
- 2023-09-08T09:06:38Z · @mimowo referenced in PR [#1069](https://github.com/kubernetes-sigs/kueue/pull/1069)

### 2023-09-15T11:05:51Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1721089655)

/assign

- 2023-09-15T11:05:52Z · @k8s-ci-robot assigned @lowang-bh

### 2023-09-19T16:12:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1726010199)

@lowang-bh FYI: https://github.com/kubernetes-sigs/kueue/pull/1135 makes the coupling somewhat stronger. I'm wondering if this is still feasible.

- 2023-09-20T09:17:45Z · @stuton referenced in PR [#1139](https://github.com/kubernetes-sigs/kueue/pull/1139)
- 2024-01-28T16:59:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1913660271)
- 2024-01-28T16:59:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-30T13:18:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916831481)

/remove-lifecycle stale

- 2024-01-30T13:18:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-01-30T13:27:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916847685)

I think it is fair to close it, we probably prefer to have the visibility server anyway, and we could drop the workloads in status entirely in the future releases. It is Alpha level anyway at this point.

### 2024-01-30T13:34:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916861159)

> we probably prefer to have the visibility server 

I'd also prefer to use the visibility server. However, we can not remove ClusterQueueVisibility without visibility-server since the ClusterQueueVisibility without visibility-server is under the beta stage, and we already expose pending workloads via beta API, ClusterQueue.

So, I think that some refactoring would still be effective.

### 2024-01-30T13:45:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916885974)

Hm, even though the feature itself is Alpha-level: https://github.com/kubernetes-sigs/kueue/blob/38cedb172e42cbbeb8c12225baab827583db6c3b/pkg/features/kube_features.go#L40? 

I would prefer to deprecate it and drop entirely.

### 2024-01-30T13:52:20Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916898038)

> Hm, even though the feature itself is Alpha-level:
> 
> https://github.com/kubernetes-sigs/kueue/blob/38cedb172e42cbbeb8c12225baab827583db6c3b/pkg/features/kube_features.go#L40
> 
> ?
> I would prefer to deprecate it and drop entirely.

Oh, I see. I thought this is in beta stage due to: https://github.com/kubernetes-sigs/kueue/blob/f2cba29c80349181773183bc053a0510ea399a5e/keps/168-pending-workloads-visibility/kep.yaml#L20

However, I think that we can not change APIs without backward compatibility since the ClusterQueue API is beta.

### 2024-01-30T14:00:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916916535)

Can we just keep dummy API and remove the code to support it, is there any procedure to remove beta apis?

### 2024-01-30T14:20:49Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1916973234)

> Can we just keep dummy API and remove the code to support it

I'm not sure that it follows the Kubernetes deprecation policy. 
@alculquicondor Let us know what we should do in this case.

> is there any procedure to remove beta apis?

You mean that introducing a new API version, v1beta2 or v1?

### 2024-01-30T14:55:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1917071350)

> You mean that introducing a new API version, v1beta2 or v1?

I meant to remove an API field, possibly going to v1beta2 without the fields.

### 2024-01-30T14:58:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1917076771)

> I meant to remove an API field

This way has breaking backward compatibility... So I think that we can not take this way.

> possibly going to v1beta2 without the fields.

If so, we probably need to provide conversion webhooks.

### 2024-01-30T22:46:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1918040409)

Yes, we should remove it once we are ready to go to v1beta2 or v1.

Let's close this for now.

/close

- 2024-01-30T22:46:49Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1099#issuecomment-1918040489)
- 2024-01-30T22:46:49Z · @k8s-ci-robot closed this (completed)
- 2024-01-31T15:15:08Z · @mimowo referenced in issue [#1138](https://github.com/kubernetes-sigs/kueue/issues/1138)
