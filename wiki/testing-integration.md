---
type: Guide
title: Integration tests
description: "Integration tests run Kueue's controllers and webhooks against a controller-runtime `envtest` (an etcd + kube-apiserver pair; no kubelet, no kube-scheduler). They are Ginkgo + Gomega suites under `test/integration/`. This page covers the suites, the CI variants (main / baseline / extended / multikueue), how to write one, and the flake patterns that recur."
tags: [developer-workflow]
sources:
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/test.mk
  - id: test-integration
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/test/integration
  - id: test-util-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/util/constants.go
  - id: test-util-util.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/test/util/util.go
  - id: site-content-en-community-contribution_guidelines-testing.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/testing.md
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: issue-9952
    resource: https://github.com/kubernetes-sigs/kueue/issues/9952
  - id: issue-9954
    resource: https://github.com/kubernetes-sigs/kueue/issues/9954
  - id: pr-2415
    resource: https://github.com/kubernetes-sigs/kueue/pull/2415
  - id: pr-6906
    resource: https://github.com/kubernetes-sigs/kueue/pull/6906
  - id: pr-16793
    resource: https://github.com/kubernetes-sigs/kueue/pull/16793
  - id: issue-16789
    resource: https://github.com/kubernetes-sigs/kueue/issues/16789
  - id: pr-16781
    resource: https://github.com/kubernetes-sigs/kueue/pull/16781
  - id: pr-16791
    resource: https://github.com/kubernetes-sigs/kueue/pull/16791
  - id: pr-16723
    resource: https://github.com/kubernetes-sigs/kueue/pull/16723
  - id: test-integration-framework-framework.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/test/integration/framework/framework.go
  - id: test-util-behavioral
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/test/util/behavioral
  - id: pr-17282
    resource: https://github.com/kubernetes-sigs/kueue/pull/17282
  - id: issue-16873
    resource: https://github.com/kubernetes-sigs/kueue/issues/16873
  - id: pr-17062
    resource: https://github.com/kubernetes-sigs/kueue/pull/17062
  - id: pr-17734
    resource: https://github.com/kubernetes-sigs/kueue/pull/17734
  - id: pr-16893
    resource: https://github.com/kubernetes-sigs/kueue/pull/16893
  - id: pr-17818
    resource: https://github.com/kubernetes-sigs/kueue/pull/17818
  - id: pr-17634
    resource: https://github.com/kubernetes-sigs/kueue/pull/17634
  - id: pr-17602
    resource: https://github.com/kubernetes-sigs/kueue/pull/17602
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
  - id: pr-16481
    resource: https://github.com/kubernetes-sigs/kueue/pull/16481
  - id: pr-18069
    resource: https://github.com/kubernetes-sigs/kueue/pull/18069
  - id: test-integration-multikueue-suite_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/test/integration/multikueue/suite_test.go
  - id: test-integration-singlecluster-kueuectl-resume_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/kueuectl/resume_test.go
  - id: test-integration-singlecluster-controller-jobs-job-job_controller_partial_preemption_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/controller/jobs/job/job_controller_partial_preemption_test.go
  - id: test-integration-singlecluster-controller-jobs-sparkapplication-sparkapplication_controller_partial_scaleup_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/controller/jobs/sparkapplication/sparkapplication_controller_partial_scaleup_test.go
  - id: test-integration-singlecluster-kueuectl-passthrough_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/kueuectl/passthrough_test.go
  - id: test-util-behavioral-objects.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/util/behavioral/objects.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:19:54Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration tests

## What envtest gives you

`envtest` downloads a real etcd binary and a real `kube-apiserver` binary and runs them locally. Kueue's controllers and webhooks then run in-process against that apiserver. What you get:

- Real CRD validation and admission webhook execution.
- Real watch/reconcile loops.
- Real conditions races between reconcilers.

What you don't get:

- **No kubelet** — Pods never start; `.status.phase` stays where you put it.
- **No kube-scheduler** — nothing assigns Nodes.
- **No external operators** — JobSet, KubeRay, Kubeflow, AppWrapper controllers are not running. You create the CRs, but nothing reconciles them except Kueue's own integration shims.

