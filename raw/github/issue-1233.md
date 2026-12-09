---
kind: issue
number: 1233
title: "Inject tolerations from ResourceFlavors"
url: "https://github.com/kubernetes-sigs/kueue/issues/1233"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-20T16:34:27Z
updated: 2023-12-12T15:01:04Z
closed: 2023-12-12T15:01:04Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["mwielgus", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1248, 1443]
reactions: 0
comments: 12
---

# Issue #1233: Inject tolerations from ResourceFlavors

## Description

**What would you like to be added**:

A field in ResourceFlavor that is used to inject tolerations in jobs that land in the flavor.

This information can then be communicated to ProvisioningRequest to inform scale ups.

Note that the ResourceFlavor already has a `nodeTaints` field that prevents jobs from landing on them, unless they explicitly tolerate them. The new `tolerations` field would be a complementary API.

**Why is this needed**:

It's useful to have taints in the nodes that back a ResourceFlavor so that they are not accidentally used by pods that are not supposed to be there.

This is common for hardware accelerators such as GPUs, to prevent non-GPU pods to land on the nodes. Cloud provider webhooks sometimes inject these tolerations into Pods, when a Pod requests the accelerator. However, they cannot possibly target every job CRD.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-20T16:34:27Z · @alculquicondor labels: added `kind/feature`

### 2023-10-20T16:35:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1773052154)

@trasc I think the ResourceFlavor API is the best place to put these tolerations, as it goes beyond ProvisioningRequest.

### 2023-10-20T16:36:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1773052932)

cc @mwielgus

### 2023-10-20T20:13:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1773338482)

How does the kueue pass tolerations's `operator` from resourceFravor to jobs?

### 2023-10-20T20:16:44Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1773341861)

this would be a new field `tolerations`, in addition to the existing `nodeTaints`.
The `tolerations` would include an `operator`.

### 2023-10-20T20:19:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1773344585)

> this would be a new field `tolerations`, in addition to the existing `nodeTaints`. The `tolerations` would include an `operator`.

Ah, this feature aims to extend the ResourceFlavor API by adding a `tolerations` field. Thanks.

### 2023-10-23T08:23:39Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1774672853)

> @trasc I think the ResourceFlavor API is the best place to put these toleration, as it goes beyond ProvisioningRequest.

On the other hand, talking strictly about provisioning ACC, when changing the configuration of a admissions check will add a new object type to take into account, additionally, the provisioning admission check controller might need to check the flavors assigned (have a whitelist or something). Having the toleration in the provisioning config will just require adding them in the PodSetUpdates to make it to the actual pod.

But I don't have any strong feelings on any of the approaches.

### 2023-10-23T14:35:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1775348133)

> the provisioning admission check controller might need to check the flavors assigned (have a whitelist or something)

Don't we already do that for injecting node selectors into the template?

That said, we should probably consider putting the node selectors and tolerations somewhere in the Workload status during quota reservation. This way, the job controllers and the AC controllers don't need to know about ResourceFlavor.

Maybe we can do it as part of this effort.

> Having the toleration in the provisioning config will just require adding them in the PodSetUpdates to make it to the actual pod.

I agree that it looks simpler, but in ResourceFlavor seems more universally useful.

### 2023-10-23T14:50:35Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1775380756)

> Don't we already do that for injecting node selectors into the template?

It's done in order to add the node selectors in the pod templates, but there is no decision in terms of I "like" this flavor or not.

> That said, we should probably consider putting the node selectors and tolerations somewhere in the Workload status during quota reservation. This way, the job controllers and the AC controllers don't need to know about ResourceFlavor.

This could be helpful, but maybe in another issue.

### 2023-10-23T15:35:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1775475846)

> It's done in order to add the node selectors in the pod templates, but there is no decision in terms of I "like" this flavor or not.

The tolerations would behave the same way. There is not decision at this point, just injection. The decision is already done by the kueue scheduler.

### 2023-10-24T06:46:07Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1776622152)

/assign

- 2023-10-24T06:46:09Z · @k8s-ci-robot assigned @trasc
- 2023-10-24T11:49:55Z · @trasc referenced in PR [#1248](https://github.com/kubernetes-sigs/kueue/pull/1248)
- 2023-10-25T14:46:00Z · @k8s-ci-robot closed this (completed)

### 2023-12-08T17:35:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1847571722)

/reopen 

We need to add documentation about this feature.

- 2023-12-08T17:35:11Z · @k8s-ci-robot reopened this
- 2023-12-08T17:35:12Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1233#issuecomment-1847571808)
- 2023-12-12T14:20:37Z · @trasc referenced in PR [#1443](https://github.com/kubernetes-sigs/kueue/pull/1443)
- 2023-12-12T15:01:04Z · @k8s-ci-robot closed this (completed)
