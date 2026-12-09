---
kind: issue
number: 6865
title: "Kubeflow Trainer v2 integration follow ups"
url: "https://github.com/kubernetes-sigs/kueue/issues/6865"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-16T18:57:15Z
updated: 2025-10-03T12:10:59Z
closed: 2025-10-03T12:10:59Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kaisoz"]
participants: ["andreyvelich", "izturn", "kaisoz", "kannon92", "mimowo", "tenzen-y"]
mentioned: ["andreyvelich", "astefanutti", "izturn", "kaisoz", "mimowo", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7056, 7135]
reactions: 2
comments: 33
---

# Issue #6865: Kubeflow Trainer v2 integration follow ups

## Description

**What would you like to be cleaned**:

This is to address remaining comments to https://github.com/kubernetes-sigs/kueue/pull/6597

1. Don't lookup the JobSet object in the GenericJob implementation
2. Don't use the Background context, instead use the "request" context from PodSets() etc.

**Why is this needed**:
1 because:
a) JobSet should be an implementation detail of the Trainer which might be replaced in the future
b) it creates tricky race conditions to reason about, because the JobSet may not be immediately created
c) it couples the JobSet API version used for Trainer with the version we integrate with

Instead, helpers exposed by the Trainer should be used, but they require releasing 2.0.1.

2. becuase:
1. background context cannot be cancelled, so the goroutine leaks / remains running even if the main Kueue goroutine is terminated
2. the "request" context may have more data to log, like the workload name etc.

## Timeline

- 2025-09-16T18:57:16Z · @mimowo labels: added `kind/cleanup`

### 2025-09-16T18:57:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3299972923)

/assign @kaisoz 
Who I think is already looking into the follow ups.
cc @tenzen-y @andreyvelich @astefanutti

