---
kind: issue
number: 1874
title: "Distinguish between preemption within ClusterQueue, reclaim within Cohort and preemption with borrowing"
url: "https://github.com/kubernetes-sigs/kueue/issues/1874"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-20T20:07:20Z
updated: 2024-04-10T15:20:00Z
closed: 2024-04-10T15:20:00Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "astefanutti", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "astefanutti", "kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1942]
reactions: 2
comments: 15
---

# Issue #1874: Distinguish between preemption within ClusterQueue, reclaim within Cohort and preemption with borrowing

## Description

**What would you like to be added**:

Preemption in Kueue can happen due to the following reasons:

- Within a Cluster Queue, due to an incoming Pod with higher priority
- Within a Cohort, to reclaim quota
- Within a Cohort, due to preemption with borrowing, because the preempted workload is below a threshold.

We need to enhance the Condition reason and messages to incorporate this information.

**Why is this needed**:

For users to better understand why Kueue preempted their Jobs.

Administrators might want to aggregate information for multiple preemptions, so ideally the Reason should be different, with a common prefix.
A potential problem is to break users that already depend on the `Preempted` reason to identify preemptions. Perhaps highlighting the breaking change should be enough in the release notes.

We can also incorporate the information in a metric label.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-03-20T20:07:20Z · @alculquicondor labels: added `kind/feature`

### 2024-03-20T20:08:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2010531814)

cc @tenzen-y @astefanutti @kerthcet wdyt of the breaking change?

### 2024-03-21T10:23:09Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2011850834)

+1 not maintaining backward compatibility is OK on our side.

I think that relates to #1741 for the metrics part.

### 2024-03-21T16:00:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2012777828)

Actually, the current state could be considered buggy, because the message in the Evicted condition always says: "Preempted to accommodate a higher priority Workload".

So at the very least we can start by distinguishing the message.

### 2024-03-22T07:28:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2014503167)

@alculquicondor, I agree with making UX better.
And I'm ok with these breaking changes. I my side, we expose such reasons via our gRPC API. So, I can just modify the internal Server logic.

But, I think we need to announce this change as breaking in RELEASE NOTE and release announcement in google groups.

### 2024-03-22T12:21:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2014962711)

Yes, we can put `ACTION REQUIRED` in the notes to highlight at the top.

### 2024-03-27T09:05:11Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2022259823)

+1. The current message is misleading because when `reclaimWithinCohort: Any` then a workload might get preempted by a lower priority workload actually.

I'm not sure using `reason` for this purpose is the right way. Currently we have 3 modes of preemption, we are likely to have more in the future, for example, if fair sharing is implemented. So we may end up adding many reasons, and determining the reasons might be tricky at some point as we need to propagate the information via a couple of functions.

I'm thinking about enriching the message, similarly as we build the events in the [k8s scheduler](https://github.com/kubernetes/kubernetes/blob/227c2e7c2b2c05a9c8b2885460e28e4da25cf558/pkg/scheduler/framework/preemption/preemption.go#L390). We could have a message like: `Preempted to accommodate the "UID-x" workload  submitted to the "team-y" ClusterQueue."

### 2024-03-27T14:22:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2022899309)

The thing is that messages are not machine-readable. For direct users of Kueue, messages are acceptable. But if you use kueue as a low-level component, then you might need a reason to distinguish between the different kinds of preemption.

The reasons having a common prefix could be good enough to group them as one thing with different variants.

Btw, in fair sharing, the preemption reason would still be PreemptDueToReclaim (or something similar). It's just that the "reclamation thresholds" are dynamic.

### 2024-03-27T14:34:43Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2022932687)

>  The thing is that messages are not machine-readable. 

I see, so maybe instead we have an extra condition type `Preempted`, with a dedicated reason. So we have 2 conditions:
```yaml
- type: Evicted
  reason: Preempted
  message: preempted to accomodate workload UID
- type: Preempted
  reason: ReclaimWithinCohort / PreemptionWithinClusterQueue / FairSharingWithinCohort ... 
  message: preempted to accomodate workload UID # possibly some more data here 
```

