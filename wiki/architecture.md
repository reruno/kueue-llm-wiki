---
type: Concept
title: Architecture
description: "Kueue is a single controller-manager binary hosting a set of controllers (queue, workload, job integrations, scheduler, cache) plus validating/mutating webhooks. It watches jobs, wraps each one in a workload, and toggles `.spec.suspend` (or Pod scheduling gates) to release the job when quota is available."
tags: [start-here]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16312
    resource: https://github.com/kubernetes-sigs/kueue/pull/16312
  - id: issue-16232
    resource: https://github.com/kubernetes-sigs/kueue/issues/16232
  - id: charts-kueue-values.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/values.yaml
  - id: charts-kueue-templates-manager-_config.tpl
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/templates/manager/_config.tpl
  - id: pr-17227
    resource: https://github.com/kubernetes-sigs/kueue/pull/17227
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pr-17455
    resource: https://github.com/kubernetes-sigs/kueue/pull/17455
  - id: pr-17582
    resource: https://github.com/kubernetes-sigs/kueue/pull/17582
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18139
    resource: https://github.com/kubernetes-sigs/kueue/pull/18139
  - id: pr-17965
    resource: https://github.com/kubernetes-sigs/kueue/pull/17965
  - id: pr-17966
    resource: https://github.com/kubernetes-sigs/kueue/pull/17966
  - id: pr-18353
    resource: https://github.com/kubernetes-sigs/kueue/pull/18353
  - id: pr-18354
    resource: https://github.com/kubernetes-sigs/kueue/pull/18354
  - id: pr-18693
    resource: https://github.com/kubernetes-sigs/kueue/pull/18693
  - id: pr-18694
    resource: https://github.com/kubernetes-sigs/kueue/pull/18694
  - id: pr-17346
    resource: https://github.com/kubernetes-sigs/kueue/pull/17346
  - id: pr-19275
    resource: https://github.com/kubernetes-sigs/kueue/pull/19275
  - id: pr-19568
    resource: https://github.com/kubernetes-sigs/kueue/pull/19568
  - id: cmd-kueue-app-server.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go
  - id: pkg-controller-core-core.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/core.go
  - id: pkg-scheduler-scheduler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
  - id: pkg-workload-evict.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go
  - id: pkg-controller-core-localqueue_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/localqueue_controller.go#L673-L689
  - id: apis-kueue-v1beta2-localqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/localqueue_types.go#L77-L122
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.21.md
  - id: charts-kueue-templates-NOTES.txt
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/charts/kueue/templates/NOTES.txt#L30-L35
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T13:55:58Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# Architecture

## The binary

Kueue ships as one `kueue-controller-manager` Deployment with leader election. It uses controller-runtime and exposes `/metrics` for Prometheus. `cmd/kueue/main.go` only calls `app.Run`. The startup code is in `cmd/kueue/app/server.go` since pr-19568 (merged 2026-11-30, a refactor without a change in behaviour)[^pr-19568][^cmd-kueue-app-server.go]. [controller-manager](controller-manager.md) gives the startup order step by step.

The in-memory scheduler cache (`pkg/cache/scheduler`) and queue manager (`pkg/cache/queue`) are the source of truth for scheduling. The event handlers of the reconcilers write to them, and the scheduling loop reads from them.