- 2025-09-16T18:57:55Z · @k8s-ci-robot assigned @kaisoz
- 2025-09-16T18:58:12Z · @mimowo referenced in PR [#6597](https://github.com/kubernetes-sigs/kueue/pull/6597)
- 2025-09-16T20:11:55Z · @kannon92 referenced in issue [#5719](https://github.com/kubernetes-sigs/kueue/issues/5719)

### 2025-09-17T18:50:26Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3304183999)

Also can we add a page in our site for trainer?

cc @andreyvelich @kaisoz

### 2025-09-18T08:09:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3306034787)

For sure we need docs, but we can add docs post code release, potentially. 

So, I would prefer to focus on addressing the code follow ups.

### 2025-09-24T08:21:05Z · @izturn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327164428)

Just tried the current code and it doesn’t seem to work in **TAS** mode. Looks like the Pods don’t get the proper podset/workload labels and annotations when they start up(at `RunWithPodSetsInfo`). Because of that, the ungater can’t find the matching Pods(at `podsForPodSet`), so the scheduling gate never gets removed and the pods just stays stuck in **Pending**. @kaisoz

- 2025-09-24T08:35:57Z · @mimowo referenced in kubeflow/trainer PR [#2785](https://github.com/kubeflow/trainer/pull/2785)

### 2025-09-24T08:36:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327223961)

Yes, this is the current "known limitation" due to the fact that Trainer v2 does not allow to update the podSetOverrides with labels & annotations, see open issue: https://github.com/kubernetes-sigs/kueue/issues/6865

It would be great to work on resoling this limitation.

cc @mwysokin

- 2025-09-24T09:18:43Z · @izturn referenced in PR [#6984](https://github.com/kubernetes-sigs/kueue/pull/6984)

### 2025-09-24T09:30:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327430352)

Actually, there might be a dirty workaround inside Kueue. We could access the JobSet object and inject the labels & annotations before unsuspending in the Resume phase. 

If we have a PR, I could support it as a "temporary fix" while waiting for Trainer v2 fixes.

### 2025-09-24T09:30:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327431459)

cc @kaisoz @andreyvelich @tenzen-y

### 2025-09-24T09:38:12Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327460877)

> Actually, there might be a dirty workaround inside Kueue. We could access the JobSet object and inject the labels & annotations before unsuspending in the Resume phase. 
> 
> If we have a PR, I could support it as a "temporary fix" while waiting for Trainer v2 fixes.

Unfortunately that won't work @mimowo because the trainjob controller reconciles the jobset and removes the labels and annotations (I've tried this already)

### 2025-09-24T09:53:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327519863)

Got it, what about mutating the Trainer's Runtime object before resuming

### 2025-09-24T09:57:54Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327536113)

@mimowo @kaisoz Can we configure those labels/annotations in the Runtime before TrainJob is created?
Or labels must be set by the Kueue controller ?

### 2025-09-24T10:03:11Z · @izturn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327556400)

the `podsForPodSet`'s filter is the podset & workload's name, so i guess they can't be configured?

> [@mimowo](https://github.com/mimowo) [@kaisoz](https://github.com/kaisoz) Can we configure those labels/annotations in the Runtime before TrainJob is created? Or labels must be set by the Kueue controller ?

### 2025-09-24T10:13:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327604965)

> Can we configure those labels/annotations in the Runtime before TrainJob is created?

before created I don't think, because Kueue may admit / evict multiple times during lifetime.

We could however "modify" the TainerRuntime object, unless it is explicitly prohibited by a webhook?

### 2025-09-24T11:15:41Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327886223)

>before created I don't think, because Kueue may admit / evict multiple times during lifetime.

Does Kueue modify the TAS labels during admission or eviction ?

### 2025-09-24T11:20:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327912425)

> Does Kueue modify the TAS labels during admission or eviction ?

Both

### 2025-09-24T11:39:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3327990454)

@izturn one more thought - can you check using "main" Kueue. I suspect that maybe there is a difference after we stopped injecting the "tas" label. Still, we will not support the "implicit" mode, but I suspect that "required" and "preferred" modes have a chance to work.

### 2025-09-24T15:02:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3329140412)

Additionally, I would like to narrow down the below annotation usage by renaming to `kueue.x-k8s.io/trainjob-override-idx` so that we can avoid accidentally introduce the annotation to different places.

https://github.com/kubernetes-sigs/kueue/blob/4c66b01c67e972c7250eeeb8ffeb87ccf961054a/pkg/controller/jobs/kubeflow/trainjob/trainjob_controller.go#L53

### 2025-09-24T15:07:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3329173383)

Ultimately I think the podSetOverrides should have the 'manager' field, then the annotation would not be needed. I discussed this with  Tomas and we came up with the annotation idea as a workaround, so that Kueue can know which overrides are done by Kueue and which by user.

### 2025-09-24T20:48:20Z · @kaisoz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3330662735)

> Got it, what about mutating the Trainer's Runtime object before resuming

I think that should work! Although it'd make both the `RunWithPodsetsInfo` and `RestorePodSetsInfo` a bit more complicated. Do you want me to try that out or better wait for Trainer PR to sink in?

### 2025-09-24T20:49:17Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3330665202)

> Additionally, I would like to narrow down the below annotation usage by renaming to `kueue.x-k8s.io/trainjob-override-idx` so that we can avoid accidentally introduce the annotation to different places.
> 
> [kueue/pkg/controller/jobs/kubeflow/trainjob/trainjob_controller.go](https://github.com/kubernetes-sigs/kueue/blob/4c66b01c67e972c7250eeeb8ffeb87ccf961054a/pkg/controller/jobs/kubeflow/trainjob/trainjob_controller.go#L53)
> 
> Line 53 in [4c66b01](/kubernetes-sigs/kueue/commit/4c66b01c67e972c7250eeeb8ffeb87ccf961054a)
> 
>  FirstOverrideIdx = "kueue.x-k8s.io/override-idx"

As @mimowo said, this is a workaround,but anyway I can rename the annotation 👍🏻

- 2025-09-24T21:02:16Z · @kaisoz referenced in PR [#6997](https://github.com/kubernetes-sigs/kueue/pull/6997)

### 2025-09-25T01:53:50Z · @izturn commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3331398190)

> [@izturn](https://github.com/izturn) one more thought - can you check using "main" Kueue. I suspect that maybe there is a difference after we stopped injecting the "tas" label. Still, we will not support the "implicit" mode, but I suspect that "required" and "preferred" modes have a chance to work.

Sure, I can try again. But tbh, as a beginner, I don’t really understand what you mean by the “main” kueue things. I’m not sure how to do that. Could you walk me through it with a bit more detail? Thanks!

### 2025-09-25T05:12:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3332174856)

> Ultimately I think the podSetOverrides should have the 'manager' field, then the annotation would not be needed. I discussed this with Tomas and we came up with the annotation idea as a workaround, so that Kueue can know which overrides are done by Kueue and which by user.

We probably need to generize the case for manager, then propose it to KF Trainer and it will not contain in the next Kueue release (v0.14).
Meanwhile, I would like to use `kueue.x-k8s.io/trainjob-override-idx` or `alpha.kueue.x-k8s.io/trainjob-override-idx` annotation.
I'm leaning towards annotation with "alpha" prefix since it should be a temporary annotation.

### 2025-09-25T05:40:51Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3332234581)

Regarding the alpha prefix I think there used to be this guidance in the past, but the API reviewers moved away from putting maturity level into the label or annotation name. I added the backOffLinitPerIndex feature which introduces annotation and I wasn't asked to add the prefix. Also I see other Alpha annotations in 1.34 not adding this https://kubernetes.io/docs/reference/labels-annotations-taints/?utm_source=chatgpt.com#applyset-kubernetes-io-additional-namespaces
so the maturity level is emphasized in the docs, but not in the annotation name.

I think if we just add to comment: This is alpha level annotation it should be enough. We could also call it deprecated already which maybe is better maturity level. I will open an issue in trainer.

### 2025-09-25T08:08:33Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3332726216)

As part of this cleanup task we can unexport the const field

- 2025-09-25T08:26:31Z · @mimowo referenced in kubeflow/trainer issue [#2856](https://github.com/kubeflow/trainer/issues/2856)

### 2025-09-25T11:11:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3333446607)

> Regarding the alpha prefix I think there used to be this guidance in the past, but the API reviewers moved away from putting maturity level into the label or annotation name. I added the backOffLinitPerIndex feature which introduces annotation and I wasn't asked to add the prefix. Also I see other Alpha annotations in 1.34 not adding this https://kubernetes.io/docs/reference/labels-annotations-taints/?utm_source=chatgpt.com#applyset-kubernetes-io-additional-namespaces so the maturity level is emphasized in the docs, but not in the annotation name.
> 
> I think if we just add to comment: This is alpha level annotation it should be enough. We could also call it deprecated already which maybe is better maturity level. I will open an issue in trainer.

That makes sense. In that case, let's use `kueue.x-k8s.io/trainjob-override-idx`.

### 2025-09-25T12:49:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3333778176)

> > [@izturn](https://github.com/izturn) one more thought - can you check using "main" Kueue. I suspect that maybe there is a difference after we stopped injecting the "tas" label. Still, we will not support the "implicit" mode, but I suspect that "required" and "preferred" modes have a chance to work.
> 
> Sure, I can try again. But tbh, as a beginner, I don’t really understand what you mean by the “main” kueue things. I’m not sure how to do that. Could you walk me through it with a bit more detail? Thanks!

Sure, by "main" I meant the latest build of Kueue from the main branch. You can install for example following https://kueue.sigs.k8s.io/docs/installation/#install-the-latest-development-version

However, I think it will not work anyway on the second thought, because we would not be able to inject the "workload" annotation :/

### 2025-09-26T01:49:11Z · @izturn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3336499060)

> > > [@izturn](https://github.com/izturn) one more thought - can you check using "main" Kueue. I suspect that maybe there is a difference after we stopped injecting the "tas" label. Still, we will not support the "implicit" mode, but I suspect that "required" and "preferred" modes have a chance to work.
> > 
> > 
> > Sure, I can try again. But tbh, as a beginner, I don’t really understand what you mean by the “main” kueue things. I’m not sure how to do that. Could you walk me through it with a bit more detail? Thanks!
> 
> Sure, by "main" I meant the latest build of Kueue from the main branch. You can install for example following https://kueue.sigs.k8s.io/docs/installation/#install-the-latest-development-version
> 
> However, I think it will not work anyway on the second thought, because we would not be able to inject the "workload" annotation :/

Oh, got it. My reply above was actually based on testing with the main branch.

- 2025-09-28T19:58:14Z · @kaisoz referenced in PR [#7030](https://github.com/kubernetes-sigs/kueue/pull/7030)
- 2025-09-28T21:55:02Z · @kaisoz referenced in PR [#7031](https://github.com/kubernetes-sigs/kueue/pull/7031)
- 2025-09-29T14:39:58Z · @kaisoz referenced in PR [#7056](https://github.com/kubernetes-sigs/kueue/pull/7056)
- 2025-09-29T16:18:27Z · @k8s-ci-robot closed this (completed)

### 2025-09-30T08:20:25Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3350610114)

/reopen 

closed by mistake, `2` should still be addressed

- 2025-09-30T08:20:30Z · @k8s-ci-robot reopened this
- 2025-09-30T08:20:31Z · @k8s-ci-robot (bot): @kaisoz: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3350610748)

### 2025-09-30T09:42:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3351002317)

@mimowo @kaisoz Additionally, I would request 2 things as I mentioned in https://github.com/kubernetes-sigs/kueue/pull/7030#pullrequestreview-3283582303.

### 2025-09-30T10:52:21Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3351349757)

> [@mimowo](https://github.com/mimowo) [@kaisoz](https://github.com/kaisoz) Additionally, I would request 2 things as I mentioned in [#7030 (review)](https://github.com/kubernetes-sigs/kueue/pull/7030#pullrequestreview-3283582303).

Hi @tenzen-y , just saw this, I'll take care of it 😊

### 2025-09-30T10:56:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3351365967)

> > [@mimowo](https://github.com/mimowo) [@kaisoz](https://github.com/kaisoz) Additionally, I would request 2 things as I mentioned in [#7030 (review)](https://github.com/kubernetes-sigs/kueue/pull/7030#pullrequestreview-3283582303).
> 
> Hi [@tenzen-y](https://github.com/tenzen-y) , just saw this, I'll take care of it 😊

Thank you!

### 2025-09-30T15:00:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3352627307)

x-ref: https://github.com/kubernetes-sigs/kueue/pull/7081#discussion_r2391731893

### 2025-10-01T07:39:32Z · @kaisoz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6865#issuecomment-3355135148)

> x-ref: [#7081 (comment)](https://github.com/kubernetes-sigs/kueue/pull/7081#discussion_r2391731893)

PR ready @tenzen-y  https://github.com/kubernetes-sigs/kueue/pull/7110
Thanks!

- 2025-10-03T08:04:21Z · @kaisoz referenced in PR [#7135](https://github.com/kubernetes-sigs/kueue/pull/7135)
- 2025-10-03T12:10:59Z · @k8s-ci-robot closed this (completed)
- 2025-10-03T12:25:11Z · @mimowo referenced in issue [#7156](https://github.com/kubernetes-sigs/kueue/issues/7156)