This is why integration tests are fast (~minutes) but cannot catch everything e2e does. Anything Pod-scheduling-sensitive has to go to [testing-e2e](testing-e2e.md).

## Directory layout

Under `test/integration/`:

```
test/integration/
├── framework/                 # Framework: envtest bootstrap, manager start/stop, log checks
├── singlecluster/
│   ├── controller/
│   │   ├── admissionchecks/   concurrentadmission/  core/  dra/
│   │   ├── dynamicquotaorchestrator/  failover/  failurerecovery/
│   │   └── jobframework/  jobs/
│   ├── importer/
│   ├── kueuectl/
│   ├── scheduler/             # scheduler_test.go, preemption_test.go, ...
│   │   ├── configurablepreemptions/  delayedadmission/  excluderesources/
│   │   ├── fairsharing/       inadmissible/  podsready/
│   │   └── quotacheckstrategy/  resourcetransformations/  was/
│   ├── tas/
│   └── webhook/               # core/, jobs/
└── multikueue/                # one manager and two worker envtests
    ├── scheduler/
    └── tas/
```

`INTEGRATION_TARGET` (default `./test/integration/singlecluster/...`) selects which subtree runs. When `INTEGRATION_TOTAL_SHARDS` is set, `hack/testing/shard-integration-tests.sh` computes `INTEGRATION_TARGET` for the shard `INTEGRATION_SHARD_INDEX`, and only the shard that contains the kueuectl suite builds `kubectl-kueue`[^hack-make-test.mk]. `INTEGRATION_TARGET_MULTIKUEUE` (default `./test/integration/multikueue/...`) is used by `make test-multikueue-integration`.

## CI variants

Four flavors exist in `hack/make/test.mk`. They differ only by label filter:

| Target | Label filter | Purpose |
|---|---|---|
| `make test-integration` | (none) | Full singlecluster suite. |
| `make test-integration-baseline` | `!slow && !redundant` | What pre-submit blocks on. Same assertions as `main`, with slow/redundant specs excluded. Runs on release branches too, e.g. `pull-kueue-test-integration-baseline-release-0-16` ([issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952)). |
| `make test-integration-extended` | `slow \|\| redundant` | Catches specs marked `slow` or `redundant` that `baseline` skips. |
| `make test-multikueue-integration` | (none) | Three envtest instances: one MultiKueue manager and two workers (`managerTestCluster`, `worker1TestCluster`, `worker2TestCluster` in `test/integration/multikueue/suite_test.go`)[^test-integration-multikueue-suite_test.go]. Has its own CI jobs `pull-kueue-test-integration-multikueue-main` (presubmit) and `periodic-kueue-test-integration-multikueue-main` (periodic) ([issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954)). |

There is no separate `feature-gates` integration variant in `hack/make/test.mk` — feature-gate combinations are exercised by enabling them inside specific specs rather than by a dedicated target.

## Running

```shell
make test-integration
make test-multikueue-integration
make test-integration-baseline
make test-integration-extended

# Narrow to one directory
INTEGRATION_TARGET='test/integration/singlecluster/scheduler' make test-integration

# Label filter
INTEGRATION_FILTERS="--label-filter=controller:localqueue" make test-integration
INTEGRATION_FILTERS="--label-filter=area:core && !slow" make test-integration

# Focus on a spec description
GINKGO_ARGS="--focus=Scheduler" make test-integration

# Parallelism (default 5; multikueue default 3)
INTEGRATION_NPROCS=1 make test-integration
INTEGRATION_NPROCS_MULTIKUEUE=1 make test-multikueue-integration

# Verbosity
TEST_LOG_LEVEL=-5 INTEGRATION_API_LOG_LEVEL=4 make test-integration
```

### Label taxonomy

From `hack/make/test.mk`:

- **Controllers**: `controller:workload`, `controller:localqueue`, `controller:clusterqueue`, `controller:admissioncheck`, `controller:resourceflavor`, `controller:provisioning`.
- **Job types**: `job:batch`, `job:pod`, `job:jobset`, `job:pytorch`, `job:tensorflow`, `job:mpi`, `job:paddle`, `job:xgboost`, `job:jax`, `job:train`, `job:ray`, `job:appwrapper`, `job:sparkapplication`.
- **Features**: `feature:tas`, `feature:multikueue`, `feature:provisioning`, `feature:fairsharing`, `feature:admissionfairsharing`.
- **Areas**: `area:core`, `area:jobs`, `area:admissionchecks`, `area:multikueue`.
- **Gating**: `slow`, `redundant` — excluded by `baseline`, selected by `extended`.

Label filters combine with Ginkgo's boolean syntax: `"area:core && !slow"`, `"feature:tas,feature:multikueue"` (comma = OR).

### Debugging with VSCode

Integration tests can be debugged in VSCode's Go extension (`run test | debug test` gutters), but envtest needs two env vars set in `settings.json`:

```json
"go.testEnvVars": {
    "KUBEBUILDER_ASSETS": "<path from `./bin/setup-envtest use $ENVTEST_K8S_VERSION -p path`>",
    "KUEUE_BIN": "<absolute path to your kueue checkout>/bin"
}
```

Get `KUBEBUILDER_ASSETS` by running `ENVTEST_K8S_VERSION=1.37 make envtest && ./bin/setup-envtest use $ENVTEST_K8S_VERSION -p path`.

## Writing an integration test

