---
kind: issue
number: 534
title: "Prevent starvation of large jobs"
url: "https://github.com/kubernetes-sigs/kueue/issues/534"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2023-01-30T03:20:46Z
updated: 2023-05-03T15:16:16Z
closed: 2023-05-03T15:16:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["ahg-g", "alculquicondor", "KunWuLuan", "trasc"]
mentioned: ["kunwuluan"]
issue_type: null
parent: null
sub_issues: []
closed_by: [710]
reactions: 0
comments: 11
---

# Issue #534: Prevent starvation of large jobs

## Description

**What would you like to be added**:

Workloads with the same priority don't preempt each other within a ClusterQueue, one consequence is that large size jobs may be starved if users submit a stream of smaller jobs from the same priority class. 

To address this case, we could add a preemption strategy that allows older jobs to preempt newer ones from the same priority class.

**Why is this needed**:

To prevent starvation of large jobs via preemption. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-01-30T03:20:46Z · @ahg-g labels: added `kind/feature`

### 2023-01-30T17:44:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1409050859)

The field `TriggerAfterWorkloadWaitingSeconds` in [1] was a proposal along these lines. Any extra signal we can incorporate in a new design?

[1] https://github.com/kubernetes-sigs/kueue/tree/main/keps/83-workload-preemption#extra-knobs-in-clusterqueue-preemption-policy

### 2023-01-30T18:02:15Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1409075970)

Yes, so smaller jobs that were submitted after the big job, but got a chance to start before the big one because they happen to fit, should be the primary candidates for preemption. 

Imagine this example (all jobs from the same priority class):
1) quota is 100
2) job1 and job2 each consumes 30; available quota is 40
3) job3 submitted and requests 50, it doesn't fit and will wait
4) job4 submitted and requests 30, it fits and will start; available quota is 10
5) job1 finishes, available quota is 40, so job3 still doesn't fit, but we can preempt job4 to fit it; job4 is a candidate because it was submitted after job3.

### 2023-01-30T18:12:12Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1409090360)

Gotcha, the creation timestamps for each Jobs is a very clear signal.

- 2023-03-15T15:59:24Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-04-18T07:44:20Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1512609508)

Maybe we can add a property in clusterQueue to allow workload preempting workloads with same priority after some time?

### 2023-04-19T14:27:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1514838507)

/assign

- 2023-04-19T14:27:33Z · @k8s-ci-robot assigned @trasc

### 2023-04-20T09:04:39Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1515980374)

A middle ground between this and `TriggerAfterWorkloadWaitingSeconds` could be something like:
```go
	// PreemptIfNewerThen if set, jobs with the same priority having a scheduling timestamp
	// bigger than the current workload + PreemptIfNewerThen seconds will be
	// considered for preemption in order to avoid starvation of large jobs.
	// This is only applicable within the same cluster queue when WithinClusterQueue
	// is set to LowerPriority.
	//
	// +optional
	PreemptIfNewerThen *int64

```

### 2023-04-20T16:02:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1516587224)

This should be a Clusterqueue API field.
I like the flexibility of the proposal above. However, the wording needs to include that this affects the same priority. And maybe that this is specific to ClusterQueue preemption, and not cohort reclaim? does it have to be?

Also, do we expect more tuning options? If so, it could be something like:

```yaml
preemption:
  withinClusterQueue: LowerThanOrEqualPriority
  samePriority:
     ifNewerThanSeconds: 100
```

Although I'm not convinced about the wording

### 2023-04-21T09:28:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1517545837)

Let's step back.
@KunWuLuan, do you have a use case for configuring the time threshold?
We could start simple and just add the policy for LowetThanOrEqualPriority

- 2023-04-21T14:23:10Z · @trasc referenced in PR [#710](https://github.com/kubernetes-sigs/kueue/pull/710)

### 2023-04-21T14:25:50Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1517916092)

I have opened #710, but I'd hold the merge and use workload.GetSchedulingTimestamp after #689 is merged.

### 2023-04-23T11:11:48Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1519037910)

> Let's step back. @KunWuLuan, do you have a use case for configuring the time threshold? We could start simple and just add the policy for LowetThanOrEqualPriority

Hi, Aldo. I think `ifNewerThanSeconds ` is enougth. Thanks. 👍

### 2023-04-24T17:47:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/534#issuecomment-1520584532)

My question was whether we could start without `ifNewerThanSeconds`.
Can you clarify why do you think this is important?
Could there be other alternatives that apply to any kind of preemption? Like `TriggerAfterWorkloadWaitingSeconds` in [1]
Or something like `IfAdmittedLessThanSeconds`.

[1] https://github.com/kubernetes-sigs/kueue/tree/main/keps/83-workload-preemption#extra-knobs-in-clusterqueue-preemption-policy

- 2023-05-03T15:16:16Z · @k8s-ci-robot closed this (completed)
