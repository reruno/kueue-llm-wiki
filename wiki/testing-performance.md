---
type: Guide
title: Performance tests
description: "Kueue has scheduler-focused performance benchmarks under `test/performance/scheduler/`. They measure admission-loop throughput, not correctness, and are driven by a generator/runner that replays synthetic Workload traffic against a minimal Kueue controller. This page covers how to run them locally and which make targets wrap them."
tags: [developer-workflow]
sources:
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/make/test.mk
  - id: test-performance-scheduler
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler
  - id: hack-testing-performance-test.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/testing/performance-test.sh
  - id: hack-testing-compare-performance.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/testing/compare-performance.sh
  - id: pr-16652
    resource: https://github.com/kubernetes-sigs/kueue/pull/16652
  - id: pr-16923
    resource: https://github.com/kubernetes-sigs/kueue/pull/16923
  - id: pr-17158
    resource: https://github.com/kubernetes-sigs/kueue/pull/17158
  - id: pr-16463
    resource: https://github.com/kubernetes-sigs/kueue/pull/16463
  - id: test-performance-multikueue-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/multikueue/README.md
  - id: test-performance-multikueue-configs-baseline-expectations.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/multikueue/configs/baseline/expectations.yaml
  - id: test-performance-scheduler-configs-large-scale-generator.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler/configs/large-scale/generator.yaml
  - id: issue-12156
    resource: https://github.com/kubernetes-sigs/kueue/issues/12156
  - id: issue-15637
    resource: https://github.com/kubernetes-sigs/kueue/issues/15637
generated: { by: kueue-llm-wiki/agent, at: "2026-10-28T00:00:00Z" }
---

# Performance tests

## What exists

Under `test/performance/`:

```
test/performance/
├── scheduler/
│   ├── checker/         # assertions over a run's summary/cmd-stats
│   ├── configs/
│   │   ├── baseline/    # default generator + range spec
│   │   ├── large-scale/ # 10 cohorts x 100 CQs, 50,000 single-pod workloads
│   │   ├── tas/         # TAS generator + range spec
│   │   └── tas-dra/     # same topology/workloads as tas/, every pod also claims DRA devices
│   ├── minimalkueue/    # a stripped-down controller binary used as the runner target
│   └── runner/          # drives the scenario, collects metrics
└── e2e/                 # (separate; exercises perf in a Kind cluster)
```

