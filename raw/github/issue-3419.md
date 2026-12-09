---
kind: issue
number: 3419
title: "Support ProvisioningRequest v1 API"
url: "https://github.com/kubernetes-sigs/kueue/issues/3419"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-11-04T06:27:15Z
updated: 2025-08-03T17:14:13Z
closed: 2025-08-03T17:14:12Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["aleksandra-malinowska", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["aleksandra-malinowska", "mwielgus", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 13
---

# Issue #3419: Support ProvisioningRequest v1 API

## Description

**What would you like to be added**:
Recently, the autoscaler has been released the v1 ProvisioningRequest API: https://github.com/kubernetes/autoscaler/tree/d06fe04ccd1814ce5ab8c4945432806a9e269bcd/cluster-autoscaler/apis/provisioningrequest/autoscaling.x-k8s.io/v1

So, I believe that we should support both v1beta1 and v1 as well.

**Why is this needed**:
I guess that v1beta1 will be removed in the future.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-11-04T06:27:15Z · @tenzen-y labels: added `kind/feature`

### 2024-11-04T06:29:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2453911085)

@yaroslava-serdiuk @mwielgus @aleksandra-malinowska Do you have any schedule to remove the v1beta1 ProvisioningRequest?

### 2024-11-05T11:38:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2456942392)

I synced with @yaroslava-serdiuk and 1.31 is the first version of CA supporting ProvReq v1. So, given our policy in Kueue to support all versions which are not EOL the easiest would be to start using v1 when all non-EOL k8s versions support it, which means around 1.34 or 1.35.

### 2024-11-05T11:40:06Z · @aleksandra-malinowska commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2456945208)

There's currently no schedule for removing v1beta1. We need to verify what are the exact deprecation requirements for SIG-owned APIs such as ProvisioningRequest, but I expect a bare minimum is 1 minor release for deprecation before it disappears. This should give Kueue more than enough time to migrate.

### 2024-11-05T11:43:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2456952318)

Ok, so let's park it for now until we get a deprecation warning in CA or when all non-EOL versions support v1.

### 2024-11-26T13:43:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2500840577)

> Ok, so let's park it for now until we get a deprecation warning in CA or when all non-EOL versions support v1.

Basically, lgtm
But what if the cluster has only v1 ProvisioningRequest CRD?
The Kueue ProvReq creation will fail, isn't it?

### 2024-11-26T15:16:44Z · @aleksandra-malinowska commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2501103641)

>But what if the cluster has only v1 ProvisioningRequest CRD?

The user can also misconfigure the cluster in other ways, for example not deploy the ProvisioningRequest CRD at all.

### 2024-11-27T13:14:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2503851377)

> > But what if the cluster has only v1 ProvisioningRequest CRD?
> 
> The user can also misconfigure the cluster in other ways, for example not deploy the ProvisioningRequest CRD at all.

I think that there are not issues in the situation since the kueue-controller-manager check if the cluster has ProvReq CRD: https://github.com/kubernetes-sigs/kueue/blob/72e44deaa5565a09f118e841b7f3c22a16ebebc2/cmd/kueue/main.go#L253C64-L253C97

Here is the problem, we can not detect the v1 ProvReq.

- 2025-02-25T13:40:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2682016943)
- 2025-02-25T13:40:19Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-02-25T15:04:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2682293141)

/remove-lifecycle stale

- 2025-02-25T15:04:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-03T16:13:54Z · @tenzen-y referenced in PR [#4444](https://github.com/kubernetes-sigs/kueue/pull/4444)
- 2025-03-08T16:05:05Z · @kannon92 referenced in issue [#4529](https://github.com/kubernetes-sigs/kueue/issues/4529)
- 2025-05-26T16:01:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2910176909)
- 2025-05-26T16:01:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-26T16:03:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-2910179601)

/remove-lifecycle stale

- 2025-05-26T16:03:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-08-03T17:14:08Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-3148569291)

https://github.com/kubernetes-sigs/kueue/pull/4444

This was done in v0.13.
/close

- 2025-08-03T17:14:12Z · @k8s-ci-robot closed this (completed)
- 2025-08-03T17:14:13Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3419#issuecomment-3148569334)
