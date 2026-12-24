---
type: Guide
title: Testing
description: "How to run, focus, and debug Kueue's three test tiers (unit, integration, e2e) on a local dev machine, which make targets and env vars each tier honors, how CI exercises them, and where to look when a test goes flaky. Entry point for the developer-workflow section."
tags: [developer-workflow]
sources:
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/make/test.mk
  - id: OWNERS_ALIASES
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/OWNERS_ALIASES
  - id: hack-tools-go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/tools/go.mod
  - id: pr-19455
    resource: https://github.com/kubernetes-sigs/kueue/pull/19455
  - id: pr-19556
    resource: https://github.com/kubernetes-sigs/kueue/pull/19556
  - id: pr-21111
    resource: https://github.com/kubernetes-sigs/kueue/pull/21111
  - id: hack-testing
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/testing
  - id: site-content-en-community-contribution_guidelines-testing.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/testing.md
  - id: test-util-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/util/constants.go
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: issue-9952
    resource: https://github.com/kubernetes-sigs/kueue/issues/9952
  - id: issue-9954
    resource: https://github.com/kubernetes-sigs/kueue/issues/9954
  - id: issue-3044
    resource: https://github.com/kubernetes-sigs/kueue/issues/3044
  - id: issue-6525
    resource: https://github.com/kubernetes-sigs/kueue/issues/6525
  - id: issue-10200
    resource: https://github.com/kubernetes-sigs/kueue/issues/10200
  - id: pr-2415
    resource: https://github.com/kubernetes-sigs/kueue/pull/2415
  - id: pr-5414
    resource: https://github.com/kubernetes-sigs/kueue/pull/5414
  - id: pr-6906
    resource: https://github.com/kubernetes-sigs/kueue/pull/6906
  - id: pr-16723
    resource: https://github.com/kubernetes-sigs/kueue/pull/16723
  - id: pr-16481
    resource: https://github.com/kubernetes-sigs/kueue/pull/16481
  - id: pr-16781
    resource: https://github.com/kubernetes-sigs/kueue/pull/16781
  - id: pr-16791
    resource: https://github.com/kubernetes-sigs/kueue/pull/16791
  - id: pr-16823
    resource: https://github.com/kubernetes-sigs/kueue/pull/16823
  - id: pr-16996
    resource: https://github.com/kubernetes-sigs/kueue/pull/16996
  - id: pr-16923
    resource: https://github.com/kubernetes-sigs/kueue/pull/16923
  - id: pr-17136
    resource: https://github.com/kubernetes-sigs/kueue/pull/17136
  - id: pr-17163
    resource: https://github.com/kubernetes-sigs/kueue/pull/17163
  - id: pr-17206
    resource: https://github.com/kubernetes-sigs/kueue/pull/17206
  - id: pr-17391
    resource: https://github.com/kubernetes-sigs/kueue/pull/17391
  - id: pr-17283
    resource: https://github.com/kubernetes-sigs/kueue/pull/17283
  - id: pr-17304
    resource: https://github.com/kubernetes-sigs/kueue/pull/17304
  - id: pr-17352
    resource: https://github.com/kubernetes-sigs/kueue/pull/17352
  - id: pr-17431
    resource: https://github.com/kubernetes-sigs/kueue/pull/17431
  - id: pr-17477
    resource: https://github.com/kubernetes-sigs/kueue/pull/17477
  - id: pr-17487
    resource: https://github.com/kubernetes-sigs/kueue/pull/17487
  - id: pr-17377
    resource: https://github.com/kubernetes-sigs/kueue/pull/17377
  - id: pr-17148
    resource: https://github.com/kubernetes-sigs/kueue/pull/17148
  - id: hack-make-verify.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/verify.mk
  - id: hack-make-failure-summary.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/make-failure-summary.sh
  - id: site-content-en-community-contribution_guidelines-writing_tests.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/writing_tests.md
  - id: pr-17882
    resource: https://github.com/kubernetes-sigs/kueue/pull/17882
  - id: pr-17822
    resource: https://github.com/kubernetes-sigs/kueue/pull/17822
  - id: pr-17807
    resource: https://github.com/kubernetes-sigs/kueue/pull/17807
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: pr-17602
    resource: https://github.com/kubernetes-sigs/kueue/pull/17602
  - id: pr-17634
    resource: https://github.com/kubernetes-sigs/kueue/pull/17634
  - id: pr-17847
    resource: https://github.com/kubernetes-sigs/kueue/pull/17847
  - id: pr-16893
    resource: https://github.com/kubernetes-sigs/kueue/pull/16893
  - id: pr-17062
    resource: https://github.com/kubernetes-sigs/kueue/pull/17062
  - id: pr-17629
    resource: https://github.com/kubernetes-sigs/kueue/pull/17629
  - id: pr-17734
    resource: https://github.com/kubernetes-sigs/kueue/pull/17734
  - id: pr-17585
    resource: https://github.com/kubernetes-sigs/kueue/pull/17585
  - id: pr-17645
    resource: https://github.com/kubernetes-sigs/kueue/pull/17645
  - id: pr-17771
    resource: https://github.com/kubernetes-sigs/kueue/pull/17771
  - id: pr-17760
    resource: https://github.com/kubernetes-sigs/kueue/pull/17760
  - id: pr-17854
    resource: https://github.com/kubernetes-sigs/kueue/pull/17854
  - id: test-util-behavioral-queues.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/util/behavioral/queues.go
  - id: test-util-behavioral-integration-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/util/behavioral/integration/workload.go
  - id: pr-18311
    resource: https://github.com/kubernetes-sigs/kueue/pull/18311
  - id: pr-18384
    resource: https://github.com/kubernetes-sigs/kueue/pull/18384
  - id: pr-18567
    resource: https://github.com/kubernetes-sigs/kueue/pull/18567
  - id: pr-18660
    resource: https://github.com/kubernetes-sigs/kueue/pull/18660
  - id: pr-18545
    resource: https://github.com/kubernetes-sigs/kueue/pull/18545
  - id: pr-18707
    resource: https://github.com/kubernetes-sigs/kueue/pull/18707
  - id: pr-18308
    resource: https://github.com/kubernetes-sigs/kueue/pull/18308
  - id: pr-16626
    resource: https://github.com/kubernetes-sigs/kueue/pull/16626
  - id: pr-18069
    resource: https://github.com/kubernetes-sigs/kueue/pull/18069
  - id: pr-17694
    resource: https://github.com/kubernetes-sigs/kueue/pull/17694
  - id: pr-20500
    resource: https://github.com/kubernetes-sigs/kueue/pull/20500
  - id: hack-tools-ruleguard-rules.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/tools/ruleguard/rules.go
  - id: test-integration-singlecluster-controller-jobs-job-job_controller_partial_preemption_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/test/integration/singlecluster/controller/jobs/job/job_controller_partial_preemption_test.go
  - id: test-integration-singlecluster-controller-jobs-sparkapplication-sparkapplication_controller_partial_scaleup_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/test/integration/singlecluster/controller/jobs/sparkapplication/sparkapplication_controller_partial_scaleup_test.go
  - id: pr-21401
    resource: https://github.com/kubernetes-sigs/kueue/pull/21401
  - id: pr-21338
    resource: https://github.com/kubernetes-sigs/kueue/pull/21338
  - id: coding_guidelines.md-L326
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/site/content/en/community/contribution_guidelines/coding_guidelines.md#L326-L342
  - id: .golangci.yaml-L113
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/.golangci.yaml#L113-L124
  - id: Makefile-L148
    resource: https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/Makefile#L148-L156
  - id: pr-21370
    resource: https://github.com/kubernetes-sigs/kueue/pull/21370
  - id: pr-21402
    resource: https://github.com/kubernetes-sigs/kueue/pull/21402
  - id: hack-tools-ruleguard-rules.go-head
    resource: https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/hack/tools/ruleguard/rules.go#L31-L130
  - id: coding_guidelines.md-L350
    resource: https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/site/content/en/community/contribution_guidelines/coding_guidelines.md#L350-L353
  - id: writing_tests.md-L61
    resource: https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/site/content/en/community/contribution_guidelines/writing_tests.md#L61-L67
