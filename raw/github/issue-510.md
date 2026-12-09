---
kind: issue
number: 510
title: "Account for terminating pods when doing preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/510"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-01-11T14:41:04Z
updated: 2023-05-04T18:52:36Z
closed: 2023-05-04T18:52:36Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "kannon92", "trasc"]
mentioned: ["alculquicondor", "kannon92", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [692]
reactions: 0
comments: 9
---

# Issue #510: Account for terminating pods when doing preemption

## Description

**What would you like to be added**:

Account for the quota in use by pods that are still terminating when doing preemptions.

**Why is this needed**:

We issue preemptions by setting `Workload.spec.admission=nil` and immediately consider these resources freed. But in reality, pods take time to terminate.

We will need to keep the old admission somewhere for the calculations, and bubble up information about running pods from the Job. Maybe this will require improvements to the job controller.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-01-11T14:41:04Z · @alculquicondor labels: added `kind/feature`
- 2023-03-15T15:59:24Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)
- 2023-03-20T18:18:43Z · @alculquicondor referenced in PR [#654](https://github.com/kubernetes-sigs/kueue/pull/654)
- 2023-04-03T17:24:35Z · @alculquicondor referenced in kubernetes/kubernetes issue [#115844](https://github.com/kubernetes/kubernetes/issues/115844)

### 2023-04-06T06:35:15Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1498562330)

/assign

- 2023-04-06T06:35:16Z · @k8s-ci-robot assigned @trasc

### 2023-04-06T11:48:02Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1498937956)

Hey @trasc,

@alculquicondor suggested I look into this issue as part of https://github.com/kubernetes/enhancements/pull/3940.

I think it’s good that you are looking into it because I’m a little confused on what Kueue would want for accounting for terminating pods.

### 2023-04-06T12:44:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499010115)

There are 2 parts to this problem:
1. In Kueue, we need to preserve the information about how the job was admitted (in which queue and using which flavors).
2. In Job status, we need the information about how many pods are still terminating.

### 2023-04-06T13:16:12Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499049155)

As I see this:

> 1. In Kueue, we need to preserve the information about how the job was admitted (in which queue and using which flavors).

#599 will add a new condition "Evicted" set upon preemption, an we can have this set without clearing up the  admission (both the condition and the struct) and only reset the admission when `job.IsActive()`  starts returning false, so the workload is considered "active" until we are "sure" that no resources are blocked by it. This should help to avoid over-provisioning.

> 2\. In Job status, we need the information about how many pods are still terminating.

In my opinion this is the job of  `job.IsActive()` and we can think of ways of making the implementation of it more accurate (maybe walk some kind of object ownership tree).

### 2023-04-06T13:33:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499073047)

> In my opinion this is the job of `job.IsActive()` and we can think of ways of making the implementation of it more accurate (maybe walk some kind of object ownership tree).

Right, we can always implement the logic in Kueue by watching pods. But ideally Kueue doesn't need to know about pods, for separation of concerns.

For the purpose of making progress, we can start with 1. and we can wait to see if we can leverage https://github.com/kubernetes/enhancements/pull/3940

### 2023-04-06T13:34:45Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499074437)

@kannon92 in the implementation of `IsActive()` for  `batch/job`  https://github.com/kubernetes-sigs/kueue/blob/3113e4b26198d4ec8c85598c53983e42aa443677/pkg/controller/jobs/job/job_controller.go#L125-L127

we are relying on `j.Status.Active`  to determine  if a job is blocking any resources.

### 2023-04-06T13:42:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499085026)

Yea so the issue is that `Active` doesn't include terminating pods.  That KEP is about including terminating pods in active but I realize that there were some design decisions around termating pods being considered failed.

If PodFailurePolicy is on, then job will mark a terminating pod as failed once it is fully terminated.  If PodFailurePolicy is off, then a job immediately transitions to failed but the pod still has resources.  

I think that we will go with what @alculquicondor has suggested and probably have a status field for terminating so we can catch this intermittent state without changing the behavior.

https://github.com/kubernetes/enhancements/blob/1a9513382b0338026a2524baa4159951f66924b0/keps/sig-apps/3939-include-terminating-pods-as-active/README.md#open-questions-on-job-controller

Does this mean that if you want this feature for other workloads (MPI, etc) then they should include terminating pods in their status?

### 2023-04-06T13:50:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499096111)

Let's leave job conversations to k/k :)

@trasc, let start by keeping the `.status.admission` field when evicting/preempting and just updating the `Admitted` condition.
We can add the `Evicted` condition in a follow up.

### 2023-04-06T13:59:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/510#issuecomment-1499109331)

Synced with @trasc offline to understand his suggestion better.

So the idea is to add the `Evicted` condition without changing the `Admitted` condition or clearing the `.status.admission` field. Once we are "certain" that the job doesn't have running pods, we actually clear `.status.admission` and update the `Admitted` condition.

This works better and is backwards-compatible.

- 2023-04-07T12:32:53Z · @trasc referenced in PR [#689](https://github.com/kubernetes-sigs/kueue/pull/689)
- 2023-04-12T14:19:54Z · @trasc referenced in PR [#692](https://github.com/kubernetes-sigs/kueue/pull/692)
- 2023-05-04T18:52:36Z · @k8s-ci-robot closed this (completed)
