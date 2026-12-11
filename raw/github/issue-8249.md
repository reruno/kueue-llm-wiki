---
kind: issue
number: 8249
title: "Add priority class label to resource-usage and workload metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/8249"
state: open
author: dominikgrewe
author_association: NONE
created: 2025-12-15T17:16:19Z
updated: 2026-12-10T16:54:15Z
closed: null
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["prash2512"]
participants: ["andrewseif", "dominikgrewe", "kannon92", "mbobrovskyi", "mimowo", "mukund-murali", "prash2512", "rishabhsai"]
mentioned: ["andrewseif", "mbobrovskyi", "mimowo", "prash2512", "rishabhsai"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 6
comments: 25
---

# Issue #8249: Add priority class label to resource-usage and workload metrics

## Description

**What would you like to be added**:

I would like have an additional label for some metrics that specifies the priority class. In particular I would like the following metrics to have the additional priority class label:

- kueue_local_queue_resource_reservation
- kueue_local_queue_resource_usage
- kueue_local_queue_pending_workloads
- kueue_cluster_queue_resource_reservation
- kueue_cluster_queue_resource_usage

**Why is this needed**:

This helps us understand how resources are used across priority classes. For example, when looking into fair sharing, we would like to understand how fairly resources are distributed within a priority class. Or when trying to understand how busy the queues are it's helpful to know what priorities pending and active workloads have.

**Completion requirements**:

The metrics listed above have an additional label indicating the priority class.

## Timeline

- 2025-12-15T17:16:20Z · @dominikgrewe labels: added `kind/feature`

### 2025-12-15T17:21:30Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3656782376)

Have you checked recent releases of Kueue?

We did have https://github.com/kubernetes-sigs/kueue/issues/5989 and I believe we addressed most of these asks.

### 2025-12-15T17:26:28Z · @dominikgrewe commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3656801389)

Yes, the ask is very similar but none of the metrics above were included in #5989 from what I can see.

### 2025-12-15T17:42:34Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3656859129)

cc @mbobrovskyi

### 2025-12-18T15:41:27Z · @mukund-murali commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3670904854)

For the reason described in the PR, adding `priority_class` to the below metrics would also be super helpful:
```
kueue_pending_workloads
kueue_reserving_active_workloads
kueue_admitted_active_workloads

kueue_local_queue_pending_workloads
kueue_local_queue_reserving_active_workloads
kueue_local_queue_admitted_active_workloads
```

### 2025-12-19T09:35:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3674298501)

/priority important-soon

- 2025-12-19T09:35:56Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2025-12-27T17:40:37Z · @andrewseif commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3694118158)

I would like to work on this feature/task 😃

- 2025-12-29T11:50:38Z · @andrewseif referenced in PR [#8426](https://github.com/kubernetes-sigs/kueue/pull/8426)

### 2025-12-29T11:55:50Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3696330616)

**LocalQueue Status Metrics:**

- [ ] #8426

### 2025-12-29T15:23:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3696812165)

This doesn’t look easy to implement. We are currently using the LocalQueue status as the source of metrics:

https://github.com/kubernetes-sigs/kueue/blob/1d5cae5e227e117dd331993f22b3d961afae6458/pkg/controller/core/localqueue_controller.go#L369-L380

We’ll probably need to make additional changes to implement this. We need to carefully consider the approach, as changes to the API are not easy.

### 2026-01-21T07:48:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3776634083)

Hi folks @andrewseif @mbobrovskyi what is the status here? Can we make some progress with some of the metrics? It is not clear to me which are hard and which are easy.

### 2026-01-21T07:53:56Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3776650779)

Actually, I would like to generalize the issue, and include the priority_class for all workload-related metrics.

Looking at https://github.com/kubernetes-sigs/kueue/blob/main/pkg/metrics/metrics.go we are missing on `admission_attempts_total` or `admission_attempt_duration_seconds`, but also many more.

### 2026-01-22T08:52:18Z · @andrewseif commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3783251183)

As far as I understand we can add the priority_class for all these metrics, but as @mbobrovskyi showed, the function (e.g. recordLocalQueueUsageMetrics) calling the Report* functions contains aggregates of the LQ/CQ, not the priority_class  of the workloads themselves. 

I remember agreeing with @mbobrovskyi to put it on hold, since the change might be big, and we were not sure what direction to take.

This issue applies to all these metrics:

- kueue_local_queue_resource_reservation
- kueue_local_queue_resource_usage
- kueue_local_queue_pending_workloads
- kueue_cluster_queue_resource_reservation
- kueue_cluster_queue_resource_usage

### 2026-01-22T08:55:53Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3783265054)

For admission_attempts_total or admission_attempt_duration_seconds, I'll have to investigate as they were not in the initial issue.

- 2026-02-10T12:08:27Z · @mimowo referenced in issue [#7539](https://github.com/kubernetes-sigs/kueue/issues/7539)
- 2026-04-20T17:47:50Z · @mimowo referenced in PR [#10323](https://github.com/kubernetes-sigs/kueue/pull/10323)

### 2026-04-20T17:52:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-4283092577)

Re as we hit the complication of adding the priority_class to some of the metrics, see https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3670904854, due to required re-org of the structures to support quick computation of the metrics.

We recently hit similar performance issue for the pending_workloads_wait_seconds, see https://github.com/kubernetes-sigs/kueue/issues/10124, and I'm cosidering the use of async computation for some of the metrics in the thread https://github.com/kubernetes-sigs/kueue/pull/10323#discussion_r310887334, that would allow us to have routine running every 15s or so to update the metrics.

- 2026-07-19T18:27:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-5016889026)
- 2026-07-19T18:27:48Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T22:29:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-6242284754)
- 2026-10-17T22:29:05Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-11-13T01:40:21Z · @prash2512 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-6841259087)

