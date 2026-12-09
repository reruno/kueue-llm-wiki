---
kind: issue
number: 9662
title: "Migrate from Provisioning Request to Buffer API"
url: "https://github.com/kubernetes-sigs/kueue/issues/9662"
state: closed
state_reason: completed
author: "DerekFrank"
author_association: MEMBER
created: 2026-03-03T22:04:32Z
updated: 2026-10-28T16:41:04Z
closed: 2026-10-23T17:30:08Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["44past4", "DerekFrank", "fg91", "jbtk", "kannon92", "mimowo", "nojnhuh"]
mentioned: ["44past4", "aaronlichen", "derekfrank", "kannon92", "mwielgus", "mwysokin", "nojnhuh", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 7
comments: 17
---

# Issue #9662: Migrate from Provisioning Request to Buffer API

## Description

**What would you like to be added**:

Given that both CAS and Karpenter will eventually support the CapacityBuffer API, Kueue should be able to leverage that API to be autoscaler agnostic.

Additional Context:
* https://github.com/kubernetes-sigs/kueue/issues/5133
* https://github.com/kubernetes-sigs/karpenter/issues/749
* https://github.com/kubernetes-sigs/karpenter/issues/2571
* https://docs.google.com/document/d/1ergKWH28EpGyYVISZbqPqIBS1wN7VNhjNa_Sl1pAFI8/edit?usp=sharing

**Why is this needed**:

Karpenter support and autoscaler API parity.

**Completion requirements**:

* Use Buffer API
* Stop Using ProvisioningRequest API

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-03-03T22:04:33Z · @DerekFrank labels: added `kind/feature`

### 2026-03-03T22:12:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-3993892296)

@DerekFrank and I were discussing this.

For Karpenter (#https://github.com/kubernetes-sigs/kueue/issues/5133), Buffers will be the integration point.

That work is still ongoing but Buffer API will also be V1 soon and supported in both CAS/Karpenter.

We should consider supporting Buffers but I am not sure if we should deprecate/stop ProvisionRequest.

It is at least useful for Kueue to also support Buffers for both CAS/Karpenter sake.

We also have https://docs.google.com/document/d/1ergKWH28EpGyYVISZbqPqIBS1wN7VNhjNa_Sl1pAFI8/edit?usp=sharing so I think its worth thinking through how to support these potential APIs.

I am curious if we want to continue maintaining https://github.com/kubernetes-sigs/kueue/blob/main/apis/kueue/v1beta2/provisioningrequestconfig_types.go if autoscaling decides to go with newer APIs.

### 2026-03-09T15:45:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-4024747517)

@DerekFrank thank you for the issue 👍 I'm happy to make Kueue support autoscaling with Karpenter well.

Let me ask some clarifying questions:
1. Do you know if the CapacityBuffers API has feature parity with ProvisioningRequests wrt "check-capacity" and "atomic-scalup" modes? This is not a blocker, mostly exploring where we are.
2. Do you maybe have some folks who could work on the implementation? 

cc @44past4 @mwielgus @yaroslava-serdiuk @mwysokin

### 2026-03-16T11:05:15Z · @44past4 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-4066867018)

From what I know Capacity Buffers API can be used in a very similar way like Provisioning Request API with a buffer referencing a pod template and specifying the number of replicas. So from this perspective I believe that adding support for Capacity Buffers API in Kueue should not be that complicated and overall makes sense taking into account that both Cluster Autoscaler and Karpenter wants to support this API.

What I am concerned about is the part where this issue suggests that the existing support for Provisioning Request API should be removed from Kueue while adding support for Capacity Buffers API. Assuming that Capacity Buffers API will gain in popularity and will offer implementations matching the functionality of current Provisioning Request implementations we may consider a slow depreciation of Provisioning Request API support. However in the meantime I strongly believe that Kueue should support both APIs.

### 2026-03-16T11:09:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-4066889474)

Indeed, I'm happy to accept the integration for CapacityBuffers API, analogously as for ProvisioningRequests. However, dropping ProvisioningRequests integration is very long way off, if ever.

### 2026-05-29T14:07:16Z · @jbtk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-4576089532)

Capacity buffers do not offer capacity check nor atomic scale up. At the moment they do not even support being ”filled in"so as soon as workload takes their place they will trigger another scale up (though there are discussions to support that)

### 2026-07-01T18:31:50Z · @nojnhuh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-4858943411)

I can start putting together an implementation.

/assign

- 2026-07-01T18:31:53Z · @kubernetes-prow assigned @nojnhuh

### 2026-07-01T18:36:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-4858974936)

Awesome, we may start with a prototype to see what is feasible but I would like to have a KEP to discuss the design before merging the impl

### 2026-07-23T23:50:27Z · @DerekFrank commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-5064662366)

We were thinking about having someone from the Karpenter space contribute the PR for this. @nojnhuh if you beat us to it be my guest. Pending Scheduler Driven Autoscaling providing kueue with a proper dry-run provisioning\binding API, Buffers is the right place to start, and capped buffers are a good iterative improvement

### 2026-07-24T10:48:43Z · @fg91 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-5069006761)

The issue says "Migrate from ...". 

I think it would be nice if the provisioning request admission check wouldn't be removed as e.g. GKE makes heavy use of it currently for what they call "dynamic workload scheduling/queued provisioning". 

https://docs.cloud.google.com/kubernetes-engine/docs/how-to/provisioningrequest

### 2026-07-24T18:20:23Z · @nojnhuh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-5073096400)

> We were thinking about having someone from the Karpenter space contribute the PR for this. @nojnhuh if you beat us to it be my guest.

@DerekFrank I've had other priorities the last few weeks so haven't made any meaningful progress on a proposal doc. Feel free to take over. @AaronLiChen has also done some exploration and might have some insight to share.

/unassign

- 2026-07-24T18:20:25Z · @kubernetes-prow unassigned @nojnhuh
- 2026-10-23T17:27:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6370778956)
- 2026-10-23T17:27:29Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-10-23T17:30:01Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6370826175)

/close

I think its too soon to migrate ProvRequest to Buffer API. And ProvRequest is v1 so we should invest resources in getting a capacity buffer support stable.

- 2026-10-23T17:30:08Z · @kubernetes-prow closed this (completed)
- 2026-10-23T17:30:09Z · @kubernetes-prow (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6370828817)

### 2026-10-23T18:20:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6371784614)

> I think its too soon to migrate ProvRequest to Buffer API. And ProvRequest is v1 so we should invest resources in getting a capacity buffer support stable.

@kannon92 sure, but I think we need to have some issue to track the CapacityBuffer integration. Should we re-open this and re-title, or you prefer to open another one?

### 2026-10-23T18:58:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6372502061)

> @kannon92 sure, but I think we need to have some issue to track the CapacityBuffer integration. Should we re-open this and re-title, or you prefer to open another one?

Capacity buffer integration seems to be a requirement for Karpenter so I think its implictly tracked there. 

I am not sure if/when CAS would support Capacity buffers.

### 2026-10-28T16:15:20Z · @DerekFrank commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6474315739)

CAS already supports buffers

### 2026-10-28T16:41:04Z · @jbtk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9662#issuecomment-6474908298)

CAS supports buffers, but the GKE CAS provisioning requests still have some features that are not supported by the buffers (and not sure whether they will be supported in the near future).