The conventions in the current codebase (see e.g. `test/integration/singlecluster/kueuectl/resume_test.go`; the pattern was established in [PR #2415](https://github.com/kubernetes-sigs/kueue/pull/2415)):

### Suite skeleton

```go
var _ = ginkgo.Describe("Kueuectl Resume", func() {
    var ns *corev1.Namespace

    ginkgo.BeforeEach(func() {
        ns = behavioral.CreateNamespaceFromPrefixWithLog(ctx, k8sClient, "ns-")
    })
    ginkgo.AfterEach(func() {
        gomega.Expect(behavioral.DeleteNamespace(ctx, k8sClient, ns)).To(gomega.Succeed())
    })

    ginkgo.When("Resuming a LocalQueue", func() {
        ginkgo.It("Should resume a LocalQueue", func() {
            ginkgo.By("Resume a LocalQueue stopped with Hold", func() {
                lq := utiltestingapi.MakeLocalQueue("lq-2", ns.Name).StopPolicy(kueue.Hold).Obj()
                behavioral.MustCreate(ctx, k8sClient, lq)
                gomega.Eventually(func(g gomega.Gomega) {
                    g.Expect(k8sClient.Get(ctx, client.ObjectKeyFromObject(lq), lq)).To(gomega.Succeed())
                    g.Expect(ptr.Deref(lq.Spec.StopPolicy, kueue.None)).Should(gomega.Equal(kueue.Hold))
                }, behavioral.Timeout, behavioral.Interval).Should(gomega.Succeed())
                // run kueuectl, then expect StopPolicy None
            })
        })
    })
})
```

The current `resume_test.go` does not use `ginkgo.Ordered` or `ginkgo.DescribeTable`. It uses one `ginkgo.It` with `ginkgo.By` steps and a generated namespace for each spec.[^test-integration-singlecluster-kueuectl-resume_test.go]

### Conventions worth internalizing

- **Avoid `ginkgo.Ordered` in single-cluster suites; start the manager per spec with `fwk.StartManagerForSpec`.** `ginkgo.Ordered` containers cannot be spread across Ginkgo processes, so tracking issue #9880 removed it from every single-cluster integration container (pr-18311, pr-18384, pr-18567, pr-18660, merged 2026-11-06 to 2026-11-16). Setup that was in `BeforeAll`/`AfterAll` moved to `BeforeEach`/`AfterEach`. `StartManagerForSpec` (pr-18545, converted across suites by pr-18707, fixes #18513) registers `StopManager` with `DeferCleanup` **before** starting the manager, so the manager is stopped even when setup fails and the stop runs after `AfterEach` (objects with finalizers can still be deleted while the manager runs). Reason: a spec that starts a manager and does not stop it lets the next `StartManager` overwrite the stored cancel function, so the old manager keeps reconciling objects of later specs. `StartManager` stays for suite-level (`BeforeSuite`) callers and for restarting the manager inside a spec (the helper's stop still stops the restarted manager). Cleanup that needs a stopped manager (`metrics.InitMetricVectors(nil)`, `fwk.Teardown()`) goes into a `DeferCleanup` registered **before** `StartManagerForSpec` (Ginkgo runs cleanups in reverse). Consequences: cluster-scoped fixtures (ResourceFlavors, PriorityClass, DeviceClass) are created and deleted in every spec, and a shared fixed-name namespace such as `unmanaged-ns` is replaced by a generated namespace per spec, because envtest never finishes deleting a namespace and the second spec on the same process fails with `AlreadyExists`. MultiKueue `Ordered` containers remain: there the manager starts in `BeforeAll` and `StartManagerForSpec` stops it after `AfterAll`. `ginkgo.Ordered` + `ginkgo.ContinueOnFailure` still fits containers whose later specs truly depend on earlier ones. On main, two single-cluster containers use it: "Job partial preemption" and "SparkApplication with partial replica scale-up for elastic jobs". Both start the manager with `fwk.StartManager` in `BeforeAll`.[^test-integration-singlecluster-controller-jobs-job-job_controller_partial_preemption_test.go][^test-integration-singlecluster-controller-jobs-sparkapplication-sparkapplication_controller_partial_scaleup_test.go] The kueuectl suites do not use `Ordered`.
- **One `ginkgo.It` per independent scenario.** `ginkgo.DescribeTable` + `ginkgo.Entry` (as in the skeleton above) is still found in older suites, but the community writing-tests guide keeps table-driven style for **unit** tests (map-based tables), and CodeRabbit was told to stop suggesting `DescribeTable`[^pr-16723][^pr-16481]. See [testing: Community test-writing guidelines](testing.md#community-test-writing-guidelines).
- **`ginkgo.DeferCleanup(...)`** for per-spec teardown. Prefer over manual `AfterEach`.
- **Builders from `pkg/util/testing/v1beta2`** (imported as `utiltestingapi`): `utiltestingapi.MakeClusterQueue(...)`, `utiltestingapi.MakeLocalQueue(...)`, `utiltestingapi.MakeWorkload(...)`, chained with fluent setters and closed with `.Obj()`.
- **Assertion helpers from `test/util/behavioral`** (package `behavioral`): `behavioral.ExpectAdmittedWorkloadsTotalMetric`, `behavioral.ExpectWorkloadToFinish`, `behavioral.ExpectWorkloadsToBePending`, `behavioral.ExpectObjectToBeDeleted`, etc. They wrap `Eventually` with the right timeout and interval. Helpers that **simulate** kubelet or controller behaviour (valid only in envtest) live in `test/util/behavioral/integration`[^pr-16781][^pr-16791]. **Correction (2026-10-21)**: earlier text cited `test/util/util.go` and a `util.` prefix, which no longer exist after the helper reorganization.
- **Never `time.Sleep`.** Use `gomega.Eventually(..., behavioral.Timeout, behavioral.Interval).Should(...)` or `gomega.Consistently(...)`.
- **Do not call `Reconcile` directly**; let event handlers trigger the work. Retry only transient errors such as conflicts inside `Eventually`, and clean up so the spec can run in a loop[^pr-16723].
- **Label your spec**. `ginkgo.It("...", ginkgo.Label("feature:fairsharing"), func(){})` lets baseline/extended pickups work.

### The suite framework

Each suite starts its control plane with `framework.Framework` (`test/integration/framework/framework.go`)[^test-integration-framework-framework.go]:

| Item | What it does |
|---|---|
| `DepCRDs`, `DepCRDPaths` | CRDs of other projects (JobSet, Kubeflow, KubeRay, ...) that envtest installs together with the Kueue CRDs from `config/components/crd/_output` (built by `make compile-crd-manifests`). |
| `WebhookPath` | The webhook manifests that envtest installs and serves. |
| `APIServerFeatureGates`, `APIServerRuntimeConfig`, `APIServerAdmissionPlugins` | Extra `kube-apiserver` flags, for example a Kubernetes feature gate for DRA. |
| `Init()` | Starts envtest and returns the `rest.Config`. It retries up to 3 times on a transient start error (connection reset or refused, EOF, timeout) and logs the tail of the `kube-apiserver` stderr on a failed start. |
| `SetupClient(cfg)` | Returns the context and a `client.WithWatch` with the Kueue and dependency schemes. |
| `StartManager(ctx, cfg, setup, opts...)` | Starts a controller-runtime manager and calls the suite's `ManagerSetup` function, which registers indexes, caches, controllers, webhooks and the scheduler. `WithNewClient` and `WithNewCache` change the manager options. |
| `StartManagerForSpec(...)` | Registers `StopManager` with `DeferCleanup`, then calls `StartManager`. Use it in `BeforeEach`. |
| `StopManager(ctx)` | Cancels the manager and waits until it stops. |
| `Teardown()` | Stops envtest and checks the observed logs (see the next section). |

`API_LOG_LEVEL` (from `INTEGRATION_API_LOG_LEVEL`) above 0 sends the `kube-apiserver` logs to the Ginkgo output at that verbosity.

### Suite teardown fails on Error-level write-conflict logs

`Framework.Teardown()` stops envtest and then calls `verifyLogs(f.ObservedLogs)` (`test/integration/framework/framework.go`). It filters observed zap entries at `Error` level or above with `behavioral.IsLoggedEntryAConcurrentModification` and expects **none**. A controller that logs an optimistic-concurrency conflict at Error therefore fails the whole suite, which enforces the logging policy rule that handled `Conflict`s are diagnostics, not errors (see [code-quality: 7. Logging policy and verbosity](code-quality.md#7-logging-policy-and-verbosity)). The helper did an unchecked `.(string)` on the entry's `"error"` context value, so an Error entry whose `error` field was not a string (for example `zap.Bool("error", true)`) **panicked** the teardown. It now uses a checked assertion (`errLog, ok := ...(string); return ok && utillogging.IsWriteConflictError(errLog)`), and missing, nil or non-string values return false[^pr-16793] (fixes [issue #16789](https://github.com/kubernetes-sigs/kueue/issues/16789); cherry-picked to release-0.19/0.20).

### Timeout constants

From `test/util/behavioral/constants.go` (formerly `test/util/constants.go`):

| Name | Value | When to use |
|---|---|---|
| `TinyTimeout` | 10 ms | Only for synchronous expectations. |
| `ShortTimeout` | 1 s | Fast reconcile loops. |
| `Timeout` | 10 s | Default. Most assertions. |
| `MediumTimeout` | 45 s | E2E: complex operations such as running Pods to completion. |
| `LongTimeout` | 90 s | E2E: Pod lifecycle incl. container/sandbox teardown; also the usual flake bump ([issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525)). |
| `VeryLongTimeout` | 5 min | Kueue startup incl. cert propagation and component readiness. |
| `ShortInterval` | 10 ms | Rarely needed. |
| `Interval` | 250 ms | Default poll interval. |
| `LongInterval` | 1 s | Use when the reconcile cadence is slow. |

## Flake patterns (learned from real incidents)

### 10-second `Eventually` too tight

[issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952) — "Scheduler ... sticky workload deleted, next workload can admit" timed out after 10 s in CI. Timestamp autopsy showed the sequence **Delete Sticky → Sync Cache → Finish Eviction → Reclaim Resources → Admit Next** completed ~70 ms *after* the test failed. The scheduler was actually correct; the timeout just didn't fit under CI load.

Fixes that actually work:

1. Bump the timeout on the final assertion from `behavioral.Timeout` to `behavioral.MediumTimeout` or `behavioral.LongTimeout`.
2. Add an explicit synchronization step: wait for the deleted object to be `NotFound` *before* starting the timer for the final admission. This gives the final `Eventually` a clean window.

### `Consistently` racing with cleanup

[issue #9954](https://github.com/kubernetes-sigs/kueue/issues/9954) — A MultiKueue spec used `Consistently` to assert that a Workload never transitioned; it flaked with `"workloads.kueue.x-k8s.io \"...\" not found"` because the cleanup path beat the assertion. Fix was structural: align the integration spec with what the e2e version already did.

### Restarting the manager drops in-flight Events

The scheduler emits `QuotaReserved` from a detached admission goroutine (`admissionRoutineWrapper.Run`), and stopping the manager does not wait for it; the event recorder stops with the caches, so an Event emitted after that is lost. A test that restarts the manager right after admission and then expects exactly one `QuotaReserved` Event flakes. Wait for the first Event **before** the restart, then keep the post-restart `Consistently(count == 1)` check, which still catches a second reservation[^pr-17282] (fixes [issue #16873](https://github.com/kubernetes-sigs/kueue/issues/16873); backports [PR #17340](https://github.com/kubernetes-sigs/kueue/pull/17340), [PR #17342](https://github.com/kubernetes-sigs/kueue/pull/17342)).

### Missing ResourceFlavor during test setup

The [issue #9952](https://github.com/kubernetes-sigs/kueue/issues/9952) Prow logs showed `ResourceFlavor "on-demand" not found` causing the Job reconciler to burn 7 cycles in 72 ms before the test timed out. If your suite creates flavors conditionally or in a non-obvious order, create them in `BeforeAll`/`BeforeEach` explicitly and assert creation succeeded, so missing-flavor paths fail fast instead of consuming the `Eventually` budget.

### Parallel-spec state bleed

With `INTEGRATION_NPROCS=5` (the default since [PR #18069](https://github.com/kubernetes-sigs/kueue/pull/18069); it was 4), specs run in parallel within a suite[^pr-18069]. Cluster-scoped objects (ClusterQueue, Cohort, ResourceFlavor) need unique names per spec (use a `ginkgo.NodeName`-derived suffix or `rand.String(...)`), and namespaces need to be created per spec. The builders in `pkg/util/testing` handle this if you use them consistently.

### A sleep standing in for "the controller has seen it"

`time.Sleep(100 * time.Millisecond)` in the provisioning suite assumed the controller had observed an admission before the test changed the ProvisioningRequest. On a loaded runner the controller had not, and it rejected the admission check. Replace such sleeps with an assertion on the state the controller acts on: `behavioral.ExpectAdmissionCheckState`, then `behavioral.ExpectWorkloadsToBeAdmitted` through a client built from `mgr.GetClient()`, which reads the **manager's cache** (pr-17062, fixes issue-17061). The direct `k8sClient` reads the API server, which can be ahead of the controller's informers.

### Ordering by creation timestamp

`creationTimestamp` has 1 s resolution, so Workloads created in the same second tie, and the FIFO tie-break in the scheduler's classical iterator is arbitrary. A test that needs A admitted before B must wait for A's quota reservation before creating B (pr-17734, fixes issue-17732).

### Cluster-scoped fixtures with fixed names

When specs reuse fixed names for cluster-scoped objects, register `ginkgo.DeferCleanup` **right after creating** each object. Delete with `client.IgnoreNotFound` and wait for NotFound. Otherwise one failed assertion leaves the object behind and every later spec fails with `AlreadyExists` (pr-17818; see [kueuectl: Pass-through commands](kueuectl.md#pass-through-commands)). On main, the kueuectl pass-through suite has one `ginkgo.It` for each kind (for example `pass-through-cq`). Each spec calls `behavioral.ExpectObjectToBeDeleted(ctx, k8sClient, obj, true)` in its `DeferCleanup`. This helper deletes with `client.IgnoreNotFound` and waits for NotFound.[^test-integration-singlecluster-kueuectl-passthrough_test.go][^test-util-behavioral-objects.go]

### Stale copies inside retry loops

Inside a get/update `Eventually`, build the update from the object you just read, never from the caller's copy. `FinishWorkloads` appended `Finished` to the caller's `w.Status.Conditions` and overwrote conditions the server had added since. It now calls `apimeta.SetStatusCondition` on the fresh object (pr-16893, fixes issue-16782). The StopPolicy helpers (`Set/Unset{Local,Cluster}QueueStopPolicy`) follow the same rule and skip the update when the value already matches (pr-17602, pr-17634; see [testing: Writing tests](testing.md#writing-tests)).

## Reproducing and stressing

```shell
# Repeat until failure
GINKGO_ARGS="--until-it-fails" make test-integration

# Repeat N times
GINKGO_ARGS="--repeat=10" INTEGRATION_TARGET='test/integration/singlecluster/scheduler/fairsharing' make test-integration

# Unit-level stress (go stress loops the compiled test binary)
go install golang.org/x/tools/cmd/stress@latest
go test ./pkg/scheduler/preemption/ -c
stress ./preemption.test -test.run TestPreemption

# Add CPU pressure in a separate shell to emulate Prow
sudo apt install stress
/usr/bin/stress --cpu 80
```

## Related pages

- [testing](testing.md) — the landing page; tiers, prerequisites, CI map.
- [testing-e2e](testing-e2e.md) — when integration can't cover it.
- [architecture](architecture.md) — the controllers these tests exercise.
- [feature-gates](feature-gates.md) — gates that alter behavior across baseline/extended.
- [admission](admission.md) — the subsystem most scheduler integration tests cover.

[^pr-16723]: [PR #16723](https://github.com/kubernetes-sigs/kueue/pull/16723)
[^pr-16481]: [PR #16481](https://github.com/kubernetes-sigs/kueue/pull/16481)
[^pr-16781]: [PR #16781](https://github.com/kubernetes-sigs/kueue/pull/16781)
[^pr-16791]: [PR #16791](https://github.com/kubernetes-sigs/kueue/pull/16791)
[^pr-16793]: [PR #16793](https://github.com/kubernetes-sigs/kueue/pull/16793)
[^pr-17282]: [PR #17282](https://github.com/kubernetes-sigs/kueue/pull/17282)
[^pr-18069]: [PR #18069](https://github.com/kubernetes-sigs/kueue/pull/18069)
[^test-integration-multikueue-suite_test.go]: [`test/integration/multikueue/suite_test.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/test/integration/multikueue/suite_test.go#L122-L124)
[^test-integration-framework-framework.go]: [`test/integration/framework/framework.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/test/integration/framework/framework.go#L87-L103)
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/test.mk#L37-L57)
[^test-integration-singlecluster-kueuectl-resume_test.go]: [`test/integration/singlecluster/kueuectl/resume_test.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/kueuectl/resume_test.go#L33-L104)
[^test-integration-singlecluster-controller-jobs-job-job_controller_partial_preemption_test.go]: [`test/integration/singlecluster/controller/jobs/job/job_controller_partial_preemption_test.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/controller/jobs/job/job_controller_partial_preemption_test.go#L90-L101)
[^test-integration-singlecluster-controller-jobs-sparkapplication-sparkapplication_controller_partial_scaleup_test.go]: [`test/integration/singlecluster/controller/jobs/sparkapplication/sparkapplication_controller_partial_scaleup_test.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/controller/jobs/sparkapplication/sparkapplication_controller_partial_scaleup_test.go#L42-L54)
[^test-integration-singlecluster-kueuectl-passthrough_test.go]: [`test/integration/singlecluster/kueuectl/passthrough_test.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/integration/singlecluster/kueuectl/passthrough_test.go#L115-L133)
[^test-util-behavioral-objects.go]: [`test/util/behavioral/objects.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/test/util/behavioral/objects.go#L73-L85)
