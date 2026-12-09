---
kind: issue
number: 599
title: "WaitForPodsReady: Requeue at the back of the queue after timeout"
url: "https://github.com/kubernetes-sigs/kueue/issues/599"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-02-27T16:27:17Z
updated: 2023-10-13T10:16:47Z
closed: 2023-04-27T14:54:19Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "mcariatm", "mimowo", "trasc"]
mentioned: ["ahg-g", "kerthcet", "mcariatm", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [689]
reactions: 0
comments: 22
---

# Issue #599: WaitForPodsReady: Requeue at the back of the queue after timeout

## Description

**What would you like to be added**:

When WaitForPodsReady is enabled, and a workload hits the timeout, it should go to the back of the queue, potentially using the sorting logic https://github.com/kubernetes-sigs/kueue/blob/b2a5e386d7e9c0e3346660dd01001734f631d7fd/pkg/scheduler/scheduler.go#L322

This can be implemented in different ways:
1.  Removing the Workload object at the time of eviction, so that the job controller creates a new Workload object that will have a new creationTimestamp. However, this requires #518.
2.  Add a field in the WorkloadStatus that stores the time when the Workload was preempted, then use in sorting.
3. Use the LastTransitionTimestamp of the Admitted condition for sorting. However, this requires #532 to be completed (I'm on it)
4. **[Chosen]** Add a new condition `Evicted` that records when the pod was evicted, use the timestamp for sorting. Also requires #532.

**Why is this needed**:

We currently just remove the Admission field from the Workload object, essentially putting the Workload at the head of the queue, to be scheduled right after the head that was waiting to be admitted.

This could lead to constant waiting in the queue if the workload happens to be to big to fit or simply badly configured with scheduling requirements that can't be satisfied.

Eventually, we could make the behavior configurable, but for now, it's more reasonable to put the workload that timed-out at the back of the queue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-27T16:27:17Z · @alculquicondor labels: added `kind/feature`

### 2023-02-27T20:52:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1447071180)

@ahg-g @mimowo @kerthcet for debate.

Option 3 could potentially be the cleanest option. But I'm not sure if we can distinguish between the first admission attempt and eviction.
Option 2 gives us more control.

### 2023-02-28T07:35:05Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1447710658)

I vote for Option 3 - reuse the `Admitted` condition, use its `Reason` to differentiate the different reasons  (preemption, pods ready timeout exceeded, or a new workload) for eviction.

Option 2 - a new field with just time of eviction may not be enough to differentiate reasons for it. Thus, it might be better to go straight for a new condition, such as `AdmissionCancelled` with `LastTransitionTime` and `Reason` for it. This would be essentially option 3, but with a new condition, which does not seem necessary.

Option 1 - I'm still not sure how we would differentiate the different reasons for the workload re-creation. Also, it involves unnecessary API requests.

### 2023-02-28T08:26:52Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1447765349)

How you are going to re-queue at the back, are you going to change the lessFunc?

### 2023-02-28T09:01:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1447809797)

Yes, this will mean modifying the `byCreationTime` function (and rename it). Even currently the name is misleading as it also takes the priority into account. 

We will also probably want to modify the entry ordering in scheduler to break the tie between nominated queue heads: https://github.com/kubernetes-sigs/kueue/blob/b2a5e386d7e9c0e3346660dd01001734f631d7fd/pkg/scheduler/scheduler.go#L322.

### 2023-02-28T14:39:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1448300703)

Let's keep in mind that we already have two cases of "removing admission":
- timeout from pods ready
- preemption

I don't think we should put the workloads at the back of the queue in the case of preemption, so we actually need to differentiate between the two scenarios.

We could use the reason of the `Admitted` condition. But I think it might not be appropriate, because the Admitted condition is also used to report why the workload is inadmissible on the next admission attempt.

We can't also reuse the `PodsReady` condition, because it doesn't transition at the time of eviction.

As a result, I like the idea of a new condition. Not sure if we should make it specific to PodsReady as `PodsReadyTimedOut` or something more generic like `Evicted` which can have two reasons: `Preemption` or `PodsReadyTimeout`.

### 2023-02-28T14:47:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1448313168)

> We could use the reason of the `Admitted` condition. But I think it might not be appropriate, because the Admitted condition is also used to report why the workload is inadmissible on the next admission attempt.

Good point, so in that cases we would lose track of the time of eviction.

> As a result, I like the idea of a new condition. Not sure if we should make it specific to PodsReady as `PodsReadyTimedOut` or something more generic like `Evicted` which can have two reasons: `Preemption` or `PodsReadyTimeout`.

I prefer something more generic so that it can be used for other eviction reasons too. `Evicted` sgtm.

### 2023-02-28T15:54:02Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1448425177)

I think we should keep the workload object to preserve relevant timestamps, like creation timestamp; but also to stress that its life is associated with the job object.

I think it makes sense to go with option 3; why would option 2 give more control?

### 2023-02-28T16:10:43Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1448454403)

Sorry, the page was stale and I didn't see the latest comments on adding a new condition; I think that makes sense.

### 2023-02-28T16:31:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1448486840)

Updated the description with concluded solution.

### 2023-03-01T04:56:07Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1449344372)

> We can't also reuse the PodsReady condition, because it doesn't transition at the time of eviction.

I think we updated here https://github.com/kubernetes-sigs/kueue/blob/b2a5e386d7e9c0e3346660dd01001734f631d7fd/pkg/controller/core/workload_controller.go#L158-L161

### 2023-03-01T13:30:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1450158189)

Note that's the `Admitted` condition.

### 2023-03-01T13:47:00Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1450178605)

/assign

- 2023-03-01T13:47:02Z · @k8s-ci-robot assigned @trasc

### 2023-03-02T10:02:00Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1451605268)

/assign

- 2023-03-02T10:02:02Z · @k8s-ci-robot assigned @mcariatm
- 2023-03-02T10:02:26Z · @trasc unassigned @trasc
- 2023-03-13T15:17:32Z · @mcariatm referenced in PR [#628](https://github.com/kubernetes-sigs/kueue/pull/628)
- 2023-03-15T15:59:24Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)
- 2023-04-06T13:16:12Z · @trasc referenced in issue [#510](https://github.com/kubernetes-sigs/kueue/issues/510)

### 2023-04-06T14:13:39Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1499132166)

/assign

- 2023-04-06T14:13:40Z · @k8s-ci-robot assigned @trasc

### 2023-04-06T14:33:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1499162908)

/unassign @mcariatm

- 2023-04-06T14:33:28Z · @k8s-ci-robot unassigned @mcariatm
- 2023-04-07T12:32:53Z · @trasc referenced in PR [#689](https://github.com/kubernetes-sigs/kueue/pull/689)

### 2023-04-12T20:52:18Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1505922654)

@trasc is implementing the sorting based on the timestamp of the Evicted condition. Even though we are adding the condition for both PodsReadyTimeout and Preemption, the timestamp is being only used for sorting if it's PodsReadyTimeout.

I think this makes sense: if a job is preempted, it shouldn't be penalized and sent to the back of the queue, as opposed to a job that was never able to become ready.

Any concerns?

### 2023-04-13T14:28:39Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1507071262)

+1 from my end

### 2023-04-13T14:34:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1507081304)

sgtm

- 2023-04-19T14:26:48Z · @trasc referenced in issue [#610](https://github.com/kubernetes-sigs/kueue/issues/610)
- 2023-04-27T14:54:20Z · @k8s-ci-robot closed this (completed)

### 2023-10-11T15:27:29Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1757957111)

Revisit this issue, currently the queueing logic is 
```
func GetQueueOrderTimestamp(w *kueue.Workload) *metav1.Time {
	if c := apimeta.FindStatusCondition(w.Status.Conditions, kueue.WorkloadEvicted); c != nil && c.Status == metav1.ConditionTrue && c.Reason == kueue.WorkloadEvictedByPodsReadyTimeout {
		return &c.LastTransitionTime
	}
	return &w.CreationTimestamp
}
```

I have two questions for FIFO queue:
- Do you think we should consider the *PodsReadyTimeout* , or we should just consider the creation time
- Because we'll rebuild workloads sometimes, can we use the job creation time when ordering to enqueue, because recreated workload may queue in the end. If we can update the workload rather than rebuild, then the problem not exists.

### 2023-10-11T15:57:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1758012791)

Maybe it can be a configuration.

Some users find it valuable to requeue at the back of the queue when NotReady, so that other jobs have the chance to run.

### 2023-10-12T03:17:29Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1758848749)

Then they can choose the BestEffort queue, the FIFO should be strict.

### 2023-10-13T10:16:46Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/599#issuecomment-1761271243)

> * Do you think we should consider the _PodsReadyTimeout_ , or we should just consider the creation time

I thing doing so it's very similar to not have PodsReady.

> * Because we'll rebuild workloads sometimes, can we use the job creation time when ordering to enqueue, because recreated workload may queue in the end. If we can update the workload rather than rebuild, then the problem not exists.

This could be tricky to do, the workload may or may not have a parent. 
Also if , as the owner of an old job that sits in a queue (lq1), you decide to change to another one (lq2), wil it be fair to go in front of workloads that are already in lq2?
