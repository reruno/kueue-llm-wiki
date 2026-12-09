---
kind: issue
number: 2941
title: "Support Structured Parameters (DRA) in Kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2941"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-08-30T13:51:42Z
updated: 2026-04-09T20:56:58Z
closed: 2026-04-09T20:56:57Z
labels: ["kind/feature"]
milestone: null
assignees: ["kannon92", "alaypatel07"]
participants: ["alaypatel07", "alculquicondor", "johnbelamaric", "kannon92", "tenzen-y"]
mentioned: ["alaypatel07", "alculquicondor", "johnbelamaric", "kannon92", "pohly", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5873]
reactions: 2
comments: 31
---

# Issue #2941: Support Structured Parameters (DRA) in Kueue

## Description

**What would you like to be added**:
Workloads should be able to use Resource Claims in their specs and Kueue should be aware of this when doing quota management.
**Why is this needed**:
Support DRA.
**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-30T13:51:42Z · @kannon92 labels: added `kind/feature`

### 2024-08-30T14:04:26Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2321370120)

Hoping to maybe discuss first what has been done with DRA. I can help with a KEP once we have a path forward.

@alculquicondor @tenzen-y Have either of you looked into how Kueue would work with DRA resources?

https://github.com/kubernetes-sigs/dra-example-driver/tree/main/demo

has a list of a few examples of how structured parameters works.

```yaml
---
apiVersion: v1
kind: Pod
metadata:
  namespace: gpu-test1
  name: pod1
  labels:
    app: pod
spec:
  containers:
  - name: ctr0
    image: ubuntu:22.04
    command: ["bash", "-c"]
    args: ["export; sleep 9999"]
    resources:
      claims:
      - name: gpu
  resourceClaims:
  - name: gpu
    resourceClaimTemplateName: gpu.example.com
```

Containers would now have a claim and the resourceClaimTemplate would dictate exactly what is being requested. It seems that there may be some indirection Kueue would need to take to support this.

### 2024-08-30T14:26:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2321434394)

Nothing has been done for DRA :)

### 2024-08-30T14:26:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2321435627)

The only other related issue is #1538

### 2024-08-30T14:41:18Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2321476592)

Okay. I'm going to spend some cycles thinking about this then.
/assign

- 2024-08-30T14:41:20Z · @k8s-ci-robot assigned @kannon92

### 2024-08-30T16:43:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2321943346)

This looks great! 
@kannon92 Which will you take the DRA? Classic DRA? or DRA with structured parameters?

### 2024-08-30T17:08:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322000012)

Classic DRA is likely getting removed in the next few versions, so I wouldn't like to invest on it in Kueue.

### 2024-08-30T17:09:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322000300)

