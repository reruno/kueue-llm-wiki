---
kind: issue
number: 3125
title: "Introduce Job-agnostic API to declare the maximal execution time for a Job"
url: "https://github.com/kubernetes-sigs/kueue/issues/3125"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-24T10:42:11Z
updated: 2024-11-04T09:59:30Z
closed: 2024-11-04T09:59:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["kannon92", "mimowo", "tardieu", "tenzen-y", "trasc"]
mentioned: ["mbobrovskyi", "mwielgus", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3308]
reactions: 3
comments: 11
---

# Issue #3125: Introduce Job-agnostic API to declare the maximal execution time for a Job

## Description

**What would you like to be added**:

A job-agnostic API to set the maximal execution time for a Job. 

There are some open questions:
- name of the API (I would initially propose annotation ` kueue.x-k8s.io/max-exec-time-seconds`)
- semantics of the deadline (measured since last admission or cumulative execution time) - I would initially suggest to measure the cumulative execution time across admissions , and re-use it in the EXEC_TIME command for kueuectl, but it will require API changes
- what happens after exceeding the time  - I would initially propose deactivating the workload, but alternatives might be worth considering

**Why is this needed**:

Different Jobs CRDs have a field with similar semantics, but there is no standard. For example batch/Job has `spec.activeDeadlneSeconds`, while JobSet does not have such an API for now.

We would like to have such an API to use it in kueuectl command as an analog of slurm's "-t" option. Long term (but out-of-scope here) we could use this value to optimize Job scheduling.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-09-24T10:42:11Z · @mimowo labels: added `kind/feature`

### 2024-09-24T10:42:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2370907544)

/cc @mwielgus @trasc @mbobrovskyi

### 2024-09-24T12:09:17Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371090092)

/assign

- 2024-09-24T12:09:20Z · @k8s-ci-robot assigned @trasc

### 2024-09-24T12:24:41Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371125489)

Maybe kueue could set activeDeadlineSeconds on all the pod templates? NVM. I see that you want the limit for the entire job so I don't think pod level is the right fit here.

### 2024-09-24T13:19:09Z · @tardieu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371254977)

Very much in favor.

Specifying a deadline for a workload (possibly wall clock time instead of cumulative execution time) would also enable capacity planning and permit developing ordering strategies to, e.g., ensure large workloads have a chance to run without resorting to priorities and preemption.

An alternative to workload deactivation could be to dynamically lower the priority of the workload, hence let it run if there is excess capacity and only evict if necessary.

### 2024-09-24T14:34:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371486041)

> (possibly wall clock time instead of cumulative execution time)

Yeah, I was thinking that "cumulative execution time" measures wall time. I say it is  cumulative because it would add up running wall time from all admission times (say if it is admitted (3min) -> suspended (whatever) -> admitted (3min), this would account to 6min, vs activeDeadlineSeconds which accounts only 3min (last admission time).

wdyt?

> would also enable capacity planning and permit developing ordering strategies to, e.g., ensure large workloads have a chance to run without resorting to priorities and preemption.

Yeah, that is the long-term plan. IIUC its counterpart ("-t" in slurm) is used for better scheduling.

> An alternative to workload deactivation could be to dynamically lower the priority of the workload, hence let it run if there is excess capacity and only evict if necessary.

Potentially, but it sounds complex (what function should decrease the priorities). Also, some users don't like to use priorities as they have the incentive of setting them as high as possible.

### 2024-09-24T14:57:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371554637)

I like this feature. Actually, users easily violate fairness using the sleep inf command. 
And the preemption is only way to prevent unfairness Jobs. Once we provide feature to enforce the deadline time, we can prevent unfairness Jobs.

My main question is, at what time can the calculation start? I guess that we need to add a dedicated field like startTime to the Workload object.

### 2024-09-24T14:59:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371560646)

Additionally, I guess that we need to consider https://github.com/kubernetes-sigs/kueue/pull/2737.
So, we may need to reset Workload startTime field (new field, and just my idea of field name) when the Workload gets WorkloadWaitForPodsReadyReplacement condition.

### 2024-09-24T15:05:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2371576568)

> My main question is, at what time can the calculation start? I guess that we need to add a dedicated field like startTime to the Workload object.

Yeah, we need a new field for that, but I was rather thinking about keeping the accumulated time from the previous admissions (say `prevAdmissionsRuntime`).

Then compute exec time as:
```
execTime = prevAdmissionsRuntime + now() - Admitted.LastTransitionTime
```
I think with startTime we would not account for the time when the job is suspended. WDYT?

- 2024-09-25T10:40:17Z · @trasc referenced in PR [#3133](https://github.com/kubernetes-sigs/kueue/pull/3133)

### 2024-09-25T10:41:58Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2373724920)

I've opened #3133 as a KEP PR for this, please have a look and let's continue the discussion there.

### 2024-09-26T07:47:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2376180103)

I have played a bit with slurm's "-t" option, and it looks like it puts a limit on the cumulative wall clock across "suspend / resume". While we don't need to follow it exactly, it seems like a sensible inspiration.

### 2024-09-27T11:01:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3125#issuecomment-2379016229)

> I think with startTime we would not account for the time when the job is suspended. WDYT?

I was supposed to reset the startTime when the job is preempted or evicted (StopJob), similar to batch/v1 Job integration.
Anyway, we can evaluate both approaches during the proposal.

- 2024-10-03T10:43:18Z · @trasc referenced in PR [#3184](https://github.com/kubernetes-sigs/kueue/pull/3184)
- 2024-10-04T09:33:00Z · @trasc referenced in PR [#3191](https://github.com/kubernetes-sigs/kueue/pull/3191)
- 2024-10-04T13:14:01Z · @mimowo referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)
- 2024-10-28T09:17:14Z · @mimowo referenced in issue [#3332](https://github.com/kubernetes-sigs/kueue/issues/3332)
- 2024-11-04T08:12:35Z · @trasc referenced in PR [#3308](https://github.com/kubernetes-sigs/kueue/pull/3308)
- 2024-11-04T09:59:30Z · @k8s-ci-robot closed this (completed)
- 2026-07-14T21:34:17Z · @sohankunkerkar referenced in PR [#12791](https://github.com/kubernetes-sigs/kueue/pull/12791)
