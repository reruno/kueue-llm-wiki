---
type: API Object
title: LocalQueue
description: "A LocalQueue (LQ) is a namespaced resource that points to exactly one cluster-queue. Tenants reference LocalQueues from their jobs via the `kueue.x-k8s.io/queue-name` label; the LQ is what enforces namespace-to-ClusterQueue binding."
tags: [core-api-objects]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-13481
    resource: https://github.com/kubernetes-sigs/kueue/pull/13481
  - id: pr-13433
    resource: https://github.com/kubernetes-sigs/kueue/pull/13433
  - id: pr-13621
    resource: https://github.com/kubernetes-sigs/kueue/pull/13621
  - id: pr-12786
    resource: https://github.com/kubernetes-sigs/kueue/pull/12786
  - id: pr-16728
    resource: https://github.com/kubernetes-sigs/kueue/pull/16728
  - id: pr-17414
    resource: https://github.com/kubernetes-sigs/kueue/pull/17414
  - id: pr-17448
    resource: https://github.com/kubernetes-sigs/kueue/pull/17448
  - id: issue-17412
    resource: https://github.com/kubernetes-sigs/kueue/issues/17412
  - id: issue-18283
    resource: https://github.com/kubernetes-sigs/kueue/issues/18283
  - id: issue-18322
    resource: https://github.com/kubernetes-sigs/kueue/issues/18322
  - id: pr-17968
    resource: https://github.com/kubernetes-sigs/kueue/pull/17968
  - id: pr-18295
    resource: https://github.com/kubernetes-sigs/kueue/pull/18295
  - id: pr-18325
    resource: https://github.com/kubernetes-sigs/kueue/pull/18325
  - id: pr-18608
    resource: https://github.com/kubernetes-sigs/kueue/pull/18608
  - id: pr-18806
    resource: https://github.com/kubernetes-sigs/kueue/pull/18806
  - id: pr-20113
    resource: https://github.com/kubernetes-sigs/kueue/pull/20113
  - id: pr-20118
    resource: https://github.com/kubernetes-sigs/kueue/pull/20118
  - id: apis-kueue-v1beta2-localqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/localqueue_types.go
  - id: pkg-controller-core-localqueue_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localqueue_controller.go
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/cache.go
  - id: pr-13885
    resource: https://github.com/kubernetes-sigs/kueue/pull/13885
  - id: pr-7449
    resource: https://github.com/kubernetes-sigs/kueue/pull/7449
  - id: pr-7793
    resource: https://github.com/kubernetes-sigs/kueue/pull/7793
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:19:08Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# LocalQueue

## Why LocalQueue exists separately

ClusterQueues are cluster-scoped and platform-owned. Jobs, however, live in namespaces that tenants own. LocalQueue is the bridge: a platform admin creates a CQ, then creates one or more LQs in tenant namespaces pointing to that CQ. Tenants never need to know the CQ name — they reference their LQ.

This also means a single CQ can be reached from many namespaces (one LQ per namespace), which is how shared quota across multiple teams is expressed.

## Defaulting and the `kueue.x-k8s.io/queue-name` label

Jobs opt into Kueue by carrying `kueue.x-k8s.io/queue-name: <local-queue-name>`. If the label is absent and `manageJobsWithoutQueueName` is `false` (the default), integration controllers ignore the job. The job then runs outside Kueue. This opt-in design is intentional: non-participating jobs on the cluster keep working. With `manageJobsWithoutQueueName: true`, Kueue suspends such jobs in the namespaces that `managedJobsNamespaceSelector` selects. They do not start until they get a queue name and are admitted (see [manage-jobs-selectively](manage-jobs-selectively.md)).

