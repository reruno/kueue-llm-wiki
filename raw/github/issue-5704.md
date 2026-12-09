---
kind: issue
number: 5704
title: "MultiKueue: Support cluster role sharing (worker and manager inside one cluster)"
url: "https://github.com/kubernetes-sigs/kueue/issues/5704"
state: open
author: "tenzen-y"
author_association: MEMBER
created: 2025-06-20T16:23:55Z
updated: 2026-11-16T20:08:02Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten", "area/multikueue"]
milestone: null
assignees: ["mszadkow"]
participants: ["khrm", "mimowo", "mszadkow", "olekzabl", "tenzen-y"]
mentioned: ["gabesaba", "irvingmg", "mimowo", "mszadkow", "mwielgus", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 24
---

# Issue #5704: MultiKueue: Support cluster role sharing (worker and manager inside one cluster)

## Description

**What would you like to be added**:

I would like to support the cluster role sharing functionality for MultiKueue.

**Why is this needed**:

This allows us to reduce the number of managed clusters, which mitigates the operation costs for admins.

Indeed, the blocker for this feature request was mostly resolved by JobManagedBy feature and almost major Job integrations like Kubeflow and Ray support the managedBy functionality as well.

> Support for cluster role sharing (worker & manager inside one cluster) is out of scope for this KEP. We will get back to the topic once https://github.com/kubernetes/enhancements/pull/4370 is merged and becomes a wider standard.

https://github.com/kubernetes-sigs/kueue/tree/main/keps/693-multikueue#non-goals

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-20T16:23:56Z · @tenzen-y labels: added `kind/feature`

### 2025-06-20T16:25:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-2992194525)

cc @mimowo @mwielgus @gabesaba @PBundyra

### 2025-06-20T16:42:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-2992228092)

> Indeed, the blocker for this feature request was mostly resolved by JobManagedBy feature and almost major Job integrations like Kubeflow and Ray support the managedBy functionality as well.

Yeah, it feels that on clusters with 1.32+, with managedBy, it is already supported. We can have one CQ using MK and another CQ not.

Unless I'm missing something it feels like just about adding tests and updating the KEP.

### 2025-06-20T16:46:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-2992237845)

> Yeah, it feels that on clusters with 1.32+, with managedBy, it is already supported. We can have one CQ using MK and another CQ not.
> 
> Unless I'm missing something it feels like just about adding tests and updating the KEP.

I hope that. Let us check the actual behavior!

- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-07-29T18:59:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3133690132)

/assign

- 2025-07-29T18:59:46Z · @k8s-ci-robot assigned @tenzen-y
- 2025-08-14T13:09:45Z · @tenzen-y referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-08-22T08:00:23Z · @tenzen-y referenced in PR [#5361](https://github.com/kubernetes-sigs/kueue/pull/5361)
- 2025-10-13T12:34:52Z · @mimowo referenced in issue [#7245](https://github.com/kubernetes-sigs/kueue/issues/7245)
- 2025-10-27T19:02:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3452860064)
- 2025-10-27T19:02:37Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-27T19:04:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3452868050)

/remove-lifecycle stale

- 2025-10-27T19:04:58Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-11-14T18:39:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3534081092)

I think @IrvingMg @mszadkow has a lot of experience setting up MultiKueue so can easily check that

Basically, we can have one CQ using MultiKueue and on the same cluster another CQ using the local cluster.

### 2025-11-14T21:10:10Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3534566129)

