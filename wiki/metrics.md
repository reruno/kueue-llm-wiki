---
type: Reference
title: Metrics
description: "The `kueue-controller-manager` binary exposes Prometheus metrics on `/metrics`. Metrics cover per-cluster-queue usage and reservation, workload admission/preemption counters, admission-check outcomes, and scheduling-loop latency. Labels include `cluster_queue`, `flavor`, `priority_class`, `replica_role`, and (Alpha, `CustomMetricLabels`) operator-defined `custom_*` labels sourced from ClusterQueues, LocalQueues, Cohorts or Workloads."
tags: [operator-tooling]
sources:
  - id: pr-20015
    resource: https://github.com/kubernetes-sigs/kueue/pull/20015
  - id: pr-20016
    resource: https://github.com/kubernetes-sigs/kueue/pull/20016
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15288
    resource: https://github.com/kubernetes-sigs/kueue/pull/15288
  - id: pr-15026
    resource: https://github.com/kubernetes-sigs/kueue/pull/15026
  - id: pr-16208
    resource: https://github.com/kubernetes-sigs/kueue/pull/16208
  - id: pkg-metrics-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go
  - id: site-content-en-docs-reference-metrics.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/reference/metrics.md
  - id: pr-13420
    resource: https://github.com/kubernetes-sigs/kueue/pull/13420
  - id: pr-13469
    resource: https://github.com/kubernetes-sigs/kueue/pull/13469
  - id: pr-13635
    resource: https://github.com/kubernetes-sigs/kueue/pull/13635
  - id: pr-16730
    resource: https://github.com/kubernetes-sigs/kueue/pull/16730
  - id: pr-16670
    resource: https://github.com/kubernetes-sigs/kueue/pull/16670
  - id: pr-16372
    resource: https://github.com/kubernetes-sigs/kueue/pull/16372
  - id: pr-16379
    resource: https://github.com/kubernetes-sigs/kueue/pull/16379
  - id: pr-16398
    resource: https://github.com/kubernetes-sigs/kueue/pull/16398
  - id: pr-16762
    resource: https://github.com/kubernetes-sigs/kueue/pull/16762
  - id: pr-16833
    resource: https://github.com/kubernetes-sigs/kueue/pull/16833
  - id: pr-16890
    resource: https://github.com/kubernetes-sigs/kueue/pull/16890
  - id: pr-16888
    resource: https://github.com/kubernetes-sigs/kueue/pull/16888
  - id: pr-16493
    resource: https://github.com/kubernetes-sigs/kueue/pull/16493
  - id: pr-16581
    resource: https://github.com/kubernetes-sigs/kueue/pull/16581
  - id: pr-17057
    resource: https://github.com/kubernetes-sigs/kueue/pull/17057
  - id: issue-16530
    resource: https://github.com/kubernetes-sigs/kueue/issues/16530
  - id: pr-16743
    resource: https://github.com/kubernetes-sigs/kueue/pull/16743
  - id: issue-16623
    resource: https://github.com/kubernetes-sigs/kueue/issues/16623
  - id: pr-15391
    resource: https://github.com/kubernetes-sigs/kueue/pull/15391
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: site-content-en-docs-tasks-manage-observability-configure_custom_metric_labels.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/tasks/manage/observability/configure_custom_metric_labels.md
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/configuration_types.go
  - id: pr-16653
    resource: https://github.com/kubernetes-sigs/kueue/pull/16653
  - id: pr-17238
    resource: https://github.com/kubernetes-sigs/kueue/pull/17238
  - id: pr-17239
    resource: https://github.com/kubernetes-sigs/kueue/pull/17239
  - id: pr-17240
    resource: https://github.com/kubernetes-sigs/kueue/pull/17240
  - id: pr-17046
    resource: https://github.com/kubernetes-sigs/kueue/pull/17046
  - id: pr-17219
    resource: https://github.com/kubernetes-sigs/kueue/pull/17219
  - id: pr-17222
    resource: https://github.com/kubernetes-sigs/kueue/pull/17222
  - id: pr-16647
    resource: https://github.com/kubernetes-sigs/kueue/pull/16647
  - id: issue-16640
    resource: https://github.com/kubernetes-sigs/kueue/issues/16640
  - id: pr-17336
    resource: https://github.com/kubernetes-sigs/kueue/pull/17336
  - id: pr-17435
    resource: https://github.com/kubernetes-sigs/kueue/pull/17435
  - id: pr-17414
    resource: https://github.com/kubernetes-sigs/kueue/pull/17414
  - id: pr-17448
    resource: https://github.com/kubernetes-sigs/kueue/pull/17448
  - id: pr-17416
    resource: https://github.com/kubernetes-sigs/kueue/pull/17416
  - id: pr-17417
    resource: https://github.com/kubernetes-sigs/kueue/pull/17417
  - id: pr-17452
    resource: https://github.com/kubernetes-sigs/kueue/pull/17452
  - id: issue-17412
    resource: https://github.com/kubernetes-sigs/kueue/issues/17412
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: pr-16535
    resource: https://github.com/kubernetes-sigs/kueue/pull/16535
  - id: issue-16029
    resource: https://github.com/kubernetes-sigs/kueue/issues/16029
  - id: issue-11843
    resource: https://github.com/kubernetes-sigs/kueue/issues/11843
  - id: pkg-cache-queue-local_queue_counts.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/local_queue_counts.go
  - id: pkg-cache-scheduler-clusterqueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue.go
  - id: pkg-config-metrics.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/metrics.go
  - id: pr-14577
    resource: https://github.com/kubernetes-sigs/kueue/pull/14577
  - id: issue-13589
    resource: https://github.com/kubernetes-sigs/kueue/issues/13589
  - id: pr-17856
    resource: https://github.com/kubernetes-sigs/kueue/pull/17856
  - id: pr-17868
    resource: https://github.com/kubernetes-sigs/kueue/pull/17868
  - id: issue-17796
    resource: https://github.com/kubernetes-sigs/kueue/issues/17796
  - id: pkg-metrics-custom_labels.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/custom_labels.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: issue-18060
    resource: https://github.com/kubernetes-sigs/kueue/issues/18060
  - id: issue-18234
    resource: https://github.com/kubernetes-sigs/kueue/issues/18234
  - id: pr-17968
    resource: https://github.com/kubernetes-sigs/kueue/pull/17968
  - id: pr-18078
    resource: https://github.com/kubernetes-sigs/kueue/pull/18078
  - id: pr-18221
    resource: https://github.com/kubernetes-sigs/kueue/pull/18221
  - id: pr-18295
    resource: https://github.com/kubernetes-sigs/kueue/pull/18295
  - id: pr-18325
    resource: https://github.com/kubernetes-sigs/kueue/pull/18325
  - id: pr-18486
    resource: https://github.com/kubernetes-sigs/kueue/pull/18486
  - id: pr-18608
    resource: https://github.com/kubernetes-sigs/kueue/pull/18608
  - id: pr-18631
    resource: https://github.com/kubernetes-sigs/kueue/pull/18631
  - id: pr-18706
    resource: https://github.com/kubernetes-sigs/kueue/pull/18706
  - id: pr-18748
    resource: https://github.com/kubernetes-sigs/kueue/pull/18748
  - id: pr-18806
    resource: https://github.com/kubernetes-sigs/kueue/pull/18806
  - id: pr-18827
    resource: https://github.com/kubernetes-sigs/kueue/pull/18827
  - id: pr-19533
    resource: https://github.com/kubernetes-sigs/kueue/pull/19533
  - id: issue-19532
    resource: https://github.com/kubernetes-sigs/kueue/issues/19532
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/workload.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pkg-config-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/validation.go
  - id: pr-19820
    resource: https://github.com/kubernetes-sigs/kueue/pull/19820
  - id: pr-19846
    resource: https://github.com/kubernetes-sigs/kueue/pull/19846
  - id: pr-19842
    resource: https://github.com/kubernetes-sigs/kueue/pull/19842
  - id: pr-20576
    resource: https://github.com/kubernetes-sigs/kueue/pull/20576
  - id: issue-20575
    resource: https://github.com/kubernetes-sigs/kueue/issues/20575
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T17:52:37Z" }
---