Scale work has focused on making those in-memory structures cheaper: node reconciler rewrites for TAS ([issue #10037](https://github.com/kubernetes-sigs/kueue/issues/10037)), cohort hierarchy manager refactors ([issue #2996](https://github.com/kubernetes-sigs/kueue/issues/2996)), and generic controller-cache tuning.

## Reconciliation flow

For one job, the pipeline is as follows. [workload-lifecycle](workload-lifecycle.md) has the full state machine and the writer of each condition.

1. **User** creates an `X` (for example a `batch/v1` Job, JobSet or RayJob) in a namespace that has a [local-queue](local-queue.md).
2. **Job reconciler of the integration** sees the new object. If it has `kueue.x-k8s.io/queue-name: <local-queue>`, the job webhook and the reconciler keep the job suspended (`.spec.suspend: true`, or Pod scheduling gates for Pod-level integrations). It creates a [workload](workload.md) that the job owns, with the `kueue.x-k8s.io/resource-in-use` finalizer. See [integrations](integrations.md).
3. **Webhooks** default and validate the job, the Workload and the queue objects. The ResourceFlavor webhook adds the finalizer of the flavor. See [webhooks](webhooks.md).
4. **Workload reconciler** puts the Workload in the queue manager through its event handlers. `Reconcile` syncs the AdmissionCheck states with the ClusterQueue, writes the `QuotaReserved=False` reason for a missing or stopped queue, and runs the PodsReady and maximum-execution-time timers.
5. **Scheduler** (the Kueue scheduler, not `kube-scheduler`) takes the head of each ClusterQueue per the [queueing-strategy](queueing-strategy.md), checks the quota, and sets `QuotaReserved=True` with `status.admission`. If no AdmissionCheck applies, it sets `Admitted=True` in the same write. Else the Workload reconciler sets `Admitted=True` when all [admission-check](admission-check.md)s are `Ready`. See [admission](admission.md).
6. **Job reconciler** sees `Admitted=True`, sets `.spec.suspend: false` (or removes the scheduling gates), and `kube-scheduler` places the Pods. The job reconciler also writes `PodsReady`.
7. **On completion**, the job reconciler sets `Finished=True`[^pkg-controller-jobframework-reconciler.go]. The Workload reconciler then removes the Workload from the cache, which frees the quota, and requeues the inadmissible Workloads of the ClusterQueue.
8. **On preemption**, the preemptor in the scheduler sets `Evicted=True` (reason `Preempted`) and `Preempted=True` on the victim[^pkg-workload-evict.go]. The job reconciler suspends the job. When no Pods are active, it releases the quota and sets `Requeued=True`, so the victim competes again at once, without backoff ([issue #1874](https://github.com/kubernetes-sigs/kueue/issues/1874)).

## In-memory state

Two packages hold the state that the scheduler reads on every cycle:

- **Scheduler cache** (`pkg/cache/scheduler`, type `Cache`): the admitted usage, nominal quota, borrowing limits and lending limits of each [cluster-queue](cluster-queue.md) and [cohort](cohort.md). The [topology-aware-scheduling](topology-aware-scheduling.md) cache of free capacity per topology domain is also here. The scheduler takes a snapshot of it at the start of each cycle.
- **Queue manager** (`pkg/cache/queue`, type `Manager`): a heap of pending Workloads for each ClusterQueue, plus an inadmissible list. The [queueing-strategy](queueing-strategy.md) and the [workload-priority](workload-priority.md) set the order.

The event handlers of the reconcilers keep these structures in sync with the API objects. Bugs here show as over-admission or under-admission ([issue #2678](https://github.com/kubernetes-sigs/kueue/issues/2678): over-admission after resources were deleted from a borrowing ClusterQueue). See [cache-architecture](cache-architecture.md).

## Controllers at a glance

`core.SetupControllers` registers the core reconcilers in this order: ResourceFlavor, AdmissionCheck, WorkloadPriorityClass, LocalQueue, Cohort, ClusterQueue, Workload[^pkg-controller-core-core.go]. Gated controllers (TAS, MultiKueue, ProvisioningRequest, elastic jobs, ConcurrentAdmission, DQO and others) and the job integrations follow. See [controller-manager: Controllers](controller-manager.md#controllers).

| Controller | Watches | Writes |
|---|---|---|
| ClusterQueue | ClusterQueue, plus updates from ResourceFlavor, AdmissionCheck, Cohort and Workload | Status: `Active` condition, pending and admitted counts, fair sharing |
| Cohort | Cohort | Status: fair sharing; notifies the ClusterQueues below it |
| LocalQueue | LocalQueue, ClusterQueue, Workload updates[^pkg-controller-core-localqueue_controller.go] | Status of the LocalQueue: conditions, Workload counts, and `flavorsReservation` and `flavorsUsage` of its Workloads[^apis-kueue-v1beta2-localqueue_types.go] |
| Workload | Workload, LimitRange, RuntimeClass, ClusterQueue, LocalQueue | Conditions: `Admitted` (with checks), `QuotaReserved=False` reasons, `Evicted` (PodsReady timeout, checks, stop policies, deactivation), `Requeued`, `DeactivationTarget` |
| Job integrations (one for each type) | `batch/v1` Job, JobSet, RayJob, PyTorchJob, ... | `.spec.suspend`, scheduling gates, the owned Workload, `PodsReady`, `Finished`, quota release after eviction |
| Scheduler loop (leader only) | queue manager and cache | `QuotaReserved=True`, `status.admission`, `Admitted` (no checks); `Evicted` and `Preempted` on victims[^pkg-scheduler-scheduler.go] |
| AdmissionCheck controllers | AdmissionCheck, Workload | `status.admissionChecks[].state` |

## Startup: the scheduler waits for the initial cache

On main (pr-16630, fixes issue-16624), and **shipped in v0.20.3 / v0.19.10** through backports pr-17455 (release-0.20) and pr-17582 (release-0.19; the v0.19.10 changelog cites the main PR #16630), `Scheduler.Start` calls `Cache.WaitForInitialSync` before the first cycle. The cache wraps the controller-runtime sources whose handlers fill it (`Cache.TrackInitialSync`: ClusterQueue, Cohort, ResourceFlavor, Workload, LocalQueue, and Topology plus the TAS ResourceFlavor source when TAS runs). A source counts as synced only after its handler has returned for every object in the informer's initial list; there is no extra timeout (a source that never syncs already stops the manager through `CacheSyncTimeout`). Before, a cold leader could schedule while ClusterQueue create handlers were still running, and TAS double-booked nodes held by ClusterQueues not yet in the cache. Since pr-17346 (on which pr-16630 builds), Cohort handlers also update the cache on **every replica**, as ClusterQueue, ResourceFlavor and Topology handlers do, so a follower that takes the lease can admit from Cohort quota at once instead of after up to one lease duration[^pr-16630][^pr-17346]. The Cohort change also shipped in v0.20.3 / v0.19.10 (#17404, and #17346 as cited in the v0.19.10 changelog)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. See [cache-architecture](cache-architecture.md).

## Configuring the manager through Helm

The manager reads one Configuration object (`config.kueue.x-k8s.io/v1beta2`) from a ConfigMap. With Helm, pr-16312 (fixes issue-16232, shipped in v0.21.0) adds structured overrides so users no longer copy the whole YAML to change one field[^pr-16312][^charts-kueue-values.yaml][^CHANGELOG-CHANGELOG-0.21.md]:

| `managerConfig` input (mode omitted) | Configuration used |
|---|---|
| neither | chart defaults |
| only `structuredOverrides` | overrides merged into chart defaults (an empty map = defaults) |
| `controllerManagerConfigYaml` set, with or without overrides | the YAML, as a complete replacement; overrides ignored |
| `controllerManagerConfigYaml: ""` | the legacy empty configuration (certificate-management settings still apply) |

`managerConfig.mode: structured` ignores the YAML and merges overrides; `mode: yaml` ignores the overrides. Defaults now live only in `templates/manager/_config.tpl`, and the manager and webhook templates consume one resolved configuration. The experimental populator follows the same selection.

**Action required only if:** your values have other keys directly under `managerConfig` (only `mode`, `structuredOverrides`, `controllerManagerConfigYaml` are allowed), invalid types (mode must be `yaml`/`structured`; overrides a map; YAML a string; checked even for the unused input), or your tooling read the default YAML from `values.yaml` (read the rendered ConfigMap instead).

**Upgrade gotcha with `--reuse-values`:** the first reuse upgrade without an explicit `mode: structured` can keep the old default YAML, which then wins over the new overrides. To migrate, copy intentional YAML customisations into `structuredOverrides` and pass `mode: structured` in the upgrade values, and keep it there. Reuse flags also keep saved overrides you omitted and can drop `null` removals; to remove an override, use `--reset-values` with all customisations you want to keep. Field values are still validated by Kueue when it loads the configuration, not by Helm.

**Null inputs (pr-18139, merged 2026-11-13, fixes #17717):** `mode`, `controllerManagerConfigYaml` and `structuredOverrides` set to `null` are treated as absent in both the Kueue and Populator charts (schemas, config selection, tests and migration docs updated). Before, migrating from the old chart's `controllerManagerConfigYaml: null` with `--reuse-values` worked once, but Helm saved the null and the next upgrade failed schema validation. An explicit empty string keeps its legacy meaning, and wrong non-null types and unknown keys are still rejected. Docs now explain what `--reuse-values`, `--reset-then-reuse-values` and `--reset-values` do with inherited defaults and saved overrides. Related: the KueueViz auth mode is validated in the values schema ([dashboard](dashboard.md)).


**Install notes (pr-19275, v0.21).** The chart now ships `NOTES.txt`: every `helm install`/`upgrade` prints commands to check the controller-manager rollout and view the manager configuration, plus a warning when part of the configuration is ignored — `structuredOverrides` ignored because `controllerManagerConfigYaml` takes precedence when `managerConfig.mode` is unset (even an empty string, and including YAML kept from an older chart by `--reuse-values`) or because `mode: yaml`; or a note that `mode: structured` ignores YAML, so settings not copied into `structuredOverrides` do not apply. A `kueue.managerConfigSource` helper (`yaml`, `structured` or `defaults`) is shared by `kueue.managerConfig` and the notes, so the notes match the rendered configuration; rendered output is unchanged[^pr-19275]. On main, the notes also give a warning on an upgrade when the manager image tag is a release version that is different from the chart version. The tag can come from the previous release[^charts-kueue-templates-NOTES.txt].

## Shipping status of fixes (patch releases, 2026-10-29 to 2026-11-12)

Details per release are in [release-process](release-process.md). Architecture-relevant items and where they shipped[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]:

| Area | Fix | Shipped in |
|---|---|---|
| API / CRDs | CRD conversion restored for unserved `v1beta1` APIs, so kube-apiserver can initialise watch caches for ClusterQueue, Cohort, LocalQueue, MultiKueueCluster, Workload (#18411; see [api-versions](api-versions.md)) | v0.20.6 |
| Admission / scheduling | Pod node selectors deterministic when flavors conflict on a label (first flavor in sorted resource-name order, #18369); preemption capacity reservation no longer negative (#18618); FairSharing second-pass workloads no longer skipped (#18674); PodSet totals past the largest Quantity no longer stored as MaxInt64 | v0.20.6 / v0.19.13; PodSet overflow v0.20.4 / v0.19.11 |
| Cache / controllers | Cohort and ClusterQueue status writes no longer fan out to every CQ in the Cohort tree (#18205); RuntimeClass events requeue only Workloads using that class (#17386); namespace-creation race for Jobs | v0.20.5 / v0.19.13; RuntimeClass v0.20.6 / v0.19.13; namespace race v0.20.4 / v0.19.11 |
| Elastic jobs | slice plus replacement no longer double-charged (#18648); rank-based Pod ungating (#18269) | v0.20.6 / v0.19.13; v0.20.5 / v0.19.12 |
| MultiKueue | resync on worker reconnect (v0.20.4), skip finished Workloads in resync and skip remote reads for replaced slices (v0.20.5), retry when no worker is connected, late ClusterProfile CRD, richer pending message (v0.20.6) | as listed |
| TAS | LWS hot swap keeps group in domain (v0.20.5); `TASAncestorCapacityTieBreak` (v0.20.6); gate-off/on requeue (v0.20.6) | as listed |
| Observability | scheduler log levels (v0.20.4), job reconciler log levels (v0.20.5): both ACTION REQUIRED for log-based alerts | as listed |

## Why a separate scheduling loop

`kube-scheduler` is Pod-centric and cannot coordinate "all 256 Pods of this Job must start together, counted against the team's GPU quota." Kueue's loop is deliberately independent so it can make whole-job decisions before any Pod exists. Once a Workload is admitted, placement is still `kube-scheduler`'s job. This split is the central design choice — see [kueue-overview](kueue-overview.md).

## Related pages

- [admission](admission.md) — scheduler internals and the admission state machine.
- [webhooks](webhooks.md) — admission webhooks.
- [workload](workload.md) — the central CRD.
- [metrics](metrics.md) — what the binary exposes for observability.
- [importer](importer.md) — the one-shot tool for backfilling Workloads on an existing cluster.
- [debugging-guide](debugging-guide.md) — diagnosing workloads stuck in pending.
- [scheduler-internals](scheduler-internals.md) — the 6-phase scheduling cycle.
- [cache-architecture](cache-architecture.md) — in-memory cache and per-cycle snapshot.
- [controller-manager](controller-manager.md) — the startup order of the binary.
- [workload-lifecycle](workload-lifecycle.md) — Workload states, conditions and the Workload reconciler.

[^pr-16630]: [PR #16630](https://github.com/kubernetes-sigs/kueue/pull/16630)
[^pr-17346]: [PR #17346](https://github.com/kubernetes-sigs/kueue/pull/17346)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-16312]: [PR #16312](https://github.com/kubernetes-sigs/kueue/pull/16312)
[^charts-kueue-values.yaml]: [`charts/kueue/values.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/charts/kueue/values.yaml)
[^pr-19275]: [PR #19275](https://github.com/kubernetes-sigs/kueue/pull/19275)
[^pr-19568]: [PR #19568](https://github.com/kubernetes-sigs/kueue/pull/19568)
[^cmd-kueue-app-server.go]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go)
[^pkg-controller-core-core.go]: [`pkg/controller/core/core.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/core.go)
[^pkg-scheduler-scheduler.go]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/scheduler.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pkg-workload-evict.go]: [`pkg/workload/evict.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/evict.go)
[^pkg-controller-core-localqueue_controller.go]: [`pkg/controller/core/localqueue_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/localqueue_controller.go#L673-L689)
[^apis-kueue-v1beta2-localqueue_types.go]: [`apis/kueue/v1beta2/localqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1beta2/localqueue_types.go#L77-L122)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.21.md)
[^charts-kueue-templates-NOTES.txt]: [`charts/kueue/templates/NOTES.txt`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/charts/kueue/templates/NOTES.txt#L30-L35)
