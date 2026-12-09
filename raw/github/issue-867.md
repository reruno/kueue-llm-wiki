---
kind: issue
number: 867
title: "Is it possible to support queueing deployment?"
url: "https://github.com/kubernetes-sigs/kueue/issues/867"
state: closed
state_reason: completed
author: lizzzcai
author_association: CONTRIBUTOR
created: 2023-06-19T07:52:32Z
updated: 2025-06-10T14:59:52Z
closed: 2025-06-10T14:59:51Z
labels: ["kind/feature", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["alculquicondor", "kannon92", "lizzzcai"]
mentioned: ["alculquicondor", "lizzzcai"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #867: Is it possible to support queueing deployment?

## Description

Hi experts,

I found this project and am keen on exploring it on queueing the job (for example argo workflow). I am wondering if k8s deployment is supported as well? or is it possible to extend it to support queueing deployment (as I saw [custom workload](https://kueue.sigs.k8s.io/docs/concepts/workload/#custom-workloads) in the doc). If yes, is there any doc and how easy it is to support a custom workload. 

The reason I checked with deployment is that I like the feature (resource quota and the good local queue isolation) supported in this project and I am thinking if it is capable to be a generic quota management service to all the workload (not just job, but pod as well.)

Thanks.

## Timeline

- 2023-06-19T07:52:32Z · @lizzzcai labels: added `kind/support`

### 2023-06-19T12:34:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1597108236)

It is currently not in our roadmap, as Deployments don't have the concept of completion.

But yes, you could implement an integration controller to support deployments. Here is the framework to implement these controllers https://github.com/kubernetes-sigs/kueue/tree/main/pkg/controller/jobframework. We haven't had the chance to write a tutorial about this yet. Also the framework is still evolving, as we integrate more CRDs.

The key concept you have to implement is the idea of "suspend": when a job is suspended, there shouldn't be any pods. I think you could implement this in the deployment by setting the replicas to zero and storing the target number of replicas in some annotation.

You can also integrate Pods. The suspend concept can be implemented using [Scheduling gates](https://kubernetes.io/docs/concepts/scheduling-eviction/pod-scheduling-readiness/). But pods cannot be restarted, so once preempted the pod is failed and you have to re-submit.

### 2023-06-19T15:52:31Z · @lizzzcai commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1597418000)

Hi @alculquicondor , thanks for your reply and explanation, I will look into it.

### 2023-08-31T15:01:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1701216534)

Hello @lizzzcai, if you looked into this, would you be interested in contributing the controller, as part of #1088 ?

### 2023-09-13T06:10:17Z · @lizzzcai commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1717004268)

> Hello @lizzzcai, if you looked into this, would you be interested in contributing the controller, as part of #1088 ?

Hi @alculquicondor, sorry for the late reply. I probably can look into it in my free time but I can not provide a timeline here.

- 2024-01-28T06:59:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1913478543)
- 2024-01-28T06:59:50Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-27T07:48:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1965964131)
- 2024-02-27T07:48:29Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-02-27T13:28:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-1966554797)

/lifecycle frozen

- 2024-02-27T13:28:54Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/rotten`

### 2024-06-25T21:00:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-2189961509)

/remove-kind support
/kind feature

- 2024-06-25T21:00:08Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/support`
- 2024-06-25T21:00:24Z · @alculquicondor referenced in issue [#2237](https://github.com/kubernetes-sigs/kueue/issues/2237)

### 2025-06-10T14:59:46Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-2959597270)

Kueue supports deployment now so we can close this.

/close

- 2025-06-10T14:59:51Z · @k8s-ci-robot closed this (completed)
- 2025-06-10T14:59:52Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/867#issuecomment-2959597660)