generated: { by: kueue-llm-wiki/claude, at: "2026-12-24T09:38:52Z" }
x-code-commit: "e79c27d20973ccf21853e6f220e5789a8e42dab4"
---

# Testing

## The test pyramid

Kueue has three tiers. The make targets of each tier are in `hack/make/test.mk`. The top-level `Makefile` includes it together with `hack/make/deps.mk`, `hack/make/verify.mk` and one fragment for an experimental component, `hack/make/kueue-priority-booster.mk`[^Makefile-L148]. PR #21370 removed the `hack/make/kueue-populator.mk` fragment, because the kueue-populator moved to kueue-addons[^pr-21370]. The old `Makefile-test.mk` and `Makefile-deps.mk` files no longer exist (#14127). [build-system](build-system.md) describes all make targets and the tool pins.

| Tier | What it exercises | Runtime | Where |
|---|---|---|---|
| **Unit** | Pure Go packages. No API server. `-race` by default. | Seconds | `make test`, `go test ./pkg/...` |
| **Integration** | Controllers + webhooks against a controller-runtime `envtest` (etcd + kube-apiserver binaries, no kubelet, no kube-scheduler). Ginkgo suites. | Minutes | `make test-integration`, `make test-multikueue-integration` |
| **E2E** | A real (Kind-based) cluster with Kueue installed, plus whichever external operators the suite needs (JobSet, KubeRay, Kubeflow Training, LeaderWorkerSet, AppWrapper, cert-manager, Prometheus Operator). | Tens of minutes per suite. MultiKueue e2e was ~19 min sequential / 22 min parallel at the time it was last measured ([issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200)). | `make test-e2e-baseline`, `make test-e2e-extended`, `make test-multikueue-e2e-baseline`, `make test-tas-e2e-baseline`, others below |

Three companion pages go deep on the heavier tiers:

- [testing-integration](testing-integration.md) — envtest suites, writing integration tests, label filters, flake patterns.
- [testing-e2e](testing-e2e.md) — Kind lifecycle, `E2E_MODE=dev`, the full MultiKueue invocation recipe, per-suite matrix.
- [testing-performance](testing-performance.md) — scheduler perf benchmarks and related CI jobs.

## Prerequisites

For unit + integration:

- Go toolchain matching `go.mod`.
- `make envtest` pulls the kubebuilder assets; integration targets set `KUBEBUILDER_ASSETS` automatically via `ENVTEST_K8S_VERSION` (default `1.37`, set in `hack/make/test.mk`).

For e2e (any suite):

- Docker (Kind needs it).
- Kind — `make kind` fetches the pinned version.
- `kubectl`, `yq`, `ginkgo` (plus `ginkgo-top`, `kind` and the dependency CRDs) are vendored into `./bin/` by `make setup-e2e-env`, so you do not need global installs. There is no separate `kustomize` tool: the make targets use `kubectl kustomize`[^hack-make-test.mk]. **`helm` is built only when a target needs it** (pr-17882): the `*-helm` targets, `test-e2e-sequential-extended` and its `-shard-1` (Spark operator install), `test-multikueue-e2e-extended` and its `-shard-0`, and the DRA targets (`test-e2e-dra-*`, `test-e2e-multikueue-dra`) depend on `helm` directly[^hack-make-test.mk], and `setup-e2e-env` adds it only for an `E2E_USE_HELM=true` override. The 28 e2e presubmits that never run helm skip a 35–64 s `go install` (about 60 s less per job on average). A new target that runs helm must list `helm` as a prerequisite itself.
- For `E2E_USE_HELM=true` flow, Helm is used to install Kueue instead of kustomize-rendered manifests.

## Build loop

Two image-build targets, for different purposes ([PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414)):

- `make kind-image-build` — native-arch image, loaded into the Kind cluster. This is the one you want for local e2e iteration.
- `make image-build` — multi-arch build via Docker Buildx. Parameterized by `PLATFORMS` (e.g. `PLATFORMS=linux/s390x,linux/ppc64le`). Used by release pipelines, not by local dev loops.

The standard local dev loop is:

```shell
make kind-image-build          # (re)build the controller image for Kind
E2E_MODE=dev make test-e2e-baseline  # create-or-reuse the cluster, run e2e, keep cluster running
```

See [testing-e2e](testing-e2e.md) for the full dev-mode flow including `E2E_SKIP_REINSTALL`, `E2E_SKIP_IMAGE_RELOAD`, and `E2E_ENFORCE_OPERATOR_UPDATE`.

## Running each tier

### Unit

```shell
make test                                         # all unit tests, -race, gotestsum + coverage, 11m timeout
GO_TEST_TARGET=./pkg/scheduler make test          # restrict to one package tree
go test ./pkg/webhooks                            # single package, no gotestsum
go test ./pkg/webhooks -run TestValidateClusterQueue   # regex on test name
go test ./pkg/scheduler/preemption/ -race         # explicit race detector
```

`make test` runs the packages that `hack/testing/filter-unit-test-packages.sh` selects. It leaves out packages under `test/`, except the performance-tool packages, `test/util/behavioral` and `test/manifests`. It writes these files to `$ARTIFACTS`[^hack-make-test.mk]:

- `junit.xml` and the coverage profile `cover.out`.
- `filtered.cov` and `filtered.html`: the coverage without generated code, `client-go`, mocks and test helpers. The Prow coverage lens shows them.
- `race.<pid>`: a race detector report. `GORACE=log_path=...` writes it only when a race occurs. Before, `gotestsum` dropped the report when a package failed without a failed test (issue 13290).

Other unit-test knobs:

- `UNIT_TEST_TIMEOUT` (default `11m`) and `GO_TEST_FLAGS` (default `-race`).
- `UNIT_TOTAL_SHARDS` and `UNIT_SHARD_INDEX` (0-based): `hack/testing/shard-unit-tests.sh` gives each shard a round-robin part of the packages. The `junit`, `cover` and `race` files then have a `-shard-<n>` suffix. `filtered.cov` and `filtered.html` have no suffix, so a local sharded run overwrites them[^hack-make-test.mk]. `make test-unit-coverage-merge` merges the coverage of the Prow shards.
- `make test-fuzz` runs each `Fuzz*` function with `go test -fuzz` for `FUZZTIME` (default `1000x`, a fixed iteration count until golang/go#75804 is fixed).

### Integration

```shell
make test-integration                 # full singlecluster suite
make test-multikueue-integration      # multikueue integration suite
make test-integration-baseline        # --label-filter="!slow && !redundant"
make test-integration-extended        # --label-filter="slow || redundant"
```

Knobs (all read by `hack/make/test.mk`):

- `INTEGRATION_NPROCS` (default `5`) — parallel specs within a suite. Suites still run sequentially. Each process starts its own envtest API server. The default was `4`. [PR #18069](https://github.com/kubernetes-sigs/kueue/pull/18069) raised it to `5`: five workers limit the concurrent API server starts and the OOM risk in the seven-CPU CI jobs[^pr-18069]. Set `1` to run without parallelism.
- `INTEGRATION_NPROCS_MULTIKUEUE` (default `3`) and `INTEGRATION_COMPILERS_MULTIKUEUE` (default `1`).
- `INTEGRATION_TOTAL_SHARDS` and `INTEGRATION_SHARD_INDEX` — split the singlecluster packages into shards (`hack/testing/shard-integration-tests.sh`, at most 16). CI runs them as `pull-kueue-test-integration-shard-<n>-main`.
- `INTEGRATION_TARGET` (default `./test/integration/singlecluster/...`) — narrow to a directory.
- `INTEGRATION_FILTERS` — Ginkgo `--label-filter` expression.
- `INTEGRATION_API_LOG_LEVEL` — apiserver log verbosity (`0` = off).

See [testing-integration](testing-integration.md) for the full label taxonomy and Ginkgo conventions.

### E2E

The common targets. All except `test-e2e-kueueviz` use `hack/testing/e2e-test.sh` or `hack/testing/e2e-multikueue-test.sh`. `test-e2e-kueueviz` uses `hack/testing/e2e-kueueviz-backend.sh`[^hack-make-test.mk]:

```shell
make kind-image-build          # (once per code change)

make test-e2e-baseline               # singlecluster core
make test-e2e-extended               # singlecluster job integrations (real operators)
make test-multikueue-e2e-baseline    # manager + worker Kind clusters
make test-multikueue-e2e-extended    # MultiKueue with job integrations
make test-multikueue-e2e-sequential  # disruptive MultiKueue specs
make test-tas-e2e-baseline           # topology-aware scheduling (also -extended)
make test-e2e-certmanager            # cert-manager-backed webhooks
make test-e2e-networkpolicy          # opt-in NetworkPolicies (pr-14142)
make test-e2e-sequential-baseline    # customconfigs baseline
make test-e2e-sequential-extended    # customconfigs extended
make test-e2e-dra-baseline           # DynamicResourceAllocation path (also test-e2e-dra-counter, test-e2e-dra-capacity, test-e2e-dra-tas)
make test-e2e-kueueviz               # KueueViz dashboard, see dashboard.md
```

Add `-helm` to install via Helm instead of kustomize (e.g. `make test-e2e-baseline-helm`, `make test-tas-e2e-baseline-helm`, `make test-e2e-sequential-baseline-helm`), or set `E2E_USE_HELM=true`.

Per-suite folder layout under `test/e2e/`: `singlecluster/{baseline,extended,tasapi/{baseline,extended,deepintegration},wasapi}`, `multikueue/{baseline,extended,sequential,dra}`, `dra/{whole-device,counter,capacity,tas}`, `sequential/{baseline,extended}`, `certmanager`, `networkpolicy`, `kueueviz`. See [testing-e2e](testing-e2e.md) for what each covers.

Knobs most contributors touch:

- `E2E_MODE=dev` — keep Kind cluster across runs (see [testing-e2e](testing-e2e.md)).
- `E2E_K8S_VERSION` (default `1.36`) — picks the Kind node image. Valid values live in `E2E_K8S_VERSIONS` (currently `1.35.8 1.36.4 1.37.0` in `hack/make/test.mk`; 1.34 was dropped at its EOL by pr-17807, see [release-process: Kubernetes version support](release-process.md#kubernetes-version-support)).
- `KIND_CLUSTER_NAME` (default `kind`) — set this if you do not want the suite's teardown to delete your personal default cluster.
- `IMAGE_TAG` — point at a released or staging image to skip `kind-image-build` entirely, e.g. `IMAGE_TAG=registry.k8s.io/kueue/kueue:v0.16.0`.
- `GINKGO_ARGS` — passed through to Ginkgo.

## Running a subset of tests

Four mechanisms, in order of preference.

### 1. Label filter

Preferred when the suite defines labels. Integration uses `INTEGRATION_FILTERS`; e2e uses `GINKGO_ARGS`.

```shell
# integration
INTEGRATION_FILTERS="--label-filter=controller:localqueue" make test-integration
INTEGRATION_FILTERS="--label-filter=area:core && !slow" make test-integration
INTEGRATION_FILTERS="--label-filter=feature:tas" make test-integration

# e2e singlecluster (job integrations live in the extended suite)
GINKGO_ARGS="--label-filter=feature:appwrapper" make test-e2e-extended
GINKGO_ARGS="--label-filter=feature:jobset,feature:trainjob" make test-e2e-extended

# e2e customconfigs
GINKGO_ARGS="--label-filter=feature:admissionfairsharing" make test-e2e-sequential-baseline
GINKGO_ARGS="--label-filter=feature:spark" make test-e2e-sequential-extended
```

Taxonomies come from `hack/make/test.mk`:

- Integration controllers: `controller:{workload,localqueue,clusterqueue,admissioncheck,resourceflavor,provisioning}`.
- Integration jobs: `job:{batch,pod,jobset,pytorch,tensorflow,mpi,paddle,xgboost,jax,train,ray,appwrapper,sparkapplication}`.
- Integration features: `feature:{tas,multikueue,provisioning,fairsharing,admissionfairsharing}`.
- Integration areas: `area:{core,jobs,admissionchecks,multikueue}`.
- E2E singlecluster features: baseline (`test-e2e-baseline`): `certs, deployment, job, fairsharing, kueuectl, metrics, pod, statefulset, visibility, ha`. Extended (`test-e2e-extended`): `appwrapper, capacitybuffer, jaxjob, jobset, kuberay, leaderworkerset, disaggregatedset, pytorchjob, trainjob, mpijob` (the label filter of `test-e2e-extended-shard-1` plus KubeRay). The taxonomy comment in `test.mk` lists eight of them. It does not list `capacitybuffer` and `disaggregatedset`[^hack-make-test.mk].
- E2E customconfigs features (baseline): `admissionfairsharing, certs, failurerecoverypolicy, localqueuemetrics, managejobswithoutqueuename, objectretentionpolicies, podintegrationautoenablement, reconcile, visibility, waitforpodsready`. Extended: `managejobswithoutqueuename, workloadidentifierannotations, disaggregatedset, spark`.

### 2. Ginkgo `--focus`

Regex match on spec description.

```shell
GINKGO_ARGS="--focus=Scheduler" make test-integration
GINKGO_ARGS="--focus='Creating a Pod requesting TAS'" make test-tas-e2e-baseline
```

### 3. `ginkgo.FIt` / `FDescribe`

Flip `ginkgo.It(...)` → `ginkgo.FIt(...)` (or `Describe` → `FDescribe`) on specs you want, then run the suite normally. Everything else is skipped. Don't commit the `F`.

### 4. Narrow the package

```shell
INTEGRATION_TARGET='test/integration/singlecluster/scheduler' make test-integration
GO_TEST_TARGET=./pkg/scheduler/preemption make test
```

## Verbosity

`TEST_LOG_LEVEL` (default `-3`) controls test logging uniformly across unit, integration, and e2e targets. Lower (more negative) is louder. `INTEGRATION_API_LOG_LEVEL=N` additionally controls envtest's apiserver logs (`0` = off).

```shell
TEST_LOG_LEVEL=-5 make test-integration    # more verbose
TEST_LOG_LEVEL=-1 make test                # quieter
```

## CI surface

CI is Prow. Logs and artifacts are at `https://prow.k8s.io/view/gs/kubernetes-ci-logs/...`. Job names you actually see as PR checks follow the pattern `pull-kueue-test-<tier>-<variant>[-<k8s-version>]`. Attested in the raw corpus:

| Job | Tier / suite | Source |
|---|---|---|
| `pull-kueue-test-integration-baseline-release-0-16` | Integration baseline, release-0.16 branch | [issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952) |
| `pull-kueue-test-integration-multikueue-main` | Integration multikueue, main | [issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954) |
| `periodic-kueue-test-integration-multikueue-main` | Periodic (not PR-gating) multikueue integration | [issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954) |
| `pull-kueue-test-e2e-main-1-31` | E2E singlecluster against k8s 1.31 | [issue #3044](https://github.com/kubernetes-sigs/kueue/issues/3044) |
| `pull-kueue-test-e2e-main-1-35` | E2E singlecluster against k8s 1.35 | [PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414) |
| `pull-kueue-test-e2e-multikueue-main` | E2E multikueue, main (before the baseline/extended split) | [issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525) |
| `pull-kueue-test-e2e-baseline-main-1-3x` (e.g. `-1-37`) | E2E singlecluster baseline per k8s version | issue-16115.md |
| `pull-kueue-test-e2e-extended-shard-{0,1,2}-main-1-3x` | E2E singlecluster extended shards per k8s version | issue-11940.md |
| `pull-kueue-test-e2e-multikueue-{baseline,extended,sequential}-main` | E2E MultiKueue suites | issue-11913.md, issue-12103.md, issue-10926.md |
| `pull-kueue-test-e2e-tas-baseline-main` | E2E TAS baseline | issue-11617.md |
| `pull-kueue-test-e2e-dra-baseline-main` | E2E DRA | issue-15637.md |
| `pull-kueue-test-e2e-sequential-baseline-main` / `-extended-main` | E2E customconfigs (sequential) suites | issue-10865.md, issue-11071.md |
| `pull-kueue-test-e2e-certmanager-main` | E2E cert-manager | issue-12091.md |
| `pull-kueue-test-e2e-kueueviz-main` | E2E KueueViz | issue-10175.md |
| `pull-kueue-test-e2e-upgrade-main`, `pull-kueue-test-e2e-certmanager-upgrade-main` | E2E upgrade suites (no matching make target at kueue@3bbb8cce4) | issue-12444.md, issue-11792.md |
| `pull-kueue-test-scheduling-perf-main` | Scheduler performance benchmark | issue-12156.md |
| `pull-kueue-test-tas-scheduling-perf-main` | TAS scheduler performance benchmark | issue-15637.md |

Dashboard: `https://testgrid.k8s.io/sig-scheduling` ([issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954)).

Bot commands (k8s-ci-robot) you will use on PRs:

- `/retest` — rerun all failed required jobs ([PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414)).
- `/retest-required` — same, limited to required ([PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414)).
- `/test <job-name>` — rerun a single job, e.g. `/test pull-kueue-test-e2e-main-1-35` ([PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414)).
- `/retitle <new-title>` — change the PR/issue title; commonly used on flakes to paste the full spec path for search ([issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954)).
- `/close` — close the issue/PR.

## Writing tests

### Unit

Normal `go test`. Table tests in the codebase-standard form use `utiltestingapi.MakeClusterQueue(...)` builders from `pkg/util/testing/v1beta2` and assertion helpers from `pkg/util/testing`; see e.g. the webhook tests adjusted in [PR #6906](https://github.com/kubernetes-sigs/kueue/pull/6906) for the current pattern (`testcases := []struct{...}{}` with `t.Run(tc.name, ...)`).

### Integration

Ginkgo suites under `test/integration/`. Shared fixtures live under `test/util/behavioral/` ([PR #2415](https://github.com/kubernetes-sigs/kueue/pull/2415) started the shared-helper pattern; see the layout note below). Common patterns:

- Most single-cluster integration specs do not use `ginkgo.Ordered`: each spec starts its manager with `fwk.StartManagerForSpec` (stop registered via `DeferCleanup`) and uses generated namespaces; see [testing-integration](testing-integration.md) (pr-18311, pr-18660, pr-18545, pr-18707). `ginkgo.Ordered, ginkgo.ContinueOnFailure` remains acceptable for kueuectl and MultiKueue suites that depend on earlier setup. Two single-cluster job suites on main still use it: Job partial preemption and SparkApplication partial scale-up[^test-integration-singlecluster-controller-jobs-job-job_controller_partial_preemption_test.go][^test-integration-singlecluster-controller-jobs-sparkapplication-sparkapplication_controller_partial_scaleup_test.go].
- One `ginkgo.It` per independent scenario. `ginkgo.DescribeTable` still appears in older suites, but the writing-tests guide keeps table-driven style for unit tests. The one exception is webhook and CRD validation tests: they can use `ginkgo.DescribeTable`[^writing_tests.md-L61]. CodeRabbit no longer suggests converting `It` blocks to `DescribeTable`[^pr-16481].
- `ginkgo.DeferCleanup(...)` over manual teardown.
- `gomega.Eventually(func(g gomega.Gomega) { ... }, behavioral.Timeout, behavioral.Interval).Should(gomega.Succeed())` rather than `time.Sleep`. A lint rule enforces this form: the `ruleguard` rule `asyncAssertionFunc` (run by `gocritic` in `make ci-lint`) rejects an `Eventually` or `Consistently` callback without a `g gomega.Gomega` parameter[^pr-20500][^hack-tools-ruleguard-rules.go]. The same rule file has these other rules[^hack-tools-ruleguard-rules.go-head]:
  - `mapTableTests` rejects slice-based table tests that name subtests with a field.
  - `quantityEqual` rejects `Quantity.Cmp(...) == 0` and `!= 0`.
  - `discardedContext` rejects a `context.Context` that the code discards with `_ =`.
  - `errorMatcherWithMessage` rejects `BeForbiddenError` or `BeInvalidError` together with a separate message check. Use `BeForbiddenErrorWithMessage` or `BeInvalidErrorWithMessage`.
  - `flatTableCases` rejects grouping structs in test cases (see "Unit" below).
- Builders from `pkg/util/testing` and the versioned `pkg/util/testing/v1beta2` (imported as `utiltestingapi`, e.g. `utiltestingapi.MakeClusterQueue("cq").Obj()`), plus `pkg/util/testingjobs`; assertion helpers from `test/util/behavioral` (e.g. `behavioral.ExpectAdmittedWorkloadsTotalMetric`, `behavioral.ExpectWorkloadsToBePending`, `behavioral.ExpectObjectToBeDeleted`).

**Correction (2026-10-21)**: earlier text named `test/util/util.go`, `test/util/constants.go` and the `util.` prefix. Helpers were reorganized in October 2026[^pr-16626][^pr-16781][^pr-16791][^pr-16823] (fixes [#15172](https://github.com/kubernetes-sigs/kueue/issues/15172)):

- `test/util/behavioral/`: helpers valid in **both** integration and e2e tests (constants, workloads, queues, metrics, events, objects, pods, jobs, namespaces, MultiKueue).
- `test/util/behavioral/integration/`: helpers that **simulate** kubelet or controller behaviour, valid only against envtest (for example faking Pod readiness or eviction completion).
- `test/util/behavioral/e2e/`: e2e-only helpers (clients, cluster components, images, kubelet/node control, restarts, KubeRay, metrics scraping).
- Log verification moved into the integration framework (`test/integration/framework`).
- Every Ginkgo helper calls `ginkgo.GinkgoHelper()`, so failures point at the caller. Explicit Gomega offsets were dropped[^pr-16996] (fixes [#16896](https://github.com/kubernetes-sigs/kueue/issues/16896); release-0.19 got the same change as a manual pick, [PR #17136](https://github.com/kubernetes-sigs/kueue/pull/17136)). Exception: a function that only **returns** a closure (for example the diagnostic message builder `AssertMsgForMk`) needs `GinkgoHelper()` inside the closure, not in the outer function, which has already returned when the closure runs (pr-17163, fixes issue-17138).
- **StopPolicy helpers (2026-10-23).** `test/util/behavioral/queues.go` now has a matching pair for each queue kind: `SetLocalQueueStopPolicy` / `UnsetLocalQueueStopPolicy` and `SetClusterQueueStopPolicy` / `UnsetClusterQueueStopPolicy` (`Unset` writes `nil`). Each pair shares a private `set...StopPolicy(…, *kueue.StopPolicy)` that runs a get/compare/update `Eventually` on a fresh read and returns early when the value already matches. `UnholdClusterQueue` was replaced by `SetClusterQueueStopPolicy` (pr-17634, pr-17602, fixes issue-17494). `SetLocalQueueStopPolicyWithTimeout` was removed (pr-17847, fixes issue-17819). Its long timeout was really waiting for the apiserver to accept webhook calls with a restored `caBundle`. Wait for that explicitly with the exported `e2e.WaitForWebhookDataPath` (`test/util/behavioral/e2e/components.go`: a dry-run `ResourceFlavor` create retried for `LongTimeout`), which `WaitForKueueAvailability` already calls. Do not stretch a helper's timeout to cover an unrelated readiness condition.
- **Mutate only the freshly read object inside `Eventually`.** `FinishWorkloads` built `newWL.Status.Conditions = append(w.Status.Conditions, Finished)` from the **caller's** stale copy, which dropped conditions the server had added since and modified the caller's slice. It now uses `apimeta.SetStatusCondition(&newWL.Status.Conditions, …)` on the object it just fetched (pr-16893, fixes issue-16782).
- **Prefer the purpose-built assertions.** MultiKueue KubeRay integration tests replaced hand-written Workload listing with `behavioral.ExpectNewWorkloadSlice` and `behavioral.ExpectWorkloadPodSetCount`, which check the replacement relationship rather than a raw Workload count (pr-17585, following a mimowo review comment).
- Shared helpers added or merged earlier in this window: `SetLocalQueueStopPolicy(ctx, c, lq, policy)` in `test/util/behavioral/queues.go` sets `spec.stopPolicy` to any value with the usual get/update `Eventually` retry, (pr-17391, fixes issue-16876). **Correction (2026-10-28):** this page earlier described `UnholdLocalQueue` as a wrapper. Neither `UnholdLocalQueue` nor `UnholdClusterQueue` exists at kueue@966f00d21. Use `Set…StopPolicy(…, kueue.None)` or `Unset…StopPolicy`. `DeleteAllPodsInNamespace` in `test/util/behavioral/pods.go` is now the single Pod-deletion helper, used by `DeleteNamespace` (pr-17206, fixes issue-17139). Both were backported to release-0.20/0.19. Reuse them instead of hand-written patch loops.

Timeout constants (from `test/util/behavioral/constants.go`):

| Name | Value |
|---|---|
| `TinyTimeout` | 10 ms |
| `ShortTimeout` | 1 s |
| `Timeout` | 10 s (default for `Eventually`) |
| `MediumTimeout` | 45 s (e2e: complex operations such as running Pods to completion) |
| `LongTimeout` | 90 s (e2e: Pod lifecycle including container/sandbox teardown) |
| `VeryLongTimeout` | 5 min (Kueue startup including cert propagation) |
| `ShortConsistentDuration` / `ConsistentDuration` / `LongConsistentDuration` | 100 ms / 300 ms / 2 s (for `Consistently`) |
| `ShortInterval` | 10 ms |
| `Interval` | 250 ms (default poll) |
| `LongInterval` | 1 s |

Reach for `LongTimeout` or higher when asserting on things that cross envtest boundaries slowly under CI load ([issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525)).

### E2E

Same Ginkgo + Gomega patterns, but every assertion crosses a real apiserver over the network and external operators. Timeouts used with `Eventually` are already more generous than integration defaults; bumping to `LongTimeout` is the standard flake fix ([issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525)). See [testing-e2e](testing-e2e.md) for the e2e-specific cluster lifecycle and operator installation flow.

## Community test-writing guidelines

`site/content/en/community/contribution_guidelines/writing_tests.md` (pr-16723.md, merged 2026-10-07, cherry-picked to release-0.19/0.20) is the reference reviewers and the reviewer agent skills now cite. It builds on Go Test Comments, the Google Go Style Guide and the Kubernetes testing and e2e best-practice guides.

**Common**

- Choose the **lowest test level that can prove the behaviour**. Cover relevant branches, edge cases and errors. Test **both feature-gate states** when the gate changes the result. A bug fix needs a case that **fails without the fix**.
- Build fixtures with the wrappers in `pkg/util/testing` and `pkg/util/testingjobs`, not ad-hoc helper functions or closures. Declare objects per test case, or clone a shared base per case. Extend the wrappers when needed, but keep them to constructing objects and setting fields, without complex fallback logic.
- Integration and e2e tests use Ginkgo/Gomega with the shared suite setup. Keep independent scenarios in **separate `ginkgo.It` blocks**. Table-driven style is for unit tests. Exception: webhook and CRD validation tests can use `ginkgo.DescribeTable`, because each case only checks if the API server accepts one create or update[^writing_tests.md-L61].

**Unit**

- Prefer testing complete operations (`Reconcile`, a scheduling cycle) or established logic layers. Test all exported functions; avoid testing unexported helpers directly.
- Use Go's `testing` package with plain checks and `cmp`, not assertion libraries.
- Extend an existing **map-based** table and reuse its runner. Add a runner setting rather than a separate setup, and start a new table only when setup really differs.
- Keep the case struct **flat**. Put the inputs and the expected values directly in the struct, not in nested `args`, `fields`, `want`, `req` or `resp` structs. A struct type is correct when it is one compared value or a list of steps, for example `wantEvents []Event` or `steps []switchStep`. Name the expected error `wantErr error` and compare it with `cmpopts.EquateErrors()`. An existing `wantError` field does not need a rename only for the name. PR #21401 wrote this rule in the coding guidelines (issue #20776)[^coding_guidelines.md-L326][^pr-21401]. Since PR #21402, `make ci-lint` reports a nested `args`, `fields`, `want`, `req` or `resp` struct field, or a struct type with one of these names, in a `_test.go` file. The `ruleguard` rule `flatTableCases` does this check[^pr-21402][^hack-tools-ruleguard-rules.go-head][^coding_guidelines.md-L350].
- Assert on the error details that matter (type or structure), not just a boolean "error/no error".
- Use the existing fake clocks for deadlines, and hooks or channels to coordinate concurrency. No fixed sleeps and no repeated attempts to win a race.

**Integration (envtest)**

- Let event handlers trigger the work. Do not call `Reconcile` directly.
- Use `Eventually` to retry transient errors (update conflicts) and fail on anything else.
- Start each helper that calls Ginkgo or Gomega with `ginkgo.GinkgoHelper()`, so that a failure points at the caller. Do not use the `*WithOffset` variants. Since PR #21338, a `forbidigo` rule in `.golangci.yaml` makes `make ci-lint` fail on `ExpectWithOffset`, `EventuallyWithOffset`, `ConsistentlyWithOffset` and `.WithOffset(n)` from the Gomega packages[^.golangci.yaml-L113][^pr-21338]. Before the rule, cleanups removed these calls (PR #16996, 105 calls; PR #18318, 21 calls), but a later PR added 3 again.
- Use `Consistently` only for "stays unchanged over time". To check the outcome of an operation, prefer a single assertion (for example on a counter metric), and only after all relevant asynchronous processing has finished.
- Clean up explicitly with the suite's helpers, so the test can run in a loop.

**E2E**

- Use e2e only when real components beyond envtest are needed (kubelet, kube-scheduler, kube-controller-manager, real operators such as KubeRay, JobSet or LWS). These tests catch regressions when Kubernetes or an operator changes behaviour. They are expensive and the hardest to debug, so add them only when necessary.
- Tests that change shared Kueue configuration go in a **sequential** suite.

Related maintainer hygiene seen in this window: many tests were converted to the wrappers and to declarative table cases (pr-16648, pr-16654, pr-16655, pr-16961). The performance-tool unit tests moved from `make verify` into the regular unit-test shards, and `verify-checks` now runs with `GOMAXPROCS=2` to reduce CPU contention[^pr-16923].

## Test review ownership

A `test-reviewers` alias (ekam-walia, henry3260, ivnovakov, mykysha, reruno, vladikkuzn) is requested as reviewer for `test/`, `hack/testing/`, `pkg/util/testing/`, `pkg/util/testingjobs/`, `*_test.go`, test/verification makefiles and linter configs; approval still comes from `test-approvers` (pr-18308). PR #19455 and PR #19556 later added henry3260 and ekam-walia to the alias[^OWNERS_ALIASES][^pr-19455][^pr-19556]. See [review-practices](review-practices.md#owners-files-and-aliases).

## Debugging flakes

Flakes are tracked with the `kind/flake` label ([issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952), [issue #3044](https://github.com/kubernetes-sigs/kueue/issues/3044), [issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525)). The recurring patterns:

- **10-second `Eventually` too tight.** The default `behavioral.Timeout` (formerly `util.Timeout`) is 10 s; under Prow load the sequence "Delete Sticky → Sync Cache → Finish Eviction → Reclaim Resources → Admit Next" often does not fit in 10 s ([issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952)). Usual fix: bump to `MediumTimeout`/`LongTimeout`, or add an explicit synchronization step (e.g. wait for `NotFound` before starting the next timer).
- **`Consistently` racing with deletion.** A `Consistently` that asserts a resource's state can fail with `NotFound` if the cleanup path races the assertion ([issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954)).
- **State race across parallel specs.** MultiKueue e2e runs disruptive tests sequentially for a reason; adding new specs into a parallel suite can surface order-dependent failures ([issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200)).
- **A fixed sleep before acting on controller state.** A provisioning test slept 100 ms, assuming the controller had seen the Workload as admitted, then changed the ProvisioningRequest. It now waits with `behavioral.ExpectAdmissionCheckState(..., CheckStateReady)` and then `ExpectWorkloadsToBeAdmitted` through a `managerClient` (`mgr.GetClient()`), which reads the **manager's cache**, the same view the controller acts on (pr-17062, fixes issue-17061). When the race is with a controller, synchronise on what the controller sees, not on the API server.
- **Creation-timestamp ties.** `metadata.creationTimestamp` has 1 s resolution. Two Workloads created back to back can tie, and the FIFO tie-break in `makeClassicalIterator` then returns an arbitrary order. A PodsReady test expected `prod-wl` to be admitted before `dev-wl` and flaked. Wait for the first Workload's quota reservation before creating the second (pr-17734, fixes issue-17732; seen on release-0.19).
- **Teardown order with ConcurrentAdmission.** Deleting the LocalQueue before the ClusterQueue let the controller recreate a Variant that the scheduler assumed into the CQ cache. After the LocalQueue was gone nothing reconciled the CQ again, because a Workload without quota reservation reaches its CQ only through its LocalQueue. The CQ kept `resource-in-use` and `AfterEach` timed out with `Object still exists`. Delete the **ClusterQueue first, then the LocalQueue**, as `scheduler_test.go` already does (pr-17629, fixes issue-17518).

When a test flakes in CI:

1. Open the Prow link and scroll down to the `kind-worker/pods/kueue-system_kueue-controller-manager*/manager/` logs (there are two replicas in e2e; check both).
2. Grep for the affected controller and the timestamps just before the failed `Eventually`. Each log line includes `file:line`, e.g. `core/clusterqueue_controller.go:341` ([issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952)).
3. Reproduce locally with `--until-it-fails` or `--repeat=N`:
   ```shell
   GINKGO_ARGS="--until-it-fails" make test-integration
   GINKGO_ARGS="--repeat=10" make test-e2e-baseline
   ```
4. For unit-level timing races: compile the test and run `stress` on it.
   ```shell
   go install golang.org/x/tools/cmd/stress@latest
   go test ./pkg/scheduler/preemption/ -c
   stress ./preemption.test -test.run TestPreemption
   ```
5. File a `kind/flake` issue linking the failed Prow URL and the failure message. The `/retitle` bot command is conventionally used to paste the full spec path into the title for future de-dup searches ([issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954)).

Add external CPU pressure with `stress` to reproduce CI-load patterns locally (`sudo apt install stress && /usr/bin/stress --cpu 80`), alongside the test run.

## Presubmit verification (not tests, but co-gated)

`make verify` runs the presubmit linters and generator-freshness checks. On failure:

- `make lint-fix` — auto-applies `golangci-lint` rules (including `gci` import ordering). Running `go fmt` alone is not enough because the repo uses custom `.golangci.yaml` ([PR #6906](https://github.com/kubernetes-sigs/kueue/pull/6906)).
- `make update-helm` — regenerates Helm charts after CRD changes ([PR #6906](https://github.com/kubernetes-sigs/kueue/pull/6906)).
- `make generate manifests` — regenerates CRDs and RBAC after API changes ([PR #6906](https://github.com/kubernetes-sigs/kueue/pull/6906)).

If a PR's `verify` job fails for import ordering, run `make lint-fix` locally and recommit.

**`make verify` with nested worktrees (2026-10-23).** `ci-lint` module discovery, `fmt-verify` and the shellcheck script used `find`, which descends into Git worktrees or clones under the repo, such as `.claude/worktrees/` or `.worktrees/` created by coding tools. With 18 worktrees, `ci-lint` linted 215 modules instead of 4 and hit its timeout. `fmt-verify` passed 207,189 files to gofmt, overflowed the argument limit, and under GNU Make 3.81 (macOS default, which ignores `.SHELLFLAGS`) **passed silently without checking anything**. The three checks now list files with `git -c core.quotePath=false ls-files --cached --others --exclude-standard`: tracked plus untracked non-ignored files, no nested repositories. They fail if `git ls-files` fails or matches nothing. Gitignored files are no longer checked, and `fmt-verify` now prints the gofmt diff[^pr-17645].

Other verify-workflow changes in this window:

- `gomod-verify` runs `go mod tidy` through `NETWORK_INSTALL_RETRY` (`hack/make/deps.mk`: up to 7 attempts, exponential backoff from 2 s). A single proxy stream reset (`HTTP/2 INTERNAL_ERROR`) used to fail the job[^pr-17771] (fixes [issue #17768](https://github.com/kubernetes-sigs/kueue/issues/17768)).
- `kueue-priority-booster-test` runs the booster's `helm-verify` before its unit tests, so the existing `pull-kueue-priority-booster-test-unit-main` job catches chart-rendering errors without a test-infra change[^pr-17760].
- Config API reference generation (genref) no longer loads `client-go`. `apis/config/v1beta2/defaults.go` sets the leader-election lock to the literal `"leases"` instead of importing `resourcelock`, and the test checks it still equals client-go's constant. Locally genref went from 25.5 s to 5.2 s[^pr-17854]. Keep heavy imports out of `apis/` packages that generators parse.

**Reading a failed `make verify` (2026-10).** Changes merged to main and both release branches:

- `verify-checks` runs through `hack/make-failure-summary.sh`. On failure, the `make[N]: ***` lines are repeated at the **end** of the log under `ERROR: failed make targets:`, with the exit status kept. Under `make -j`, the real failure used to sit hundreds of lines up (line 946 of 1262 in one case). Covered by the `verify-make-failure-summary` target[^pr-17304].
- `verify-e2e-common-test` (`hack/testing/e2e-common_test.sh`, which fakes `docker` and `kind`) prints its output only when it fails. Its expected `net/http: TLS handshake timeout` for `registry.example.com` used to appear in **every** verify log and was repeatedly mistaken for a registry flake while the real failure was a lint or typecheck error[^pr-17283] (fixes [issue #16959](https://github.com/kubernetes-sigs/kueue/issues/16959)). If you see a TLS timeout in a verify log now, it is real.
- `verify-skills-lint` runs skillsaw (0.22.0+) with `-q`: a clean run prints nothing; the full report is in `$ARTIFACTS/skillsaw-summary.html`. Its config is `cmd/experimental/skills/.skillsaw.yaml`, owned by the skills sub-approvers, and the container runs with rootless-Podman user-namespace options[^pr-17352][^pr-17477][^pr-17487].
- The standalone `make skills-lint` and `make ray-version-verify` targets were removed; use `make verify-skills-lint` and `make verify-ray-version`. Convention: a separate `X` target exists next to `verify-X` only when `verify-X` depends on `verify-tree-prereqs`[^pr-17431].
- golangci-lint was pinned to **v2.14.0** in `hack/tools/go.mod`, because Go 1.27.2 writes export data v5, which v2.13.x cannot read: every package failed with `typecheck`[^pr-17148]. Dependabot later moved the pin to v2.15.0[^pr-17694]. The pin on main is now v2.16.0[^pr-21111][^hack-tools-go.mod]. The custom API linter (`make golangci-lint-kal`) is built with `GOTOOLCHAIN=$(go env GOVERSION)`; otherwise an older local Go could build it and it refused to analyse Kueue (`built with go1.26.x`)[^pr-17377].

## Related pages

- [testing-integration](testing-integration.md) — envtest-based integration suites.
- [testing-e2e](testing-e2e.md) — Kind-based e2e: dev mode, MultiKueue recipe, per-suite matrix.
- [testing-performance](testing-performance.md) — scheduler benchmarks.
- [build-system](build-system.md) — all make targets, the `hack/make/` fragments and the tool pins.
- [architecture](architecture.md) — what the integration tests are actually testing.
- [feature-gates](feature-gates.md) — baseline vs extended integration variants exercise different feature-gate combinations.
- [release-process](release-process.md) — how release branches (`release-0-16`, …) map to CI jobs.
- [performance-and-scale](performance-and-scale.md) — what perf tests are measuring.
- [metrics](metrics.md) — signals you will look at during test runs.

[^pr-16481]: [PR #16481](https://github.com/kubernetes-sigs/kueue/pull/16481)
[^pr-16626]: [PR #16626](https://github.com/kubernetes-sigs/kueue/pull/16626)
[^pr-16781]: [PR #16781](https://github.com/kubernetes-sigs/kueue/pull/16781)
[^pr-16791]: [PR #16791](https://github.com/kubernetes-sigs/kueue/pull/16791)
[^pr-16823]: [PR #16823](https://github.com/kubernetes-sigs/kueue/pull/16823)
[^pr-16996]: [PR #16996](https://github.com/kubernetes-sigs/kueue/pull/16996)
[^pr-16923]: [PR #16923](https://github.com/kubernetes-sigs/kueue/pull/16923)
[^pr-17645]: [PR #17645](https://github.com/kubernetes-sigs/kueue/pull/17645)
[^pr-17771]: [PR #17771](https://github.com/kubernetes-sigs/kueue/pull/17771)
[^pr-17760]: [PR #17760](https://github.com/kubernetes-sigs/kueue/pull/17760)
[^pr-17854]: [PR #17854](https://github.com/kubernetes-sigs/kueue/pull/17854)
[^pr-17304]: [PR #17304](https://github.com/kubernetes-sigs/kueue/pull/17304)
[^pr-17283]: [PR #17283](https://github.com/kubernetes-sigs/kueue/pull/17283)
[^pr-17352]: [PR #17352](https://github.com/kubernetes-sigs/kueue/pull/17352)
[^pr-17477]: [PR #17477](https://github.com/kubernetes-sigs/kueue/pull/17477)
[^pr-17487]: [PR #17487](https://github.com/kubernetes-sigs/kueue/pull/17487)
[^pr-17431]: [PR #17431](https://github.com/kubernetes-sigs/kueue/pull/17431)
[^pr-17148]: [PR #17148](https://github.com/kubernetes-sigs/kueue/pull/17148)
[^pr-17377]: [PR #17377](https://github.com/kubernetes-sigs/kueue/pull/17377)
[^pr-18069]: [PR #18069](https://github.com/kubernetes-sigs/kueue/pull/18069)
[^pr-17694]: [PR #17694](https://github.com/kubernetes-sigs/kueue/pull/17694)
[^pr-20500]: [PR #20500](https://github.com/kubernetes-sigs/kueue/pull/20500)
[^hack-tools-ruleguard-rules.go]: [`hack/tools/ruleguard/rules.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/tools/ruleguard/rules.go)
[^pr-21401]: [PR #21401](https://github.com/kubernetes-sigs/kueue/pull/21401)
[^pr-21338]: [PR #21338](https://github.com/kubernetes-sigs/kueue/pull/21338)
[^coding_guidelines.md-L326]: [`site/content/en/community/contribution_guidelines/coding_guidelines.md` L326-L342](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/site/content/en/community/contribution_guidelines/coding_guidelines.md#L326-L342)
[^.golangci.yaml-L113]: [`.golangci.yaml` L113-L124](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/.golangci.yaml#L113-L124)
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/make/test.mk#L121-L134): the `test` target (L121-L134), the e2e extended label taxonomy (L316-L338), `setup-e2e-env` (L1117-L1120) and `test-e2e-kueueviz` (L1138-L1150).
[^OWNERS_ALIASES]: [`OWNERS_ALIASES`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/OWNERS_ALIASES#L84-L93)
[^pr-19455]: [PR #19455](https://github.com/kubernetes-sigs/kueue/pull/19455)
[^pr-19556]: [PR #19556](https://github.com/kubernetes-sigs/kueue/pull/19556)
[^pr-21111]: [PR #21111](https://github.com/kubernetes-sigs/kueue/pull/21111)
[^hack-tools-go.mod]: [`hack/tools/go.mod`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/tools/go.mod#L26)
[^test-integration-singlecluster-controller-jobs-job-job_controller_partial_preemption_test.go]: [`job_controller_partial_preemption_test.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/test/integration/singlecluster/controller/jobs/job/job_controller_partial_preemption_test.go#L90)
[^test-integration-singlecluster-controller-jobs-sparkapplication-sparkapplication_controller_partial_scaleup_test.go]: [`sparkapplication_controller_partial_scaleup_test.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/test/integration/singlecluster/controller/jobs/sparkapplication/sparkapplication_controller_partial_scaleup_test.go#L42)
[^Makefile-L148]: [`Makefile` L148-L156](https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/Makefile#L148-L156)
[^pr-21370]: [PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370)
[^pr-21402]: [PR #21402](https://github.com/kubernetes-sigs/kueue/pull/21402)
[^hack-tools-ruleguard-rules.go-head]: [`hack/tools/ruleguard/rules.go` L31-L130](https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/hack/tools/ruleguard/rules.go#L31-L130)
[^coding_guidelines.md-L350]: [`site/content/en/community/contribution_guidelines/coding_guidelines.md` L350-L353](https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/site/content/en/community/contribution_guidelines/coding_guidelines.md#L350-L353)
[^writing_tests.md-L61]: [`site/content/en/community/contribution_guidelines/writing_tests.md` L61-L67](https://github.com/kubernetes-sigs/kueue/blob/e79c27d20973ccf21853e6f220e5789a8e42dab4/site/content/en/community/contribution_guidelines/writing_tests.md#L61-L67)
