# LocalQueue

**Summary**: A LocalQueue (LQ) is a namespaced resource that points to exactly one [[cluster-queue]]. Tenants reference LocalQueues from their jobs via the `kueue.x-k8s.io/queue-name` label; the LQ is what enforces namespace-to-ClusterQueue binding.

**Sources**: `raw/github/kubernetes-sigs__kueue/`, pr-13481.md, pr-13433.md, pr-13621.md, pr-12786.md, pr-16728.md, pr-17414.md, pr-17448.md, issue-17412.md, issue-18283.md, issue-18322.md, pr-17968.md, pr-18295.md, pr-18325.md, pr-18608.md, pr-18806.md

**Last updated**: 2026-11-24

---

## Why LocalQueue exists separately

ClusterQueues are cluster-scoped and platform-owned. Jobs, however, live in namespaces that tenants own. LocalQueue is the bridge: a platform admin creates a CQ, then creates one or more LQs in tenant namespaces pointing to that CQ. Tenants never need to know the CQ name — they reference their LQ.

This also means a single CQ can be reached from many namespaces (one LQ per namespace), which is how shared quota across multiple teams is expressed.

## Defaulting and the `kueue.x-k8s.io/queue-name` label

Jobs opt into Kueue by carrying `kueue.x-k8s.io/queue-name: <local-queue-name>`. If the label is absent, integration controllers ignore the job — it runs normally, outside any Kueue gating. This opt-in design is intentional: non-participating jobs on the cluster keep working.

KEP-2936 ([[feature-gates]] `LocalQueueDefaulting`) added a per-namespace default LocalQueue so that jobs without the label can still be gated ([[pr-3652]], [[issue-9633]]). When a LocalQueue named `default` exists in the namespace, jobs without the label get admitted through it.

## Status: summary of the CQ

Recent versions added per-LQ status fields that mirror the CQ (pending/admitted counts, usage, fair-share weight) so tenants can query their own LQ without needing RBAC on the cluster-scoped CQ ([[pr-10145]]). Before this, observability was limited for non-admins.

## Visibility

Pending-workload visibility is per-LQ (and per-CQ) and served by the [[visibility-api]] aggregated-API extension.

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

Retargeting a LocalQueue's `spec.clusterQueue` used to leave the **previous** ClusterQueue counting the moved Workloads as pending. The inflight cleanup now happens inside `Manager.RequeueWorkload`, before `info.Update` clears the source ClusterQueue, which fixes both the retarget path and the `requeueAndUpdate` path ([[pr-13885]]). See [[scheduler-internals#Popped heads must survive a snapshot failure]].

## LocalQueue identity is `namespace/name`