# Metrics

## Core families

- `kueue_pending_workloads` (gauge, per CQ) — pending counts by `status` (`active`, `inadmissible`).
- `kueue_reserving_active_workloads`, `kueue_admitted_active_workloads` — currently reserving/admitted.
- `kueue_admitted_workloads_total`, `kueue_evicted_workloads_total` — admissions and preemptions, labeled by reason (see [preemption](preemption.md)).
- `kueue_cluster_queue_nominal_quota`, `kueue_cluster_queue_borrowing_limit`, `kueue_cluster_queue_lending_limit`, `kueue_cluster_queue_resource_usage` — per-CQ quota shape.
- `kueue_cohort_*` — equivalent gauges at the [cohort](cohort.md) level.
- `kueue_admission_attempts_total`, `kueue_admission_attempt_duration_seconds` — scheduling loop instrumentation.

## Labels

Labels are expanded incrementally. Relevant issues:

- "Add priority_class label to Kueue metrics" ([issue #5989](https://github.com/kubernetes-sigs/kueue/issues/5989)).
- "Add priority_class_source label to Kueue metrics" ([issue #7291](https://github.com/kubernetes-sigs/kueue/issues/7291)). Closed as not planned; no such label exists.

There is no `priority_class_source` label; only `priority_class` is exposed. See [workload-priority](workload-priority.md).

## Cohort metrics reliability

Cohort-level metrics have had flakes as the hierarchical-cohort accounting matured:

- "[Flaky] Cohorts follows reporting correct metrics" ([issue #10195](https://github.com/kubernetes-sigs/kueue/issues/10195)).
- "flaky test: Cohorts when creating, modifying and removing follows reporting correct metrics" ([issue #10417](https://github.com/kubernetes-sigs/kueue/issues/10417)).
- "Cohorts when creating, modifying and removing correctly handles cohort metrics when workload admitted with admission check" ([issue #10057](https://github.com/kubernetes-sigs/kueue/issues/10057)).

These are test flakes, not always reliability issues in production; still, dashboards that sum across cohort levels should be checked for double-counting under hierarchical setups.

### Cohort CPU unit fix (v0.17.2 / v0.18.0)

Before v0.17.2 / v0.18.0 (and on every 0.16 release), `kueue_cohort_subtree_quota` and `kueue_cohort_subtree_resource_reservations` reported raw **milliCPU** values (e.g. `30000`) for CPU resources, while the equivalent ClusterQueue metrics correctly reported **CPU units** (e.g. `30.0`). The cohort variant did not call `resourceFloat()`. Dashboards that summed CQ + cohort metrics or compared them side-by-side would get wildly inconsistent numbers. [PR #10747](https://github.com/kubernetes-sigs/kueue/pull/10747) aligns the cohort path: `applyCohortMetricPoint` now applies the same conversion and the metric function signatures take `float64`. Fixes #10746.

### Stale cohort metrics after subtree change

`kueue_cohort_subtree_admitted_workloads_total` and `kueue_cohort_subtree_admitted_active_workloads` could include results for an implicit root Cohort after a child Cohort or ClusterQueue was deleted. Fixed via #10080 (in v0.18.0 changelog). See also `SubtreeQuota` invalidation under [fair-sharing](fair-sharing.md).

## v0.18.0 metric changes

- **`workload_eviction_latency_seconds`** — new histogram recording the time from when an eviction is started to when it is finalized (#10323). Useful as a SLO metric for preemption efficiency.
- **`evicted_workloads_once_total`** — the `detailed_reason` label was **renamed** to `underlying_cause` for consistency with other metrics (#10637). **Action required**: dashboards/alerts using `detailed_reason` must migrate to `underlying_cause`.

## What to alert on

Common alert patterns:

- Sustained pending count growth → saturated CQ.
- Admission attempt duration p99 spike → scheduler loop overload (see [performance-and-scale](performance-and-scale.md)).
- Eviction rate by reason — per-reason deltas indicate policy misconfiguration (e.g. too much reclaim-within-cohort implies lending limits are too aggressive).
- AdmissionCheck Ready time — high p99 signals ProvisioningRequest or MultiKueue backpressure.

## Changes in v0.18.6 / v0.19.2 / v0.20

### New: workload recovery wait time

[PR #14766](https://github.com/kubernetes-sigs/kueue/pull/14766) (fixes [issue #14636](https://github.com/kubernetes-sigs/kueue/issues/14636)) adds two histograms measured only when `WaitForPodsReady` with `recoveryTimeout` is enabled:

| Metric | Scope |
|---|---|
| `kueue_workload_recovery_wait_time_seconds` | per ClusterQueue |
| `kueue_local_queue_workload_recovery_wait_time_seconds` | per LocalQueue |

Both measure from the Workload entering recovery (`PodsReady=False`, `Reason=WaitForRecovery`) until it becomes ready again (`PodsReady=True`, `Reason=Recovered`). Observations are clamped to `>= 0` ([PR #14800](https://github.com/kubernetes-sigs/kueue/pull/14800), fixes [issue #14797](https://github.com/kubernetes-sigs/kueue/issues/14797)).

### Readiness metrics are no longer emitted after a recovery

`kueue_ready_wait_time_seconds`, `kueue_admitted_until_ready_wait_time_seconds`, `kueue_local_queue_ready_wait_time_seconds` and `kueue_local_queue_admitted_until_ready_wait_time_seconds` were being emitted again when a Workload *recovered*, not only when it first became ready — which skewed every one of them toward longer waits. [PR #14626](https://github.com/kubernetes-sigs/kueue/pull/14626) (fixes #14623) records them only on the initial readiness transition; use the recovery histograms above for the recovery path.

### `kueue_pod_scheduling_gate_removal_seconds`

Two independent fixes to the same metric:

- **Negative observations are clamped to zero** ([PR #14474](https://github.com/kubernetes-sigs/kueue/pull/14474) / [PR #14731](https://github.com/kubernetes-sigs/kueue/pull/14731), fixes [issue #14456](https://github.com/kubernetes-sigs/kueue/issues/14456)). `pkg/util/pod.RecordPodSchedulingGateRemovalSeconds` computes `cl.Now().Sub(cond.LastTransitionTime.Time)`. `LastTransitionTime` is stamped by the **apiserver** while `Now()` reads the **controller's** clock, so skew, a leader transition, or a wall-clock adjustment can make the duration negative. A negative observation makes the classic histogram's `_sum` *decrease*, Prometheus reads the drop as a counter reset, and `rate()` over that series returns garbage. This matches the guard `ReportWorkloadEvictionLatency` already had. The timestamp-source comment was corrected in [PR #14740](https://github.com/kubernetes-sigs/kueue/pull/14740) / [PR #14750](https://github.com/kubernetes-sigs/kueue/pull/14750) ([issue #14730](https://github.com/kubernetes-sigs/kueue/issues/14730)).
- **`replica_role` label added** ([PR #14488](https://github.com/kubernetes-sigs/kueue/pull/14488) / [PR #14530](https://github.com/kubernetes-sigs/kueue/pull/14530), fixes #14457). It was the only metric in the health group without it, so leader / follower / standalone observations were indistinguishable. The `RoleTracker` is threaded through the shared recording helper and all three emit paths (Pod controller via a new `WithRoleTracker` PodOption; the TAS topology ungater and the elastic-job ungater already carried a tracker); `roletracker.GetRole` yields `standalone` when the tracker is nil. The label is placed **before** the configured ClusterQueue custom labels, matching every other role-labeled metric. **Adding a label changes series identity** — existing queries on this metric must be updated.

Related: the "Job controller with CustomMetricLabels" integration block widened the shared metric vectors and panicked later specs ([issue #14744](https://github.com/kubernetes-sigs/kueue/issues/14744), fixed by [PR #14745](https://github.com/kubernetes-sigs/kueue/pull/14745) / [PR #14751](https://github.com/kubernetes-sigs/kueue/pull/14751)).

### New in v0.20

- **`kueue_unadmitted_workloads`** (gauge; `cluster_queue`, `reason`, `underlying_cause`, `replica_role`) and **`kueue_local_queue_unadmitted_workloads`** (`name`, `namespace`, `cluster_queue`, `reason`, `underlying_cause`, ...): counts Workloads without quota reservation per tiered reason. Emitted only with `UnadmittedWorkloadsObservability` (Beta/on in v0.20). Unlike `kueue_pending_workloads` (`active`/`inadmissible`), it also counts Workloads that referenced a missing queue ([unadmitted-workloads-observability](unadmitted-workloads-observability.md)).
- **`multikueue_workloads_evicted_total`** (counter; `cluster_queue`, `cluster`, `reason`, `replica_role`, pr-15288): remote Workload evictions on a worker cluster, next to `multikueue_workloads_dispatched_total`, `multikueue_workloads_admitted_total` and the `multikueue_cluster_status` gauge (one series per manager ClusterQueue referencing a worker, so use `max by (cluster)` not `sum` to count distinct workers). See [multikueue](multikueue.md).
- **Preemption `reason` label value `ConfigurablePreemption`** on `kueue_preempted_workloads_total` and the eviction metrics when a `PreemptionConfig` rule selected the victim (Alpha, [configurable-preemptions](configurable-preemptions.md)); eviction metrics that carry an `underlying_cause` label use the PreemptionConfig name.
- **`kueue_preemption_target_recomputations_total`** (label `result`) and **`kueue_admission_cycle_preemption_skips`** (gauge per ClusterQueue: Workloads that had candidates but were skipped because another ClusterQueue needed the same resources in the cycle) describe overlap handling in the scheduling cycle ([scheduler-internals: Recompute an assignment when preemption targets overlap](scheduler-internals.md#recompute-an-assignment-when-preemption-targets-overlap)).
- **`kueue_pending_scheduling_hashes`** (gauge; `cluster_queue`, `status`): unique pending scheduling-equivalence hashes, reported only with `SchedulingEquivalenceHashing`.
- **`replica_role`** is a label on all of these; custom metric labels are appended to ClusterQueue and LocalQueue series.

### Exact quota amounts and `+Inf`

pr-15026 changed how large quota and usage are reported: an amount at or past `math.MaxInt64` is `+Inf` as before, but for CPU the boundary moved from `MaxInt64/1000` cores to `MaxInt64` milli (0.807 cores apart), and amounts between are now exact rather than saturated ([cache-architecture: Quota amounts are exact past int64 (pr-15026)](cache-architecture.md#quota-amounts-are-exact-past-int64-pr-15026)).

### Integer overflow and unlimited quota

Kueue metrics could silently report incorrect quota and usage for very large resource quantities because of `int64` overflow. Large values are now preserved, and an **unlimited quota is reported as `+Inf`** ([PR #14050](https://github.com/kubernetes-sigs/kueue/pull/14050), original #13585). See [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety).

## New in v0.20: execution-time histograms (pr-13420)

`kueue_execution_time_seconds{cluster_queue, priority_class, replica_role, ...CQ custom labels}` and `kueue_local_queue_execution_time_seconds{name, namespace, priority_class, replica_role, ...}` are histograms observed once, when a Workload finishes[^pr-13420] (CHANGELOG-0.20.md v0.20.0).

- **Value** = `status.accumulatedPastExecutionTimeSeconds` + (`Finished.LastTransitionTime` − `Admitted.LastTransitionTime`), computed by `workload.TotalExecutionTime` and recorded from `WorkloadReconciler.reportFinishedWorkload`[^pkg-workload-workload.go]. It therefore spans every admission, including readmissions after eviction — the same accumulator [workload-max-execution-time](workload-max-execution-time.md) uses.
- **Not observed** when the Workload finishes without `Admitted=True` (returns `nil`, review asked for `nil` rather than a `-1` sentinel)[^pr-13420].
- The LocalQueue variant obeys the LocalQueue-metrics selector (`ShouldExposeLocalQueueMetricsForWorkload`).
- **Buckets**: `generateExponentialBuckets(16)` = `1, 2.5, 5, … 40960` s (about 11.4 h); longer runs land only in `+Inf`, so quantiles above ~11 h are not meaningful[^pkg-metrics-metrics.go].

## `MetricForWorkloadCreationLatency` is GA (main, v0.21 dev)

pr-16493 locks the gate on (`0.21 GA`, `LockToDefault`); `kueue_workload_creation_latency_seconds{job_kind, replica_role}` is registered and recorded without checking the gate. Recording is still limited to job objects with `metadata.generation <= 1`, so a Workload recreated for an already-edited job is not sampled[^pr-16493][^pkg-features-kube_features.go]. See [feature-gates](feature-gates.md).

## Custom metric labels (`CustomMetricLabels`, Alpha, off; Beta and on by default on main for 0.21)

Configured under `metrics.customLabels` in the Configuration[^apis-config-v1beta2-configuration_types.go][^site-content-en-docs-tasks-manage-observability-configure_custom_metric_labels.md]:

| Field | Rule |
|---|---|
| `name` | Prometheus suffix; label is `custom_<name>`; `[a-zA-Z][a-zA-Z0-9_]*`, unique |
| `sourceKind` | `ClusterQueue` (default), `LocalQueue`, `Cohort`, `Workload` |
| `sourceLabelKey` / `sourceAnnotationKey` | mutually exclusive; default `sourceLabelKey = name` |
| `trackedValues` | **required for `Workload`** (1-12 values); 0-16 for other kinds (empty = any value). Out-of-list values are reported as `kueue.x-k8s.io/_UNTRACKED_VALUE_` |
| limits | at most **2** Workload-sourced labels, **6** per other kind, **20** total; validated at startup (invalid config = manager does not start) |

A Workload-sourced value is read from the Workload; the job framework copies the configured key from the job onto the Workload it creates. Kueue's internal labels/annotations (`kueue.x-k8s.io/job-uid`, `multikueue-origin`, `workload-slice-name`, `priority-boost`, …) are never copied even if a custom label names them (v0.20.1 / v0.19.8, #16773/#16774); StatefulSet did not copy these sources at all until v0.20.1 / v0.19.8 (#16751/#16770)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

**Which metrics take Workload-sourced labels** (each a separate PR, all require the gate):

| Metric | Since |
|---|---|
| `kueue_admitted_active_workloads` (CQ) | earlier (the only one the user guide still lists — the doc is stale) |
| `kueue_pending_workloads` | v0.20.0 (pr-13469) |
| `kueue_local_queue_pending_workloads` | v0.20.0 (#14167) |
| `kueue_local_queue_admitted_active_workloads`, `kueue_local_queue_admitted_workloads_total`, `kueue_local_queue_admission_wait_time_seconds` | v0.20.0 (pr-13635) |
| `kueue_cohort_subtree_admitted_workloads_total` | main only, v0.21 dev (pr-16730) |
| `kueue_admitted_workloads_total`, `kueue_admission_wait_time_seconds` (ClusterQueue) | main only, v0.21 dev (pr-14577, fixes issue-13589; merged 2026-10-28, no backport) |

`kueue_admission_checks_wait_time_seconds` (ClusterQueue) still takes only ClusterQueue-sourced labels[^pkg-metrics-metrics.go].

Implementation notes for contributors[^pr-13469][^pr-16670]:

- `ClusterQueue.Pending(cl)` in `pkg/cache/queue` now returns two `metrics.LabelValsTracker`s (active, inadmissible) instead of two ints; without Workload labels it records one entry under `metrics.Empty()`. The inflight Workload counts as active.
- When a ClusterQueue is **stopped**, `reportCQPendingWorkloads` merges the active tracker into the inadmissible one — all pending Workloads of an inactive CQ are reported as `status="inadmissible"`.
- **Stale-series bug (fixed in v0.20.1, pr-16670 / #16871):** the old code deleted only label sets present in a tracker with a zero count. On stop the active tracker was replaced by an empty one, so the old `status="active"` series never got deleted; on resume the merge-only `inadmissible` series were never deleted. `sum(kueue_pending_workloads)` double-counted after a stop/resume. The fix takes the union of active and inadmissible label sets (trackers retain zero-count sets), then for each set and both statuses sets the series if positive or calls `DeleteLabelValues` otherwise — only the CQ's own series, no metric scan, no transient disappearance of valid series. `LabelValsTracker.PopZeroCounts` was removed; `Count` added. Not backported to 0.19 because Workload labels on pending metrics are 0.20+ only.
- **Counters and histograms derive Workload label values; they do not store them** (pr-14577, pr-17856). `CustomLabels.Store` / `GetFor` keep per-Workload values for gauges, and the cache adds and removes those entries on Workload events. Admission counters and histograms instead build the values from the Workload object they are recording, with `MakeValsSet(SourceKindWorkload, wl.Labels, wl.Annotations)` and then `CombineLabelValues` with the ClusterQueue (`CQGet`) or LocalQueue (`LQGet`) values. This is done in `Scheduler.recordWorkloadAdmissionEvents` and in the `WorkloadReconciler` path that reports admission once checks pass, because nothing would clear a stored entry for a non-gauge[^pkg-scheduler-scheduler.go][^pkg-controller-core-workload_controller.go][^pkg-metrics-custom_labels.go].
- **Late admission report restored deleted label values (fixed by pr-17856, fixes issue-17796).** The scheduler records admission metrics after the status write returns. When LocalQueue metrics were exposed for the Workload, it also called `customLabels.Store(SourceKindWorkload, ...)` at that point. A delete or label update the cache had handled in between was therefore undone. A deleted Workload's values stayed in memory (seen as an integration flake on release-0.20), and after a relabel in that window `kueue_admitted_active_workloads` and `kueue_local_queue_admitted_active_workloads` ended at -1 for the old value and +1 for the new one once the Workload was gone. The `Store` call is removed and the LocalQueue admission metrics use derived values. Invariant: only the scheduler cache (`pkg/cache/scheduler`, on Workload add, update and delete) writes or deletes Workload entries in the custom-label store. Main and release-0.20 (pr-17868) merged 2026-10-28, pending the next patch. release-0.19 does not have this `Store`[^pr-17856][^issue-17796][^pr-17868].
- Panic fixed in v0.20.0 (#14419, backported as pr-15391): `kueue_pod_scheduling_gate_removal_seconds` with a ClusterQueue-sourced custom label could crash the manager; the metric is now recorded with the CQ's custom labels[^pr-15391].

## Pending-workload gauges: refresh on queue lifecycle events

The pending gauges are pushed from the queue manager, not computed at scrape time, so every event that changes what a queue counts must trigger a report:

- **ClusterQueue stop/resume** (pr-16833, v0.20.1 / v0.19.8): `UpdateClusterQueue` now refreshes pending-workload metrics after every successful CQ update, including updates that do not change readiness; it only *broadcasts* (wakes the scheduler) on an inactive→active transition. Before, stopping a CQ that moved no inadmissible Workloads published nothing until the next Workload update (issue-16825 flake)[^pr-16833].
- **LocalQueue create / resume / internal move / stop / delete** (#15576, backported as pr-16890 to 0.20 and pr-16888 to 0.19; in v0.20.1 / v0.19.8): metrics are refreshed on each event, and the LocalQueue's custom labels are stored *before* the create handler reports, so Workloads observed before their LocalQueue are counted under the right labels[^pr-16890][^pr-16888].
- v0.20.0 also fixed `kueue_cluster_queue_resource_pending` being permanently inflated when a LocalQueue resync pushed a Workload already tracked as inadmissible (#13660), and stale LocalQueue admitted/reserving counts after the referenced ClusterQueue was deleted (#13708)[^CHANGELOG-CHANGELOG-0.20.md].

Testing note: the requeuer is asynchronous with a 100 ms batch period in integration tests, so tests that hand-craft an inadmissible state race with it; such coverage moved to table-driven unit tests with the synchronous requeuer (pr-16372, closes issue-16559).

## Invalid `localQueueSelector` now fails startup (v0.20.0, ACTION REQUIRED)

`NewLocalQueueMetricsConfig` used to discard the selector-parse error and return `nil`, and `nil` means "no filtering", so with `metrics.localQueueMetrics.enable: true` an invalid `localQueueSelector` (e.g. `operator: InvalidOp`) silently exposed metrics for **every** LocalQueue — higher cardinality and a wider monitoring scope than intended. The error is now propagated and the manager refuses to start. Fix invalid selectors before upgrading[^pr-16379] (backported to release-0.19 as [PR #16977](https://github.com/kubernetes-sigs/kueue/pull/16977), shipped in v0.19.9 as ACTION REQUIRED per CHANGELOG-0.19.md). General rule: a failed parse must never be represented by the same value as "no restriction" (see [security-code-patterns](security-code-patterns.md)).

## Cohort metrics after hierarchy changes

- **`kueue_cohort_subtree_admitted_active_workloads`** (v0.20.0, v0.19.7, v0.18.11; pr-16398): a Cohort's `admittedWorkloadsCount` was maintained incrementally on Workload events but not rebuilt when the Cohort tree changed, so the gauge could go stale, zero or **negative** (e.g. reconciling a Cohort with an unchanged parent recreated its implicit root with a zero count; reparenting or deleting a Cohort with children did the same). Now the count is rebuilt from children together with the rest of the tree, and the gauge is re-reported for both the old and new trees *during the cache's tree rebuild* (old trees and implicit Cohorts may never be reconciled again). Semantics: the gauge follows the **current** subtree (moving `ch1` with 3 admitted under `root2` with 2 makes `root2` = 5), whereas `kueue_cohort_subtree_admitted_workloads_total` is a counter of admissions and is not moved. Deleting an explicit Cohort that still has children leaves it as an implicit Cohort, so its gauge is kept (its counter is cleared)[^pr-16398].
- **ClusterQueue deletion** (pr-16762, main; shipped in v0.20.2 as #16941 and v0.19.9 as pr-17240): the CQ delete handler called `ClearCohortMetrics`, which computes subtree metrics as if the whole Cohort were removed, and nothing re-recorded them. A Cohort that still had other CQs or child Cohorts lost its `kueue_cohort_subtree_quota` and `kueue_cohort_subtree_resource_reservations` series (for a root Cohort until another member CQ reconciled). The delete path now re-records from the updated cache, like the cohort-change path in `Update`[^pr-16762].

## Weighted-share gauges: `NaN` for a zero-weight borrower

Both `kueue_cluster_queue_weighted_share` and `kueue_cohort_weighted_share` are documented to return `NaN` when weight is 0 and the node is borrowing. #7338 added the `+Inf → NaN` conversion only to the ClusterQueue controller; `CohortReconciler.updateCohortStatusIfChanged` and `Cache.ResyncCohortGaugeMetrics` passed `+Inf` through (issue-16530). pr-16581 fixed both Cohort paths (v0.20.1 #16818, v0.19.8 #16864); `status.fairSharing.weightedShare` still stores `math.MaxInt64` because the status is an `int64` and cannot hold `NaN`/`+Inf`[^pr-16581][^issue-16530]. pr-17057 (main, no user-visible change) makes all four reporting sites test `ZeroWeightBorrows()` carried on the usage stats instead of `share == +Inf` — with any non-zero weight (the webhook requires ≥ 1n) the share overflows to `+Inf` only after borrowing more than ~1e296, so the old check worked only by accident; tests also assert the gauge returns to 0 when borrowing stops[^pr-17057]. Related v0.20.1 fix: a borrowing node with a huge weight (e.g. 1e308) now reports the smallest positive float64 instead of 0 (#16584, source: CHANGELOG-0.20.md). See [fair-sharing](fair-sharing.md).

## `kueue_replaced_workload_slices_total` was never registered

The counter (`cluster_queue`, `replica_role`) was defined, incremented on slice replacement and documented since v0.13 (#5510, KEP-77 Beta criterion), but missing from `Register()`, so it never appeared on `/metrics` while `kueue_admitted_workloads_total` counted both slices. Registered by pr-16743 (fixes issue-16623; v0.20.1 #16763, v0.19.8 #16856). Lesson for reviewers: a new metric needs a test that it is exposed, not only that it is incremented[^issue-16623][^pr-16743]. See [elastic-jobs](elastic-jobs.md).

## Stale series after ClusterQueue deletion or Cohort change (pr-16653)

`kueue_cluster_queue_weighted_share` and `kueue_replaced_workload_slices_total` were cleared only when a ClusterQueue's custom metric labels changed. After a ClusterQueue was deleted their series stayed, and after a ClusterQueue moved to another Cohort the weighted-share series with the old `cohort` label stayed next to the new one. The weighted-share gauge is now in the ClusterQueue resource-cleanup scope (cleared on deletion and on Cohort change), and `ClearClusterQueueMetrics` clears the replaced-slices counter; the label-change-only cleanup scope was removed as redundant[^pr-16653] (v0.20.2 [PR #17239](https://github.com/kubernetes-sigs/kueue/pull/17239), v0.19.9 [PR #17238](https://github.com/kubernetes-sigs/kueue/pull/17238)).

## Custom-label resync depends on event order (pr-17046)

The ClusterQueue and LocalQueue Update handlers resync gauges when custom labels change. They detected the change with `CQStore`/`LQStore`, which return `false` if the cache already holds the new values. When `Reconcile` ran first it stored the new values, so the handler saw "no change" and left the old label series in Prometheus. `CustomLabels.ValuesChanged` / `CQValuesChanged` / `LQValuesChanged` now compare old and new object metadata directly, so the resync runs in either order. Tests cover both interleavings (`TestClusterQueueCustomLabelUpdateMetricRefresh`, `TestLocalQueueCustomLabelUpdateMetricRefresh`). This is the first of three cases tracked in #16840[^pr-17046] (v0.20.2 [PR #17219](https://github.com/kubernetes-sigs/kueue/pull/17219), v0.19.9 [PR #17222](https://github.com/kubernetes-sigs/kueue/pull/17222)). Reviewer note from the PR: a `nil` LocalQueue selector means "expose all LocalQueues", so do not add nil-selector shortcuts in `pkg/metrics/localqueue.go`.

## `kueue_local_queue_admitted_active_workloads` after label changes (pr-17336)

Since pr-13635 the LocalQueue series of this gauge are incremented per Workload inside the ClusterQueue's report. On a custom-label resync this broke in two ways: a **ClusterQueue** label change re-added the Workloads, so the LocalQueue gauge **doubled**; a **LocalQueue** label change cleared the series and nothing re-reported them, so the gauge went to **-1** when the Workloads finished. The same happened when a LocalQueue started to match `localQueueSelector`. Now `resyncLocalQueueAdmittedActiveWorkloads` (`pkg/cache/scheduler/clusterqueue.go`) clears and rebuilds the LocalQueue series from the cached Workloads in one pass; both the ClusterQueue resync and `Cache.ResyncLocalQueueGaugeMetrics` call it, and the ClusterQueue resync reports only ClusterQueue series[^pr-17336] (release-0.20 [PR #17435](https://github.com/kubernetes-sigs/kueue/pull/17435), shipped in v0.20.3).

Known gap, still open: when **one** LocalQueue update both changes a custom label value and sets `spec.stopPolicy`, the controller clears the gauges but skips the resync for a stopping queue (`!stoppingQueue` in `LocalQueueReconciler.Update`), so the gauge goes to -1 when the Workloads finish and `kueue_local_queue_reserving_active_workloads` is missing until the next Workload change (issue-17356).

## Per-LocalQueue pending counts (pr-17414, pr-17448)

`kueue_local_queue_pending_workloads` used to be computed by scanning every pending Workload of the ClusterQueue on each queue change. `localQueueCounts` (`pkg/cache/queue/local_queue_counts.go`) now keeps, per LocalQueue, one `metrics.LabelValsTracker` for `active` (heap plus inflight Workloads) and one for `inadmissible`, keyed by the Workload custom label values. The counts are updated in the same `PendingWorkloads` helpers that maintain `schedulingHashCounts` (push, update, pop, requeue, moves to and from inadmissible, delete, LocalQueue delete). The struct has its own `sync.RWMutex`, so the metric read path does not take the ClusterQueue-wide lock. `pendingInLocalQueue` returns the totals, `pendingBreakdownInLocalQueue` returns tracker copies for the `CustomMetricLabels` path[^pkg-cache-queue-local_queue_counts.go][^pr-17414][^pr-17448].

Measured with one Workload custom label in `make run-performance-scheduler`: `reportLQPendingWorkloads` fell from 31.6% to 2.7% of Kueue CPU; the author asked that this land before `CustomMetricLabels` goes Beta[^pr-17448]. release-0.19 got only pr-17417, because Workload labels on LocalQueue pending metrics (#14167) are 0.20+.

## Sentinel error for an invalid LocalQueue selector (pr-16647)

`NewLocalQueueMetricsConfig` wraps both `ErrInvalidLocalQueueSelector` and the parse error (`%w: %w`), so callers can use `errors.Is`. The message is unchanged (`invalid metrics.localQueueMetrics.localQueueSelector: <parse error>`) and an invalid enabled selector still fails startup. Tests compare errors with `cmpopts.EquateErrors()`. Note that `ShouldExposeLocalQueueMetrics` on a `nil` config returns `true` ("expose all"), which is why the startup error matters[^pr-16647] (fixes [issue #16640](https://github.com/kubernetes-sigs/kueue/issues/16640)). On release-0.19 the selector became a startup failure only in **v0.19.9**, which lists it as ACTION REQUIRED (#16977)[^CHANGELOG-CHANGELOG-0.19.md].

## Metrics access control for loopback scrapers (`MetricsAccessControl`, Alpha, main)

`metrics.accessControlMode` (v1beta2 Configuration): `Delegated` (default; TokenReview + SubjectAccessReview via controller-runtime's `filters.WithAuthenticationAndAuthorization`) or `None` (no filter). It requires the Alpha `MetricsAccessControl` gate (0.21, off); with the gate off, setting the field is a validation error. `None` is valid only with a literal loopback `bindAddress` and a port 1-65535 (for example `127.0.0.1:8443` or `[::1]:8443`); `bindAddress: "0"` disables metrics and skips that check. HTTPS stays on; the startup log warns that metrics may expose tenant information. The intended use is a sidecar scraper in the manager Pod that verifies the serving certificate. A ServiceMonitor cannot reach a loopback listener through the Service or Pod IP[^pkg-config-metrics.go][^pkg-config-validation.go][^pr-16035] (KEP in [PR #16535](https://github.com/kubernetes-sigs/kueue/pull/16535), fixes [issue #16029](https://github.com/kubernetes-sigs/kueue/issues/16029)). Security analysis: [security-authn-authz: Metrics listener: opting out of authentication (main, Alpha)](security-authn-authz.md#metrics-listener-opting-out-of-authentication-main-alpha). Client-certificate authentication is a separate open proposal (issue-17432).

```yaml
featureGates:
  MetricsAccessControl: true
metrics:
  accessControlMode: None
  bindAddress: "127.0.0.1:8443"
```

## Pending metrics with a `reason` label: use `kueue_unadmitted_workloads`

issue-11843 asked for a `reason` label on `kueue_pending_workloads`. It was closed as covered by KEP-10852: use `kueue_unadmitted_workloads` / `kueue_local_queue_unadmitted_workloads`, which carry `reason` and `underlying_cause`[^issue-11843]. See [unadmitted-workloads-observability](unadmitted-workloads-observability.md).

## Release map for this batch

| Fix | main PR | First release(s) |
|---|---|---|
| Execution-time histograms | pr-13420 | v0.20.0 |
| Workload labels on pending / LQ pending / LQ admitted metrics | pr-13469, #14167, pr-13635 | v0.20.0 |
| Invalid LQ selector fails startup | pr-16379 | v0.20.0, v0.19.9 |
| Cohort subtree gauge after hierarchy change | pr-16398 | v0.20.0, v0.19.7, v0.18.11 |
| Stale custom-label pending series on CQ stop/resume | pr-16670 | v0.20.1 |
| Pending refresh on CQ stop/resume and LQ lifecycle | pr-16833, #15576 | v0.20.1, v0.19.8 |
| `kueue_cohort_weighted_share` NaN | pr-16581 | v0.20.1, v0.19.8 |
| `kueue_replaced_workload_slices_total` registered | pr-16743 | v0.20.1, v0.19.8 |
| Cohort subtree quota series kept after CQ delete | pr-16762 | v0.20.2, v0.19.9 |
| Weighted share / replaced-slices series cleared on CQ delete and Cohort change | pr-16653 | v0.20.2, v0.19.9 |
| Custom-label gauge resync when Reconcile runs before the Update handler | pr-17046 | v0.20.2, v0.19.9 |
| `ErrInvalidLocalQueueSelector` sentinel (no behaviour change) | pr-16647 | v0.20.2, v0.19.9 (refactor backports) |
| LQ admitted active gauge doubled / negative after label change | pr-17336 | v0.20.3 (#17435); not backported to 0.19 |
| Per-LocalQueue pending counts without a CQ scan | pr-17414, pr-17448 | v0.20.3 (#17416, #17452); v0.19.10 (#17417 only) |
| Workload labels on CQ `admitted_workloads_total` / `admission_wait_time_seconds` | pr-14577 | main only (v0.21 dev) |
| Late admission report restores deleted Workload label values / -1 gauges | pr-17856 | main and release-0.20 (pr-17868), pending the next patch; not applicable to 0.19 |
| `metrics.accessControlMode` / `MetricsAccessControl` | pr-16035 | main only (Alpha, v0.21 dev) |
| Workload labels on cohort subtree admitted total; creation-latency gate GA | pr-16730, pr-16493 | main (v0.21 dev) |


## New and changed metrics on main (v0.21 dev)

| Metric | Notes |
|---|---|
| `kueue_local_queue_workload_creation_latency_seconds` | per-LocalQueue variant of `kueue_workload_creation_latency_seconds` with `name`, `namespace`, `job_kind`, `replica_role` and LocalQueue custom labels; the global one keeps only `job_kind`, `replica_role`; recorded only while the LocalQueue exists and is not stopped[^pr-18295] |

`CustomMetricLabels` graduated to Beta (on by default) for ClusterQueue, LocalQueue, Cohort and Workload metrics[^pr-18706].

## Metric lifecycle and correctness fixes (v0.21 main)

- **Cohort subtree gauge with custom labels.** `kueue_cohort_subtree_admitted_active_workloads` series each carried the whole subtree count, so summing over-counted; each series now counts only CQs whose custom label values match (nested Cohorts: ancestors count only matching CQs). Relabeling a CQ moves its count immediately (the Cohort keeps incremental per-label counts); an old series is deleted only when its last contributing CQ leaves. Without custom labels there is one series, unchanged[^pr-18078][^pr-18486] (fixes [issue #18060](https://github.com/kubernetes-sigs/kueue/issues/18060), [issue #18234](https://github.com/kubernetes-sigs/kueue/issues/18234)).
- **Terminating ClusterQueues.** Resource metrics and cohort metrics keep updating while a CQ is held by the `resource-in-use` finalizer[^pr-18631].
- **Missing ClusterQueue.** Unadmitted-workload metrics are reported/cleared at CQ level only when the CQ exists (`ClusterQueueNameForWorkloadWithoutLock` returns an `ok` flag that callers used to drop); prevents a stale empty-label series after delete-and-recreate. In-memory counts, stored statuses and LocalQueue metrics are unchanged[^pr-18221].
- **LocalQueue metrics.** Stop clears gauges only; delete clears all; records for Workloads go through `Cache.RecordLocalQueueMetricsForWorkload` under one read lock so deleted LocalQueues' series cannot reappear; the unadmitted gauge is not reported for a deleted or stopped LocalQueue[^pr-17968][^pr-18325][^pr-18608].
- **Pending counts with ConcurrentAdmission** count each Parent once for ClusterQueue and LocalQueue (`variantParentCounts`); the custom-label breakdown and Visibility API still list Variants[^pr-18748][^pr-18806].
- **Fair-sharing gauges.** A CQ with usage on a flavor it has no quota for now has non-zero weighted share[^pr-18827].

## LocalQueue pending metrics when the ClusterQueue is missing (v0.21 main; v0.20.7/v0.19.14)

`reportLQPendingWorkloads` only counted inadmissible Workloads when the ClusterQueue existed, so a LocalQueue pointing at a deleted or non-existent ClusterQueue reported **zero** pending after a resync although it still held Workloads. Now all its pending Workloads are reported as **inadmissible** in that case, and `DeleteClusterQueue` refreshes the LocalQueue pending metrics immediately (part of issue-16840; source: pr-19001.md, backports pr-19017, pr-19018). Separately, one LocalQueue update that changed a custom metric label value (or a label matched by `localQueueSelector`) *and* `spec.stopPolicy` cleared the gauges but skipped the resync, so `kueue_local_queue_admitted_active_workloads` / `_reserving_active_workloads` went missing and the admitted gauge later went to -1; the controller now always resyncs after clearing and refreshes the cached LocalQueue on every update (pr-19026, fixes issue-17356; backports pr-19089, pr-19092).

## `kueue_admitted_active_workloads` rebuild runs under the cache lock (pr-19533, fixes issue-19532)

When a ClusterQueue custom-label value changes, the gauge series is rebuilt: the old series is cleared and `clusterQueue.resyncAdmittedActiveWorkloads` adds 1 per admitted Workload under the cache **read** lock. `ClusterQueueReconciler.resyncClusterQueueGaugeMetrics` used to clear the series **before** taking that lock. A Workload removed between the clear and the rebuild wrote -1 into the series for the new label value (two admitted Workloads ended at 0 instead of 1), and a Workload admitted in the window was counted twice. Now `resyncAdmittedActiveWorkloads` clears the series itself (`metrics.ClearClusterQueueAdmittedActiveWorkloadsSeries`) inside the read lock, and a per-ClusterQueue `admittedActiveResync` mutex stops two concurrent rebuilds from interleaving clear and add, the same pattern the LocalQueue series already had (`lqAdmittedActiveResync`). Invariant: a gauge series is cleared and refilled in one critical section, never across two[^pr-19533][^issue-19532] (merged 2026-11-24, main only).

## Gauges for relabeled terminating ClusterQueues (pr-18770)

With `CustomMetricLabels` on, changing a custom label on a **terminating** ClusterQueue left its gauges under the old label value, and `kueue_admitted_active_workloads` could go negative under the new value. Gauges are now resynced for the relabeled queue. Backports pr-19820 (0.20), pr-19854 (0.19). Sibling fix: the admitted-active gauge rebuild under the cache lock (pr-19533, backports pr-19859 / pr-19861; pr-19825 closed unmerged). Prep refactors without behaviour change: `CustomLabels.WithWorkloadValues` for pending-workload gauges (pr-19846) and one `updateWorkloadUsage` for LocalQueue usage (pr-19842)[^pr-19820][^pr-19846][^pr-19842].

**Cohort subtree gauges are written under the cache read lock (pr-18771; cherry-picked to release-0.21 as pr-20015 and release-0.20 as pr-20016, merged 2026-11-30).** Release note: "Observability: Fixed a bug where `kueue_cohort_subtree_quota` and `kueue_cohort_subtree_resource_reservations` could keep a stale value when ClusterQueues in the same Cohort tree were reconciled concurrently." The gauges are now written while the cache read lock is held, consistent with the invariant above (publish gauge values inside the critical section that reads the cache state). The original pr-18771 was not in the data set; the mechanism is inferred from the release note and should be verified against the code[^pr-20015][^pr-20016].


## Admission-check wait-time histograms on the TAS delayed second pass (pr-20576, fixes issue-20575)

Usually the workload controller observes `kueue_admission_checks_wait_time_seconds` and `kueue_local_queue_admission_checks_wait_time_seconds` ("time from quota reservation until admission"). A TAS Workload behind a ProvisioningRequest reserves quota on the first pass, and the topology assignment is delayed. On the second pass, after the check is `Ready`, the **scheduler** sets `Admitted`. The workload controller skips Workloads that are already Admitted. `recordWorkloadAdmissionEvents` in `pkg/scheduler/scheduler.go` observed a hardcoded `0` in both histograms. Thus, the metrics recorded the longest waits as 0s. Now the scheduler observes the time since the quota reservation, the same value that the Admitted event uses. A unit test with a reservation that is 10 minutes old observes 601s. On a first-pass admission the reservation is new, so the value stays near 0. The count of observations does not change, only the values. Thus, integration tests that count observations see no change[^pr-20576][^issue-20575].

## Related pages

- [cluster-queue](cluster-queue.md) — where per-CQ labels come from.
- [performance-and-scale](performance-and-scale.md) — interpreting scheduling-loop metrics.
- [visibility-api](visibility-api.md) — complementary view.
- [dashboard](dashboard.md) — KueueViz, the UI-layer consumer of the same data.
- [workload-priority](workload-priority.md) — `priority_class*` labels.
- [debugging-guide](debugging-guide.md) — which metrics to check when triaging stuck workloads.
- [unadmitted-workloads-observability](unadmitted-workloads-observability.md) — `kueue_unadmitted_workloads`.
- [fair-sharing](fair-sharing.md) — weighted-share semantics.
- [feature-gates](feature-gates.md) — `CustomMetricLabels`, `LocalQueueMetrics`, `MetricForWorkloadCreationLatency`.

[^pr-13420]: [PR #13420](https://github.com/kubernetes-sigs/kueue/pull/13420)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/workload.go)
[^pkg-metrics-metrics.go]: [`pkg/metrics/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/metrics.go)
[^pr-16493]: [PR #16493](https://github.com/kubernetes-sigs/kueue/pull/16493)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/configuration_types.go)
[^site-content-en-docs-tasks-manage-observability-configure_custom_metric_labels.md]: [`site/content/en/docs/tasks/manage/observability/configure_custom_metric_labels.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/docs/tasks/manage/observability/configure_custom_metric_labels.md)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-13469]: [PR #13469](https://github.com/kubernetes-sigs/kueue/pull/13469)
[^pr-16670]: [PR #16670](https://github.com/kubernetes-sigs/kueue/pull/16670)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/scheduler.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^pkg-metrics-custom_labels.go]: [`pkg/metrics/custom_labels.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/metrics/custom_labels.go)
[^pr-17856]: [PR #17856](https://github.com/kubernetes-sigs/kueue/pull/17856)
[^issue-17796]: [issue #17796](https://github.com/kubernetes-sigs/kueue/issues/17796)
[^pr-17868]: [PR #17868](https://github.com/kubernetes-sigs/kueue/pull/17868)
[^pr-15391]: [PR #15391](https://github.com/kubernetes-sigs/kueue/pull/15391)
[^pr-16833]: [PR #16833](https://github.com/kubernetes-sigs/kueue/pull/16833)
[^pr-16890]: [PR #16890](https://github.com/kubernetes-sigs/kueue/pull/16890)
[^pr-16888]: [PR #16888](https://github.com/kubernetes-sigs/kueue/pull/16888)
[^pr-16379]: [PR #16379](https://github.com/kubernetes-sigs/kueue/pull/16379)
[^pr-16398]: [PR #16398](https://github.com/kubernetes-sigs/kueue/pull/16398)
[^pr-16762]: [PR #16762](https://github.com/kubernetes-sigs/kueue/pull/16762)
[^pr-16581]: [PR #16581](https://github.com/kubernetes-sigs/kueue/pull/16581)
[^issue-16530]: [issue #16530](https://github.com/kubernetes-sigs/kueue/issues/16530)
[^pr-17057]: [PR #17057](https://github.com/kubernetes-sigs/kueue/pull/17057)
[^issue-16623]: [issue #16623](https://github.com/kubernetes-sigs/kueue/issues/16623)
[^pr-16743]: [PR #16743](https://github.com/kubernetes-sigs/kueue/pull/16743)
[^pr-16653]: [PR #16653](https://github.com/kubernetes-sigs/kueue/pull/16653)
[^pr-17046]: [PR #17046](https://github.com/kubernetes-sigs/kueue/pull/17046)
[^pr-17336]: [PR #17336](https://github.com/kubernetes-sigs/kueue/pull/17336)
[^pkg-cache-queue-local_queue_counts.go]: [`pkg/cache/queue/local_queue_counts.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/local_queue_counts.go)
[^pr-17414]: [PR #17414](https://github.com/kubernetes-sigs/kueue/pull/17414)
[^pr-17448]: [PR #17448](https://github.com/kubernetes-sigs/kueue/pull/17448)
[^pr-16647]: [PR #16647](https://github.com/kubernetes-sigs/kueue/pull/16647)
[^pkg-config-metrics.go]: [`pkg/config/metrics.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/metrics.go)
[^pkg-config-validation.go]: [`pkg/config/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/config/validation.go)
[^pr-16035]: [PR #16035](https://github.com/kubernetes-sigs/kueue/pull/16035)
[^issue-11843]: [issue #11843](https://github.com/kubernetes-sigs/kueue/issues/11843)
[^pr-18295]: [PR #18295](https://github.com/kubernetes-sigs/kueue/pull/18295)
[^pr-18706]: [PR #18706](https://github.com/kubernetes-sigs/kueue/pull/18706)
[^pr-18078]: [PR #18078](https://github.com/kubernetes-sigs/kueue/pull/18078)
[^pr-18486]: [PR #18486](https://github.com/kubernetes-sigs/kueue/pull/18486)
[^pr-18631]: [PR #18631](https://github.com/kubernetes-sigs/kueue/pull/18631)
[^pr-18221]: [PR #18221](https://github.com/kubernetes-sigs/kueue/pull/18221)
[^pr-17968]: [PR #17968](https://github.com/kubernetes-sigs/kueue/pull/17968)
[^pr-18325]: [PR #18325](https://github.com/kubernetes-sigs/kueue/pull/18325)
[^pr-18608]: [PR #18608](https://github.com/kubernetes-sigs/kueue/pull/18608)
[^pr-18748]: [PR #18748](https://github.com/kubernetes-sigs/kueue/pull/18748)
[^pr-18806]: [PR #18806](https://github.com/kubernetes-sigs/kueue/pull/18806)
[^pr-18827]: [PR #18827](https://github.com/kubernetes-sigs/kueue/pull/18827)
[^pr-19533]: [PR #19533](https://github.com/kubernetes-sigs/kueue/pull/19533)
[^issue-19532]: [issue #19532](https://github.com/kubernetes-sigs/kueue/issues/19532)
[^pr-19820]: [PR #19820](https://github.com/kubernetes-sigs/kueue/pull/19820)
[^pr-19846]: [PR #19846](https://github.com/kubernetes-sigs/kueue/pull/19846)
[^pr-19842]: [PR #19842](https://github.com/kubernetes-sigs/kueue/pull/19842)
[^pr-20015]: [PR #20015](https://github.com/kubernetes-sigs/kueue/pull/20015)
[^pr-20016]: [PR #20016](https://github.com/kubernetes-sigs/kueue/pull/20016)
[^pr-20576]: [PR #20576](https://github.com/kubernetes-sigs/kueue/pull/20576)
[^issue-20575]: [issue #20575](https://github.com/kubernetes-sigs/kueue/issues/20575)
