---
type: Concept
title: Performance and scale
description: "Kueue's throughput is bounded by its single scheduling loop, the cost of its in-memory cache updates, and the cost of the visibility-api snapshot. Scale pain has clustered around topology-aware-scheduling (per-domain accounting), cohort hierarchy updates, and visibility under load."
tags: [lifecycle-and-performance]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15538
    resource: https://github.com/kubernetes-sigs/kueue/pull/15538
  - id: pr-15949
    resource: https://github.com/kubernetes-sigs/kueue/pull/15949
  - id: pr-16282
    resource: https://github.com/kubernetes-sigs/kueue/pull/16282
  - id: pr-15026
    resource: https://github.com/kubernetes-sigs/kueue/pull/15026
  - id: issue-15957
    resource: https://github.com/kubernetes-sigs/kueue/issues/15957
  - id: issue-15537
    resource: https://github.com/kubernetes-sigs/kueue/issues/15537
  - id: issue-14608
    resource: https://github.com/kubernetes-sigs/kueue/issues/14608
  - id: issue-16338
    resource: https://github.com/kubernetes-sigs/kueue/issues/16338
  - id: pr-16340
    resource: https://github.com/kubernetes-sigs/kueue/pull/16340
  - id: pr-16463
    resource: https://github.com/kubernetes-sigs/kueue/pull/16463
  - id: pr-17218
    resource: https://github.com/kubernetes-sigs/kueue/pull/17218
  - id: pr-17231
    resource: https://github.com/kubernetes-sigs/kueue/pull/17231
  - id: pr-17414
    resource: https://github.com/kubernetes-sigs/kueue/pull/17414
  - id: pr-17448
    resource: https://github.com/kubernetes-sigs/kueue/pull/17448
  - id: issue-17412
    resource: https://github.com/kubernetes-sigs/kueue/issues/17412
  - id: pr-17461
    resource: https://github.com/kubernetes-sigs/kueue/pull/17461
  - id: pr-17424
    resource: https://github.com/kubernetes-sigs/kueue/pull/17424
  - id: pr-17157
    resource: https://github.com/kubernetes-sigs/kueue/pull/17157
  - id: pr-17227
    resource: https://github.com/kubernetes-sigs/kueue/pull/17227
  - id: pr-16630
    resource: https://github.com/kubernetes-sigs/kueue/pull/16630
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/multikueuecluster.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: apis-config-v1beta2-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/config/v1beta2/defaults.go
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17370
    resource: https://github.com/kubernetes-sigs/kueue/pull/17370
  - id: pr-17371
    resource: https://github.com/kubernetes-sigs/kueue/pull/17371
  - id: pr-17822
    resource: https://github.com/kubernetes-sigs/kueue/pull/17822
  - id: pr-17882
    resource: https://github.com/kubernetes-sigs/kueue/pull/17882
  - id: pr-14442
    resource: https://github.com/kubernetes-sigs/kueue/pull/14442
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: test-performance-scheduler-runner-generator-generator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler/runner/generator/generator.go
  - id: cmd-kueue-app-server.go-L891
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L891
  - id: pkg-config-validation.go-L528
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go#L528
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:35:03Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Performance and scale

## Where the loop spends time

Per scheduling cycle, cost drivers:

- Walking the per-CQ heap to pick candidates.
- For each candidate, computing the flavor-by-resource-group assignment.
- For TAS, computing the per-topology-domain fit.
- On preemption, collecting candidates and marking them evicted.

At moderate scale (hundreds of CQs, thousands of pending Workloads) the loop fits comfortably. At larger scale, hot spots appear:

- **TAS reconcile cost.** Listing all Workloads in the Node reconciler is expensive ([issue #10037](https://github.com/kubernetes-sigs/kueue/issues/10037) — TAS NodeHotSwap: Fix performance issue due to listing all Workloads in Reconcile).
- **TAS memory footprint.** "Optimize memory usage of TAS" ([issue #3522](https://github.com/kubernetes-sigs/kueue/issues/3522)) tracks the cache shape.
- **Visibility snapshot lock.** "Release the lock as soon as possible when computing the snapshot for CQ visibility" ([issue #1098](https://github.com/kubernetes-sigs/kueue/issues/1098)).
- **Cohort hierarchy updates.** "Unexport access to Cohorts and ClusterQueues maps in hierarchy.Manager" ([issue #2996](https://github.com/kubernetes-sigs/kueue/issues/2996)) was a cleanup that tightened mutation patterns so accesses could be made faster.
- **Terminating-pod accounting.** "TAS capacity accounting doesn't track Terminating pods" ([issue #10076](https://github.com/kubernetes-sigs/kueue/issues/10076)) caused false-negative admission decisions.

## Scale-oriented features

- **TAS NodeHotSwap** — a path for node replacement that avoids full re-reconcile.
- **Hierarchical cohort validation** — cheap checks that catch malformed trees before they enter the cache.
- **Subtree borrowing accounting** — correct subtree math was a bug ([issue #10615](https://github.com/kubernetes-sigs/kueue/issues/10615) — Subtree borrowing ignored when scheduling) whose fix also tightened the iteration hot path.

## Known non-linearities

- **`ClusterQueue.spec.resourceGroups` size.** Each resource group is walked per admission attempt; very wide groups multiply the cost per Workload.
- **Hierarchical cohort depth.** Borrowing walks upward at admission and preemption; deep trees pay that cost each time.
- **Number of TAS domains.** Per-domain accounting scales with the fanout at the innermost topology level.

## Integration-side scale

RayCluster with many worker groups, or a JobSet with many replicated jobs, creates multi-PodSet Workloads. Per-PodSet admission cost is linear; cohort-level preemption candidates include all admitted Workloads in the cohort, so CQ-per-namespace deployments keep this set small.

## Client-side rate limiting

Throughput is frequently bounded not by the scheduling loop but by the client-go token bucket in front of the API server.

- **Kueue's own client** is configured from the Configuration field `clientConnection` (`qps`, `burst`), which defaults to **`qps: 1000` / `burst: 1000`** (`DefaultClientConnectionQPS`/`DefaultClientConnectionBurst` in `apis/config/v1beta2/defaults.go`). **Correction (2026-10-21)**: this page used to say `300`/`500` in `apis/config/v1beta1/defaults.go`. The defaults were raised to 1000/1000 across client connections in v0.20.0 (#15206; source: CHANGELOG-0.20.md), and config `v1beta1` is gone in v0.20 (see [api-versions](api-versions.md)). `cmd/kueue/app/server.go` installs a shared `flowcontrol.NewTokenBucketRateLimiter(qps, burst)` **only when `qps >= 0`**[^cmd-kueue-app-server.go-L891]; a **negative `qps` deliberately disables** client-side rate limiting altogether.
- **MultiKueue's worker clients** inherited client-go's defaults of **QPS 5 / Burst 10** until v0.20. Gate `MultiKueueReuseClientConnectionConfigForWorkers` (Beta, **on by default since v0.20**) now applies the same `clientConnection` `qps`/`burst` to each worker cluster with its own per-cluster token bucket; on older versions or with the gate off this remains a large, easily-missed bottleneck — see [multikueue: Manager → worker clients: `clientConnection` QPS/Burst now applies (v0.20, Beta)](multikueue.md#manager--worker-clients-clientconnection-qpsburst-now-applies-v020-beta).
- **Leader-election lease client (pr-15538, fixes issue-15537).** With `leaderElection.leaderElect: true` the Lease renewal client used to share the controllers' rate limiter object (`cmd/kueue/app/server.go` sets one explicit `kubeConfig.RateLimiter`; controller-runtime's fallback `rest.CopyConfig` copies the pointer). Under a low `clientConnection.qps`/`burst`, a reconcile burst (for example the startup replay of retained finished Workloads) starved the Lease update past `renewDeadline`, the manager exited with `leader election lost`, and the Deployment crash-looped while nothing was admitted. `config.SetLeaderElectionConfig` (`pkg/config/config.go`) now sets `ctrl.Options.LeaderElectionConfig` to a copy of the manager `rest.Config` **without** the shared `RateLimiter`, so the lease client builds its own bucket from the same `qps`/`burst` (negative `qps` still disables throttling; behaviour with leader election off is unchanged). If you see `leader election lost` right after start-up on a large cluster, check the version and `clientConnection`.

**Zero values are rejected since v0.21.0 (pr-14442, merged 2026-11-11).** `qps` and `burst` are pointers defaulted with `cmp.Or`, so an explicit `0` survives defaulting. Before the fix, nothing validated it[^pr-14442][^CHANGELOG-CHANGELOG-0.21.md]:

- `burst: 0` made every request fail at once at the limiter with `rate: Wait(n=1) exceeds limiter's burst 0`.
- `qps: 0` with a non-zero burst let the first `burst` requests through. Then the bucket never refilled, and later requests blocked until their context ended.

Now `validateClientConnection` rejects `qps: 0`, and rejects `burst <= 0` when `qps` is positive. A negative `qps` is still valid: it turns client-side rate limiting off, and Kueue ignores `burst`[^pkg-config-validation.go-L528]. **Correction (2026-12-09)**: this page previously said that zero is accepted and that pr-14442 is open. Older releases (v0.20.x and before) still accept zero, so keep `qps > 0` and `burst > 0` there.

## Parallel API writes within one reconcile

Controllers that fan out API updates within one reconcile can run up to **32** concurrent updates instead of 8 with the `HighMaxParallelismWithinReconcile` gate. It is Beta and on by default in v0.20 (`pkg/features/kube_features.go`: `{0.20, Default: true, Beta}`), and the gate was also backported to v0.19.7 and v0.18.11 (CHANGELOG-0.20.md [#16336](https://github.com/kubernetes-sigs/kueue/issues/16336); CHANGELOG-0.19.md [#16387](https://github.com/kubernetes-sigs/kueue/issues/16387); CHANGELOG-0.18.md [#16388](https://github.com/kubernetes-sigs/kueue/issues/16388)). With 32 parallel writes the controller depends even more on the client token bucket above.

## Many flavors and Variant Workloads

Flavor assignment cost grows with the number of flavors in a ResourceGroup, and with ConcurrentAdmission each flavor also becomes a Variant Workload. The API comments on ClusterQueue `flavors` now warn about the performance impact of many flavors (pr-16282), and the ConcurrentAdmission cap was raised from 16 to 32 with a docs caution about very many ClusterQueues (pr-15949; [concurrent-admission](concurrent-admission.md)).

## Known hot spots

- Fair-sharing preemption recomputed cohort lendable capacity once per candidate (~11% of CPU on preemption-heavy clusters, issue-15957.md). **Fixed**: #15955 precomputes lendable Cohort capacity, making preemption up to 20% faster. Shipped in v0.20.0, v0.19.7 and v0.18.11[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md]; see [fair-sharing: Performance note: lendable capacity is precomputed per Cohort](fair-sharing.md#performance-note-lendable-capacity-is-precomputed-per-cohort).
- Classical preemption collects and sorts the candidate pool even when preemption provably cannot help This is a known limitation on main ([issue #14608](https://github.com/kubernetes-sigs/kueue/issues/14608)). Related: the sorting cost (issue-16338) was fixed by pr-16340, which caches candidate ordering per ClusterQueue for the scheduling cycle and merges candidates lazily (gate `ClassicalPreemptionCandidateOrderCache`, Beta/on at 0.21 on main, Alpha/off in the 0.20/0.19 backports pr-17296/pr-17295, shipped in v0.20.3 / v0.19.10). Reported 18-36 to 104-117 scheduling ops/s in a 10,000-Workload reclaim benchmark ([preemption: Classical preemption reuses a per-cycle candidate ordering (`ClassicalPreemptionCandidateOrderCache`)](preemption.md#classical-preemption-reuses-a-per-cycle-candidate-ordering-classicalpreemptioncandidateordercache)).
- Exact big-integer quota amounts add cost only beyond `int64`; the `int64` fast path allocates nothing, but `ResourceNodeClone` grew ~20% (pr-15026, [cache-architecture: Quota amounts are exact past int64 (pr-15026)](cache-architecture.md#quota-amounts-are-exact-past-int64-pr-15026)).

## Event-path CPU fixes in the October 2026 wave

Measured with `make run-performance-scheduler` CPU profiles (the PRs cited):

| Hot spot | Fix | Effect |
|---|---|---|
| `reportLQPendingWorkloads` scanned every pending Workload of the CQ per queue change, under the queue lock (O(N^2) to drain) | per-LocalQueue counts in `PendingWorkloads` (pr-17414), per-LocalQueue custom-label trackers (pr-17448) | 9.0% of Kueue CPU (more than `schedule`) to gone; with one custom label 31.6% to 2.7% ([cache-architecture: Queue manager: per-LocalQueue pending counts (pr-17414, pr-17448)](cache-architecture.md#queue-manager-per-localqueue-pending-counts-pr-17414-pr-17448)) |
| Scheduling hash computed for every Info, also outside the queue | `WithSkipSchedulingHash()` for cache, unadmitted-condition and DRA Infos (pr-17461) | 1.79 s to 0 (about 1.7% of CPU) |
| Workload controller built a full Info for the DRA check and compared whole PodSpecs | build only when a DeviceClass backs an extended resource; compare only adjusted fields (pr-17424) | `Info.Update` 8.49 s to 4.98 s ([workload-resource-adjustment](workload-resource-adjustment.md)) |
| MultiKueue workers wrote and lost a `Closed` preemption-gate state per replicated Workload | stop writing `Closed` states (pr-17157) | fixes a regression (CI fell from about 46 to 33 workloads/s when the gate went on); locally 99-100 vs 86-94 workloads/s, same as gate off ([multikueue-orchestrated-preemption](multikueue-orchestrated-preemption.md)) |

All of them shipped in **v0.20.3** (#17416, #17452, #17514, #17444, #17468). **v0.19.10** has all of them except the custom-label tracker (#17417, #17517, #17443, #17469). `ClassicalPreemptionCandidateOrderCache` shipped in both as Alpha/off (#17296 / #17295)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. Separately, on main the eight per-cycle scheduler progress log lines moved from V(2) to V(3) unconditionally (pr-17227). On the release branches the same move shipped in v0.20.3 / v0.19.10 **behind the Alpha `LogLevelForSchedulerMainLoop` gate (off)** (#17370 / #17371), so at the default verbosity those releases still log them; a Workload waiting for preemption could otherwise produce about 740 log lines per second at the default verbosity ([scheduler-internals: Scheduler progress logs are at V(3) (pr-17227, main only)](scheduler-internals.md#scheduler-progress-logs-are-at-v3-pr-17227)).

**CI wall-clock in this window.** Two e2e setup changes cut presubmit time without touching Kueue itself. Helm is built only for targets that use it, which saves about 60 s per job on 28 presubmits (pr-17882). The singlecluster suite compiles in the background during cluster bring-up, which saves about 42–44 s to first spec (pr-17822). See [testing-e2e](testing-e2e.md).

**Startup.** Since pr-16630 the scheduler waits for the cache-filling event handlers' initial lists before its first cycle. On a cold start with many objects the first cycle starts later, but no longer decides on a partial cache; a warm follower does not wait ([scheduler-internals: Phase 0: wait for the initial cache sync (pr-16630)](scheduler-internals.md#phase-0-wait-for-the-initial-cache-sync-pr-16630)).

**Performance scheduler tool.** pr-16463 (backports pr-17218/0.20, pr-17231/0.19) extended `test/performance/scheduler` with nested Cohorts, ClusterQueue `lendingLimit`, delayed Workload-set submission (`initialDelayMs`), configurable runner QPS/burst and Workload concurrency, and scheduled CPU profiling, to reproduce preemption-heavy scenarios such as issue-16338; see [testing-performance](testing-performance.md)[^pr-16463][^test-performance-scheduler-runner-generator-generator.go].

## Interpreting metrics

`kueue_admission_attempt_duration_seconds` and `kueue_admission_attempts_total` are the primary signals for loop health (see [metrics](metrics.md)). A climbing p99 with stable attempt count means per-attempt cost is rising (flavor groups grew, TAS domains grew, cohort deepened). A climbing attempt count with stable duration means demand is rising; tune queue strategy or split CQs.

## Related pages

- [architecture](architecture.md) — where the cache and queue live.
- [metrics](metrics.md) — scheduling-loop instrumentation.
- [topology-aware-scheduling](topology-aware-scheduling.md) — main source of scale work.
- [visibility-api](visibility-api.md) — snapshot cost.
- [testing-performance](testing-performance.md) — how to run the scheduler perf benchmarks that substantiate the claims on this page.
- [multikueue](multikueue.md) — the manager→worker leg, whose clients are throttled separately.

[^pr-14442]: [PR #14442](https://github.com/kubernetes-sigs/kueue/pull/14442)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md)
[^pr-16463]: [PR #16463](https://github.com/kubernetes-sigs/kueue/pull/16463)
[^test-performance-scheduler-runner-generator-generator.go]: [`test/performance/scheduler/runner/generator/generator.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler/runner/generator/generator.go)
[^cmd-kueue-app-server.go-L891]: [`cmd/kueue/app/server.go#L891`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L891)
[^pkg-config-validation.go-L528]: [`pkg/config/validation.go#L528`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/config/validation.go#L528)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
