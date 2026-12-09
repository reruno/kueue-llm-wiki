---
kind: issue
number: 7139
title: "Time-based safety scheduling cycle to check if there are schedulable workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/7139"
state: open
author: mimowo
author_association: MEMBER
created: 2025-10-02T12:31:51Z
updated: 2026-11-22T18:12:04Z
closed: null
labels: ["kind/feature", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: ["piyushbag"]
participants: ["mimowo", "piyushbag", "tenzen-y"]
mentioned: ["mwielgus", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13483]
reactions: 0
comments: 9
---

# Issue #7139: Time-based safety scheduling cycle to check if there are schedulable workloads

## Description

**What would you like to be added**:

A time-based safety mechanism in scheduler to trigger a scheduling cycle after a while, even if using "BestEffortFIFO".

Before doing I would like to consult community if they hit such issues, so that we can assess the importance.

**Why is this needed**:

To have a safety mechanism in case of bugs, for example:
- scheduler stops retrying https://github.com/kubernetes-sigs/kueue/issues/5590
- moving workloads from the inadmissibleworkloads list to the queue is event-driven. If there is a missing event 

Sure, ideally we have no bugs like this, but in practice a safety measure like "recheck every 1min or so.

## Timeline

- 2025-10-02T12:31:53Z · @mimowo labels: added `kind/feature`

### 2025-10-02T12:31:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-3361000983)

cc @mwysokin @mwielgus

### 2025-11-15T00:15:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-3535132287)

Does this issue mean that you want to trigger the scheduling cycle even if there are no events (no object updating, creation, etc)?
Do you assume that we want to define the fixed time for triggering?
Do you assume that introducing backoff mechanism to the fixed time to avoid too busy?

### 2025-11-17T08:00:46Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-3540429415)

I was thinking about the mechanism similar to periodicResync in controllers based on informers, as the go-clients provides this functionality. However, periodic resync is not available in scheduler, because it does not maintain an informer on its own. I think something like once in 5min should be enough, and would not generate too much load on scheduler, wdyt?

I think it could be triggered either 5min from the last scheduling cycle only if not triggered otherwise.

EDIT: in any case this is not for 0.15 for sure

### 2025-12-19T10:47:37Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-3674576165)

/priority important-longterm

- 2025-12-19T10:47:40Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T12:48:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-4089901477)
- 2026-03-19T12:48:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T13:17:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-4273738001)
- 2026-04-18T13:17:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-07-24T18:19:16Z · @piyushbag commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-5073087332)

Hi, I would like to take this on. I traced the current event path and propose putting the safety mechanism in the `InadmissibleWorkloadRequeuer`, rather than adding another wake-up path to the scheduler loop:

- On a fixed five-minute interval, enumerate ClusterQueues and enqueue the existing retry requests.
- Reuse the current delaying workqueue so root Cohorts are naturally deduplicated and requeue batching remains intact.
- Keep this as an internal safety invariant initially—no API or configuration change.
- Add fake-clock unit coverage for interval behavior, root-Cohort deduplication, and context cancellation.
- Add an integration scenario proving an inadmissible workload is reconsidered without a resource/configuration event.

I favor a fixed wall-clock interval over “five minutes since the last scheduling cycle”: unrelated active workloads could otherwise keep resetting the timer while a workload affected by a missing event remains stuck indefinitely. The periodic scan is bounded and only pushes existing deduplicated requeue requests.

I will include before/after test evidence and check the hot-path cost. Please let me know if you prefer the last-cycle-based interpretation.

/assign
/remove-lifecycle rotten

- 2026-07-24T18:19:18Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-07-24T18:19:18Z · @kubernetes-prow assigned @piyushbag
- 2026-07-24T18:35:21Z · @piyushbag referenced in PR [#13483](https://github.com/kubernetes-sigs/kueue/pull/13483)
- 2026-10-23T17:27:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-6370779578)
- 2026-10-23T17:27:30Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-09T13:58:45Z · @gola referenced in issue [#18521](https://github.com/kubernetes-sigs/kueue/issues/18521)
- 2026-11-09T13:58:55Z · @gola referenced in PR [#18522](https://github.com/kubernetes-sigs/kueue/pull/18522)
- 2026-11-16T08:11:35Z · @YevheniiOrlovEngineering referenced in issue [#18833](https://github.com/kubernetes-sigs/kueue/issues/18833)
- 2026-11-22T18:12:01Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7139#issuecomment-7083419986)
- 2026-11-22T18:12:04Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
