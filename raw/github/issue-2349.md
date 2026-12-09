---
kind: issue
number: 2349
title: "Provide a way to implement a MultiKueue support for the custom Jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/2349"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-06-03T16:54:15Z
updated: 2025-09-19T13:57:29Z
closed: 2025-09-19T13:57:28Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["alculquicondor", "dgrove-oss", "kannon92", "mimowo", "mszadkow", "pramodbindal", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "khrm", "khurram", "mimowo", "mszadkow", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 43
---

# Issue #2349: Provide a way to implement a MultiKueue support for the custom Jobs

## Description

This is blocked by 

- [x] #2331 
- [x] #2350.

**What would you like to be added**:
I would like to support the extension mechanism so that we can implement the MultiKueue controller for the custom / in-house Jobs. I'm thinking of exposing the `jobAdapter` interface and implementing a mechanism to add arbitrary objects to the `adapters` similar to the jobframework integration manager:

`adapters`: https://github.com/kubernetes-sigs/kueue/blob/e461fe0827786e5cd6f45ff6739ebeed9a700b05/pkg/controller/admissionchecks/multikueue/workload.go#L48-L51
`jobAdapters` interface: https://github.com/kubernetes-sigs/kueue/blob/e461fe0827786e5cd6f45ff6739ebeed9a700b05/pkg/controller/admissionchecks/multikueue/workload.go#L66-L81

`jobframework integration manager`: https://github.com/kubernetes-sigs/kueue/blob/e461fe0827786e5cd6f45ff6739ebeed9a700b05/pkg/controller/jobframework/integrationmanager.go

**Why is this needed**:
In many company, they have company specific CustomResources, and we should give a possibility to manage such CustomResources across multiple clusters.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-03T16:54:15Z · @tenzen-y labels: added `kind/feature`

### 2024-06-03T16:54:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2145696589)

cc: @trasc @mimowo @alculquicondor

### 2024-06-03T17:01:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2145708253)

+1
Is this something you want to give a first try to?

We've had requests to support kubeflow TFJobs

### 2024-06-03T17:36:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2145770729)

> Is this something you want to give a first try to?

I will try this issue after I finish #2175.
So, feel free to assign this issue to anyone.

### 2024-06-03T18:03:54Z · @dgrove-oss commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2145817563)

We should design this to support external integrations as well.

### 2024-06-03T18:45:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2145891016)

> We should design this to support external integrations as well.

Yes, we can do it. But I think starting things as a minimum required is better. So, I want to take the external integrations as a separate issue.

### 2024-06-04T05:35:05Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2146649932)

For other jobs with built-in support in kueue it is fairly easy to do.

For fully external implementation it might be a bit harder, the multikueue admission check controller is composed of 3 object controllers (reconcilers for workload, admissionchecks and multikueue clusters)  and some long lived clients with watchers connected to the worker clusters. It's likely that the MulikueueCluster API needs to be modified to ensure that one multikueue cluster is only managed by one admission check controller.

For now I wold suggest to do the builtin jobs support and create a follow-up  for the external usage.

### 2024-06-04T05:35:28Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2146650301)

/assign

- 2024-06-04T05:35:30Z · @k8s-ci-robot assigned @trasc

### 2024-06-04T05:38:52Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2146653712)

> For other jobs with built-in support in kueue it is fairly easy to do.
> 
> For fully external implementation it might be a bit harder, the multikueue admission check controller is composed of 3 object controllers (reconcilers for workload, admissionchecks and multikueue clusters) and some long lived clients with watchers connected to the worker clusters. It's likely that the MulikueueCluster API needs to be modified to ensure that one multikueue cluster is only managed by one admission check controller.
> 
> For now I wold suggest to do the builtin jobs support and create a follow-up for the external usage.

@trasc This issue motivation is supporting in-house/external jobs. So, if you work only on built-in jobs like TFJob, could you open another issue?

- 2024-06-04T05:54:29Z · @trasc referenced in issue [#2350](https://github.com/kubernetes-sigs/kueue/issues/2350)

### 2024-06-04T05:55:15Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2146670724)

> @trasc This issue motivation is supporting in-house/external jobs. So, if you work only on built-in jobs like TFJob, could you open another issue?

Done #2350

### 2024-06-04T05:57:07Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2146672714)

> > @trasc This issue motivation is supporting in-house/external jobs. So, if you work only on built-in jobs like TFJob, could you open another issue?
> 
> Done #2350

@trasc Thank you. I'm guessing that we can work on this after #2350 is done because we will implement a mechanism to support more bilt-in Jobs in #2350, right?

### 2024-06-04T06:56:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2146750167)

I synced supporting MultiKueue for the custom Jobs with @trasc.
In conclusion, we need to have 2 phases to support it in the following:

1. Move JobAdapters to JobFramework, and then expose the interface to other Go packages.
2. Implement a mechanism to specify AdmissionCheck ControllerName for the MultiKueue via JobFramwork.

In #2350, @trasc tries the first phase, and then he will try the second phase in this issue.

- 2024-06-10T10:20:10Z · @trasc referenced in PR [#2373](https://github.com/kubernetes-sigs/kueue/pull/2373)

### 2024-06-10T12:12:19Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2158179629)

/assign

- 2024-06-10T12:12:21Z · @k8s-ci-robot assigned @mszadkow
- 2024-06-12T13:59:44Z · @mszadkow referenced in PR [#2405](https://github.com/kubernetes-sigs/kueue/pull/2405)

### 2024-06-12T17:38:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2163580673)

> Implement a mechanism to specify AdmissionCheck ControllerName for the MultiKueue via JobFramwork.

That sounds odd. External controllers shouldn't have to re-implement the admission check. They should only implement how to sync jobs.

If those two things are tightly coupled, they should be decoupled.

@trasc can you actually write a short description of the components involved in MultiKueue and put it in https://github.com/kubernetes-sigs/kueue/tree/main/keps/693-multikueue

### 2024-06-13T20:27:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2166705707)

@alculquicondor @trasc TBH, as an external contributor (non Googler), I'm feeling that the MultiKueue specifications is not clearing.
Because even though the current MultuKueue is significantly evolving different from the design phase, the KEP is too outdated (actually, we don't have the `MultiKueueConfig` resource in the implementations level): https://github.com/kubernetes-sigs/kueue/tree/main/keps/693-multikueue#design-details.

So, before we apply the something enhancements into the MultiKueue, shouldn't we update the KEP to align with the actual implementations and behavior?

After that, can we add new enhancements to the MultiKueue?

### 2024-06-14T05:36:26Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2167246105)

Hi @tenzen-y , indeed the KEP does not contain all the implementation details, but I don't think it should,  and I don't see any significant deviations from the design. 

To be specific  `MultiKueueConfig` is defined here: 
https://github.com/kubernetes-sigs/kueue/blob/8b217c67c6cfb2a588a90107a63d3cf19182b191/apis/kueue/v1alpha1/multikueue_types.go#L112-L118

and used:

https://github.com/search?q=repo%3Akubernetes-sigs%2Fkueue+%22MultiKueueConfig%22+language%3AGo&type=code

`<site>/docs/concepts/multikueue` and `<site>/docs/tasks/manage/setup_multikueue` are also providing additional information about MultiKueue.

### 2024-06-14T15:48:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2168307324)

> To be specific MultiKueueConfig is defined here:

I meant the MultiKueueCluster.

> <site>/docs/concepts/multikueue and <site>/docs/tasks/manage/setup_multikueue are also providing additional information about MultiKueue.

That is user documentation, so I still think updating the MultiKueue proposal would be worth it since clarifying the internal mechanism would be worth it. Even if some maintainers step down from this project, this Kueue project continue to be the journey. Actually, I have some experience in the unclear internal specifications brought OSS projects bugs and challenging maintenance.

Additionally, the latest KEP (not outdated) allows us to clear the place where the rabbit hole is and could reduce the risks of generating traps by being reviewed by multiple contributors.

### 2024-06-14T16:40:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2168392481)

Personally, I think this is a distinguished feature which justifies a dedicated KEP (even though I would be acceptive of MultiKueue KEP update). I would like to see the chosen approach outlined, and indicated alternatives, along with pros and cons. Additionally, the KEP process creates space for early feedback from users who are not code reviewers.

My ask is motivated by difficulty understanding design choices taken in the pending PRs (https://github.com/kubernetes-sigs/kueue/pull/2373 and https://github.com/kubernetes-sigs/kueue/pull/2405). Getting the decisions discussed and agreed early on could avoid the confusion, and potentially dropping a significant amount of code in case we decide to change the approach.

### 2024-06-14T16:54:46Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2168422103)

> I meant the MultiKueueCluster.

https://github.com/kubernetes-sigs/kueue/blob/8b217c67c6cfb2a588a90107a63d3cf19182b191/apis/kueue/v1alpha1/multikueue_types.go#L57-L85

### 2024-06-14T16:58:37Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2168427306)

> Additionally, the latest KEP (not outdated) allows us to clear the place where the rabbit hole is and could reduce the risks of generating traps by being reviewed by multiple contributors.

The KEP cannot cover all the implementation details, The details in all the KEPs are limited, take the provisioning admission check controller , a very similar component, there is no mentioning of it's internal components.

### 2024-06-17T19:00:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2174215938)

I synced with @trasc offline.

We agreed that there are quite a few mini-components in MultiKueue that it is a bit hard to keep track of as an outsider. Traian will update the KEP with those design elements, spending about 1 paragraph for each mini-component.

I agree that most features don't require such level of detail, but the complexity in MultiKueue is a bit higher.

### 2024-06-18T11:57:15Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2175924438)

#2436 opened, but on hold pending the merge of #2373

### 2024-06-18T21:50:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2177137765)

#2373 looks like a simple refactoring overall to me. I'm ok merging it and have the documentation match those changes.

- 2024-06-19T16:51:39Z · @trasc unassigned @trasc

### 2024-06-20T06:26:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2179913506)

> > Additionally, the latest KEP (not outdated) allows us to clear the place where the rabbit hole is and could reduce the risks of generating traps by being reviewed by multiple contributors.
> 
> The KEP cannot cover all the implementation details, The details in all the KEPs are limited, take the provisioning admission check controller , a very similar component, there is no mentioning of it's internal components.

Actually, I synced with @trasc regarding to MultiKueue previous KEP, In conclusion, I agree with the current proposal, basically.

- 2024-06-20T13:58:10Z · @mszadkow referenced in PR [#2458](https://github.com/kubernetes-sigs/kueue/pull/2458)

### 2024-06-20T15:01:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2180926751)

> Actually, I synced with @trasc regarding to MultiKueue previous KEP, In conclusion, I agree with the current proposal, basically.

I'm sorry in advance if I ask stupid questions, but I still have some difficulty understanding the approach which I see continues to be implemented in https://github.com/kubernetes-sigs/kueue/pull/2458. 

Specifically:
- is it going to be a single AdmissionCheck per Job? In that case how a user can configure a single ClusterQueue to run multiple types of built-in jobs?
- will the new AdmissionChecks also run the built-in jobs, or the admins are expected to configure different admission checks for custom and built-in jobs?
- do we really need the new zoo of MultiKueue Admission checks? 

Can we at least consider a design where we still have a single MultiKueue admission check, but the custom jobs adapters are registered to it. I think it will make life on OnCall easier to have a single MutliKueue admission check that can be quickly identified by its name rather than a zoo of AdmissionChecks. It would also make admin users life easier to have a global configuration for the MK AC plugins, rather than doing this per ClusterQueue.

### 2024-06-20T15:04:15Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2180932104)

We are preparing a KEP for that.

### 2024-06-20T15:35:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2180998264)

Ok great!

### 2024-06-28T13:59:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2196994343)

> We are preparing a KEP for that.

That sounds great to me. I will review the submitted design soon.
Thank you.

- 2024-09-26T14:33:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2377151499)
- 2024-09-26T14:33:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-09-26T15:22:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2377279156)

/remove-lifecycle stale

- 2024-09-26T15:22:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-09-26T15:22:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2377279986)

@mszadkow Is there any progressing on your KEP?

### 2024-09-26T15:38:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2377318783)

We will probably postpone the KEP effort until after MK goes beta

### 2024-09-26T15:44:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2377333160)

> We will probably postpone the KEP effort until after MK goes beta

That makes sense. The KEP could move forward during the MK beta graduation if @mszadkow has time.
But, we can prioritize the MK beta beta graduation rather than this feature.

- 2024-12-25T16:15:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2561941912)
- 2024-12-25T16:15:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-28T19:45:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2564416513)

/remove-lifecycle stale

- 2024-12-28T19:45:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-01-13T08:47:57Z · @mimowo referenced in PR [#3953](https://github.com/kubernetes-sigs/kueue/pull/3953)
- 2025-03-28T20:14:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2762353723)
- 2025-03-28T20:14:18Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-04-27T20:57:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2833637325)
- 2025-04-27T20:57:47Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-04-28T00:35:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-2833733234)

