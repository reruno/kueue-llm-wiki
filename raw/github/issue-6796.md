---
kind: issue
number: 6796
title: "JobSet integration: Support DependsOn for PodsReady"
url: "https://github.com/kubernetes-sigs/kueue/issues/6796"
state: open
author: mimowo
author_association: MEMBER
created: 2025-09-11T14:20:39Z
updated: 2026-10-25T02:39:26Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["dundysm", "MaysaMacedo", "mimowo", "tenzen-y"]
mentioned: ["maysamacedo", "michalzylinski", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7889]
reactions: 4
comments: 18
---

# Issue #6796: JobSet integration: Support DependsOn for PodsReady

## Description

**What would you like to be added**:

Correct support for PodsReady when JobSet dependsOn is used.

So, with dependsOn feature, a JobSet may say "start Job B after Job A completes". 

This means that we should not expect all pods to be ready, because the Pods of Job B will only start after Job A completes. 

So we should first wait for number of Pods in A, then number of Pods in A+B.

**Why is this needed**:

To properly support WaitForPodsReady for JobSets with dependsOn feature used.

## Timeline

- 2025-09-11T14:20:41Z · @mimowo labels: added `kind/feature`
- 2025-09-14T17:01:41Z · @andreyvelich referenced in kubeflow/trainer PR [#2729](https://github.com/kubeflow/trainer/pull/2729)

### 2025-09-18T15:03:18Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3307990545)

@mimowo hello, I would like to try helping with this task. Would that be ok?
Let me know if anything else would be needed in order to start checking it out.

### 2025-09-18T15:04:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3307997963)

Sure, you are welcome!

### 2025-09-18T15:05:40Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3308004866)

/assign

- 2025-09-18T15:05:43Z · @k8s-ci-robot assigned @MaysaMacedo

### 2025-09-25T12:25:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3333695677)

cc @MichalZylinski

- 2025-11-20T21:03:35Z · @kannon92 referenced in issue [#7783](https://github.com/kubernetes-sigs/kueue/issues/7783)
- 2025-11-25T15:43:39Z · @MaysaMacedo referenced in PR [#7889](https://github.com/kubernetes-sigs/kueue/pull/7889)
- 2025-12-16T19:10:13Z · @k8s-ci-robot closed this (completed)

### 2025-12-17T05:51:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3663770772)

/reopen

- 2025-12-17T05:52:02Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3663770921)
- 2025-12-17T05:52:02Z · @k8s-ci-robot reopened this
- 2025-12-17T08:52:30Z · @mimowo referenced in PR [#8294](https://github.com/kubernetes-sigs/kueue/pull/8294)

### 2025-12-17T12:59:07Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3665237772)

We have attempted to fix this, but the fix turned out to have some issues, I summarized them here: https://github.com/kubernetes-sigs/kueue/pull/7889#issuecomment-3663785196

We need some design and KEP update first to discuss how we are going to fix this. At this moment I'm not sure.

I **think** the way it should work is that whenever Job referenced by dependsOn=Ready gets Ready, or depends=Complete gets complete, then we start counting waitForPodsReady.timeout from that moment. 

However, we only set PodsReady=true at the end of the process, when **all** Pods are ready, to be consistent with the [definition](https://github.com/kubernetes-sigs/kueue/blob/9477dda80722d6694bdf83508e53bb82f9f4dde5/apis/kueue/v1beta1/workload_types.go#L640-L642).

And only then we start counting waitForPodsReady.recoveryTimeout.

### 2025-12-17T22:23:13Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3667438895)

@mimowo I'm trying understand the issue that we are trying to solve.
Are we trying to solve a possible premature eviction?
For example, WaitForPodsReady.Timeout=1 and  JobB dependsOn completion of JobA, jobA takes the hole 1 min to complete, then the workload is evicted and re-queued, given the Timeout was reached, but the jobB didn't even have a chance to start, so it shouldn't be re-queued because it wasn't failing or didn't have any problems, it was just waiting for it's dependency to be finished. Is that the considered issue?

Some additional questions:

- If we move the Timeout to only start counting when JobB starts, couldn't we be in a situation that if JobA takes the hole timeout, the workload wouldn't be evicted? or there is something else that controls eviction besides `WaitForPodsReady.Timeout`?
- For JobSet with DependsOn maybe we could consider start the Timeout when jobA starts, then re-start the Timeout when JobB starts? But then it would move away from the Timeout description given we only want to set PodsReady=true when all the Pods are ready.

```
	// Timeout defines the time for an admitted workload to reach the
	// PodsReady=true condition. When the timeout is exceeded, the workload
	// evicted and requeued in the same cluster queue.
```

### 2025-12-18T08:39:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3669082433)

> it was just waiting for it's dependency to be finished. Is that the considered issue?

Yes, the main motivation for the issue is that with the dependsOn feature the JobSet may take arbitrarily long to have all Pods running. It can even take hours. So, it requires the system administrators to increase the waitForPodsReady.timeout to very high numbers.

### 2025-12-18T08:43:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3669106685)

> If we move the Timeout to only start counting when JobB starts, couldn't we be in a situation that if JobA takes the hole timeout, the workload wouldn't be evicted?

Exactly, this is the problem with the initial implementation.

> or there is something else that controls eviction besides WaitForPodsReady.Timeout?

We also have waitForPodsReady.recoveryTimeout which could mitigate the problem if we use it to wait for "Job2" and potentially evict "job2". However this timeout is only meant to be relevant for already fully running jobs, when a single pod requires fixing. So `waitForPodsReady.recoveryTimeout` is meant to be small like 3min or so.

> For JobSet with DependsOn maybe we could consider start the Timeout when jobA starts, then re-start the Timeout when JobB starts? But then it would move away from the Timeout description given we only want to set PodsReady=true when all the Pods are ready.

Yes, with this proposed approach (of updating PodsReady=False with new message and LastTransitionTime) we would need to adjust this code to count from Admitted=True, or PodsReady=False .LastTransitionTime. I think it will be virtually the same for all other Jobs than JobSet, so I think adjusting the definition is fine.

### 2025-12-19T09:59:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-3674377970)

/priority important-longterm

- 2025-12-19T09:59:47Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2025-12-23T14:09:51Z · @MaysaMacedo referenced in PR [#8354](https://github.com/kubernetes-sigs/kueue/pull/8354)
- 2026-03-19T10:46:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-4089250166)
- 2026-03-19T10:46:25Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-4273517945)
- 2026-04-18T11:15:57Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T05:47:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-4278175376)

/remove-lifecycle rotten

- 2026-04-20T05:47:54Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-07-19T06:15:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-5014672132)
- 2026-07-19T06:15:51Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-03T11:31:22Z · @kongjun586999 referenced in issue [#16629](https://github.com/kubernetes-sigs/kueue/issues/16629)
- 2026-10-17T21:28:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-6241364156)
- 2026-10-17T21:28:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-10-19T13:31:47Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-6268445333)

/unassign

- 2026-10-19T13:31:49Z · @kubernetes-prow unassigned @MaysaMacedo

### 2026-10-25T02:39:26Z · @dundysm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6796#issuecomment-6392553364)

@mimowo i'd like to take this one. cc @MaysaMacedo, thanks for the earlier work on #7889 and the kep in #8354, i'd build directly on both.

plan:
- start with an updated kep based on #8354 that closes the hole from the #7889 revert (if job a consumes the whole timeout, the workload is never evicted). the idea is a staged pods-ready timeout per dependsOn stage, bounded by an overall limit so the workload is always evicted eventually.
- once the design is agreed, follow up with the implementation plus integration and e2e tests.

@mimowo are you ok with me picking this up? @MaysaMacedo hope you don't mind, happy to loop you in on the kep review.

- 2026-11-17T16:55:55Z · @VLukiantsev referenced in google/xmc issue [#1635](https://github.com/google/xmc/issues/1635)
- 2026-11-30T21:13:46Z · @zxqlxy referenced in PR [#20052](https://github.com/kubernetes-sigs/kueue/pull/20052)
