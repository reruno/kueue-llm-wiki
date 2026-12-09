---
kind: issue
number: 369
title: "Add Job interface to restrain the behaviors of different Job implementations"
url: "https://github.com/kubernetes-sigs/kueue/issues/369"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-09-05T07:29:16Z
updated: 2023-05-11T13:31:12Z
closed: 2023-05-11T13:31:11Z
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #369: Add Job interface to restrain the behaviors of different Job implementations

## Description

**What would you like to be added**:

Currently, we have a default integrated implementation of batchv1 job, we achieve the expected behaviors by the experiences of kubernetes, and most importantly, we know the project well.  

But for people who wants to implement a special controller in kueue, they have little knowledges and they may don't know where to start. Documents are great and always needed, but they're not binding. 

So we should make a contract known as interface in golang, which defines the behaviors of the various jobs. E.g.:

```
type Job interface {
	Suspend()
	UnSuspend()
	QueueName()
	IsSuspend() bool
	Start() error
	Stop() error
	ConstructWorkload() (*kueue.Workload, error)
}
````

And we can wrap batch job like below, `BatchJob` is an  implement of kueue.Job

```
type BatchJob struct {
	job batchv1.Job
}
```      

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-09-05T07:29:16Z · @kerthcet labels: added `kind/feature`

### 2022-09-05T18:38:05Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1237382286)

That sounds great!
The job interface helps support Kueue with custom jobs such as TFJob, PytorchJob, and MPIJob in `kubeflow/training-operator` and `kubeflow/mpi-operator/v2`.

### 2022-09-06T14:00:25Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1238193440)

I would also add some form of `InjectNodeAffinity`

### 2022-09-12T14:14:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1243806439)

> I would also add some form of `InjectNodeAffinity`

Does this mean the following?

https://github.com/kubernetes-sigs/kueue/blob/6e403b517b8a3bfcc71b7ded10be9ca9d8634c5b/pkg/controller/workload/job/job_controller.go#L263-L278

### 2022-09-12T14:17:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1243810396)

yes

### 2022-09-12T14:17:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1243811176)

SGTM

- 2022-12-11T14:21:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1345567785)
- 2022-12-11T14:21:15Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-12-11T14:25:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1345568726)

/lifecycle frozen

- 2022-12-11T14:25:33Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`

### 2023-01-09T02:29:39Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375034684)

We have a plan to integrate with other workloads, also see https://github.com/kubernetes-sigs/kueue/issues/499, I'd like to write a design doc at first.
/assign

- 2023-01-09T02:29:40Z · @k8s-ci-robot assigned @kerthcet

### 2023-01-09T03:02:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375046245)

I'm also working on the kubeflow project.

So I'm thinking of giving feedback on the design doc since I'd like to support Kueue with training-operator and mpi-operator v2.

### 2023-01-09T03:10:58Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375053420)

Thanks @tenzen-y , when you're ready, plz also cc me, thanks.

### 2023-01-09T13:35:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375636020)

From the messages above, I'm not sure who is writing the design doc. It sounds like @kerthcet, is that correct?

### 2023-01-09T13:38:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375639464)

> From the messages above, I'm not sure who is writing the design doc. It sounds like @kerthcet, is that correct?

Probably, @kerthcet is writing the doc.

### 2023-01-09T13:41:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375642625)

If @kerthcet doesn't have enough time, I can write it.

### 2023-01-09T14:30:09Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375708951)

Yes, I'm writing now, almost finished.

### 2023-01-09T14:56:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1375746053)

Sounds great.

- 2023-01-16T04:10:53Z · @kerthcet referenced in PR [#505](https://github.com/kubernetes-sigs/kueue/pull/505)
- 2023-01-20T20:02:06Z · @tenzen-y referenced in kubeflow/common PR [#196](https://github.com/kubeflow/common/pull/196)

### 2023-01-20T20:13:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1398881020)

@kerthcet do you have a draft to share? It might be beneficial to provide you feedback already.

- 2023-01-24T16:18:58Z · @alculquicondor referenced in issue [#65](https://github.com/kubernetes-sigs/kueue/issues/65)

### 2023-01-24T16:19:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1402218840)

Oh, from slack, it seems that Kante is OOO until the end of the month

### 2023-01-24T16:20:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1402220422)

Thank you for letting us know.

- 2023-01-24T18:59:52Z · @tenzen-y referenced in kubeflow/mpi-operator issue [#505](https://github.com/kubeflow/mpi-operator/issues/505)
- 2023-01-30T10:27:32Z · @kerthcet referenced in PR [#537](https://github.com/kubernetes-sigs/kueue/pull/537)

### 2023-01-30T10:28:28Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1408365844)

FYI https://github.com/kubernetes-sigs/kueue/pull/537 KEP is ready for first round of review.

- 2023-02-02T10:57:44Z · @kerthcet referenced in PR [#544](https://github.com/kubernetes-sigs/kueue/pull/544)
- 2023-03-08T14:07:45Z · @mimowo referenced in PR [#616](https://github.com/kubernetes-sigs/kueue/pull/616)
- 2023-03-09T13:34:20Z · @mimowo referenced in PR [#619](https://github.com/kubernetes-sigs/kueue/pull/619)
- 2023-03-13T11:21:40Z · @mimowo referenced in PR [#627](https://github.com/kubernetes-sigs/kueue/pull/627)
- 2023-03-14T17:46:19Z · @mimowo referenced in PR [#631](https://github.com/kubernetes-sigs/kueue/pull/631)
- 2023-03-15T09:22:44Z · @mimowo referenced in PR [#633](https://github.com/kubernetes-sigs/kueue/pull/633)
- 2023-03-16T14:53:19Z · @mimowo referenced in PR [#640](https://github.com/kubernetes-sigs/kueue/pull/640)

### 2023-05-11T13:31:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1544017310)

This is completed

/close

- 2023-05-11T13:31:11Z · @k8s-ci-robot closed this (completed)
- 2023-05-11T13:31:12Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/369#issuecomment-1544017504)
