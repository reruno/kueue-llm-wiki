---
kind: issue
number: 8522
title: "[Time Sharing]  Support Time-Sharing in ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/8522"
state: closed
state_reason: completed
author: dddwsd
author_association: CONTRIBUTOR
created: 2026-01-10T09:16:26Z
updated: 2026-05-20T01:39:26Z
closed: 2026-05-20T01:39:26Z
labels: ["kind/feature"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["dddwsd", "Ladicle", "mimowo", "mwielgus", "sohankunkerkar", "vladikkuzn"]
mentioned: ["dddwsd", "ladicle", "mimowo", "sohankunkerkar", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #8522: [Time Sharing]  Support Time-Sharing in ClusterQueue

## Description

**What would you like to be added**:

A same-priority preemption mechanism based on a minimum admitted runtime (minAdmitDuration) to prevent starvation and improve fairness among workloads in a ClusterQueue.

Scenario
* A ClusterQueue has a fixed quota of 8 GPUs.
*  Three users submit workloads A, B, and C with:
    * the same ClusterQueue and WorkloadPriorityClass
    * unknown execution durations
    * each workload requests 8 GPUs
* Workload A is admitted first and starts running.
* Shortly after, workloads B and C are queued.

Current behavior (without this proposal)
* Workload A continues running until completion.
* Workloads B and C remain pending, potentially for hours or days.
* Even though all workloads have the same priority, A monopolizes the ClusterQueue quota, causing excessive starvation.

Behavior with minAdmitDuration-based same-priority preemption
* Workload A is guaranteed to run for at least minAdmitDuration = 30 minutes after being admitted.
* After 30 minutes, if workloads B or C are still pending:
* Kueue may preempt workload A
* A is re-queued to the back of the ClusterQueue
* Workload B is then admitted and runs for at least 30 minutes.
* The same process repeats for C, enabling round-robin–style fairness at the admission level.

**Why is this needed**:

In environments where workloads of the same priority with unknown execution durations are continuously submitted by multiple users, this mechanism ensures fair resource allocation while guaranteeing a minimum resource holding time so that workloads are not preempted too aggressively.

**Completion requirements**:

This enhancement requires the following artifacts:

- [v] Design doc
- [v] API change
- [v] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2026-01-10T09:16:27Z · @dddwsd labels: added `kind/feature`

### 2026-01-13T16:10:58Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3745183756)

Yeah, this looks like a valid feature request. I looked into this. Today, withinClusterQueue: `LowerOrNewerEqualPriority` allows older waiting workloads to preempt newer admitted ones at the same priority, and Admission Fair Sharing provides usage-based ordering but operates at the LocalQueue level rather than individual workloads. Neither provides a minimum runtime guarantee before a workload becomes preemptible. I'm guessing this matters for workloads that checkpoint periodically and need minimum runtime to save progress or interactive sessions like Jupyter notebooks that need guaranteed allocation time.

I'm happy to drive this feature if @mimowo or @tenzen-y  feels okay with it.

### 2026-01-13T16:24:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3745248013)

Hm, I can see the problem and I'm open for solving this, but I'm wondering about the API and the scope. 

For example doing it by wall time has some drawbacks, as measuring by GPU time might be preferred. It feels better for me to measure the usage as in AdmissionFairSharing. Maybe we could have an option like `LowerOrEqualPriority`, but then in AdmissionFairSharing we would have a strategy of allowing to evict if sufficiently lower usage.

### 2026-01-13T17:12:20Z · @sohankunkerkar commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3745476729)

That makes sense; especially for heterogeneous workloads. I have one clarification: the original issue's scenario (Workloads A, B, C competing), would this be across different LocalQueues, or within the same LocalQueue? 
AdmissionFairSharing currently tracks usage per LocalQueue, so if A, B, C are from the same queue, we'd need workload-level usage tracking rather than queue-level. If they're from different queues (different tenants), then extending strategy would fit nicely.

### 2026-01-14T00:22:10Z · @Ladicle commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3747125772)

+1 on this feature.

We are facing the exact same challenge in our production environment. Our setup consists of dedicated ClusterQueues for reserved resources and shared ClusterQueues for spare resources. For the shared ones, fairness is critical to prevent starvation.

Currently, to achieve this, we maintain a custom controller that monitors the runtime of Workloads. Once a Workload exceeds our minimum guaranteed runtime (e.g., 24 hours), the controller dynamically downgrades the priority of the kueue Workload resource. This is how we implement same-priority preemption for now.

### 2026-01-14T01:22:38Z · @dddwsd commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3747269473)

My situation is identical to Ladicle’s use case.

> For example doing it by wall time has some drawbacks, as measuring by GPU time might be preferred. It feels better for me to measure the usage as in AdmissionFairSharing

Since these workloads are meant to consume **spare resources**, GPU time tends to be high across all workloads. Because of that I don’t expect there to be many cases where eviction would happen based on sufficiently low usage.

>I have one clarification: the original issue's scenario (Workloads A, B, C competing), would this be across different LocalQueues, or within the same LocalQueue?

In our case, the workloads all belong to the same LocalQueue.

### 2026-01-14T11:51:07Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3749202068)

Would it be ok to rename this request as "Time Sharing" (in the identical sense as operating systems grant cpu shares/access to processes running on the same machines)? 

A simple implementation could be to start adding same priority processes to preemption candidates after X seconds/minutes after they are admitted.

### 2026-01-14T16:05:48Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3750296778)

That sounds reasonable to me. We’ve been using a similar "N duration since admission" logic in our current controller, and it works well for our use cases.

A quick note on our use case: in our Hierarchical Cohort setup, we need to prevent a CQ from preempting its own workloads. As long as the new time-sharing mechanism respects the existing withinClusterQueue policy (specifically Never), this should work well for us.

### 2026-01-14T16:21:11Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3750374433)

/assign
I will propose this KEP soon.

- 2026-01-14T16:21:16Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-01-15T21:10:32Z · @dddwsd changed the title from "[Preemption]  Support Same-Priority Preemption After minAdmitDuration in ClusterQueue"

### 2026-01-15T21:17:12Z · @dddwsd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3756904979)

'Time Sharing' provides great clarity—I was looking for a term exactly like that. 

Thanks to everyone for the quick feedback and alignment. We're eager to see this in action and plan to deploy it in our environment as soon as possible.

- 2026-01-16T22:01:17Z · @sohankunkerkar referenced in PR [#8646](https://github.com/kubernetes-sigs/kueue/pull/8646)

### 2026-01-19T14:30:32Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-3768620948)

Thanks! Overall, it looks good to me. This should work for my use case.

- 2026-01-27T15:56:48Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-01-27T17:48:04Z · @tenzen-y referenced in issue [#8654](https://github.com/kubernetes-sigs/kueue/issues/8654)
- 2026-03-14T08:52:18Z · @mukund-wayve referenced in PR [#9874](https://github.com/kubernetes-sigs/kueue/pull/9874)
- 2026-03-14T21:31:41Z · @mukund-wayve referenced in issue [#9876](https://github.com/kubernetes-sigs/kueue/issues/9876)

### 2026-03-16T10:24:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-4066631480)

Folks, @Ladicle, @sohankunkerkar @dddwsd I think the "time-sharing" deserves to be a native feature.

However, maybe it is achievable with minimal effort by a small controller based on the "priority-boost" mechanism: https://github.com/kubernetes-sigs/kueue/pull/9120. The controller could do round-robin and boost priority of a selected workload so that it can preempt.

I think this could be our "example controller" for the mechanism as we are planning to develop as part of the "priority boost" story. wdyt? cc @vladikkuzn 

If that works well, maybe we could just make the controller opt-in.

### 2026-03-16T10:46:19Z · @Ladicle commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-4066759352)

The opt-in controller approach sounds good to me. The negative 'priority boost' behavior aligns well with our in-house controller and works fine with TAS. I’m still catching up on the details, but at a glance, the negative unit test cases seem to meet our requirements.

### 2026-03-17T12:03:39Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-4074465276)

> I think this could be our "example controller" for the mechanism as we are planning to develop as part of the "priority boost" story

Yeah, sound reasonable, as long as we can define how "priority boost" is calculated

- 2026-03-17T18:47:49Z · @vladikkuzn referenced in PR [#9959](https://github.com/kubernetes-sigs/kueue/pull/9959)

### 2026-03-19T20:40:38Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-4093164869)

@Ladicle @dddwsd Please review https://github.com/epam/kubernetes-kueue/blob/priority-boost-controller/cmd/experimental/priority-boost-controller/README.md
I think we can continue the collaboration on [PR](https://github.com/kubernetes-sigs/kueue/pull/9959) if it suites your needs

### 2026-03-23T08:39:41Z · @dddwsd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-4108909954)

@mimowo  @vladikkuzn 
Thanks for the great suggestion — this appears to align very closely with what I was looking for.
I’ve left my review as a comment on the [PR](https://github.com/kubernetes-sigs/kueue/pull/9959).

### 2026-05-20T01:39:26Z · @dddwsd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8522#issuecomment-4493739708)

Issue will be closed as MR(https://github.com/kubernetes-sigs/kueue/pull/9959) has been merged.

- 2026-05-20T01:39:26Z · @dddwsd closed this (completed)
