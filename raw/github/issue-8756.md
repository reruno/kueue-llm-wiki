---
kind: issue
number: 8756
title: "Investigate: the cache invariant for finished workload seems broken"
url: "https://github.com/kubernetes-sigs/kueue/issues/8756"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-23T08:53:58Z
updated: 2026-05-07T15:56:23Z
closed: 2026-05-07T15:56:21Z
labels: ["kind/bug", "priority/important-soon", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo", "Singularity23x0"]
mentioned: ["mbobrovskyi", "mimowo", "pbundyra", "singularity23x0"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 19
---

# Issue #8756: Investigate: the cache invariant for finished workload seems broken

## Description

**What happened**:

It seems the cache invariant about the finished workloads being tracked in [workloadAssignedQueues](https://github.com/kubernetes-sigs/kueue/blob/74e77c93677bb5b4dcdfeb232628358e1f00c6e2/pkg/cache/queue/manager.go#L119-L120)
is invalid, becasue we wouldn't track the finished workloads on restarting Kueue (Create events), see here: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L810-L812

**What you expected to happen**:

We maintain the assumed invariants after restart of Kueue.

**How to reproduce it (as minimally and precisely as possible)**:

1.  Create some workload and let it finish
2. Restart Kueue
Issue: it would not be accounted in the workloadAssignedQueues (IIUC) leading to potentially unexpected consequences (I'm not yet clear what)

## Timeline

- 2026-01-23T08:53:59Z · @mimowo labels: added `kind/bug`

### 2026-01-23T08:55:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3789132980)

cc @Singularity23x0 @PBundyra 
Thank you @mbobrovskyi for drawing attention to this while working on https://github.com/kubernetes-sigs/kueue/pull/8724

Let's make sure the logic is sound before building much on top of it.

### 2026-01-23T09:01:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3789155378)

/assign

- 2026-01-23T09:01:51Z · @k8s-ci-robot assigned @mbobrovskyi

### 2026-01-23T11:37:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3789846616)

/priority important-soon

- 2026-01-23T11:37:29Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-26T13:59:13Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3799758020)

As part of https://github.com/kubernetes-sigs/kueue/issues/5310 I will soon be doing a refactor of the update/create logic in the Workload Controller.
I can implement a fix for this issue as part of that, but it would be part of a larger whole and, as a result, arrive sooner than a dedicated fix.
@mimowo @mbobrovskyi lmk what are your opinions on the matter.

### 2026-01-26T15:42:52Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800273255)

@Singularity23x0 I think this issue is independent of what you’re doing. We need to reconsider workloadAssignedQueues as a whole. Right now, we partially keep quotaReserved, finished, and inactive workloads. On Update events, we keep these workloads in workloadAssignedQueues – it's ok, but on Create events, we don’t add them at all. Let me try to explain what’s going on.

Here is the Create event, and we skip finished workloads entirely:

https://github.com/kubernetes-sigs/kueue/blob/a6db1ccaa134076b125da2ba5057d59167e3733c/pkg/controller/core/workload_controller.go#L813-L816

On the other hand, if the workload is not admissible, we also skip adding it to this map.

https://github.com/kubernetes-sigs/kueue/blob/a6db1ccaa134076b125da2ba5057d59167e3733c/pkg/controller/core/workload_controller.go#L829-L834

So on create event we missed quotaReserved, finished and inactive workloads.

### 2026-01-26T15:45:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800287011)

So I’m not sure what result we expect. Should we add workloads to workloadAssignedQueues during the Create event, or should we remove this kind of workload on Update? That’s the open question. But we definitely need to keep this consistent.

@mimowo WDYT?

### 2026-01-26T15:49:44Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800307053)

Also, even if we try to add it to the cache, we have a guard that prevents us from doing that.

https://github.com/kubernetes-sigs/kueue/blob/a6db1ccaa134076b125da2ba5057d59167e3733c/pkg/cache/queue/manager.go#L536-L539

### 2026-01-26T16:11:58Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800417448)

One question I would have before choosing one way or another - are we able to come up with a user-observable issue caused by the cache invariant breaking after Kueue restart? I would love to fix it in TDD way, by adding the test first.

### 2026-01-26T17:10:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800698191)

Yes, that’s the key question: what behavior do we expect after a restart? I don’t see any use of these types of workloads in the queue cache.

### 2026-01-26T17:21:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800751926)

Ah, I think this is not needed currently, but this was a preparatory work for the deletion handling planned by @Singularity23x0 : https://github.com/kubernetes-sigs/kueue/pull/8655

We need to make sure that finished workloads are correctly accounted after restart

### 2026-01-26T17:22:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800754453)

@mbobrovskyi do we have a test which demonstates that a finished workload is accounted in metrics after Kueue restart?

### 2026-01-26T17:24:50Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800765552)

> @mbobrovskyi do we have a test which demonstates that a finished workload is accounted in metrics after Kueue restart?

No. But for finished workloads we are using another map.

### 2026-01-26T17:28:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3800782622)

Let's add that test then. It will be useful to make sure we don't regress in https://github.com/kubernetes-sigs/kueue/pull/8655

### 2026-01-26T18:49:03Z · @Singularity23x0 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3801161442)

When considered outside of QueueAssociatedInadmissibleWorkloadsAfter the map should be filled only while the workloads are in the cache.

The mechanism of queueing inadmissible workloads complicates things however, as we need to extract the information on what queue the workload was assigned to when calling this function.
We need to either make the cache hold the information of this assignment until the workload is deleted from the system or source that information form outside the function (like it was done before).
The problem with the latter is that, once moved to the "Reconcile" method, the deletion logic has no way of gaining that information easily. We could try retrieving it form the other cache (scheduler cache), but we have no guarantee that the other cache did not get updated due to an error of the system before the queue cache did, making it impossible to figure out what queue the workload was assign to in such a case.

### 2026-01-27T09:06:53Z · @Singularity23x0 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3803994421)

As an fyi - https://github.com/kubernetes-sigs/kueue/pull/8655 got merged so this issue should be made a priority. If any help is needed @mbobrovskyi feel free to ping me on it.

- 2026-01-27T13:04:49Z · @mbobrovskyi referenced in PR [#8818](https://github.com/kubernetes-sigs/kueue/pull/8818)

### 2026-01-27T14:51:12Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-3805660993)

/unassign

- 2026-01-27T14:51:15Z · @k8s-ci-robot unassigned @mbobrovskyi
- 2026-01-30T17:21:21Z · @mimowo referenced in PR [#8919](https://github.com/kubernetes-sigs/kueue/pull/8919)
- 2026-04-27T15:27:41Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-4328260356)
- 2026-04-27T15:27:44Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-05-07T15:56:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-4398720509)

/close
I think this code evolved recently a lot, and the issue is probably fixed. IF the issue still exists then we need to re-evaluate again from scratch. So let me close it for now.

- 2026-05-07T15:56:21Z · @k8s-ci-robot closed this (completed)
- 2026-05-07T15:56:23Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8756#issuecomment-4398721713)
