---
kind: issue
number: 1962
title: "[metrics] Add Kueue scheduler preemption metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/1962"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-04-09T12:45:46Z
updated: 2024-04-12T08:07:16Z
closed: 2024-04-12T08:07:15Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "mimowo", "tenzen-y"]
mentioned: ["alculquicondor", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #1962: [metrics] Add Kueue scheduler preemption metrics

## Description

**What would you like to be added**:

Currently, there are no Scheduler metrics for preemption. 

Proposed metrics:
- `PreemptedWorkloadsTotal` (counter by analogy to `AdmittedWorkloadsTotal`)
- `PreemptionAttemptsTotal`     (counter by analogy to the kube-scheduler metric  [PreemptionAttempts](https://github.com/kubernetes/kubernetes/blob/9791f0d1f39f3f1e0796add7833c1059325d5098/pkg/scheduler/metrics/metrics.go#L95-L101)

**Why is this needed**:

This is inspired by the scalability tests in https://github.com/kubernetes-sigs/kueue/issues/1912. 

We need some observability for Job-level preemptions by Kueue.

## Timeline

- 2024-04-09T12:45:47Z · @mimowo labels: added `kind/feature`
- 2024-04-09T12:45:58Z · @mimowo changed the title from "[metrics] Add scheduler metrics for preemption"

### 2024-04-09T12:49:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2045107674)

/cc @alculquicondor @tenzen-y WDYT?

- 2024-04-09T12:57:58Z · @mimowo changed the title from "[metrics] Add Kueue scheduler metrics for preemption"
- 2024-04-09T13:01:42Z · @mimowo changed the title from "[metrics] Add Kueue scheduler metrics for preemption and cycle time"

### 2024-04-09T15:17:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2045449500)

> PreemptedWorkloadsTotal

This one is being added in #1955

> PreemptionAttemptsTotal

This could be useful to understand the performance.

> SchedulingCycleDuration

We have `admission_attempt_duration_seconds`. But we might want to add some granularity for certain steps (like preemption calculation).

### 2024-04-10T09:28:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2047018108)

> > PreemptedWorkloadsTotal
> 
> This one is being added in #1955
> 
> > PreemptionAttemptsTotal
> 
> This could be useful to understand the performance.
> 
> > SchedulingCycleDuration
> 
> We have `admission_attempt_duration_seconds`. But we might want to add some granularity for certain steps (like preemption calculation).

SGTM

### 2024-04-11T19:26:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2050369243)

> > PreemptedWorkloadsTotal
> 
> This one is being added in #1955

I see, I missed `admissionAttemptDuration` (the analog of `SchedulingCycleDuration`), this metric along with `evicted_workloads` covers already 90% of the original scope. 

> > SchedulingCycleDuration
> 
> We have `admission_attempt_duration_seconds`. But we might want to add some granularity for certain steps (like preemption calculation).

I  think that we don't need more granularity into preemption calculations at this moment.

### 2024-04-11T19:29:52Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2050377159)

I'm hesitant regarding `PreemptionAttemptsTotal`. It will be mostly redundant to EvictedWorkloads[reason=Preempted], but maybe useful if the preemption attempts are retried continuously.

- 2024-04-11T19:32:19Z · @mimowo changed the title from "[metrics] Add Kueue scheduler metrics"

### 2024-04-12T08:07:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2051236476)

/close
Let's close for now, as the original plan is mostly covered as per https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2050369243

- 2024-04-12T08:07:15Z · @k8s-ci-robot closed this (completed)
- 2024-04-12T08:07:16Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1962#issuecomment-2051236601)