/remove-lifecycle rotten

- 2025-04-28T00:35:22Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-07-07T09:11:48Z · @pramodbindal commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-3044109201)

Hi,
We at RedHat are adding MultiKueue feature in Tekton Pipelines.

This feature will allow PipelineRuns to be distributed across cluster. But PipelineRun being external framework we are not able to admit PipelineRun jobs in MultiKueue.

```
status:
  admission:
    clusterQueue: cluster-queue
    podSetAssignments:
    - count: 1
      flavors:
        tekton.dev/pipelineruns: default-flavor
      name: pod-set-1
      resourceUsage:
        tekton.dev/pipelineruns: "1"
  admissionChecks:
  - lastTransitionTime: "2025-07-04T13:44:14Z"
    message: No multikueue adapter found for owner kind "tekton.dev/v1, Kind=PipelineRun"
    name: sample-multikueue
    state: Rejected
```

Please let me know the process I need to follow to be able to admit my PipelineRun Workloads to MultiKueue.

> _FYI: I am able to admit PipelineRun workloads to single cluster setup._

### 2025-07-08T15:14:08Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-3049360756)

IIRC, this is pending at https://github.com/kubernetes-sigs/kueue/pull/2458 due to deprioritization.
However, I think this is still a valid feature request.

/remove-lifecycle rotten

- 2025-07-09T07:12:11Z · @mimowo referenced in issue [#5141](https://github.com/kubernetes-sigs/kueue/issues/5141)
- 2025-07-15T09:48:15Z · @khrm referenced in PR [#5981](https://github.com/kubernetes-sigs/kueue/pull/5981)
- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-09-08T07:27:37Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-3264963432)

FYI we have decided to go with the design merged in: https://github.com/kubernetes-sigs/kueue/pull/5981

~cc @Khurram~

### 2025-09-08T07:28:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-3264964784)

@khrm

### 2025-09-19T13:57:23Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-3312309161)

With https://github.com/kubernetes-sigs/kueue/pull/6760, I think we can mark this as done.

/close

- 2025-09-19T13:57:28Z · @k8s-ci-robot closed this (completed)
- 2025-09-19T13:57:29Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2349#issuecomment-3312309476)
- 2025-11-04T09:33:05Z · @khrm referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
