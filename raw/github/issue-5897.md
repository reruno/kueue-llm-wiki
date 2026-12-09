---
kind: issue
number: 5897
title: "Evaluate the \"WorkloadResize\" approach to DynamicallySized Jobs (ResizeRequests)"
url: "https://github.com/kubernetes-sigs/kueue/issues/5897"
state: open
author: mimowo
author_association: MEMBER
created: 2025-07-08T06:41:57Z
updated: 2026-11-22T16:10:06Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["amy", "hiboyang", "ichekrygin", "mimowo", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["garg02", "hiboyang", "ichekrygin", "sohankunkerkar", "tenzen-y", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 20
---

# Issue #5897: Evaluate the "WorkloadResize" approach to DynamicallySized Jobs (ResizeRequests)

## Description

**What would you like to be added**:

I would like to evaluate the "WorkloadResize" as an alternative to Dynamically Sized Jobs. I'm ok exploring both options for the time being so that we have more context. See [WorkloadSlice](https://github.com/kubernetes-sigs/kueue/pull/5648) approach currently attempted.

Outline of the approach:
- we only have one workload and maintain one-to-one correspondence with the Job
- when a user modifies the Job and we detect it is not equivalent to the workload only by the size, then instead of deleting and re-creating the workload we update the Workload with the following structure. 
```yaml
spec:
   resizeRequest:
    podsets:
    - name: "main"
      count: 10
```
I think this could be done in Job reconciler's `ensureOneWorkload`.

- once the workload controller sees the `spec.resizeRequests` it adds the workload again into the queues (even though it already has QuotaReservation), so some checks will need to be relaxed.
- the new "WorkloadResizeRequest` when searching for quota always subtracts the quota coming from the already admitted copy of the workload
- once there is enough quota for the WorkloadResizeRequest, then the scheduler assumes the new version of the workload, and sends the workload Update request, updating the "status.admission" field
- the mechanics related to gating / ungating new Pods would be similar as in the WorkloadSlice approach

**Why is this needed**:

The one-to-one correspondence has some advantages which are tricky in the workload slices approach:
- Metrics are properly counting the workloads
- MultiKueue support is simplified
- Workload object validation can be very specific
- ensuring the new assignment lands on the same ResourceFlavor is simple

Maybe the API would also be flexible to accommodate "in-place" pod scale ups, but we can keep it out of scope.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Prototype
- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-07-08T06:41:59Z · @mimowo labels: added `kind/feature`

### 2025-07-08T06:42:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3047569629)

cc @ichekrygin @tenzen-y

- 2025-07-08T06:43:55Z · @mimowo referenced in PR [#5648](https://github.com/kubernetes-sigs/kueue/pull/5648)
- 2025-08-26T09:48:21Z · @tenzen-y referenced in issue [#3762](https://github.com/kubernetes-sigs/kueue/issues/3762)
- 2025-10-06T07:38:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3370304708)
- 2025-10-06T07:38:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-06T07:40:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3370310817)

/remove-lifecycle

### 2025-10-06T07:40:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3370311560)

/remove-lifecycle stale

- 2025-10-06T07:40:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-10T10:02:02Z · @mimowo referenced in issue [#8160](https://github.com/kubernetes-sigs/kueue/issues/8160)

### 2025-12-19T08:27:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3674079177)

/priority important-longterm

- 2025-12-19T08:27:11Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-19T17:56:40Z · @tenzen-y referenced in issue [#8651](https://github.com/kubernetes-sigs/kueue/issues/8651)

### 2026-02-02T09:57:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3834103940)

cc @yaroslava-serdiuk

### 2026-02-05T16:35:08Z · @hiboyang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3854813455)

+1 this will simplify Dynamically Sized jobs. We hit issue that current two steps (finishing old workload slice then admitting new workload slice) are not within a single atomic transaction, which has a time gap in the middle that there is no admitted workload for the job.

### 2026-02-05T18:05:24Z · @ichekrygin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3855323263)

> +1 this will simplify Dynamically Sized jobs. We hit issue that current two steps (finishing old workload slice then admitting new workload slice) are not within a single atomic transaction, which has a time gap in the middle that there is no admitted workload for the job.

I’d be very interested to hear more details about this case as well. I’m not sure this thread is the best place to fully unpack it, but could you share a bit more context, specifically around what you mean by the “gap”?

In particular:

* Is this gap something you’ve observed in practice, or is it primarily a theoretical concern based on the current two-step flow?
* Did you encounter situations where the old slice was evicted or finished, but the new slice failed to get admitted?

### 2026-02-05T18:35:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3855463028)

@hiboyang has a particular issue in PR : https://github.com/kubernetes-sigs/kueue/pull/8341#discussion_r2762655778. We can discuss more there.

Aside from this particular issue, the current design has the problem with the "quota violation", due to the gap between the old Workload getting Finished, and the getting Admitted, but Pods are running during this gap and occupy resources (topology domains / nodes).

This gap is usually small, but might be arbitrarily large.  This can happen if the request to Admit the new workload fails (for whatever reason), and in the next scheduling cycle picks up a high priority workload.

This quota violation may also be a problem for the coming TAS + ElasticWorklaods that @sohankunkerkar is doing, as Kueue TAS scheduler may wrongly put Pods on the occupied domains.

I think if we aim to build a reliable solution we need to make the process transactional and guarantee "stickiness" - that even a high priority workload cannot "slip in" when the replacement getting Admitted. Another alternative is the WorklaodResize approach to make the process atomic.

On top of that the integration with MultiKueue is much harder than if this was a single Workload.

### 2026-02-05T18:56:09Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3855573544)

> > +1 this will simplify Dynamically Sized jobs. We hit issue that current two steps (finishing old workload slice then admitting new workload slice) are not within a single atomic transaction, which has a time gap in the middle that there is no admitted workload for the job.
> 
> I’d be very interested to hear more details about this case as well. I’m not sure this thread is the best place to fully unpack it, but could you share a bit more context, specifically around what you mean by the “gap”?
> 
> In particular:
> 
> * Is this gap something you’ve observed in practice, or is it primarily a theoretical concern based on the current two-step flow?
> * Did you encounter situations where the old slice was evicted or finished, but the new slice failed to get admitted?

I had the issue when one workload is finished and another is not admitted when tested ProvisioningRequest support for Elastic Workloads. The gap there is the time for ProvisioningRequest to be Provisioned, which could be a lot.

### 2026-02-05T20:42:57Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3856083111)

> This gap is usually small, but might be arbitrarily large. This can happen if the request to admit the new workload fails (for whatever reason), and in the next scheduling cycle a higher-priority workload is picked up.

Use case: during scale-up, the old workload slice is evicted, but the new workload slice is not admitted.

First, old workload-slice eviction does not follow or rely on the workload preemption paradigm, where evicted workloads do not guarantee preemptor admission and where a scheduling gap between preemption and admission is expected. In contrast, old workload-slice eviction here is an explicit call that immediately precedes new workload-slice admission. That said, I agree there is a class of transient failures, for example API or network errors, that could cause the new workload-slice admission request to fail, resulting in eviction of the old slice without successful admission of the new one. I want to explicitly call out this class of errors as the relevant risk.

Second, in such cases, when a job ends up with a new but unadmitted slice, the job should be suspended and capacity accounting restored. If this does not happen, that would be a bug rather than an intended behavior.

This is precisely why I am keen to get as much detail as possible about the reported scenario. Ideally, this would be captured as a GitHub issue with concrete reproduction steps, logs, and any other supporting details, so we can investigate it properly.

### 2026-02-05T20:44:09Z · @ichekrygin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3856087930)

> I had the issue when one workload is finished and another is not admitted when tested ProvisioningRequest support for Elastic Workloads. The gap there is the time for ProvisioningRequest to be Provisioned, which could be a lot.

@yaroslava-serdiuk, would it be possible to report this as a GitHub issue and provide supporting repro details?

### 2026-02-05T20:49:19Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-3856115910)

I went ahead and reported this as an issue: [https://github.com/kubernetes-sigs/kueue/issues/9015](https://github.com/kubernetes-sigs/kueue/issues/9015)

@yaroslava-serdiuk and @hiboyang, if you’re able to, it would be great to collaborate on this. Any details you can share, such as setup, reproduction steps, logs, or observations, would be really helpful in understanding and addressing the issue.

- 2026-02-05T20:50:53Z · @ichekrygin referenced in issue [#9015](https://github.com/kubernetes-sigs/kueue/issues/9015)
- 2026-02-05T22:11:29Z · @mukund-wayve referenced in issue [#975](https://github.com/kubernetes-sigs/kueue/issues/975)
- 2026-02-06T16:39:27Z · @mimowo referenced in PR [#8642](https://github.com/kubernetes-sigs/kueue/pull/8642)
- 2026-04-08T09:32:41Z · @mimowo changed the title from "Evaluate the \"WorkloadResize\" approach to DynamicallySized Jobs"

### 2026-04-09T09:27:34Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-4213083775)

/assign

- 2026-04-09T09:27:37Z · @k8s-ci-robot assigned @yaroslava-serdiuk
- 2026-04-09T16:10:10Z · @tenzen-y referenced in PR [#8861](https://github.com/kubernetes-sigs/kueue/pull/8861)

### 2026-05-22T17:05:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-4520957528)

> /assign

@yaroslava-serdiuk  What about progressing?

### 2026-05-26T12:32:41Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-4544060081)

> > /assign
> 
> [@yaroslava-serdiuk](https://github.com/yaroslava-serdiuk) What about progressing?

Hi @tenzen-y, unfortunately I haven't started this yet. I plan to come to this issue in few weeks

### 2026-06-12T17:21:07Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-4693619175)

unfortunately I won't have free cycles to come to this issue any time soon
/unassign

- 2026-06-12T17:21:09Z · @k8s-ci-robot unassigned @yaroslava-serdiuk
- 2026-07-10T07:20:11Z · @zhengchenyu referenced in issue [#12944](https://github.com/kubernetes-sigs/kueue/issues/12944)

### 2026-07-24T04:33:38Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-5066174759)

cc/ @garg02

- 2026-07-24T13:52:52Z · @zhengchenyu referenced in PR [#13470](https://github.com/kubernetes-sigs/kueue/pull/13470)
- 2026-07-30T02:49:14Z · @zhengchenyu referenced in PR [#13646](https://github.com/kubernetes-sigs/kueue/pull/13646)
- 2026-10-23T15:25:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-6368395626)
- 2026-10-23T15:25:31Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-22T16:10:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5897#issuecomment-7081864405)
- 2026-11-22T16:10:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
