---
kind: issue
number: 6480
title: "Allow Pods to identify the workload which admitted them without the \"kueue.x-k8s.io/workload\" annotation"
url: "https://github.com/kubernetes-sigs/kueue/issues/6480"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-06T11:27:05Z
updated: 2026-03-19T09:01:25Z
closed: 2026-03-19T09:01:24Z
labels: ["kind/feature", "priority/important-soon", "lifecycle/stale"]
milestone: null
assignees: ["mimowo"]
participants: ["ichekrygin", "mimowo", "yaroslava-serdiuk"]
mentioned: ["ichekrygin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 19
---

# Issue #6480: Allow Pods to identify the workload which admitted them without the "kueue.x-k8s.io/workload" annotation

## Description

**What would you like to be added**:

Currently we use the "kueue.x-k8s.io/workload" annotation introduced for TopologyUngater to identify the Workload which admitted the Pods. The workload is needed as it contains the TopologyAssignment.

I expect we could use the current indexer for Workloads, we just need to pass the Job GVK and Job name to the pods. So, I propose to have the two annotations instead:
- kueue.x-k8s.io/job-name (example MyJob)
- kueue.x-k8s.io/job-gvk (example batch/v1.Job)

By combining this information TopologyUngater can find the workload by using the current Workload indexing mechanism.

**Why is this needed**:

- as a prerequisite for TAS and ElasticJobs integration, because in ElasticJobs the workload may change during lifetime of the Job, whilst the current approach assumes the "workload" annotation remains not mutated for Pods.
- for ElasticJobs to follow the pattern of ungating in a dedicated controller, offloading the main Job reconciler.

## Timeline

- 2025-08-06T11:27:06Z · @mimowo labels: added `kind/feature`

### 2025-08-06T11:27:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3159769985)

cc @tenzen-y @ichekrygin

### 2025-08-06T15:54:32Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3160723067)

> Currently we use the "kueue.x-k8s.io/workload" annotation introduced for TopologyUngater to identify the Workload which admitted the Pods.

To clarify, which object does the annotation apply to?

### 2025-08-06T16:04:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3160754535)

It is set on the Jobs managed by Kueue in the PodTemplate on admission, as a result it lands on the Pods.

### 2025-08-06T16:10:51Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3160773963)

>It is set on the Jobs managed by Kueue in the PodTemplate on admission, as a result it lands on the Pods.

Sorry if this is a naive question, just want to make sure I fully understand.

Are we saying that the `Job` object is annotated with workload information at the time of admission? If so, that doesn't seem quite right to me.

As I understand it, the `Job` is the *parent* of the `Workload`, and it's created (and admitted) before the corresponding `Workload` exists. That is, unless we're talking about a **MultiKueue** context, where the remote `Job` may be created *after* the workload has already been admitted, effectively reversing the usual order.

Just to clarify, are we specifically discussing the MultiKueue case here?

### 2025-08-06T16:37:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3160847017)

> Are we saying that the Job object is annotated with workload information at the time of admission? If so, that doesn't seem quite right to me.

Yes, we have a generic mechanism in Kueue which modifies the Job on admission (suspend-> false, but also injects nodeSelectors, tolerations, schedulingGates, but also annotations, which is used in this context). 

> As I understand it, the Job is the parent of the Workload, and it's created (and admitted) before the corresponding Workload exists.

Job is created before Workload exists, but is admitted along with the workload. Technically it is workload that is admitted, Job just "follows".

> Just to clarify, are we specifically discussing the MultiKueue case here?

I didn't mean MultiKueue.

### 2025-08-06T17:33:20Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3161002932)

I think I may be conflating two different meanings of "admission", specifically, Kubernetes Job admission during create/update, and Kueue workload admission.

> "Job is created before Workload exists, but is admitted along with the workload."

From a Kubernetes perspective, the Job is considered *admitted* when it is created by the API server. So it might be helpful to disambiguate what’s meant by "admitted along with the workload".

### 2025-08-06T17:47:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3161042329)

Ah yes, I meant Job admission a bit informally here, meaning the update to unsuspend the Job and inject various Kueue bits, following the admission of the associated Workload. 

Actually, we very rarely in the context Kueue think of admission as creation. Indeed the terminology is also used in core k8s too for object creation. afaik kubełet is using the term of admission for the process of accepting new Pod scheduling. Finally Workload admission could also mean by API server or Kueue. So by default admission to me means by Kueue. On top of that for Jobs it means that the related Workload is admitted.

### 2025-08-06T18:02:28Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3161081300)

> So by default, admission to me means by Kueue.

Thank you for the clarification.

With that out of the way, let me ask the following:
Today, the `Job` is the *parent* object of the `Workload` (or multiple workloads, in the case of ElasticJobs). Kueue already uses the Job’s `controllerOwnerReference` to locate the corresponding workload(s). From what I understand, both the Job's pods and the Job's workload share the same *parent*, the Job itself.

Therefore, it should be possible to associate a workload with its pods by using said owner reference, without needing additional annotations. Do I have that correct?

### 2025-08-06T18:13:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3161117559)

Not really, for many integrations there are multiple layers in between Pods and the Job that owns the Workload: JobSet, AppWrapper, LWS, RayCluster, probably more.

Sometimes the number of owners in the chain may be tricky for example for AppWrapper.

Thus to make the mechanism of ungating pods in TAG generic we relied on the annotation, but this is not compatible with WorkloadSlices.

Actually, this is also partly why I liked the WorkloadResize idea to maintain the 1:1 correspondence. Nowe we need to work carefully to relax it l for the features like TAS or MultiKueue, or use WorkloadResize. I'm trying to make sure it is not a blocker for TAS in case we decide to support many workloads per Job, but this is a conceptaul change.

### 2025-08-06T18:25:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3161159215)

Maybe instead of the proposal as in the issue we can just simply walk up the chain as we already have a helper and index the result, this should work too. I will think it more.

### 2025-08-06T19:28:20Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3161333893)

Perhaps, another alternative could be pushing down the functionality of "finding" or "operating" on workload pods to the Job interface implementation, with some generic helpers for common use cases (i.e., immediate parent, etc.)

### 2025-09-09T17:09:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3271587966)

/assign

- 2025-09-09T17:09:33Z · @k8s-ci-robot assigned @mimowo
- 2025-12-08T18:04:31Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3628348792)
- 2025-12-08T18:04:33Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-10T09:57:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3636267714)

/remove-lifecycle stale

- 2025-12-10T09:57:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-10T10:02:02Z · @mimowo referenced in issue [#8160](https://github.com/kubernetes-sigs/kueue/issues/8160)

### 2025-12-17T09:36:38Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3664500382)

/cc

### 2025-12-19T08:23:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-3674067182)

/priority important-soon

- 2025-12-19T08:23:45Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-03-19T08:44:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-4088641102)
- 2026-03-19T08:44:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:01:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-4088719954)

/close
The problem is already solved with the workload-slice-name annotation

- 2026-03-19T09:01:24Z · @k8s-ci-robot closed this (completed)
- 2026-03-19T09:01:25Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6480#issuecomment-4088720428)
