---
kind: issue
number: 5590
title: "Kueue Scheduler getting stuck if preemption request fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/5590"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-09T15:13:58Z
updated: 2025-11-21T16:12:36Z
closed: 2025-11-21T16:12:36Z
labels: ["kind/bug"]
milestone: null
assignees: ["olekzabl"]
participants: ["Manish4044", "mimowo", "olekzabl", "PBundyra"]
mentioned: ["gabesaba", "mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7665]
reactions: 1
comments: 12
---

# Issue #5590: Kueue Scheduler getting stuck if preemption request fails

## Description

**What happened**:

When IssuePreemptions returns an error, and there are no successfully preempted workloads, then scheduler "gives up" and does not retry. 

**What you expected to happen**:

Scheduler to retry regardless if there were any successful preemptions or not. Surprisingly scheduler would retry if there are some.

Here is the code in question: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L266-L273

**How to reproduce it (as minimally and precisely as possible)**:

Inject an random error for the preemption request like [here](https://github.com/kubernetes-sigs/kueue/pull/5589/files#diff-cd44f6e671ae7fdc7882224c13986f4b1b98e1ea45f65bdbcc9ae185d8e91496R195-R197)

**Anything else we need to know?**:

This bug was discovered when investigating https://github.com/kubernetes-sigs/kueue/issues/5511

This may not be a huge issue for production systems with a constant inflow of Jobs which would trigger scheduling, but it might be a very hard to debug situation if there is no inflow - say the admin sent "hero" job and is observing the system.

## Timeline

- 2025-06-09T15:13:59Z · @mimowo labels: added `kind/bug`

### 2025-06-09T15:14:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-2956097610)

cc @gabesaba @PBundyra

- 2025-06-09T15:14:27Z · @mimowo referenced in issue [#5511](https://github.com/kubernetes-sigs/kueue/issues/5511)
- 2025-09-07T15:24:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3263849088)
- 2025-09-07T15:24:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-08T09:24:53Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3265392646)

/remove-lifecycle stale

- 2025-09-08T09:24:55Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-18T17:31:52Z · @Manish4044 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3308716316)

/assign

- 2025-09-18T17:31:54Z · @k8s-ci-robot assigned @Manish4044
- 2025-10-02T12:31:52Z · @mimowo referenced in issue [#7139](https://github.com/kubernetes-sigs/kueue/issues/7139)

### 2025-11-06T10:19:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3496387528)

/unassign Manish4044
since there is no progress reported for 3 weeks or so, and this items is on our radar as important

- 2025-11-06T10:19:56Z · @k8s-ci-robot unassigned @Manish4044

### 2025-11-12T14:01:49Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3522097739)

/assign

- 2025-11-12T14:01:51Z · @k8s-ci-robot assigned @olekzabl

### 2025-11-14T13:00:40Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3532620377)

I'm assuming that:

* The fix should only apply to `BestEffortFIFO`, not to `StrictFIFO`.
* Fully-failed preemptors shouldn't get sticky (in the sense of #7157). \
  (While we can afford "blocking" the queue for the time of waiting for preemption(s) to complete, I imagine "failing preemption" is a situation which may hold for longer, or even be non-retryable, so blocking the queue for so long would be wrong).

Please speak up if these assumptions are wrong.

### 2025-11-14T13:01:54Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3532624072)

Also @mimowo let me check if I correctly understood these parts of your earlier comments:

> then scheduler "gives up" and does not retry

> This may not be a huge issue for production systems with a constant inflow of Jobs which would trigger scheduling, but it might be a very hard to debug situation if there is no inflow

At first, these sounded to me as if the problem was in not scheduling subsequent scheduler cycle(s).

However, AFAICS, subsequent cycles do happen anyway: whenever we reach the code where preempting _may fail_

https://github.com/kubernetes-sigs/kueue/blob/36e330ef5aa07ec20157cd523805cd173dac488b/pkg/scheduler/scheduler.go#L299-L307

then - AFAICS - the only options to return from `schedule()` are these:

https://github.com/kubernetes-sigs/kueue/blob/36e330ef5aa07ec20157cd523805cd173dac488b/pkg/scheduler/scheduler.go#L371-L374

so subsequent scheduler cycles are going to happen ~soon, regardless of "inflow".

IIUC the real difference is in _how_ we do requeue the unsuccessful preemptor: depending on the `requeueReason` (set to `PendingPreemption` if any preemption succeeded, left empty otherwise), we flip the boolean param here

https://github.com/kubernetes-sigs/kueue/blob/36e330ef5aa07ec20157cd523805cd173dac488b/pkg/cache/queue/cluster_queue.go#L544

which then controls whether the workload will land in the "proper queue" or "inadmissible waitroom" here:

https://github.com/kubernetes-sigs/kueue/blob/36e330ef5aa07ec20157cd523805cd173dac488b/pkg/cache/queue/cluster_queue.go#L287-L296

https://github.com/kubernetes-sigs/kueue/blob/36e330ef5aa07ec20157cd523805cd173dac488b/pkg/cache/queue/cluster_queue.go#L306

In the latter case (empty `reason`, inadmissible waitroom), if there are no triggers towards rescheduling, the subsequent scheduler cycle(s) may likely hang waiting here:

https://github.com/kubernetes-sigs/kueue/blob/36e330ef5aa07ec20157cd523805cd173dac488b/pkg/cache/queue/manager.go#L656-L665

So I guess this is what you meant by "giving up & not retrying" - is that right?

- 2025-11-14T13:07:23Z · @olekzabl referenced in PR [#7665](https://github.com/kubernetes-sigs/kueue/pull/7665)

### 2025-11-14T13:08:43Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3532654093)

For now, I checked that #7665 fixes @mimowo's repro from #5589.
However, I'll need to test that code more thoroughly.

### 2025-11-14T13:09:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3532660266)

> The fix should only apply to BestEffortFIFO, not to StrictFIFO.

yes 

> Fully-failed preemptors shouldn't get sticky (in the sense ...

Yes, we don't have "sticky preemptions" yet at all. We only have "sticky" preemptor - the head.

> However, AFAICS, subsequent cycles do happen anyway: whenever we reach the code where preempting may fail

Yes the cycle happens, but IIUC the workload would be put into inadmissibleList, and so not part of "head"

> So I guess this is what you meant by "giving up & not retrying" - is that right?

Yes. 

> or now, I checked that #7665 fixes @mimowo's repro from #5589.

Yes, this repro should capture pretty well what I meant

### 2025-11-14T13:10:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3532666613)

Now, from my preliminary static code analysis it depends on inflow of new workloads. because a new workload will requeue all workloads in inadmissibleList, and so the workload for which preemption failed will be retried

### 2025-11-18T23:17:11Z · @olekzabl commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5590#issuecomment-3549834084)

Update: I extended #7665 with some draft test coverage; will now look for reviews of that.

- 2025-11-21T16:12:37Z · @k8s-ci-robot closed this (completed)