Two binaries are built from this tree by `hack/make/test.mk` (formerly `Makefile-test.mk`, split up in #14127):

- `bin/performance-scheduler-runner` — the scenario driver (`make performance-scheduler-runner`).
- `bin/minimalkueue` — a reduced Kueue that the runner targets (`make minimalkueue`).

## Make targets

### Scheduler perf (baseline config)

```shell
make run-performance-scheduler          # runs the scenario, writes results under $ARTIFACTS/run-performance-scheduler/
make test-performance-scheduler-once    # run + validate against configs/baseline/rangespec.yaml
make test-performance-scheduler         # same, but wrapped by hack/testing/performance-test.sh with retries (PERFORMANCE_RETRY_COUNT, default 2)
make run-performance-scheduler-in-cluster   # variant used inside a cluster: no minimalkueue, higher QPS/burst, 15m timeout
```

Controls (`hack/make/test.mk`):

- `SCALABILITY_GENERATOR_CONFIG` (default `test/performance/scheduler/configs/baseline/generator.yaml`).
- `SCALABILITY_CPU_PROFILE` — set (truthy) to enable CPU profiling (`--withCPUProfile=true`).
- `SCALABILITY_MEM_PROFILE` — same for memory.
- `SCALABILITY_SCRAPE_URL` — point scraping at a specific metrics URL.
- `SCALABILITY_SCRAPE_INTERVAL` (default `5s`).
- `NO_SCALABILITY_KUEUE_LOGS` — unset by default; when set, suppresses `--withLogs --logToFile` flags.
- `NO_SCALABILITY_SCRAPE` — same, suppresses metrics scraping.
- `PERFORMANCE_RETRY_COUNT` (default `2`) — retries for the wrapped perf test.

### Scheduler perf with TAS

```shell
make run-tas-performance-scheduler
make test-tas-performance-scheduler-once
make test-tas-performance-scheduler
make run-tas-performance-scheduler-in-cluster
```

Controls:

- `SCALABILITY_TAS_GENERATOR_CONFIG` (default `test/performance/scheduler/configs/tas/generator.yaml`).
- `SCALABILITY_TAS_RANGE_FILE` (default `test/performance/scheduler/configs/tas/rangespec.yaml`).

TAS runs pass `--enableTAS=true` and a 20-min or 25-min timeout depending on mode.

### Scheduler perf with TAS + DRA

```shell
make run-tas-dra-performance-scheduler
make test-tas-dra-performance-scheduler-once
make test-tas-dra-performance-scheduler
```

Controls: `SCALABILITY_TAS_DRA_GENERATOR_CONFIG`, `SCALABILITY_TAS_DRA_RANGE_FILE` (defaults under `configs/tas-dra/`). Runs pass `--enableTAS=true --enableDRA=true` with a 20-min timeout. The generator uses the same 640-node topology and 15,000 workloads as `configs/tas`, so the two runs compare directly. Each node publishes 8 devices; small and medium pods claim 1 and large pods 2. Device quota is twice the CPU quota, so CPU stays the binding quota. There is no kube-scheduler, so devices are never allocated: the run measures the cost of the per-node **device feasibility check** in each scheduling cycle, not device contention. Devices carry no attributes, so each is cheaper to evaluate than a real GPU with attribute selectors.

The `rangespec.yaml` thresholds were set from **10 CI runs**: wall time and per-class average time-to-admission use mean + 20%, rounded up to 1000 ms (for example `maxWallMs: 436_000`; `small-required-rack` 288 s); ClusterQueue minimum usage uses mean − 7% (`cq: 49.7`%)[^pr-16652] (fixes [#16352](https://github.com/kubernetes-sigs/kueue/issues/16352)). The same method (mean ± a margin from repeated CI runs, with mean/stddev/CV recorded as comments) is the pattern to follow when adjusting any rangespec.

### Large-scale config

`run-large-scale-performance-scheduler` / `test-large-scale-performance-scheduler[-once]` (and an `-in-cluster` variant with `--qps=1000 --burst=2000`) use `configs/large-scale`: 10 cohorts × 100 ClusterQueues = 1,000 CQs, with 50 single-pod Workloads per queue (50,000 total) and a 30-min timeout[^hack-make-test.mk][^test-performance-scheduler-configs-large-scale-generator.yaml].

### MultiKueue throughput floor

The MultiKueue performance periodic (`periodic-kueue-test-multikueue-perf-main`, tool under `test/performance/multikueue/`) checks `minThroughputPerSecond: 35` in `configs/baseline/expectations.yaml`, about 22% below the slowest CI attempt (CI measured 44-47 workloads/s). A lint-enablement PR (#15982) had silently reverted this calibration to the 75 workloads/s floor measured on a laptop, which no CI run reaches; pr-17158 restored it (backport pr-17217). Replaying the restored checker on saved runs showed the floor catches a real regression from #16235 (29-34 workloads/s), addressed by pr-17157[^pr-17158][^test-performance-multikueue-README.md]. Lesson: thresholds must be calibrated on CI hardware, and the README records the calibration so a later diff can be checked against it.

### More knobs in the scheduler performance generator

pr-16463 (main; backports pr-17218, pr-17231) lets scheduler perf configs describe nested Cohorts, ClusterQueue lending limits, delayed (staged) Workload submission, runner QPS/burst and Workload concurrency, and scheduled CPU profiles; `SCALABILITY_EXTRA_ARGS` given on the command line no longer drops the profiling and logging arguments. It was added for the preemption candidate-ordering experiment behind `ClassicalPreemptionCandidateOrderCache`[^pr-16463].

## CI

The unit tests of the performance tooling itself (for example the MultiKueue performance tool) now run in the regular unit-test shards, with race detection, JUnit and coverage. They no longer run as a separate race-test step in `make verify`[^pr-16923]. Presubmits: `pull-kueue-test-scheduling-perf-main` and `pull-kueue-test-tas-scheduling-perf-main`[^issue-12156][^issue-15637]. The make targets above are what contributors invoke locally; corresponding Prow jobs wrap them.

## Comparing runs

`hack/testing/compare-performance.sh` compares two runs' output directories to surface regressions. Pair it with CPU/memory profiles written to `$ARTIFACTS/run-*-scheduler/` when profiling is enabled.

## What to watch

Primary signals (emitted by the running Kueue controller and collected by the runner via Prometheus scrape):

- `kueue_admission_attempt_duration_seconds` — scheduling loop latency.
- `kueue_admission_attempts_total` — attempt rate.

See [metrics](metrics.md) for the full surface and [performance-and-scale](performance-and-scale.md) for what rising numbers mean in each regime.

## When to run these

You generally don't, during a feature PR. Reach for the perf targets when:

- A change touches the hot path: `pkg/cache/`, `pkg/scheduler/`, cohort-hierarchy walks, TAS per-domain accounting.
- A reviewer asks for a before/after on a specific generator config.
- You are investigating a regression reported against a release.

For all other work, the normal integration and e2e tiers are sufficient.

## Related pages

- [performance-and-scale](performance-and-scale.md) — what the perf benchmarks are designed to prove out, and where the hotspots live.
- [metrics](metrics.md) — the instrumentation these benchmarks read.
- [topology-aware-scheduling](topology-aware-scheduling.md) — subject of the TAS-specific perf config.
- [architecture](architecture.md) — the cache and queue whose cost these benchmarks measure.
- [testing](testing.md) — the developer-workflow landing page.

[^pr-16652]: [PR #16652](https://github.com/kubernetes-sigs/kueue/pull/16652)
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/make/test.mk)
[^test-performance-scheduler-configs-large-scale-generator.yaml]: [`test/performance/scheduler/configs/large-scale/generator.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler/configs/large-scale/generator.yaml)
[^pr-17158]: [PR #17158](https://github.com/kubernetes-sigs/kueue/pull/17158)
[^test-performance-multikueue-README.md]: [`test/performance/multikueue/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/multikueue/README.md)
[^pr-16463]: [PR #16463](https://github.com/kubernetes-sigs/kueue/pull/16463)
[^pr-16923]: [PR #16923](https://github.com/kubernetes-sigs/kueue/pull/16923)
[^issue-12156]: [issue #12156](https://github.com/kubernetes-sigs/kueue/issues/12156)
[^issue-15637]: [issue #15637](https://github.com/kubernetes-sigs/kueue/issues/15637)