Hey @tenzen-y. From the source (https://github.com/kubernetes/enhancements/issues/3063#issuecomment-2302065085), Classic DRA may be dropped in 1.32 so I will go with structured parameters

### 2024-08-30T17:15:51Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322009645)

I agree with you.
In that case, we can somehow take the exact resource amount from the ResourceSlice object.
Although, we maybe want to tackle to handle ResourceSlice object as the separate features.

It would be great if you could consider the future ResourceSlice collaboration in this design.
In other words, I don't want to block the possibility of collaborating with Kueue and ResourceSlice with this ResourceClaim feature.

### 2024-08-30T17:17:13Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322011472)

/retitle Support Structured Parameters (DRA) in Kueue

- 2024-08-30T17:17:15Z · @k8s-ci-robot changed the title from "Support Resource Claims in Kueue"

### 2024-08-30T17:17:56Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322012674)

I think the API I use is what I need to research. Going to retitle as I don't have a clear direction yet.

### 2024-08-30T17:22:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322021196)

So @tenzen-y you are saying that something like:

```yaml
---
apiVersion: v1
kind: Namespace
metadata:
  name: gpu-test4

---
apiVersion: resource.k8s.io/v1alpha3
kind: ResourceClaimTemplate
metadata:
  namespace: gpu-test4
  name: multiple-gpus
spec:
  spec:
    devices:
      requests:
      - name: gpus
        deviceClassName: gpu.example.com
        allocationMode: ExactCount
        count: 4

---
apiVersion: v1
kind: Pod
metadata:
  namespace: gpu-test4
  name: pod0
  labels:
    app: pod
spec:
  containers:
  - name: ctr0
    image: ubuntu:22.04
    command: ["bash", "-c"]
    args: ["export; sleep 9999"]
    resources:
      claims:
      - name: gpus
  resourceClaims:
  - name: gpus
    resourceClaimTemplateName: multiple-gpus
```

In this case, if a resourceClaimTemplate is using an allocationMode of ExactCount, that may be easier to support.

@alculquicondor @tenzen-y I'm open to suggestions on how you want to tackle DRA support in Kueue. We could piece by piece it or we create a KEP walking through the different options?

### 2024-08-30T17:29:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322029271)

cc @johnbelamaric @pohly

### 2024-08-30T17:39:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2322043245)

@kannon92 I'm not sure which approaches we should take here. I guess that DRA support is a big project, and we need to support all features step by step.
So, we want to evaluate in the KEP which features are supported in which iteration.

### 2024-09-03T13:21:20Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2326513599)

So I am not exactly sure what how we want to limit DRA claims in a ClusterQueue. I was thinking that we could add a counts to the claims but ResourceClaims are namespace scoped.

We could require that ResoureClaims that Kueue needs to be aware of in ClusterQueue are cluster scoped and enforce that?

It does look like ResourceSlices are cluster scoped so that could be an option.

- 2024-09-16T20:30:37Z · @kannon92 referenced in PR [#3071](https://github.com/kubernetes-sigs/kueue/pull/3071)

### 2024-09-24T15:35:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2371652658)

> So I am not exactly sure what how we want to limit DRA claims in a ClusterQueue. I was thinking that we could add a counts to the claims but ResourceClaims are namespace scoped.
> 
> We could require that ResoureClaims that Kueue needs to be aware of in ClusterQueue are cluster scoped and enforce that?
> 
> It does look like ResourceSlices are cluster scoped so that could be an option.

That makes sense. Let's discuss it in the KEP.

### 2024-09-24T15:50:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2371688160)

@tenzen-y I drafted the main idea I have in the KEP. We can defer those discussions to there for now on.

- 2024-12-23T16:02:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2559954042)
- 2024-12-23T16:02:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-28T19:45:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2564416448)

/remove-lifecycle stale

- 2024-12-28T19:45:02Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-03-28T20:14:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2762353701)
- 2025-03-28T20:14:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-28T21:16:05Z · @johnbelamaric commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2762540241)

/remove-lifecycle stale

- 2025-03-28T21:16:12Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-04-10T16:23:23Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2794428774)

/assign @alaypatel07 

I don't have much cycles to focus on this anymore but @alaypatel07 has volunteered to take this work on. 

Thank you @alaypatel07!

- 2025-04-10T16:23:27Z · @k8s-ci-robot (bot): @kannon92: GitHub didn't allow me to assign the following users: alaypatel07. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented… · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2794428927)

### 2025-04-11T21:44:04Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-2798061544)

/assign

- 2025-04-11T21:44:06Z · @k8s-ci-robot assigned @alaypatel07
- 2025-04-26T15:44:34Z · @kannon92 referenced in kubernetes/enhancements issue [#5291](https://github.com/kubernetes/enhancements/issues/5291)
- 2025-05-02T19:55:54Z · @alaypatel07 referenced in PR [#5149](https://github.com/kubernetes-sigs/kueue/pull/5149)
- 2025-05-02T20:22:37Z · @alaypatel07 referenced in PR [#5151](https://github.com/kubernetes-sigs/kueue/pull/5151)
- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)
- 2025-07-10T21:45:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-3059203916)
- 2025-07-10T21:45:50Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-07-11T14:02:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-3062462909)

/remove-lifecycle stale

- 2025-07-11T14:02:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-07T21:08:21Z · @kannon92 referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-08-11T17:07:59Z · @alaypatel07 referenced in PR [#5873](https://github.com/kubernetes-sigs/kueue/pull/5873)
- 2025-09-17T09:36:15Z · @k8s-ci-robot closed this (completed)

### 2025-11-09T21:41:03Z · @alaypatel07 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-3508862140)

/reopen

- 2025-11-09T21:41:08Z · @k8s-ci-robot (bot): @alaypatel07: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-3508862191)
- 2025-11-09T21:41:08Z · @k8s-ci-robot reopened this
- 2026-02-07T22:18:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-3865635796)
- 2026-02-07T22:18:21Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-02-11T12:18:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-3884072580)

/remove-lifecycle stale

- 2026-02-11T12:18:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-09T20:56:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-4217426144)

I don't know if we need to track this issue anymore.

DRA is in Kueue and work is ongoing to get this more stable.

/close

- 2026-04-09T20:56:57Z · @k8s-ci-robot closed this (completed)
- 2026-04-09T20:56:58Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2941#issuecomment-4217426738)
