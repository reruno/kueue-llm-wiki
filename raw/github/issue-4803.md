---
kind: issue
number: 4803
title: "Add `waitForPodsReady` to `Workload` API"
url: "https://github.com/kubernetes-sigs/kueue/issues/4803"
state: closed
state_reason: completed
author: "KPostOffice"
author_association: CONTRIBUTOR
created: 2025-03-26T20:01:24Z
updated: 2026-09-24T06:00:17Z
closed: 2026-09-24T06:00:17Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["MaysaMacedo"]
participants: ["amy", "edmund-shi-arm", "kannon92", "kaushik229", "kimminw00", "KPostOffice", "MaysaMacedo", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["amy", "kpostoffice", "maysamacedo", "mimowo", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [15503, 16177, 16217]
reactions: 3
comments: 28
---

# Issue #4803: Add `waitForPodsReady` to `Workload` API

## Description

**What would you like to be added**:
`waitForPodsReady` per workload

**Why is this needed**:
I think it would be useful to be able to specify `waitForPodsReady` on a per Workload basis. Certain workloads may take longer to get to a ready state than others, so configuring this on at a cluster-wide scope feels awkward. These values can be propagated to the workload via annotations or labels maybe.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-26T20:01:25Z · @KPostOffice labels: added `kind/feature`

### 2025-03-26T21:10:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-2755756245)

https://github.com/kubernetes-sigs/kueue/tree/main/keps/349-all-or-nothing#more-granular-configuration-to-enable-the-mechanism

This was discussed briefly when this API was introduced.

### 2025-03-26T21:12:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-2755758393)

One issue is that workloads are not really exposed by Kueue so I think it would be labels/annotations on the Job objects that would get passed down to workload object once workload is created.

- 2025-06-25T06:09:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3003468517)
- 2025-06-25T06:09:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-25T06:24:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3116559541)
- 2025-07-25T06:24:56Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-07-25T06:34:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3116579152)

/remove-lifecycle rotten

- 2025-07-25T06:34:50Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-10-23T07:23:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3435510627)
- 2025-10-23T07:23:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-11-05T14:42:48Z · @kannon92 referenced in issue [#7542](https://github.com/kubernetes-sigs/kueue/issues/7542)
- 2025-11-22T08:19:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3566065070)
- 2025-11-22T08:19:20Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-12-22T08:36:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3681031678)
- 2025-12-22T08:36:12Z · @k8s-ci-robot closed this (not_planned)
- 2025-12-22T08:36:13Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-3681031913)

### 2026-05-06T16:34:01Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4390111837)

/reopen

- 2026-05-06T16:34:06Z · @k8s-ci-robot reopened this
- 2026-05-06T16:34:07Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4390112580)

### 2026-05-13T13:52:48Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4441690692)

@mimowo @tenzen-y @PBundyra @amy 

WDYT of this? This came up as a feature request recently for us.

### 2026-05-13T13:56:13Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4441719532)

Not opposed. Probably also means you need a default number configured for the cluster though and not rely on users to remember to configure the number.

### 2026-05-13T14:45:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4442205885)

I'm supportive for that 👍 

However, we need to iron out the details in the KEP. Some questions which come up to my mind:
1. should we enable that even if the global waitForPodsReady is disabled?
2. the API - probably a JSON-based annotation

### 2026-05-13T14:52:50Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4442275349)

cc @MaysaMacedo 
I followed up offline and she is interested in looking into this.

### 2026-05-13T19:33:27Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4444580069)

/assign

- 2026-05-13T19:33:29Z · @k8s-ci-robot assigned @MaysaMacedo

### 2026-05-14T13:44:16Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4451216924)

> I'm supportive for that 👍
> 
> However, we need to iron out the details in the KEP. Some questions which come up to my mind:
> 
> 1. should we enable that even if the global waitForPodsReady is disabled?
> 2. the API - probably a JSON-based annotation

+1 to all the above

### 2026-06-03T15:34:03Z · @edmund-shi-arm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4614087795)

really looking forward to this feature!!! what is the progress?

### 2026-06-05T06:55:01Z · @kimminw00 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4628984862)

Heterogeneous workloads have very different readiness characteristics—large distributed jobs take much longer to become ready, while smaller jobs complete quickly. With `waitForPodsReady` configured globally, it is difficult to find a single value that fits all workloads in a congested, multi-tenant cluster. Short timeouts can cause premature eviction for large jobs, while long timeouts can delay smaller workloads and reduce overall efficiency. As a result, a one-size-fits-all configuration often leads to suboptimal scheduling behavior. For this reason, supporting `waitForPodsReady` at the Workload level is highly desirable and necessary to achieve efficient and reliable scheduling across diverse workloads.

### 2026-06-25T20:32:03Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4803899842)

@KPostOffice @mimowo
Is the intent to have all the fields from the `WaitForPodsReady` like (`Timeout` , `BlockAdmission`, `RequeuingStrategy`, `RecoveryTimeout`) supported per Job/Workload level? or should only the `Timeout` be allowed at that level?

