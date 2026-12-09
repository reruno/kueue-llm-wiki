---
kind: issue
number: 7783
title: "JobSet: Expose the information in PodsReady event & condition messages which Jobs (or Pods) are not ready"
url: "https://github.com/kubernetes-sigs/kueue/issues/7783"
state: open
author: mimowo
author_association: MEMBER
created: 2025-11-20T13:13:29Z
updated: 2026-12-07T15:24:52Z
closed: null
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["chethanv28", "chethanuk"]
participants: ["andreyvelich", "chethanuk", "chethanv28", "kannon92", "mimowo"]
mentioned: ["andreyvelich", "chethanv28", "giuseppett", "kannon92", "maysamacedo", "mwysokin", "mykysha", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [19117]
reactions: 0
comments: 12
---

# Issue #7783: JobSet: Expose the information in PodsReady event & condition messages which Jobs (or Pods) are not ready

## Description

**What would you like to be added**:

I would like to expose information which Jobs  in a JobSet are not ready, thus violating the PodsReady timeout.

Ideally we also get into the level of Pods, but this requires listing the Pods.

**Why is this needed**:

Currently users need to do an extra amount of work (reading logs etc) to know which Jobs and Pods violated the PodsReady timeout for JobSet.

## Timeline

- 2025-11-20T13:13:29Z · @mimowo labels: added `kind/feature`

### 2025-11-20T13:14:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-3558000782)

cc @tenzen-y @mwysokin

- 2025-11-20T13:15:48Z · @mimowo changed the title from "JobSet: Expose the information in PodsReady event & condition messages which Jobs are not ready"

### 2025-11-20T14:05:03Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-3558240479)

cc @GiuseppeTT @andreyvelich

### 2025-11-20T21:03:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-3560033978)

cc @MaysaMacedo 

This may useful to keep in mind as you start thinking through https://github.com/kubernetes-sigs/kueue/issues/6796.

### 2025-11-20T23:44:50Z · @andreyvelich commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-3560668357)

Doesn't `replicatedJobsStatus.ready`  and `replicatedJobsStatus.active` expose this information ?

### 2025-11-21T01:35:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-3560950133)

I think PodsReady is a Kueue condition for WaitForPodsReady.

So the ask to bubble up information about Jobset to this condition.

### 2025-12-19T10:05:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-3674402782)

/priority important-soon
cc @mykysha who recently worked on observability issues so maybe this would fit him nicely
cc @mwysokin

- 2025-12-19T10:05:30Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-03-19T10:46:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-4089250303)
- 2026-03-19T10:46:26Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T11:15:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-4273517960)
- 2026-04-18T11:15:57Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-18T21:25:17Z · @chethanuk referenced in chethanuk/kueue PR [#3](https://github.com/chethanuk/kueue/pull/3)
- 2026-11-19T06:46:51Z · @chethanuk referenced in PR [#19117](https://github.com/kubernetes-sigs/kueue/pull/19117)

### 2026-11-19T14:12:21Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-7011577692)

@chethanv28 
can you please summarize your implementation plan here? I'd rather make sure we got agreement on the design before jumping into the PR.

### 2026-11-19T14:12:32Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-7011582365)

/assign @chethanv28

- 2026-11-19T14:12:36Z · @kubernetes-prow assigned @chethanv28

### 2026-11-20T20:57:04Z · @chethanuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-7050432985)

Hi @kannon92, sorry for the delay. @chethanv28 isn't me, I'm the one working on this.

/assign

Here's the plan, as implemented in #19117 (CI is green; happy to change anything before review):

- New optional interface in jobframework: `JobWithPodsNotReadyDetails { PodsNotReadyDetails() string }`. An empty string means nothing to add.
- When the reconciler builds the PodsReady=False condition (WaitForStart, WaitForScheduling, WaitForRecovery), it appends `"; " + details` if the job implements the interface.
- JobSet implements it by listing the replicatedJobs where ready + succeeded < replicas, using the same math as `PodsReady()`. Names only, no counts, so the Workload is only patched when the set of not-ready jobs changes, not on every pod update. Example:

      Not all pods are ready or succeeded; replicatedJobs not ready: workers, driver

- If only the message changes, the condition keeps its `lastTransitionTime`, so the WaitForPodsReady timeout isn't reset.
- No write once the workload is evicted, so the last message still says which jobs weren't ready.
- No API change. The eviction message and other integrations stay as they are.
- Pod-level detail is left out, since it needs listing Pods. Could be a follow-up if wanted.

Two questions:
1. Are you OK with an optional jobframework interface, or would you rather keep this JobSet-only?
2. Is jobs-level detail enough for now, or do you want pod names too?

- 2026-11-20T20:57:07Z · @kubernetes-prow assigned @chethanuk

### 2026-12-07T15:24:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7783#issuecomment-7486804491)

/remove-lifecycle rotten

- 2026-12-07T15:24:52Z · @kubernetes-prow labels: removed `lifecycle/rotten`
