---
kind: issue
number: 420
title: "Allow partial admission of jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/420"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-10-18T20:26:05Z
updated: 2023-06-07T12:50:16Z
closed: 2023-06-07T12:50:15Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["ahaysx", "ahg-g", "alculquicondor", "kannon92", "kerthcet", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [763, 771]
reactions: 0
comments: 19
---

# Issue #420: Allow partial admission of jobs

## Description

**What would you like to be added**:

A mode of operation that allows partial admission of jobs, for example if parallelism is x and there is only quota available for y < x, then jobs should still be admitted. 

In this mode, the job needs to specify some minimum number of pods that is less than parallelism. To force the job controller to start only what was allowed, we need to reset parallelism to match the partial assignment, we can do that in the same update request that unsuspends the job

**Why is this needed**:

Not all jobs require all-or-nothing.

**Completion requirements**:

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-10-18T20:26:05Z · @ahg-g labels: added `kind/feature`

### 2023-01-03T15:33:33Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1369907464)

I'm interested in tackling this feature.  If there is no object, I will assign it to me and I will attempt a design doc first.  

/assign @kannon92

- 2023-01-03T15:33:34Z · @k8s-ci-robot assigned @kannon92

### 2023-01-03T19:03:40Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1370123659)

> A mode of operation that allows partial admission of jobs, for example if parallelism is x and there is only quota available for y < x, then jobs should still be admitted.

So I am reading this as we probably want some kueue configuration option to allow this globally?

I know that we probably want to implement this without "hard-coding" anything on the Job API as we want Kueue to be a general solution for workloads other than the Job API.  So I am a bit confused on where this item should live?  A user will submit a Job with a CQ annotation so I don't think it should be an API field on the Job API.   

Should a user opt-in into this via a CQ setting?  Or do we want a global setting in the Kueue Configuration that allows this behavior if an admin enables it?

### 2023-01-03T19:42:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1370156668)

> So I am reading this as we probably want some kueue configuration option to allow this globally?

No, the each workload should dictate whether they can handle lower parallelism.

It probably needs to be an annotation for now.

I think we might be able to justify a field upstream, if we offer some behavior for it. For example, you could have the job controller stop retrying pod creations if it has reached the `minParallelism` and the last pod creation failed because of lack of ResourceQuota. But I'm just thinking out-loud.

### 2023-01-09T17:56:04Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1376026498)

I'm afraid I may not have the time to tackle this in the short term.  /unassign @kannon92

- 2023-01-09T17:56:10Z · @kannon92 unassigned @kannon92

### 2023-02-06T14:56:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1419214572)

MPIJob has a parameter like this, although not properly supported kubeflow/mpi-operator#518

### 2023-02-17T03:05:45Z · @ahaysx commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1434032904)

A few questions

1. Should a `min-parallelism` annotation be hooked into the all-or-nothing scheduling feature? For example, if a Kueue has `waitForPodsReady` enabled, should the annotation replace parallelism when determining `PodsReady`? Or are you just asking to consider this annotation when admitting for quota.
2. Do you want this feature to be gated at the Kueue level? Or should the annotation always be respected?
3. By design doc are you looking for a KEP or something more informal.

### 2023-02-17T04:03:51Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1434066216)

> Should a min-parallelism annotation be hooked into the all-or-nothing scheduling feature? 

I think it's independent of `waitForPodsReady`, currently we only admit the job iff there's enough quota for parallelism or completions pods, with the feature enabled, `min-parallelism` pods is enough. But we may also treat job ready when `min-parallelism` is reached, so we should also change the codes with `waitForPodsReady`.

> Do you want this feature to be gated at the Kueue level? Or should the annotation always be respected?

I think we can have a flag like `waitForPodsReady`.

> By design doc are you looking for a KEP or something more informal.

Yes, see https://github.com/kubernetes-sigs/kueue/tree/main/keps

Some thoughts, I think we should implant the field to Workload maybe inside the PodSet, to make it awared by Kueue, one more thing is should we also record the original parallelism?

### 2023-02-17T13:28:29Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1434651885)

There are two things at play here:
- How to define and support min-parallelism in an abstract way. This usually implies changes to the Workload API and the admission logic.
- How to apply the selected parallelism to the (custom) job API. In the case of a kubernetes Job, we probably need to update the `parallelism` field itself, before setting `suspend=false`.

> Do you want this feature to be gated at the Kueue level? Or should the annotation always be respected?

Since the annotation is opt-in, I don't see why we need a gate.

- 2023-03-15T15:59:25Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-03-22T07:22:12Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1479029952)