LocalQueue names are namespace-scoped, so `spec.queueName` alone is **not** an identity. Comparing Workloads by `spec.queueName` made `team-a/default` and `team-b/default` indistinguishable and broke admission fair-sharing preemption ordering; the comparison must use the namespace-qualified key (`utilqueue.KeyFromWorkload`) — [[pr-14547]], see [[admission-fair-sharing#LocalQueue identity is namespace-qualified]].

## Held or deleted LocalQueues and the ClusterQueue's `HoldAndDrain`

A Workload that already holds a quota reservation is tied to the ClusterQueue in `status.admission.clusterQueue`, not to its LocalQueue. Since pr-16728 the queue manager resolves such a Workload's ClusterQueue from that field, and ClusterQueue events also enqueue Workloads found through the `status.admission.clusterQueue` index. So putting the ClusterQueue in `HoldAndDrain` now evicts admitted Workloads even when their LocalQueue is held (`stopPolicy: Hold`) or was deleted (source: pr-16728.md). See [[cluster-queue#Stop policies]].

**A held LocalQueue is invisible to the queue manager but not to the cache.** The webhook that defaults `spec.managedBy` for [[multikueue]] therefore resolves the ClusterQueue with `Cache.ClusterQueueForLocalQueue` (scheduler cache, keeps held LocalQueues). Using the queue manager made jobs created during a hold miss `managedBy`, which is immutable, so MultiKueue rejected their Workloads after resume (source: pr-20113.md, pr-20118.md).

## Pending counts per LocalQueue are tracked incrementally

The LocalQueue pending-workload metric no longer scans the whole ClusterQueue on every queue change; the queue manager keeps per-LocalQueue active and inadmissible counts, and per-LocalQueue custom-label breakdowns with `CustomMetricLabels` (pr-17414, pr-17448; fixes issue-17412). See [[cache-architecture#Queue manager: per-LocalQueue pending counts (pr-17414, pr-17448)]] and [[metrics]].

## `fairSharing.weight` on a LocalQueue (Admission Fair Sharing)

With [[admission-fair-sharing]], pending Workloads in a ClusterQueue are ordered by LocalQueue usage divided by `spec.fairSharing.weight` (default 1). Validation accepts `0`; since pr-13481 (v0.20.0, backported to 0.19/0.18) a weight `<= 0` gives usage `+Inf`, so the LocalQueue is served **last**. Before, an idle zero-weight LocalQueue computed `0/0 = NaN`, which sorted first. Weights are read from a per-ClusterQueue cache in the queue manager (`lqWeights`, default `1.0` for an unknown LocalQueue), not from the API at sort time ([[fair-sharing#LocalQueue weight lookup: one cached path for heap and snapshot (AFS ordering)]]).

Other AFS accounting fixes that show up in LocalQueue `status.fairSharing` (`admissionFairSharingStatus.consumedResources`): sub-milli CPU/GPU contributions are no longer truncated to 0 (pr-13621), and Workloads admitted via AdmissionChecks no longer keep their entry penalty forever (pr-12786). Both can change observed ordering after an upgrade ([[admission-fair-sharing#Sub-milli usage is no longer truncated (pr-13621)]]).

## Metrics lifecycle across stop and delete (v0.21 main)

- **Stop keeps counters, delete clears everything.** Stopping a LocalQueue (`stopPolicy: Hold`/`HoldAndDrain`) used to call `ClearLocalQueueMetrics()`, wiping cumulative counters (`kueue_local_queue_admitted_workloads_total`, `finished_workloads_total`, `evicted_workloads_total`) and histograms, and a later `kubectl delete` returned early from `Manager.DeleteLocalQueue()` (the queue was already out of the manager map), leaking counters recorded while stopped. `clearLQMetrics()` now calls `ClearLocalQueueGaugeMetrics()` (gauge scope only), and `LocalQueueReconciler.Delete()` explicitly calls `ClearLocalQueueMetrics()` (source: pr-17968.md).
- **Deleted queues are not resurrected.** Records for a Workload (e.g. `kueue_local_queue_evicted_workloads_total`) were checked against the scheduler cache, lock released, then recorded; nine call sites in `Evict` checked before the status write and recorded after, so a record after the clear recreated the series. They now go through `Cache.RecordLocalQueueMetricsForWorkload`, which checks the LocalQueue and `localQueueSelector` and records under one read lock; deletion clears under the write lock (source: pr-18325.md, fixes issue-18322.md).
- **Unadmitted gauge.** `kueue_local_queue_unadmitted_workloads` could be reported after delete or stop: `DeleteLocalQueue` (also run on stop) cleared metrics before removing queued Workloads from the unadmitted tracker, whose removals re-reported the gauge, and updates checked the LocalQueue the Workload names now rather than the one in its old status. The manager now drops the LocalQueue first and each status checks its own LocalQueue (source: pr-18608.md).
- **Creation latency.** `kueue_local_queue_workload_creation_latency_seconds` (labels `name`, `namespace`, `job_kind`, `replica_role` plus LocalQueue custom labels) is recorded only while the LocalQueue exists and is not stopped, honouring `LocalQueueMetrics` and `metrics.localQueueMetrics`; the queue manager (keyed by LocalQueue) is consulted because a new Workload has no admission yet. The global histogram keeps only `job_kind` and `replica_role` (source: pr-18295.md, fixes issue-18283.md).

## Pending count under ConcurrentAdmission

LocalQueue `status.pendingWorkloads` and `kueue_local_queue_pending_workloads` count each Parent once, and the Parent itself is never counted as an item (restart ordering, early Parent events and eviction requeue paths previously leaked it) (source: pr-18806.md).

## Related pages

- [[cluster-queue]] — the quota pool the LQ points to.
- [[workload]] — what gets created when an LQ-bound job is submitted.
- [[feature-gates]] — `LocalQueueDefaulting` lifecycle.
- [[visibility-api]] — how tenants query pending workloads.
- [[admission-fair-sharing]] — LocalQueue usage-based ordering.
