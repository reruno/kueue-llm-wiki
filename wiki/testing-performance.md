---
type: Guide
title: Performance tests
description: "Kueue has scheduler-focused performance benchmarks under `test/performance/scheduler/`. They measure admission-loop throughput, not correctness, and are driven by a generator/runner that replays synthetic Workload traffic against a minimal Kueue controller. This page covers how to run them locally and which make targets wrap them."
tags: [developer-workflow]
sources:
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/test.mk
  - id: test-performance-scheduler
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler
  - id: hack-testing-performance-test.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/testing/performance-test.sh
  - id: hack-testing-compare-performance.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/testing/compare-performance.sh#L21-L79
  - id: runner-main.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/runner/main.go#L64-L85
  - id: minimalkueue-main.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/minimalkueue/main.go#L209-L216
  - id: generator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/runner/generator/generator.go#L59-L87
  - id: test-performance-scheduler-configs-tas-rangespec.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/configs/tas/rangespec.yaml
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
  - id: pr-19119
    resource: https://github.com/kubernetes-sigs/kueue/pull/19119
  - id: pr-20259
    resource: https://github.com/kubernetes-sigs/kueue/pull/20259
  - id: pr-19634
    resource: https://github.com/kubernetes-sigs/kueue/pull/19634
  - id: pr-21399
    resource: https://github.com/kubernetes-sigs/kueue/pull/21399
  - id: hack-make-test.mk-L879
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/test.mk#L879-L889
  - id: minimalkueue-main.go-L230
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/test/performance/scheduler/minimalkueue/main.go#L230-L253
  - id: minimalkueue-main.go-L110
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/test/performance/scheduler/minimalkueue/main.go#L110-L117
  - id: test-performance-scheduler-README.md-L232
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/test/performance/scheduler/README.md#L232-L246
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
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
│   │   ├── afs/         # Admission Fair Sharing: 2 cohorts x 10 CQs x 10 LocalQueues
│   │   ├── large-scale/ # 10 cohorts x 100 CQs, 50,000 single-pod workloads
│   │   ├── tas/         # TAS generator + range spec
│   │   ├── tas-dra/     # same topology/workloads as tas/, every pod also claims DRA devices
│   │   └── tas-dra-attributes/ # same as tas-dra/, devices with attributes and an attribute selector
│   ├── minimalkueue/    # a stripped-down controller binary used as the runner target
│   └── runner/          # controller, generator, recorder, scraper, stats
├── multikueue/          # MultiKueue throughput tool: checker/, config/, configs/baseline/, report/
├── framework/           # shared controllers for the performance tools
└── e2e/                 # (separate; job and pod-group manifests for perf runs in a cluster)
```

Three binaries are built from this tree by `hack/make/test.mk` (formerly `Makefile-test.mk`, split up in #14127; see [build-system](build-system.md)):

- `bin/performance-scheduler-runner` — the scenario driver (`make performance-scheduler-runner`).
- `bin/minimalkueue` — a reduced Kueue that the runner targets (`make minimalkueue`).
- `bin/performance-multikueue` — the MultiKueue throughput tool (`make performance-multikueue-runner`).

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
- `SCALABILITY_SCRAPE_URL` — point scraping at a specific metrics URL. The runner ignores it when it starts minimalkueue, and scrapes the metrics port of minimalkueue instead[^runner-main.go].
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

Controls: `SCALABILITY_TAS_DRA_GENERATOR_CONFIG`, `SCALABILITY_TAS_DRA_RANGE_FILE` (defaults under `configs/tas-dra/`). Runs pass `--enableTAS=true --enableDRA=true` with a 20-min timeout. The generator uses the same 640-node topology and 15,000 workloads as `configs/tas`, so the two runs compare directly. Each node publishes 8 devices; small and medium pods claim 1 and large pods 2. Device quota is twice the CPU quota, so CPU stays the binding quota. The run mainly measures the cost of the per-node **device feasibility check** in each scheduling cycle. There is no kube-scheduler, so no claim is allocated. **Correction (2026-12-09):** this page said that devices are therefore never consumed. Since [PR #19634](https://github.com/kubernetes-sigs/kueue/pull/19634), Kueue holds the devices of admitted Workloads whose Pods are not bound, so held devices can limit later admissions in this run[^pr-19634][^pr-20259]. Devices carry no attributes, so each is cheaper to evaluate than a real GPU with attribute selectors.

### TAS + DRA with device attributes

`run-tas-dra-attributes-performance-scheduler` and `test-tas-dra-attributes-performance-scheduler[-once]` use `configs/tas-dra-attributes`: the `tas-dra` scenario, but each device carries string and version attributes, and the DeviceClass selector reads an attribute as well as the driver. Compare it with `tas-dra` to see the cost of attributes and selectors. Controls: `SCALABILITY_TAS_DRA_ATTRIBUTES_GENERATOR_CONFIG`, `SCALABILITY_TAS_DRA_ATTRIBUTES_RANGE_FILE`. No CI job runs it yet, so its thresholds are loose[^pr-20259][^hack-make-test.mk].

### Admission Fair Sharing

`run-afs-performance-scheduler` and `test-afs-performance-scheduler[-once]` use `configs/afs` with `--enableAdmissionFairSharing=true` and a 20-min timeout. The generator has 2 Cohorts of 10 ClusterQueues, each with 10 LocalQueues and `admissionMode: UsageBasedAdmissionFairSharing`. Two generator fields make this possible: `localQueuesCount` (Workloads go to the LocalQueues round-robin) and `admissionMode`. The runner gives the flag to minimalkueue. Minimalkueue then sets an AFS configuration with a 10 s sampling interval and a 1 m half-life[^runner-main.go][^minimalkueue-main.go]. Every LocalQueue gets the same Workload mix, so the run measures the scheduling cost of AFS, not fairness between tenants. The thresholds in `configs/afs/rangespec.yaml` were placeholders when the config was added, so the run checks only that it finishes[^pr-19119][^hack-make-test.mk]. See [admission-fair-sharing](admission-fair-sharing.md).

The thresholds in `configs/tas/rangespec.yaml` come from **10 CI runs**: wall time and per-class average time-to-admission use mean + 20%, rounded up to 1000 ms; ClusterQueue minimum usage uses mean − 7%. PR #16652 first set these values (`maxWallMs: 436_000`, `small-required-rack` 288 s, `cq: 49.7`%)[^pr-16652] (fixes [#16352](https://github.com/kubernetes-sigs/kueue/issues/16352)). On main, the values are `maxWallMs: 482_000`, `small-required-rack` 297 s and `cq: 57.0`%. The file says that the `cq` value is lower because of flakes[^test-performance-scheduler-configs-tas-rangespec.yaml]. The same method (mean ± a margin from repeated CI runs, with mean/stddev/CV recorded as comments) is the pattern to follow when adjusting any rangespec.

### Fair Sharing and `FairSharingRefill`

The scheduler harness can run with Fair Sharing. PR #21399 added these make variables (part of issue #21055)[^pr-21399][^hack-make-test.mk-L879]:

| Variable | Flag | Effect |
|---|---|---|
| `SCALABILITY_ENABLE_FAIR_SHARING` | `--enableFairSharing` | Minimalkueue sets the `fairSharing` configuration with both preemption strategies (`LessThanOrEqualToFinalShare`, `LessThanInitialShare`). |
| `SCALABILITY_ENABLE_FAIR_SHARING_REFILL` | `--enableFairSharingRefill` | Turns on the `FairSharingRefill` gate (Alpha, off since 0.20). Needs `--enableFairSharing`. |
| `SCALABILITY_REFILL_BUDGET` | `--refillBudget=<n>` | Sets the refill budget of each cycle through `scheduler.WithRefillBudget`. It is a test option, not a configuration field. `-1` (default) keeps the scheduler default. A non-negative value needs `--enableFairSharingRefill`. `0` runs the refill path but pulls in no Workload. |

With Fair Sharing on, minimalkueue always sets the `FairSharingRefill` gate to the value of `--enableFairSharingRefill`. Thus a run without refill stays a baseline also when the gate default changes[^minimalkueue-main.go-L230]. Minimalkueue and the runner exit with an error for a refill flag without Fair Sharing, or for a budget below `-1`[^minimalkueue-main.go-L110]. The variables are `ifdef` checks, so any non-empty value, also `0`, turns them on. They apply to the targets that start minimalkueue. The `*-in-cluster` and MultiKueue targets ignore them. The thresholds in `rangespec.yaml` were measured without Fair Sharing[^test-performance-scheduler-README.md-L232]. See [fair-sharing](fair-sharing.md).

### Large-scale config

`run-large-scale-performance-scheduler` / `test-large-scale-performance-scheduler[-once]` (and an `-in-cluster` variant with `--qps=1000 --burst=2000`) use `configs/large-scale`: 10 cohorts × 100 ClusterQueues = 1,000 CQs, with 50 single-pod Workloads per queue (50,000 total) and a 30-min timeout[^hack-make-test.mk][^test-performance-scheduler-configs-large-scale-generator.yaml].

### MultiKueue throughput floor

Targets: `run-performance-multikueue`, `test-performance-multikueue-once` (unit tests of the tool, the run, then the checker against `configs/baseline/expectations.yaml`) and `test-performance-multikueue` (with retries). Controls: `MULTIKUEUE_PERFORMANCE_CONFIG`, `MULTIKUEUE_PERFORMANCE_EXPECTATIONS`, `MULTIKUEUE_PERFORMANCE_ARGS`[^hack-make-test.mk].


The MultiKueue performance periodic (`periodic-kueue-test-multikueue-perf-main`, tool under `test/performance/multikueue/`) checks `minThroughputPerSecond: 35` in `configs/baseline/expectations.yaml`, about 22% below the slowest CI attempt (CI measured 44-47 workloads/s). A lint-enablement PR (#15982) had silently reverted this calibration to the 75 workloads/s floor measured on a laptop, which no CI run reaches; pr-17158 restored it (backport pr-17217). Replaying the restored checker on saved runs showed the floor catches a real regression from #16235 (29-34 workloads/s), addressed by pr-17157[^pr-17158][^test-performance-multikueue-README.md]. Lesson: thresholds must be calibrated on CI hardware, and the README records the calibration so a later diff can be checked against it.

### More knobs in the scheduler performance generator

pr-16463 (main; backports pr-17218, pr-17231) lets scheduler perf configs describe nested Cohorts (`children`), ClusterQueue lending limits (`lendingLimit`) and delayed (staged) Workload submission (`initialDelayMs`). It also adds runner flags for QPS/burst, Workload concurrency and scheduled CPU profiles[^generator.go][^runner-main.go]; `SCALABILITY_EXTRA_ARGS` given on the command line no longer drops the profiling and logging arguments. It was added for the preemption candidate-ordering experiment behind `ClassicalPreemptionCandidateOrderCache`[^pr-16463].

## CI

The unit tests of the performance tooling itself (for example the MultiKueue performance tool) now run in the regular unit-test shards, with race detection, JUnit and coverage. They no longer run as a separate race-test step in `make verify`[^pr-16923]. Presubmits: `pull-kueue-test-scheduling-perf-main` and `pull-kueue-test-tas-scheduling-perf-main`[^issue-12156][^issue-15637]. The make targets above are what contributors invoke locally; corresponding Prow jobs wrap them.

## Comparing runs

`hack/testing/compare-performance.sh <rev1> <rev2> [num-iterations [summary-dir]]` compares two Git revisions. It needs a clean Git tree. For each iteration (default 5), it checks out each revision, runs `make run-performance-scheduler`, and appends the values to the summary directory. The stats go to `perf_stats.yaml`. Because of a typo in the script, the summary goes to a file with the name `perf_stats.yaml}`[^hack-testing-compare-performance.sh]. Pair it with CPU/memory profiles written to `$ARTIFACTS/run-*-scheduler/` when profiling is enabled.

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
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/test.mk)
[^test-performance-scheduler-configs-large-scale-generator.yaml]: [`test/performance/scheduler/configs/large-scale/generator.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/scheduler/configs/large-scale/generator.yaml)
[^pr-17158]: [PR #17158](https://github.com/kubernetes-sigs/kueue/pull/17158)
[^test-performance-multikueue-README.md]: [`test/performance/multikueue/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/performance/multikueue/README.md)
[^pr-16463]: [PR #16463](https://github.com/kubernetes-sigs/kueue/pull/16463)
[^pr-16923]: [PR #16923](https://github.com/kubernetes-sigs/kueue/pull/16923)
[^issue-12156]: [issue #12156](https://github.com/kubernetes-sigs/kueue/issues/12156)
[^issue-15637]: [issue #15637](https://github.com/kubernetes-sigs/kueue/issues/15637)
[^pr-19119]: [PR #19119](https://github.com/kubernetes-sigs/kueue/pull/19119)
[^pr-20259]: [PR #20259](https://github.com/kubernetes-sigs/kueue/pull/20259)
[^pr-19634]: [PR #19634](https://github.com/kubernetes-sigs/kueue/pull/19634)
[^pr-21399]: [PR #21399](https://github.com/kubernetes-sigs/kueue/pull/21399)
[^hack-make-test.mk-L879]: [`hack/make/test.mk` L879-L889](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/test.mk#L879-L889)
[^minimalkueue-main.go-L230]: [`test/performance/scheduler/minimalkueue/main.go` L230-L253](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/test/performance/scheduler/minimalkueue/main.go#L230-L253)
[^minimalkueue-main.go-L110]: [`test/performance/scheduler/minimalkueue/main.go` L110-L117](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/test/performance/scheduler/minimalkueue/main.go#L110-L117)
[^test-performance-scheduler-README.md-L232]: [`test/performance/scheduler/README.md` L232-L246](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/test/performance/scheduler/README.md#L232-L246)
[^hack-testing-compare-performance.sh]: [`hack/testing/compare-performance.sh`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/testing/compare-performance.sh#L21-L79)
[^runner-main.go]: [`test/performance/scheduler/runner/main.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/runner/main.go#L64-L85)
[^minimalkueue-main.go]: [`test/performance/scheduler/minimalkueue/main.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/minimalkueue/main.go#L209-L216)
[^generator.go]: [`test/performance/scheduler/runner/generator/generator.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/runner/generator/generator.go#L59-L87)
[^test-performance-scheduler-configs-tas-rangespec.yaml]: [`test/performance/scheduler/configs/tas/rangespec.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/performance/scheduler/configs/tas/rangespec.yaml#L13-L34)
