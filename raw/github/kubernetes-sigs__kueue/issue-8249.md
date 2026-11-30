# Issue #8249: Add priority class label to resource-usage and workload metrics

**Summary**: Add priority class label to resource-usage and workload metrics

**Sources**: https://github.com/kubernetes-sigs/kueue/issues/8249

**Last updated**: 2026-11-27T18:08:11Z

---

## Metadata

- **State**: open
- **Author**: [@dominikgrewe](https://github.com/dominikgrewe)
- **Created**: 2025-12-15T17:16:19Z
- **Updated**: 2026-11-27T18:08:11Z
- **Closed**: —
- **Labels**: `kind/feature`, `priority/important-soon`
- **Assignees**: _none_
- **Comments**: 21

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

## Discussion

### Comment by [@kannon92](https://github.com/kannon92) — 2025-12-15T17:21:30Z

Have you checked recent releases of Kueue?

We did have https://github.com/kubernetes-sigs/kueue/issues/5989 and I believe we addressed most of these asks.

### Comment by [@dominikgrewe](https://github.com/dominikgrewe) — 2025-12-15T17:26:28Z

Yes, the ask is very similar but none of the metrics above were included in #5989 from what I can see.

### Comment by [@kannon92](https://github.com/kannon92) — 2025-12-15T17:42:34Z

cc @mbobrovskyi

### Comment by [@mukund-murali](https://github.com/mukund-murali) — 2025-12-18T15:41:27Z

For the reason described in the PR, adding `priority_class` to the below metrics would also be super helpful:
```
kueue_pending_workloads
kueue_reserving_active_workloads
kueue_admitted_active_workloads

kueue_local_queue_pending_workloads
kueue_local_queue_reserving_active_workloads
kueue_local_queue_admitted_active_workloads
```

### Comment by [@mimowo](https://github.com/mimowo) — 2025-12-19T09:35:53Z

/priority important-soon

### Comment by [@andrewseif](https://github.com/andrewseif) — 2025-12-27T17:40:37Z

I would like to work on this feature/task 😃

### Comment by [@andrewseif](https://github.com/andrewseif) — 2025-12-29T11:55:50Z

**LocalQueue Status Metrics:**

- [ ] #8426

### Comment by [@mbobrovskyi](https://github.com/mbobrovskyi) — 2025-12-29T15:23:59Z

This doesn’t look easy to implement. We are currently using the LocalQueue status as the source of metrics:

https://github.com/kubernetes-sigs/kueue/blob/1d5cae5e227e117dd331993f22b3d961afae6458/pkg/controller/core/localqueue_controller.go#L369-L380

We’ll probably need to make additional changes to implement this. We need to carefully consider the approach, as changes to the API are not easy.

### Comment by [@mimowo](https://github.com/mimowo) — 2026-01-21T07:48:22Z

Hi folks @andrewseif @mbobrovskyi what is the status here? Can we make some progress with some of the metrics? It is not clear to me which are hard and which are easy.

### Comment by [@mimowo](https://github.com/mimowo) — 2026-01-21T07:53:56Z

Actually, I would like to generalize the issue, and include the priority_class for all workload-related metrics.

Looking at https://github.com/kubernetes-sigs/kueue/blob/main/pkg/metrics/metrics.go we are missing on `admission_attempts_total` or `admission_attempt_duration_seconds`, but also many more.

### Comment by [@andrewseif](https://github.com/andrewseif) — 2026-01-22T08:52:18Z

As far as I understand we can add the priority_class for all these metrics, but as @mbobrovskyi showed, the function (e.g. recordLocalQueueUsageMetrics) calling the Report* functions contains aggregates of the LQ/CQ, not the priority_class  of the workloads themselves. 

I remember agreeing with @mbobrovskyi to put it on hold, since the change might be big, and we were not sure what direction to take.

This issue applies to all these metrics:

- kueue_local_queue_resource_reservation
- kueue_local_queue_resource_usage
- kueue_local_queue_pending_workloads
- kueue_cluster_queue_resource_reservation
- kueue_cluster_queue_resource_usage

### Comment by [@andrewseif](https://github.com/andrewseif) — 2026-01-22T08:55:53Z

For admission_attempts_total or admission_attempt_duration_seconds, I'll have to investigate as they were not in the initial issue.

### Comment by [@mimowo](https://github.com/mimowo) — 2026-04-20T17:52:01Z

Re as we hit the complication of adding the priority_class to some of the metrics, see https://github.com/kubernetes-sigs/kueue/issues/8249#issuecomment-3670904854, due to required re-org of the structures to support quick computation of the metrics.

We recently hit similar performance issue for the pending_workloads_wait_seconds, see https://github.com/kubernetes-sigs/kueue/issues/10124, and I'm cosidering the use of async computation for some of the metrics in the thread https://github.com/kubernetes-sigs/kueue/pull/10323#discussion_r310887334, that would allow us to have routine running every 15s or so to update the metrics.

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2026-07-19T18:27:46Z

The Kubernetes project currently lacks enough contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle stale`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle stale

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@k8s-triage-robot](https://github.com/k8s-triage-robot) — 2026-10-17T22:29:03Z

The Kubernetes project currently lacks enough active contributors to adequately respond to all issues.

This bot triages un-triaged issues according to the following rules:
- After 90d of inactivity, `lifecycle/stale` is applied
- After 30d of inactivity since `lifecycle/stale` was applied, `lifecycle/rotten` is applied
- After 30d of inactivity since `lifecycle/rotten` was applied, the issue is closed

You can:
- Mark this issue as fresh with `/remove-lifecycle rotten`
- Close this issue with `/close`
- Offer to help out with [Issue Triage][1]

Please send feedback to sig-contributor-experience at [kubernetes/community](https://github.com/kubernetes/community).

/lifecycle rotten

[1]: https://www.kubernetes.dev/docs/guide/issue-triage/

### Comment by [@prash2512](https://github.com/prash2512) — 2026-11-13T01:40:21Z

/remove-lifecycle rotten

We'd like to see this land, mainly `priority_class` on `kueue_pending_workloads`,`kueue_reserving_active_workloads` and `kueue_admitted_active_workloads`, so we can see per ClusterQueue grouped by priority of what's waiting and what's running.. The LocalQueue ones seem fine to leave for later given the cardinality.

On the perf concern from #10323, I wonder if the pending trackers added in #13469 could help here, with priority class as one more key. Happy to help with this if that direction makes sense.

cc @mimowo @mbobrovskyi

### Comment by [@rishabhsai](https://github.com/rishabhsai) — 2026-11-26T05:30:45Z

I'd like to help get this in, scoped the way @prash2512 described: `priority_class` on the ClusterQueue `kueue_pending_workloads`, `kueue_reserving_active_workloads` and `kueue_admitted_active_workloads`, with the LocalQueue metrics left for later.

For pending, I'd add priority class as one more key on the #13469 trackers. For reserving and admitted, I'd keep a per-priority-class count in the cache that is updated on admit and evict, so nothing is recomputed when metrics are reported.

@prash2512, are you already working on this, or would you like to split it? @mimowo, would that avoid the performance problem you raised, and should the label go behind a feature gate?

### Comment by [@prash2512](https://github.com/prash2512) — 2026-11-26T16:40:41Z

Hi @rishabhsai 
Thanks for offering to help
I'm already tracking and working on this. It needs few design inputs before beginning work.

### Comment by [@rishabhsai](https://github.com/rishabhsai) — 2026-11-26T22:50:29Z

Sounds good, I'll leave it with you. Happy to review or help test once you have a PR up.

### Comment by [@mimowo](https://github.com/mimowo) — 2026-11-27T08:10:35Z

Also note that we now have the CustomLabels mechanism which allows users to extend the metrics by any label, so potentially also priority. I think we miss the support for `kueue_reserving_active_workloads`. Still, built-in support for priority label makes sense anyway.

### Comment by [@prash2512](https://github.com/prash2512) — 2026-11-27T17:01:14Z

Thanks @mimowo, agreed on built-in. The Pod side of the same use case is in #18596 

A few things I'd like to agree on before starting:
1. Custom labels only read labels and annotations, so they'd miss a priority from the Pod template's priorityClassName or a default class.
2. Pending now keeps per-label counts as workloads come and go, so priority class would be one more part of that count, with nothing recomputed on each report.
3. I'd do pending after #19176, since it reworks the same counts. Reserving can go first.
4. Reserving is one total per ClusterQueue today. I'd change it to count per workload like admitted, which also adds the custom labels support you mentioned.

Would you like a KEP for this, or should I open a PR and we settle the details in review?
