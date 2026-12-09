---
kind: issue
number: 65
title: "Support kubeflow's MPIJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/65"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-02-24T19:12:56Z
updated: 2023-03-03T14:56:59Z
closed: 2023-03-03T14:56:59Z
labels: ["kind/feature", "priority/important-longterm", "lifecycle/frozen", "kind/grand-feature"]
milestone: null
assignees: ["mimowo"]
participants: ["ahg-g", "alculquicondor", "denkensk", "kerthcet", "mimowo", "tenzen-y", "zvonkok"]
mentioned: ["alculquicondor", "arangogutierrez", "kerthcet", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [578]
reactions: 0
comments: 15
---

# Issue #65: Support kubeflow's MPIJob

## Description

That is kubeflow's mpi-operator. We could have started with other custom jobs, but this one seems important enough for our audience.

They currently don't have a suspend field, so we need to add it. Then, we program the controller based on the existing kueue job-controller.

/label feature
/size L
/priority important-longterm

## Timeline

- 2022-02-24T19:12:58Z · @k8s-ci-robot (bot): @alculquicondor: The label(s) `/label feature ` cannot be applied. These labels are supported: `api-review, tide/merge-method-merge, tide/merge-method-rebase, tide/merge-method-squash, team/katacoda, refactor` · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1050174624)
- 2022-02-24T19:12:58Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2022-02-24T19:13:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1050174927)

/kind feature

- 2022-02-24T19:13:10Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-02-24T19:13:45Z · @alculquicondor labels: added `size/L`
- 2022-02-24T19:14:09Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-02-25T08:57:03Z · @zvonkok commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1050660182)

Just out of curiosity how many ranks are you going to test? Are you also looking into different distributions frameworks besides Horovod?

### 2022-02-25T10:47:04Z · @denkensk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1050744149)

> Just out of curiosity how many ranks are you going to test? 

Any suggestions? I think our first step is to choose a small number of ranks (for example 3 ) to ensure that the whole process is feasible.

> Are you also looking into different distributions frameworks besides Horovod?

I think Kueue is agnostic about the framework. Whether it is Horovrd or pytorch, as long as it can be launched by MPI through mpi-operator, it is fine.

### 2022-02-25T11:07:46Z · @zvonkok commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1050758287)

@ArangoGutierrez Help me out, what was the critical amount of ranks aka nodes where we have seen bad scaling for the MPI operator?

### 2022-02-25T14:55:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1050923851)

Sorry, we are not planning to implement an MPIJob. We are planning to support queuing for the existing kubeflow mpi-operator https://github.com/kubeflow/mpi-operator/tree/master/v2

I think your questions fit better in that repository.

- 2022-02-25T14:55:40Z · @alculquicondor changed the title from "Support MPIJob"
- 2022-02-25T21:09:20Z · @ahg-g referenced in issue [#74](https://github.com/kubernetes-sigs/kueue/issues/74)
- 2022-03-01T17:53:59Z · @alculquicondor referenced in kubeflow/trainer issue [#1519](https://github.com/kubeflow/trainer/issues/1519)
- 2022-03-10T18:19:52Z · @ArangoGutierrez referenced in issue [#112](https://github.com/kubernetes-sigs/kueue/issues/112)
- 2022-04-13T02:32:50Z · @ahg-g labels: added `kind/grand-feature`; removed `size/L`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-12T03:12:11Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1181265388)
- 2022-07-12T03:12:12Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T03:15:02Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1181266734)

/remove-lifecycle stale

- 2022-07-12T03:15:03Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2022-07-12T13:21:42Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1181754238)

/lifecycle frozen

- 2022-07-12T13:21:43Z · @k8s-ci-robot labels: added `lifecycle/frozen`
- 2022-07-14T00:38:45Z · @xiaoxubeii referenced in issue [#297](https://github.com/kubernetes-sigs/kueue/issues/297)
- 2022-08-24T13:29:56Z · @alculquicondor referenced in kubeflow/mpi-operator issue [#474](https://github.com/kubeflow/mpi-operator/issues/474)
- 2023-01-03T13:22:37Z · @alculquicondor referenced in issue [#499](https://github.com/kubernetes-sigs/kueue/issues/499)

### 2023-01-24T16:18:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1402217601)

Work on mpi-operator will initiate soon https://github.com/kubeflow/mpi-operator/issues/504

The kueue size of things is currently blocked on #369

- 2023-01-24T18:59:52Z · @tenzen-y referenced in kubeflow/mpi-operator issue [#505](https://github.com/kubeflow/mpi-operator/issues/505)
- 2023-02-16T09:14:10Z · @tenzen-y referenced in issue [#577](https://github.com/kubernetes-sigs/kueue/issues/577)

### 2023-02-16T09:17:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1432764624)

/assign

- 2023-02-16T09:17:14Z · @k8s-ci-robot assigned @mimowo
- 2023-02-16T09:20:03Z · @mimowo referenced in PR [#578](https://github.com/kubernetes-sigs/kueue/pull/578)

### 2023-02-16T09:27:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1432778824)

Starting the work under https://github.com/kubernetes-sigs/kueue/pull/578.

IIUC the work isn't strictly blocked on https://github.com/kubernetes-sigs/kueue/issues/369. Moreover, the working initial implementation of the MPI integration may help us to better abstract out the interfaces, which could happen as a follow up. Adding the interfaces prior to the MPI integration also makes sense, but we then may need to adapt them, but this may anyway happen with future framework integrations, so maybe there is no point block over another, but just try to align in the process.

### 2023-02-16T09:58:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1432820139)

> Starting the work under #578.
> 
> IIUC the work isn't strictly blocked on #369. Moreover, the working initial implementation of the MPI integration may help us to better abstract out the interfaces, which could happen as a follow up. Adding the interfaces prior to the MPI integration also makes sense, but we then may need to adapt them, but this may anyway happen with future framework integrations, so maybe there is no point block over another, but just try to align in the process.

I'm ok with either using the job interface or not since releasing v0.3 isn't blocked by this feature.
cc: @kerthcet @alculquicondor

### 2023-02-16T10:28:26Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1432863359)

Either, just hope to avoid repetitive work.

- 2023-02-16T10:45:44Z · @mimowo referenced in kubeflow/mpi-operator issue [#507](https://github.com/kubeflow/mpi-operator/issues/507)

### 2023-02-16T16:57:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/65#issuecomment-1433404332)

I think @kerthcet and @mimowo can make progress in parallel. Please stay in touch.

- 2023-02-21T16:48:00Z · @mimowo referenced in PR [#591](https://github.com/kubernetes-sigs/kueue/pull/591)
- 2023-03-03T14:56:59Z · @k8s-ci-robot closed this (completed)
- 2026-10-30T08:44:43Z · @mimowo referenced in PR [#17799](https://github.com/kubernetes-sigs/kueue/pull/17799)