> I think [@IrvingMg](https://github.com/IrvingMg) [@mszadkow](https://github.com/mszadkow) has a lot of experience setting up MultiKueue so can easily check that
> 
> Basically, we can have one CQ using MultiKueue and on the same cluster another CQ using the local cluster.

If @IrvingMg or @mszadkow has enough bandwidth, feel free to take this issue.
It would be great if we can such integration or E2E tests to verify the behavior.

### 2025-11-18T08:27:16Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3546158274)

/assign

- 2025-11-18T08:27:19Z · @k8s-ci-robot assigned @mszadkow

### 2025-11-18T08:35:53Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3546190940)

I'm also fine with either integration or e2e tests, I would probably suggest to start with integration tests as easier to write and debug, and see where we are.

### 2025-11-18T15:00:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3548020420)

> I'm also fine with either integration or e2e tests, I would probably suggest to start with integration tests as easier to write and debug, and see where we are.

SGTM

/unassign

- 2025-11-18T15:00:36Z · @k8s-ci-robot unassigned @tenzen-y
- 2025-11-20T07:04:05Z · @mszadkow referenced in PR [#7774](https://github.com/kubernetes-sigs/kueue/pull/7774)

### 2025-11-20T14:18:34Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3558307089)

I was able to run the tests in GKE.

Manager cluster 
workloads:
job-sample-job-b49sg-50a94   user-queue-single   cluster-queue-single   True       True       78s
job-sample-job-h4ds2-cf483   user-queue          cluster-queue          True       True       82s

jobs:
sample-job-b49sg   Complete   3/3           67s        2m22s
sample-job-h4ds2   Complete   3/3           79s        2m25s

Also, I noticed there is no `admittedWorkloads`, even though there were... (or maybe it's cleared after the job is finished?)
NAME                   COHORT   STRATEGY         PENDING WORKLOADS   ADMITTED WORKLOADS
cluster-queue                   BestEffortFIFO   0                   0
cluster-queue-single            BestEffortFIFO   0                   0

### 2025-11-20T14:31:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3558364013)

> or maybe it's cleared after the job is finished?)

Yes, we only count non-finished admitted workloads:
https://github.com/kubernetes-sigs/kueue/blob/main/apis/kueue/v1beta2/clusterqueue_types.go#L541

says **Number of admitted workloads that haven't finished yet**

### 2025-11-21T08:54:42Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3562032283)

@mszadkow please also update the documentation to say that the hybrid mode is supported. By hybrid (or role sharing) we mean the manager cluster taking the role of the manger, but also running some jobs in another CQ.

### 2025-11-21T09:40:52Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3562198299)

I will follow with:
- e2e test for manager
- documentation of this feature

- 2025-11-28T11:38:37Z · @mszadkow referenced in PR [#7994](https://github.com/kubernetes-sigs/kueue/pull/7994)
- 2025-12-01T09:23:34Z · @mszadkow referenced in PR [#8013](https://github.com/kubernetes-sigs/kueue/pull/8013)
- 2025-12-02T10:39:35Z · @mszadkow referenced in PR [#8035](https://github.com/kubernetes-sigs/kueue/pull/8035)

### 2025-12-08T09:27:59Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3625905650)

> I will follow with:
> 
> * e2e test for manager
> * documentation of this feature

@mimowo @tenzen-y is there anything left for this ticket?
I recall this discussion - https://github.com/kubernetes-sigs/kueue/pull/8035#issuecomment-3612681074, thus the question

### 2025-12-08T10:41:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3626246286)

Yes, it requires design how to support the case. One idea is that the manager cluster would create local copies of the workload in another CQ.

### 2025-12-19T08:27:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-3674080698)

/area multikueue
/priority important-longterm

- 2025-12-19T08:27:40Z · @k8s-ci-robot labels: added `area/multikueue`, `priority/important-longterm`
- 2026-03-19T09:45:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-4088945372)
- 2026-03-19T09:45:24Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T09:50:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-4088972334)

/remove-lifecycle stale

- 2026-03-19T09:50:54Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-16T11:43:19Z · @khrm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-4259776263)

Based on the last WG call. We can have
1. Adding the manager as a worker.
2. Copying the job with a different name. This ensures that we can copy to the manager without mutating `managedBy` field.

Problem with 2: It might not be compatible with everything. Let's say we copied and then ran for some part. Then it got evicted. The status might change if we assign the job to a different worker with different name again.
 

One other challenge that remains is how do we avoid the MultiKueue admission check after the job is copied to the manager again?

- @mimowo

- 2026-05-07T16:00:46Z · @tenzen-y referenced in PR [#10145](https://github.com/kubernetes-sigs/kueue/pull/10145)

### 2026-05-07T22:24:15Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-4401615443)

Another question (raised by @mimowo on the Apr 9 WG call but then apparently lost in the discussion?) is: which ClusterQueue should be used for the MultiK workloads dispatched to the "manager as worker"?

By the current rules, it'd be the same CQ to which the original workload belonged, but this sounds like trouble (even if we use a copy with a different name). For example, such "naive approach" would mean *double accounting* of the workload's requests against CQ quota.

For my intuition, it'd be cleanest to separate CQs and LQs per the manager/worker role. This would require introducing new kinds of dispatching rules, like "dispatch from manager LQ `lq1` to worker LQs named `lq2`". (So far, we assumed equality of those names).

- 2026-06-01T12:11:18Z · @mszadkow referenced in issue [#11849](https://github.com/kubernetes-sigs/kueue/issues/11849)
- 2026-06-08T10:18:18Z · @mszadkow referenced in PR [#11877](https://github.com/kubernetes-sigs/kueue/pull/11877)
- 2026-10-17T19:29:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-6239581442)
- 2026-10-17T19:29:21Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-16T20:07:58Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5704#issuecomment-6927822580)
- 2026-11-16T20:08:01Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
