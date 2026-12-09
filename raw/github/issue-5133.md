---
kind: issue
number: 5133
title: "[Discussion]: Kueue and Karpenter Support"
url: "https://github.com/kubernetes-sigs/kueue/issues/5133"
state: open
author: "kannon92"
author_association: MEMBER
created: 2025-04-26T14:31:05Z
updated: 2026-11-20T16:53:47Z
closed: null
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["DerekFrank", "jigisha620", "jonathan-innis", "kannon92", "mimowo", "tenzen-y", "Zhenshan-Jin"]
mentioned: ["jonathan-innis", "kannon92", "mwielgus", "mwysokin", "tenzen-y", "zhenshan-jin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [14700]
reactions: 15
comments: 26
---

# Issue #5133: [Discussion]: Kueue and Karpenter Support

## Description

**What would you like to be added**:
Similar to CAS, it would be nice to be able to integrate with Karpenter for autoscaling.
**Why is this needed**:
Karpenter is a popular autoscaling framework and I don't think it is possible to use this with Kueue.

**Discussion**:

The real way to support this is probably through use of admission checks like Kueue does for ProvisioningRequest. The main question i have is the only way to support this with Kueue would be to get ProvisionRequests in Karpenter?

Or should we explore other options?

Relevant issues:
- https://github.com/kubernetes-sigs/karpenter/issues/742
- https://docs.google.com/document/d/1SyqStWUt407Rcwdtv25yG6MpHdNnbfB3KPmc4zQuz1M/edit?tab=t.0

## Timeline

- 2025-04-26T14:31:05Z · @kannon92 labels: added `kind/feature`
- 2025-04-26T14:43:36Z · @kannon92 referenced in kubernetes-sigs/karpenter issue [#749](https://github.com/kubernetes-sigs/karpenter/issues/749)

### 2025-05-02T01:49:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-2846125953)

> Karpenter is a popular autoscaling framework and I don't think it is possible to use this with Kueue.

The mitigation way is specifying larger resources in cq. In that case, Kueue dispatches workloads beyond current actual cluster capacities, after that Karpenter tries to scale the cluster based on the Pending Pods.
However, I can understand that this is not ideal.

> The real way to support this is probably through use of admission checks like Kueue does for ProvisioningRequest. The main question i have is the only way to support this with Kueue would be to get ProvisionRequests in Karpenter?
> 
> Or should we explore other options?

I think a seamless way is supporting ProvisioningRequest in Karpenter as well as you say. However, if Karpenter provides any CustomResource to tell Pod spec in advance, we can reuse it. Do you know if Karpenter provides the way?

### 2025-05-13T21:04:17Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-2877938271)

> I think a seamless way is supporting ProvisioningRequest in Karpenter as well as you say. However, if Karpenter provides any CustomResource to tell Pod spec in advance, we can reuse it. Do you know if Karpenter provides the way?

I'm not sure. @jonathan-innis Do you know?

### 2025-05-14T05:32:29Z · @jonathan-innis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-2878727421)

We don't have a way to do that right now outside of negative priority pods. I'm not 100% sure if we're going to support ProvisioningRequest in its current form. There's a separate proposal that's coming from folks in SIG Autoscaling at the same time called [Buffer](https://github.com/kubernetes-sigs/karpenter/issues/749#issuecomment-2877569528) that I think more folks are aligned with and supports similar use-cases. I'd be interested to hear what y'all think about that proposal in the context of Karpenter and Kueue

### 2025-05-16T15:33:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-2887063217)

> We don't have a way to do that right now outside of negative priority pods. I'm not 100% sure if we're going to support ProvisioningRequest in its current form. There's a separate proposal that's coming from folks in SIG Autoscaling at the same time called [Buffer](https://github.com/kubernetes-sigs/karpenter/issues/749#issuecomment-2877569528) that I think more folks are aligned with and supports similar use-cases. I'd be interested to hear what y'all think about that proposal in the context of Karpenter and Kueue

Thank you for letting me know. TBH, I think the supporting ProvisioningRequest in Karpenter is not a requirement for Kueue.
We have an Intermediate resource, AdmissionCheck. So, if Karpenter provides any CustomResource to request provisioning node resources, Kueue can leverage it.

### 2025-05-19T06:44:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-2889806477)

> Thank you for letting me know. TBH, I think the supporting ProvisioningRequest in Karpenter is not a requirement for Kueue. 

Well, it would be great if Kueue supported Karpenter OOTB, but I think the code needs to be done either in Karpenter (to support the ProvReq), or inside autoscaler (to adjust the API definition for the needs of Karpenter). There is little that can be done inside Kueue.

> We don't have a way to do that right now outside of negative priority pods. I'm not 100% sure if we're going to support ProvisioningRequest in its current form. 

@jonathan-innis, so IIUC ProvReq API has some limitations that hold you back supporting it in Karpenter, related to "negative priority pods"? Could you expand on this a bit more so that we learn the context,  maybe this could be handled with a small adjustment of the API?

cc @mwielgus @mwysokin in case some of you have more context.

### 2025-05-20T04:56:58Z · @jonathan-innis commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-2892961764)

> We have an Intermediate resource, AdmissionCheck. So, if Karpenter provides any CustomResource to request provisioning node resources, Kueue can leverage it

I'd say it's much more likely that we support something like Buffer since it has overlapping use-cases with PR -- are there any parts of the Buffer proposal that don't work with Kueue? From my initial read of it, I'm not sure we would need both in the project.

I'd love to discuss more online! Happy to either join WG Batch or if y'all wanted to [join our Karpenter WG that we have bi-weekly](https://github.com/kubernetes-sigs/karpenter?tab=readme-ov-file#working-group-meetings) we could probably have a more fleshed-out discussion there.

- 2025-08-18T05:01:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3195105715)
- 2025-08-18T05:01:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-19T18:56:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3201876450)

/remove-lifecycle stale

- 2025-08-19T18:57:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-03T20:11:21Z · @Zhenshan-Jin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3250623255)