> For direct users of Kueue, messages are acceptable. But if you use kueue as a low-level component, then you might need a reason to distinguish between the different kinds of preemption.

Yes, but then when a new reason is added by Kueue, then the external system also needs to be extended for monitoring, when a new version of Kueue introduces a new reason (if the system does not need fine grained information). I guess we could mitigate this by some convention, say all reasons start with "PreemptedDueTo".

### 2024-03-27T14:37:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2022938767)

I like the idea of a dedicated Preempted condition. It's fully backwards compatible. We just need to make sure that the documentation makes a distinction between the two conditions (or that one is a subset of the other).

### 2024-03-27T15:31:45Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2023071356)

A separate Preempted condition looks like a good solution, bringing better structure maintaining backward compatibility.

### 2024-03-28T18:55:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2025901128)

+1 on having the `Evicted` and the `Preempted` condition type.
Also, we may need to clarify what the difference is between Preemption and Eviction in the documentation.

### 2024-04-03T08:51:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2033953519)

/assign

- 2024-04-03T08:51:28Z · @k8s-ci-robot assigned @mimowo
- 2024-04-03T17:23:22Z · @mimowo referenced in PR [#1942](https://github.com/kubernetes-sigs/kueue/pull/1942)

### 2024-04-04T12:59:18Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2037150136)

I'm wondering if we should distinguish `reclaimWithinCohort` and preemption while borrowing, at the reason level, as suggested in the issue description. 

I think preemption while borrowing can happen it two scenarios:
1. we are only preempting workloads within ClusterQueue [here](https://github.com/kubernetes-sigs/kueue/blob/1aa8adee3ca6ed55405ed468a947cbe2cd99090c/pkg/scheduler/preemption/preemption.go#L102)
2. we are preempting workloads within cohort (enabled by `preemption.BorrowWithinCohort`), see [here](https://github.com/kubernetes-sigs/kueue/blob/1aa8adee3ca6ed55405ed468a947cbe2cd99090c/pkg/scheduler/preemption/preemption.go#L116).

Then, there are variants of (2), because the threshold does not need to be specified. Also, `preemption.BorrowWithinCohort` can only be enabled when `preemption.reclaimWithinCohort` is enabled, so it is more of an additional configuration option, rather than a new "mode" of preempting.

My suggestion would be to just go with two reasons:
`PreemptionInClusterQueue` and `ReclaimWithinCohort` .  Then, we put the preemptor UID into the message so that one can figure out more if has access to the workload (this is is what I do in the initial version of the PR: https://github.com/kubernetes-sigs/kueue/pull/1942).

Any views?

### 2024-04-04T14:07:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2037315072)

If we can make the distinction between the two, that would be better IMO.

End users might have access to the preemption condition, but they might not have access to the names or priorities or other workloads. But they still would want to know roughly why they were preempted.

A nit on `PreemptionInClusterQueue`: It shouldn't start with preemption, because that's already the name of the condition. But maybe we can say `HigherPriorityWithinClusterQueue`. And similarly `UnderPriorityThresholdForPreemptionWithBorrowing` (I'm open to ideas for a shorter version).

### 2024-04-04T15:22:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1874#issuecomment-2037510785)

From the offline discussions we want to balance two aspects: satisfy the MVP which distinguishes "In ClusterQueue" and "In cohort", and being as granular as possible.

I think there will always be a possibility, that a new config option or threshold is introduced, making the reason to split into two or more detailed reasons.

In that case, I would suggest to start with something simple for now, two reasons: `InClusterQueue` and `InCohort`. Then, we say that reasons prefixed by them are meant to provide more detailed information. So, in the future we may have:
`InClusterQueueByHigherPriorityWorkload` or `InCohortByBorrowingWorkload`, etc.

- 2024-04-10T15:20:00Z · @k8s-ci-robot closed this (completed)
