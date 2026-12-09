---
kind: issue
number: 1982
title: "Include a Failed condition in Workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/1982"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-04-15T19:15:34Z
updated: 2024-04-26T15:03:33Z
closed: 2024-04-26T15:03:33Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["alculquicondor", "astefanutti", "mimowo", "tenzen-y", "trasc", "vladikkuzn"]
mentioned: ["alculquicondor", "astefanutti", "mimowo", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2026]
reactions: 2
comments: 15
---

# Issue #1982: Include a Failed condition in Workloads

## Description

**What would you like to be added**:

A Failed condition when a Workload finishes because the corresponding Job failed, with a reason coming from the job integration.

Just a reason in the existing Finished condition could work, although that could lead to different job integrations choosing different strings for the common idea of "failed".

**Why is this needed**:

Improved visibility.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-04-15T19:15:34Z · @alculquicondor labels: added `kind/feature`

### 2024-04-15T19:15:51Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2057629244)

I remember I discussed this with someone in the past. Was it you @astefanutti ?

### 2024-04-16T09:30:39Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2058652770)

@alculquicondor that is likely me :) I've also touched on this with @mimowo a little while.

For the UI we're building (and generally for other services that could integrate with Kueue) the Workload API provides a convenient abstraction over the different underlying workload types.

There is already the `Finished` condition that's set when the workload has completed, though most of the time other services / UIs also need to differentiate successful completion from failed one. At the moment, each of these services / UIs has to re-implement the logic / heuristic for each integrations.

It seems that logic could be encapsulated into the framework integrations, and increase the added-value of the Workload API even more.

### 2024-04-16T12:22:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2058961343)

Everyone ok with using a Reason to indicate failure?

Adding an additional condition could also be an option, but the current reason is just a placeholder.

cc @tenzen-y

### 2024-04-16T13:54:04Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059155618)

Actually, this discussion happened at the KubeCon Paris 2024 with @mimowo, @astefanutti, and me :)
Also, I agree with this idea.

### 2024-04-16T14:32:16Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059242509)

/assign @trasc

- 2024-04-16T14:32:18Z · @k8s-ci-robot assigned @trasc

### 2024-04-16T14:35:37Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059250332)

The reason and message of the finished condition should already provide this, Am I missing something?

### 2024-04-16T14:40:24Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059260957)

The purpose of this is to have the reason be "fixed", like `Failed`, computed by each framework integration, similarly to how `GenericJob.Finished` is implemented.

### 2024-04-16T15:00:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059307976)

In the case of Job, we have reason `JobFinished` regardless of whether the job finished successfully or not:

https://github.com/kubernetes-sigs/kueue/blob/206b59fd24d0bac711a99c24f43de90e8488b347/pkg/controller/jobs/job/job_controller.go#L295

So the question is whether we want to change all implementations of `Finished` to have a common reason for the case of "Failed" or add an additional condition based on a new `Failed` method in the GenericJob interface.

A separate condition could give us a standard condition plus additional granularity for failure reasons.

### 2024-04-16T15:01:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059309909)

Still, it might be worth it to start just with a standard `Failed` reason in the existing `Finished` condition.

### 2024-04-16T15:17:54Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059344933)

Right, as you said previously, the current reason is just a placeholder, so this can probably be changed.

As to whether introduce a separate condition, the batch Job API has one:
```
JobFailed JobConditionType = "Failed"
```
I don't know what drove that design decision, but if that was for "good" reasons, we could be consistent with it.

### 2024-04-16T15:24:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059358997)

> Right, as you said previously, the current reason is just a placeholder, so this can probably be changed.
> 
> As to whether introduce a separate condition, the batch Job API has one:
> 
> ```
> JobFailed JobConditionType = "Failed"
> ```
> 
> I don't know what drove that design decision, but if that was for "good" reasons, we could be consistent with it.

As far as I understand, the Job API was provided before the standardized metav1.Conditions including `reason`.
So, currently, I'm curious about whether we can use the `Reason` field as @alculquicondor mentioned above.

### 2024-04-16T15:31:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059375570)

I think we should just start simple. The current reason `JobFinished` is not helpful at all.

### 2024-04-16T15:38:13Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2059389632)

That sounds good to me.

### 2024-04-18T07:36:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2063221139)

I like this idea of starting simple and using reason in the `Finished` condition. Instead of the generic reason `JobFinished` we would have two: `Failed` and `Succeeded`.

### 2024-04-18T19:30:48Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1982#issuecomment-2065068396)

/assign

- 2024-04-18T19:30:50Z · @k8s-ci-robot assigned @vladikkuzn
- 2024-04-21T17:27:03Z · @vladikkuzn referenced in PR [#2026](https://github.com/kubernetes-sigs/kueue/pull/2026)
- 2024-04-25T14:56:13Z · @trasc unassigned @trasc
- 2024-04-26T01:09:08Z · @vladikkuzn referenced in kubernetes/org issue [#4911](https://github.com/kubernetes/org/issues/4911)
- 2024-04-26T15:03:33Z · @k8s-ci-robot closed this (completed)