KEP-2936 added a default LocalQueue for each namespace, so that jobs without the label still go through Kueue ([PR #3652](https://github.com/kubernetes-sigs/kueue/pull/3652), [issue #9633](https://github.com/kubernetes-sigs/kueue/issues/9633)). When a LocalQueue named `default` exists in the namespace, the job webhook adds `kueue.x-k8s.io/queue-name: default`. The `LocalQueueDefaulting` gate went GA in v0.17 and is now removed. See [local-queue-defaulting](local-queue-defaulting.md).

## Field reference (v1beta2)

The Go type is `LocalQueue` in `apis/kueue/v1beta2/localqueue_types.go`[^apis-kueue-v1beta2-localqueue_types.go]. The object is namespaced, has the short names `queue`, `queues` and `lq`, and has a `status` subresource. No webhook validates it, and it has no finalizer.

### Spec

| Field | Default | Meaning |
| :--- | :--- | :--- |
| [`clusterQueue`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/localqueue_types.go#L37) | none | The name of the backing ClusterQueue. A CEL rule makes it immutable. |
| [`stopPolicy`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/localqueue_types.go#L51) | `None` | `None`, `Hold` or `HoldAndDrain`. `Hold` stops new quota reservations, and admitted Workloads run to completion. `HoldAndDrain` also evicts admitted Workloads with reason `LocalQueueStopped`. |
| [`fairSharing.weight`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/localqueue_types.go#L57) | `1` | The weight for [admission-fair-sharing](admission-fair-sharing.md). |

### Status

| Field | Meaning |
| :--- | :--- |
| `conditions` | At most 16. The type is `Active`. See the reasons below. |
| `pendingWorkloads` | Workloads of this LocalQueue that are not admitted. |
| `reservingWorkloads`, `admittedWorkloads` | Workloads with a quota reservation, and admitted Workloads, that did not finish. |
| `flavorsReservation`, `flavorsUsage` | The reserved and the used quota of this LocalQueue, for each flavor and resource (`total` only). |
| `fairSharing.weightedShare` | A share value in the same format as on the ClusterQueue. |
| `fairSharing.admissionFairSharingStatus` | `consumedResources` (usage with decay) and `lastUpdate`. Kueue writes it when Admission Fair Sharing is on. |

These fields let tenants see their usage without RBAC on the cluster-scoped ClusterQueue ([PR #10145](https://github.com/kubernetes-sigs/kueue/pull/10145)). v1beta2 dropped the old `status.flavors` list (pr-7449) and added `LocalQueueFairSharingStatus` (pr-7793)[^pr-7449][^pr-7793]. The unused type `TopologyInfo` in the same file is left over from `status.flavors`.

`kubectl get lq` shows `ClusterQueue`, `Pending Workloads` and `Admitted Workloads`. With `-o wide`, it also shows `Active` and `Reason`.

### Active condition reasons

The LocalQueue reconciler sets the condition[^pkg-controller-core-localqueue_controller.go] ([`localqueue_controller.go:175`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localqueue_controller.go#L175)):

| Status | Reason | Cause |
| :--- | :--- | :--- |
| `True` | `Ready` | The ClusterQueue exists and is active. |
| `False` | `Stopped` | `stopPolicy` is not `None`. |
| `False` | `ClusterQueueDoesNotExist` | The reconciler cannot find the ClusterQueue object. |
| `False` | `ClusterQueueIsInactive` | The `Active` condition of the ClusterQueue is not `True`. |

A LocalQueue whose `stopPolicy` is not `None` is not in the queue manager. The `Create` and `Update` event handlers add it only when the policy is `None`, and remove it when the policy changes away from `None` ([`localqueue_controller.go:252`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localqueue_controller.go#L252), [`localqueue_controller.go:300`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localqueue_controller.go#L300)). The scheduler cache keeps it.

The namespace of the LocalQueue must match the `namespaceSelector` of the ClusterQueue. Otherwise the Workloads of the LocalQueue are not admitted.

## Visibility

Pending-workload visibility is per-LQ (and per-CQ) and served by the [visibility-api](visibility-api.md) aggregated-API extension.

## Typical use pattern

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: LocalQueue
metadata:
  namespace: team-ml
  name: team-ml-gpu
spec:
  clusterQueue: shared-gpu-pool
```

Then:

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  namespace: team-ml
  labels:
    kueue.x-k8s.io/queue-name: team-ml-gpu
# ...
```

## Moving a LocalQueue to another ClusterQueue

The API rejects a change of `spec.clusterQueue` (CEL rule `self == oldSelf`). To move tenants to another ClusterQueue, delete the LocalQueue and create it again with the new `spec.clusterQueue`. The queue manager also handles a ClusterQueue change in `Manager.UpdateLocalQueue`[^pkg-cache-queue-manager.go] ([`manager.go:628`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go#L628)).

A LocalQueue move used to leave the **previous** ClusterQueue counting the moved Workloads as pending. The inflight cleanup now happens inside `Manager.RequeueWorkload`, before `info.Update` clears the source ClusterQueue, which fixes both the move and the `requeueAndUpdate` path ([PR #13885](https://github.com/kubernetes-sigs/kueue/pull/13885))[^pr-13885]. See [scheduler-internals: Popped heads must survive a snapshot failure](scheduler-internals.md#popped-heads-must-survive-a-snapshot-failure).

## LocalQueue identity is `namespace/name`

LocalQueue names are namespace-scoped, so `spec.queueName` alone is **not** an identity. Comparing Workloads by `spec.queueName` made `team-a/default` and `team-b/default` indistinguishable and broke admission fair-sharing preemption ordering; the comparison must use the namespace-qualified key (`utilqueue.KeyFromWorkload`) — [PR #14547](https://github.com/kubernetes-sigs/kueue/pull/14547), see [admission-fair-sharing: LocalQueue identity is namespace-qualified](admission-fair-sharing.md#localqueue-identity-is-namespace-qualified).

## Held or deleted LocalQueues and the ClusterQueue's `HoldAndDrain`

A Workload that already holds a quota reservation is tied to the ClusterQueue in `status.admission.clusterQueue`, not to its LocalQueue. Since pr-16728 the queue manager resolves such a Workload's ClusterQueue from that field, and ClusterQueue events also enqueue Workloads found through the `status.admission.clusterQueue` index. So putting the ClusterQueue in `HoldAndDrain` now evicts admitted Workloads even when their LocalQueue is held (`stopPolicy: Hold`) or was deleted[^pr-16728]. See [cluster-queue: Stop policies](cluster-queue.md#stop-policies).

**A held LocalQueue is invisible to the queue manager but not to the cache.** The webhook that defaults `spec.managedBy` for [multikueue](multikueue.md) therefore resolves the ClusterQueue with `Cache.ClusterQueueForLocalQueue` (scheduler cache, keeps held LocalQueues). Using the queue manager made jobs created during a hold miss `managedBy`, which is immutable, so MultiKueue rejected their Workloads after resume[^pr-20113][^pr-20118].

## Pending counts per LocalQueue are tracked incrementally

The LocalQueue pending-workload metric no longer scans the whole ClusterQueue on every queue change; the queue manager keeps per-LocalQueue active and inadmissible counts, and per-LocalQueue custom-label breakdowns with `CustomMetricLabels` (pr-17414, pr-17448; fixes issue-17412). See [cache-architecture: Queue manager: per-LocalQueue pending counts (pr-17414, pr-17448)](cache-architecture.md#queue-manager-per-localqueue-pending-counts-pr-17414-pr-17448) and [metrics](metrics.md).

## `fairSharing.weight` on a LocalQueue (Admission Fair Sharing)

With [admission-fair-sharing](admission-fair-sharing.md), pending Workloads in a ClusterQueue are ordered by LocalQueue usage divided by `spec.fairSharing.weight` (default 1). Validation accepts `0`; since pr-13481 (v0.20.0, backported to 0.19/0.18) a weight `<= 0` gives usage `+Inf`, so the LocalQueue is served **last**. Before, an idle zero-weight LocalQueue computed `0/0 = NaN`, which sorted first. Weights are read from a per-ClusterQueue cache in the queue manager (`lqWeights`, default `1.0` for an unknown LocalQueue), not from the API at sort time ([fair-sharing: LocalQueue weight lookup: one cached path for heap and snapshot (AFS ordering)](fair-sharing.md#localqueue-weight-lookup-one-cached-path-for-heap-and-snapshot-afs-ordering)).

Other AFS accounting fixes that show up in LocalQueue `status.fairSharing` (`admissionFairSharingStatus.consumedResources`): sub-milli CPU/GPU contributions are no longer truncated to 0 (pr-13621), and Workloads admitted via AdmissionChecks no longer keep their entry penalty forever (pr-12786). Both can change observed ordering after an upgrade ([admission-fair-sharing: Sub-milli usage is no longer truncated (pr-13621)](admission-fair-sharing.md#sub-milli-usage-is-no-longer-truncated-pr-13621)).

## Metrics lifecycle across stop and delete (v0.21.0)

- **Stop keeps counters, delete clears everything.** Stopping a LocalQueue (`stopPolicy: Hold`/`HoldAndDrain`) used to call `ClearLocalQueueMetrics()`, wiping cumulative counters (`kueue_local_queue_admitted_workloads_total`, `finished_workloads_total`, `evicted_workloads_total`) and histograms, and a later `kubectl delete` returned early from `Manager.DeleteLocalQueue()` (the queue was already out of the manager map), leaking counters recorded while stopped. `clearLQMetrics()` now calls `ClearLocalQueueGaugeMetrics()` (gauge scope only)[^pr-17968]. On main, `LocalQueueReconciler.Delete()` calls `Manager.DeleteLocalQueue()` first and then `Cache.DeleteLocalQueue()`. The cache calls `ClearLocalQueueMetrics()` under its write lock[^pkg-controller-core-localqueue_controller.go][^pkg-cache-scheduler-cache.go] ([`localqueue_controller.go:285`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localqueue_controller.go#L285), [`cache.go:801`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/cache.go#L801)). PR #17968 put a direct `ClearLocalQueueMetrics()` call in `Delete()`. A later change moved the call into the cache.
- **Deleted queues are not resurrected.** Records for a Workload (e.g. `kueue_local_queue_evicted_workloads_total`) were checked against the scheduler cache, lock released, then recorded; nine call sites in `Evict` checked before the status write and recorded after, so a record after the clear recreated the series. They now go through `Cache.RecordLocalQueueMetricsForWorkload`, which checks the LocalQueue and `localQueueSelector` and records under one read lock; deletion clears under the write lock[^pr-18325] (fixes [issue #18322](https://github.com/kubernetes-sigs/kueue/issues/18322)).
- **Unadmitted gauge.** `kueue_local_queue_unadmitted_workloads` could be reported after delete or stop: `DeleteLocalQueue` (also run on stop) cleared metrics before removing queued Workloads from the unadmitted tracker, whose removals re-reported the gauge, and updates checked the LocalQueue the Workload names now rather than the one in its old status. The manager now drops the LocalQueue first and each status checks its own LocalQueue[^pr-18608].
- **Creation latency.** `kueue_local_queue_workload_creation_latency_seconds` (labels `name`, `namespace`, `job_kind`, `replica_role` plus LocalQueue custom labels) is recorded only while the LocalQueue exists and is not stopped, honouring `LocalQueueMetrics` and `metrics.localQueueMetrics`; the queue manager (keyed by LocalQueue) is consulted because a new Workload has no admission yet. The global histogram keeps only `job_kind` and `replica_role`[^pr-18295] (fixes [issue #18283](https://github.com/kubernetes-sigs/kueue/issues/18283)).

## Pending count under ConcurrentAdmission

LocalQueue `status.pendingWorkloads` and `kueue_local_queue_pending_workloads` count each Parent once, and the Parent itself is never counted as an item (restart ordering, early Parent events and eviction requeue paths previously leaked it)[^pr-18806].

## Related pages

- [cluster-queue](cluster-queue.md) — the quota pool the LQ points to.
- [workload](workload.md) — what gets created when an LQ-bound job is submitted.
- [local-queue-defaulting](local-queue-defaulting.md) — the `default` LocalQueue.
- [feature-gates](feature-gates.md) — `LocalQueueDefaulting` lifecycle.
- [visibility-api](visibility-api.md) — how tenants query pending workloads.
- [admission-fair-sharing](admission-fair-sharing.md) — LocalQueue usage-based ordering.

[^pr-16728]: [PR #16728](https://github.com/kubernetes-sigs/kueue/pull/16728)
[^pr-20113]: [PR #20113](https://github.com/kubernetes-sigs/kueue/pull/20113)
[^pr-20118]: [PR #20118](https://github.com/kubernetes-sigs/kueue/pull/20118)
[^pr-17968]: [PR #17968](https://github.com/kubernetes-sigs/kueue/pull/17968)
[^pr-18325]: [PR #18325](https://github.com/kubernetes-sigs/kueue/pull/18325)
[^pr-18608]: [PR #18608](https://github.com/kubernetes-sigs/kueue/pull/18608)
[^pr-18295]: [PR #18295](https://github.com/kubernetes-sigs/kueue/pull/18295)
[^pr-18806]: [PR #18806](https://github.com/kubernetes-sigs/kueue/pull/18806)
[^apis-kueue-v1beta2-localqueue_types.go]: [`apis/kueue/v1beta2/localqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/localqueue_types.go)
[^pkg-controller-core-localqueue_controller.go]: [`pkg/controller/core/localqueue_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localqueue_controller.go)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/scheduler/cache.go)
[^pr-13885]: [PR #13885](https://github.com/kubernetes-sigs/kueue/pull/13885)
[^pr-7449]: [PR #7449](https://github.com/kubernetes-sigs/kueue/pull/7449)
[^pr-7793]: [PR #7793](https://github.com/kubernetes-sigs/kueue/pull/7793)