@tenzen-y what is the next step here to support Kueue with Karpenter? 

If I understand correctly, if Karpenter decide to support Buffer instead of ProvisioningRequest, then we will do something like similar as https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/ for the Buffer? 

Thank you!

### 2025-09-03T20:14:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3250632875)

That is correct. It looks like https://github.com/kubernetes/autoscaler/pull/8151 design merged at least.

### 2025-09-04T15:35:13Z · @Zhenshan-Jin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3254267901)

Thank you! @kannon92 

@jonathan-innis have we concluded the plan to move forward about how to integrate Karpenter with Buffer API which has been merged already? Thank you!

### 2025-09-12T10:58:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3284810806)

> [@tenzen-y](https://github.com/tenzen-y) what is the next step here to support Kueue with Karpenter?
> 
> If I understand correctly, if Karpenter decide to support Buffer instead of ProvisioningRequest, then we will do something like similar as https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/ for the Buffer?
> 
> Thank you!

Yes, after the Buffer API has been released and support that in Karpenter. We can start the Kueue Karpenter support via Buffer Admission Check.

- 2025-12-11T11:33:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3641500459)
- 2025-12-11T11:33:36Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-11T21:56:36Z · @Zhenshan-Jin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3643945567)

hi is this in the roadmap for 2026? We are looking for leverage for our use case.

### 2025-12-11T22:09:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3643990013)

/remove-lifecycle stale

- 2025-12-11T22:09:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-12-11T22:14:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3644010331)

@Zhenshan-Jin I have not heard anyone signing up for this work.

Its not really a priority for me for 2026.

If there is interest from you, you could consider creating an admission check once Karpenter supports the BufferAPI.

It seems that that work is still in the desigh phase so I don't think this is happening anytime soon.

### 2025-12-12T02:19:47Z · @Zhenshan-Jin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-3644615743)

link the issue here for future reference about the Karpenter integration with BufferAPI: https://github.com/kubernetes-sigs/karpenter/issues/2571

- 2026-03-03T22:04:33Z · @DerekFrank referenced in issue [#9662](https://github.com/kubernetes-sigs/kueue/issues/9662)
- 2026-03-12T02:53:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-4043549862)
- 2026-03-12T02:53:34Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-11T03:36:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-4228087819)
- 2026-04-11T03:36:28Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-13T05:28:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-4234054755)

/remove-lifecycle rotten

- 2026-04-13T05:28:50Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-06-30T23:51:44Z · @DerekFrank commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-4848901575)

/lifecycle frozen

- 2026-06-30T23:51:46Z · @kubernetes-prow labels: added `lifecycle/frozen`

### 2026-08-07T20:35:16Z · @jigisha620 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-5221755871)

Hey @kannon92, Karpenter now supports the CapacityBuffer API. I would like to contribute an admission check controller for it, similar to the existing ProvisioningRequest support. Do you need a KEP for this, or given the existing pattern is a PR sufficient?

### 2026-08-08T04:01:16Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-5224404508)

A KEP would be good.

- 2026-08-20T22:32:59Z · @jigisha620 referenced in PR [#14700](https://github.com/kubernetes-sigs/kueue/pull/14700)
- 2026-10-27T05:10:51Z · @jigisha620 referenced in PR [#17781](https://github.com/kubernetes-sigs/kueue/pull/17781)
- 2026-11-04T20:26:36Z · @gkjedrzejak referenced in kubernetes-sigs/karpenter issue [#3191](https://github.com/kubernetes-sigs/karpenter/issues/3191)
- 2026-11-20T16:18:45Z · @kubernetes-prow closed this (completed)

### 2026-11-20T16:21:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-7044635186)

/reopen

- 2026-11-20T16:21:15Z · @kubernetes-prow reopened this
- 2026-11-20T16:21:16Z · @kubernetes-prow (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-7044639018)

### 2026-11-20T16:53:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5133#issuecomment-7045367389)

FYI we just merged the KEP and the impl will follow soon, so I expect the functionality to land in 0.21. I would love to follow up with the TAS support.
