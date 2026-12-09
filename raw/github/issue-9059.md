---
kind: issue
number: 9059
title: "KubeRay integration: Support RayService as a top-level Job"
url: "https://github.com/kubernetes-sigs/kueue/issues/9059"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-09T13:18:00Z
updated: 2026-02-24T17:24:43Z
closed: 2026-02-24T07:01:38Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["Future-Outlier", "hiboyang", "mimowo"]
mentioned: ["andrewsykim", "future-outlier", "hiboyang", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9102, 9430, 9460]
reactions: 0
comments: 14
---

# Issue #9059: KubeRay integration: Support RayService as a top-level Job

## Description

**What would you like to be added**:

I would like to introduce support for RayService as a top-level Job, rather than via RayCluster.

**Why is this needed**:

To support dispatching RayService via MultiKueue, see related effort in KubeRay: https://github.com/ray-project/kuberay/issues/4486

Currently RayService can only be managed by Kueue at the RayCluster level, see https://kueue.sigs.k8s.io/docs/tasks/run/rayservices/ but this solution does not transfer fully to MultiKueue, because then the Gateway is not created on the worker cluster.

## Timeline

- 2026-02-09T13:18:02Z · @mimowo labels: added `kind/feature`

### 2026-02-09T13:19:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3871664052)

cc @hiboyang @andrewsykim

- 2026-02-09T13:19:52Z · @mimowo referenced in kuberay-project/kuberay issue [#4486](https://github.com/kuberay-project/kuberay/issues/4486)

### 2026-02-09T13:20:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3871669506)

/assign @hiboyang
Tentatively as Bo is already driving the effort.

- 2026-02-09T13:20:41Z · @k8s-ci-robot (bot): @mimowo: GitHub didn't allow me to assign the following users: hiboyang. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on th… · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3871669791)

### 2026-02-09T14:15:48Z · @Future-Outlier commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3871982629)

should we also consider autoscaler's case?

### 2026-02-09T14:16:56Z · @Future-Outlier commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3871990115)

I mean right now kueue works well with rayservice CR, but actually kueue didn't have rayserivce controller, we rely on raycluster controller, it is a little bit hacky IMO.

### 2026-02-09T15:03:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3872262523)

@Future-Outlier I need more context to better understand the questions, can you please elaborate? 

For now, the main usecase for making RayService top-level is MultiKueue. Here it is necessary to make sure Gateway is created on the worker cluster.

If we have more use-cases opened by this change, then great!

### 2026-02-09T17:22:11Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3872938767)

Yes, will be great to have RayService as top-level job to support MultiKueue. I will work on this, or chat with our internal team, to figure out people to work on this.

### 2026-02-10T01:45:11Z · @Future-Outlier commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3874850813)

Hi @mimowo,
In this folder we don’t have a RayService controller. It still works, but the structure looks a bit odd. Are we planning to add a RayService controller here?
https://github.com/kubernetes-sigs/kueue/tree/9a1de0101409e94adf3bc6ccc4e02831f587f987/pkg/controller/jobs

### 2026-02-10T06:03:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3875513552)

iiuc you say weird because the service controller will be in the job folder?

Yes, this is because Kueue historically we supported batch workloads, thus we introduced Job framework. Since then we havent figured out a better name than Job for whatever Kueue is managing.

### 2026-02-10T06:57:37Z · @Future-Outlier commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3875723390)

> iiuc you say weird because the service controller will be in the job folder?
> 
> Yes, this is because Kueue historically we supported batch workloads, thus we introduced Job framework. Since then we havent figured out a better name than Job for whatever Kueue is managing.

got it, thank you

- 2026-02-10T23:27:16Z · @hiboyang referenced in PR [#9102](https://github.com/kubernetes-sigs/kueue/pull/9102)

### 2026-02-16T22:19:40Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3910740840)

I got basic working with RayService as top level job: https://github.com/kubernetes-sigs/kueue/pull/9102

- 2026-02-23T09:15:41Z · @k8s-ci-robot closed this (completed)

### 2026-02-23T11:40:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3944264759)

/reopen
This yet requires making sure the rayservice is enabled in the integrations, or at least added there as disabled (commented out). 

Also, I would expect documentation before we can close.

- 2026-02-23T11:40:21Z · @k8s-ci-robot reopened this
- 2026-02-23T11:40:22Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3944265125)
- 2026-02-23T17:13:07Z · @hiboyang referenced in PR [#9430](https://github.com/kubernetes-sigs/kueue/pull/9430)
- 2026-02-24T07:01:38Z · @k8s-ci-robot closed this (completed)

### 2026-02-24T17:24:42Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9059#issuecomment-3953613210)

> /reopen This yet requires making sure the rayservice is enabled in the integrations, or at least added there as disabled (commented out).
> 
> Also, I would expect documentation before we can close.

This PR https://github.com/kubernetes-sigs/kueue/pull/9430 enabled rayservice in the integration:
```
    integrations:
      frameworks:
      - "batch/job"
      - "kubeflow.org/mpijob"
      - "ray.io/rayjob"
      - "ray.io/rayservice"
      - "ray.io/raycluster"
      - "jobset.x-k8s.io/jobset"
      - "trainer.kubeflow.org/trainjob"
```

Will create a follow-up PR to update RayService doc

- 2026-02-24T17:47:04Z · @hiboyang referenced in PR [#9460](https://github.com/kubernetes-sigs/kueue/pull/9460)
- 2026-03-03T18:16:59Z · @hiboyang referenced in PR [#9660](https://github.com/kubernetes-sigs/kueue/pull/9660)
- 2026-03-19T22:05:27Z · @hiboyang referenced in kubernetes/org issue [#6228](https://github.com/kubernetes/org/issues/6228)
- 2026-05-15T17:30:59Z · @kevin85421 referenced in issue [#11102](https://github.com/kubernetes-sigs/kueue/issues/11102)