- 2026-06-25T20:46:12Z · @mimowo referenced in PR [#11855](https://github.com/kubernetes-sigs/kueue/pull/11855)

### 2026-06-25T20:48:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4804015035)

One puzzle to me is the semantics of waitForPodsReady enabled by workload while disabled globally. Should we then ignore per-workload, or respect? Making sure waitForPodsReady is always enabled makes it this scenario go away, releated to this discussion: https://github.com/kubernetes-sigs/kueue/pull/11855#discussion_r3475811314

### 2026-06-25T21:14:16Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4804214856)

Good point, I'm also not sure.
BTW, have you guys seen people configuring all the `WaitForPodsReady` fields or just `Timeout`? Perhaps if that is the one most configured we should consider only that field for MVP.

- 2026-07-03T21:20:46Z · @MaysaMacedo referenced in PR [#12776](https://github.com/kubernetes-sigs/kueue/pull/12776)

### 2026-07-03T21:39:04Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-4879454798)

A KEP has been proposed and it would be great to have inputs there https://github.com/kubernetes-sigs/kueue/pull/12776
There are a couple of open questions.

### 2026-07-31T21:57:26Z · @kaushik229 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-5147811882)

+1 — here's a concrete data point on why cluster-wide waitForPodsReady is painful: with blockAdmission: true, a single admitted-but-not-yet-PodsReady workload blocks admission cluster-globally — across ClusterQueues in different cohorts, not just its own queue.
Minimal reproduction (kind, Kueue main, blockAdmission: true):
- cq-a in cohort-a and cq-b in cohort-b — two distinct cohorts, each with spare quota.
- wl-a → cq-a: admitted on quota, but its pod is unschedulable, so it never reaches PodsReady.
- wl-b → cq-b (empty): a trivially-fitting workload is not admitted (QuotaReserved never set), even though cq-b/cohort-b is completely empty.
- Deleting wl-a immediately unblocks wl-b.

Mechanism: waitForPodsReadyIfBlocked → cache.WaitForPodsReady blocks the (single) scheduling goroutine until podsReadyForAllAdmittedWorkloads is true, and that check iterates all ClusterQueues — so any not-ready admitted workload anywhere halts admission everywhere. This is exactly why per-workload readiness (this issue) is valuable. It may also be worth revisiting the scope of the block: KEP-349's "More granular configuration to enable the mechanism" already lists Job/LocalQueue/ClusterQueue/ResourceFlavor-level opt-in as deferred ("keep API commitments small for now"). A per-workload timeout helps, but a workload with a long/absent timeout would still freeze unrelated cohorts unless the block is also scoped.

- 2026-08-19T17:33:50Z · @MaysaMacedo referenced in PR [#14640](https://github.com/kubernetes-sigs/kueue/pull/14640)
- 2026-09-04T18:23:23Z · @mimowo referenced in PR [#14041](https://github.com/kubernetes-sigs/kueue/pull/14041)

### 2026-09-04T18:24:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-5544787912)

I think will also nicely complement the "UnschedulablePodsTimeout" extension which is currently being worked on: https://github.com/kubernetes-sigs/kueue/pull/14041/changes#r3936834345

### 2026-09-04T18:55:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-5545142225)

> I think will also nicely complement the "UnschedulablePodsTimeout" extension which is currently being worked on: https://github.com/kubernetes-sigs/kueue/pull/14041/changes#r3936834345

That sounds good to me. Question for @mimowo: does your comment indicate KEP-13502 should also lead the per-workload unschedulable pods timeout? Or should KEP-4803 take responsibility for the per-workload timeout mechanism?

### 2026-09-04T19:18:50Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-5545394694)

I would propose:
- for Alpha1 develop both KEPs independently, in terms of code independently
- for Beta (or Alpha2) I would add a point to the per-workload KEP to add the UnschedulableTimeout to the new per-workload annotation KEP

### 2026-09-04T19:21:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4803#issuecomment-5545417709)

> * for Alpha1 develop both KEPs independently, in terms of code independently
> * for Beta (or Alpha2) I would add a point to the per-workload KEP to add the UnschedulableTimeout to the new per-workload annotation KEP

SGTM

- 2026-09-11T21:31:35Z · @MaysaMacedo referenced in PR [#15503](https://github.com/kubernetes-sigs/kueue/pull/15503)
- 2026-09-24T06:00:17Z · @kubernetes-prow closed this (completed)
- 2026-09-24T21:09:31Z · @MaysaMacedo referenced in PR [#16177](https://github.com/kubernetes-sigs/kueue/pull/16177)
- 2026-09-25T15:32:27Z · @MaysaMacedo referenced in PR [#16217](https://github.com/kubernetes-sigs/kueue/pull/16217)
- 2026-10-21T01:58:01Z · @MaysaMacedo referenced in PR [#17526](https://github.com/kubernetes-sigs/kueue/pull/17526)