Probably, we want to add this feature for the MPIJob with Elastic Training (Elastic Horovod). Also, PytorchJob has Elastic Training mode.

### 2023-03-22T13:52:54Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1479607501)

This is simpler than elastic. Here we want to start a job with Y pods (where Y>=X), and keep the number at Y during the life of the job.

### 2023-03-22T15:55:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1479834242)

> This is simpler than elastic. Here we want to start a job with Y pods (where Y>=X), and keep the number at Y during the life of the job.

Ah, I see. Thanks for clarifying.

### 2023-05-10T08:51:27Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1541604995)

/assign

- 2023-05-10T08:51:28Z · @k8s-ci-robot assigned @trasc

### 2023-05-10T09:24:10Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1541725853)

Do we need a KEP for this?

The way I see it: 

After #756 we will have a way of knowing the number of pods for which the admission was done 

https://github.com/epam/kubernetes-kueue/blob/0d840050ad4a09f36b00db2988552955db46898b/apis/kueue/v1beta1/workload_types.go#LL67C1-L84C2

What's still needed:
+ core
  - a way to mark that a podSet accepts partial admission (likely API change)
  - if the case, try the flavor assigment with lower pod count
  - prepare the job for partial execution,  this should be done similary to the way node selectors are handled (likely with restore mechanism)
+ batch/job 
  - a way to mark that a job supports partial admission (likely annotation)
  - implement set/restore parallelism for partial admission
  - change the job vs workload equivalent function to account for partial admission

### 2023-05-10T10:23:07Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1541881007)

If we don't need to modify any APIs (adding new APIs), I'm ok with no KEP.
@alculquicondor WDYT?

### 2023-05-10T12:37:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1542137238)

We need to add new APIs. Otherwise how do users communicate that they are ok with partial admission. And how do we communicate back to the user what was the decision taken?

And the implementation might not be trivial. So a KEP helps put everything in perspective. As the project grows, we might be requiring more KEPs.

### 2023-05-10T12:39:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1542139573)

> And the implementation might not be trivial. So a KEP helps put everything in perspective. As the project grows, we might be requiring more KEPs.

That's right.

- 2023-05-11T10:33:00Z · @trasc referenced in PR [#763](https://github.com/kubernetes-sigs/kueue/pull/763)
- 2023-05-15T12:48:22Z · @trasc referenced in PR [#771](https://github.com/kubernetes-sigs/kueue/pull/771)
- 2023-05-19T08:36:26Z · @trasc referenced in issue [#783](https://github.com/kubernetes-sigs/kueue/issues/783)
- 2023-05-24T14:47:23Z · @trasc referenced in PR [#806](https://github.com/kubernetes-sigs/kueue/pull/806)
- 2023-05-25T18:14:54Z · @k8s-ci-robot closed this (completed)

### 2023-05-25T18:52:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1563363898)

/reopn

#763 was only the high level design

### 2023-05-26T04:09:11Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1563784798)

/reopen

- 2023-05-26T04:09:15Z · @k8s-ci-robot (bot): @kerthcet: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/420#issuecomment-1563784833)
- 2023-05-26T04:09:15Z · @k8s-ci-robot reopened this
- 2023-06-07T12:50:16Z · @k8s-ci-robot closed this (completed)