/remove-lifecycle rotten

We'd like to see this land, mainly `priority_class` on `kueue_pending_workloads`,`kueue_reserving_active_workloads` and `kueue_admitted_active_workloads`, so we can see per ClusterQueue grouped by priority of what's waiting and what's running.. The LocalQueue ones seem fine to leave for later given the cardinality.

On the perf concern from #10323, I wonder if the pending trackers added in #13469 could help here, with priority class as one more key. Happy to help with this if that direction makes sense.

cc @mimowo @mbobrovskyi

- 2026-11-13T01:40:24Z · @kubernetes-prow labels: removed `lifecycle/rotten`
- 2026-11-19T20:44:47Z · @prash2512 referenced in issue [#19174](https://github.com/kubernetes-sigs/kueue/issues/19174)
- 2026-11-25T19:08:58Z · @prash2512 referenced in issue [#19701](https://github.com/kubernetes-sigs/kueue/issues/19701)

### 2026-11-26T05:30:45Z · @rishabhsai commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7183551832)

I'd like to help get this in, scoped the way @prash2512 described: `priority_class` on the ClusterQueue `kueue_pending_workloads`, `kueue_reserving_active_workloads` and `kueue_admitted_active_workloads`, with the LocalQueue metrics left for later.

For pending, I'd add priority class as one more key on the #13469 trackers. For reserving and admitted, I'd keep a per-priority-class count in the cache that is updated on admit and evict, so nothing is recomputed when metrics are reported.

@prash2512, are you already working on this, or would you like to split it? @mimowo, would that avoid the performance problem you raised, and should the label go behind a feature gate?

### 2026-11-26T16:40:41Z · @prash2512 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7197955728)

Hi @rishabhsai 
Thanks for offering to help
I'm already tracking and working on this. It needs few design inputs before beginning work.

### 2026-11-26T22:50:29Z · @rishabhsai commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7205030643)

Sounds good, I'll leave it with you. Happy to review or help test once you have a PR up.

### 2026-11-27T08:10:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7213234663)

Also note that we now have the CustomLabels mechanism which allows users to extend the metrics by any label, so potentially also priority. I think we miss the support for `kueue_reserving_active_workloads`. Still, built-in support for priority label makes sense anyway.

### 2026-11-27T17:01:14Z · @prash2512 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7223934422)

Thanks @mimowo, agreed on built-in. The Pod side of the same use case is in #18596 

A few things I'd like to agree on before starting:
1. Custom labels only read labels and annotations, so they'd miss a priority from the Pod template's priorityClassName
2. Pending now keeps per-label counts as workloads come and go, so priority class would be one more part of that count, with nothing recomputed on each report.
3. I'd do pending after #19176, since it reworks the same counts. Reserving can go first.
4. Reserving is one total per ClusterQueue today. I'd change it to count per workload like admitted, which also adds the custom labels support you mentioned.

Would you like a KEP for this, or should I open a PR and we settle the details in review?

- 2026-11-27T18:19:33Z · @prash2512 referenced in PR [#18596](https://github.com/kubernetes-sigs/kueue/pull/18596)

### 2026-12-10T01:41:55Z · @prash2512 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7571972570)

/assign

- 2026-12-10T01:41:57Z · @kubernetes-prow assigned @prash2512

### 2026-12-10T16:47:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7593427668)

@prash2512 thanks for the plan. My earlier concern about API changes was about the LocalQueue metrics, which were computed from the LocalQueue status. Since #9985 they come from the scheduler cache, so it no longer applies. The three ClusterQueue metrics are also computed in the caches, so no API change is needed for them.

No separate KEP. Open a PR and put the short design in the description. I'd put the new `priority_class` label on these gauges behind a feature gate: no built-in label has split an existing gauge yet, so a threshold alert like `kueue_pending_workloads > N` without `sum by` can silently stop firing.

@mimowo does this match your view?

### 2026-12-10T16:52:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7593560107)

Yes, fully 👍

### 2026-12-10T16:54:15Z · @prash2512 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-7593620629)

Thanks @mbobrovskyi @mimowo for green-lighting this. 

Next steps:

1. A small issue and PR to count kueue_reserving_active_workloads per workload, so custom Workload labels apply to it the same way they do for admitted and pending. No new labels, no gate.
2. A PR adding priority_class to the reserving and admitted gauges behind a feature gate, with the short design in the description. It builds on 1.
3. Pending once #19176 merges, then LocalQueue gauges.

I'll link each one here.

- 2026-12-10T19:26:17Z · @prash2512 referenced in issue [#20958](https://github.com/kubernetes-sigs/kueue/issues/20958)
- 2026-12-10T19:56:25Z · @prash2512 referenced in PR [#20959](https://github.com/kubernetes-sigs/kueue/pull/20959)
