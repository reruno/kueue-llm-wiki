---
type: Guide
title: E2E tests
description: "E2E tests run Kueue against a real (Kind-based) Kubernetes cluster, with any external operators (JobSet, KubeRay, Kubeflow Training, LeaderWorkerSet, AppWrapper, cert-manager, Prometheus Operator) installed alongside. This page covers the per-suite matrix, the dev-mode Kind lifecycle (`E2E_MODE=dev`), the full MultiKueue invocation recipe, and flake patterns specific to e2e."
tags: [developer-workflow]
sources:
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/make/test.mk
  - id: hack-testing-e2e-common.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/testing/e2e-common.sh
  - id: hack-testing-e2e-test.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/testing/e2e-test.sh
  - id: hack-testing-e2e-multikueue-test.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/testing/e2e-multikueue-test.sh
  - id: test-util-behavioral-e2e-components.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/util/behavioral/e2e/components.go
  - id: test-e2e-sequential-baseline-ha_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/sequential/baseline/ha_test.go
  - id: test-e2e-config-baseline-kustomization.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/config/baseline/kustomization.yaml
  - id: test-e2e-config-default-kustomization.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/config/default/kustomization.yaml
  - id: test-e2e
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/test/e2e
  - id: site-content-en-community-contribution_guidelines-testing.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/testing.md
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: issue-3044
    resource: https://github.com/kubernetes-sigs/kueue/issues/3044
  - id: issue-6525
    resource: https://github.com/kubernetes-sigs/kueue/issues/6525
  - id: issue-10200
    resource: https://github.com/kubernetes-sigs/kueue/issues/10200
  - id: pr-5414
    resource: https://github.com/kubernetes-sigs/kueue/pull/5414
  - id: pr-16348
    resource: https://github.com/kubernetes-sigs/kueue/pull/16348
  - id: pr-17050
    resource: https://github.com/kubernetes-sigs/kueue/pull/17050
  - id: pr-16753
    resource: https://github.com/kubernetes-sigs/kueue/pull/16753
  - id: pr-16723
    resource: https://github.com/kubernetes-sigs/kueue/pull/16723
  - id: pr-17822
    resource: https://github.com/kubernetes-sigs/kueue/pull/17822
  - id: pr-17882
    resource: https://github.com/kubernetes-sigs/kueue/pull/17882
  - id: pr-17704
    resource: https://github.com/kubernetes-sigs/kueue/pull/17704
  - id: issue-17702
    resource: https://github.com/kubernetes-sigs/kueue/issues/17702
  - id: pr-17686
    resource: https://github.com/kubernetes-sigs/kueue/pull/17686
  - id: pr-17807
    resource: https://github.com/kubernetes-sigs/kueue/pull/17807
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: pr-17847
    resource: https://github.com/kubernetes-sigs/kueue/pull/17847
  - id: pr-17629
    resource: https://github.com/kubernetes-sigs/kueue/pull/17629
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T13:51:16Z" }
x-code-commit: "a3b839e52762f045b814769e0ea8cf9434a12a34"
---

# E2E tests

## What e2e covers that integration doesn't

- Real `kubelet` + real `kube-scheduler`. Pod placement actually happens.
- External operator reconciliation — JobSet, KubeRay, Kubeflow Training, LeaderWorkerSet, AppWrapper, cert-manager, Prometheus Operator are installed and run.
- Image loading, RBAC, CRD apply paths — things that are bypassed by envtest.
- Upgrade / downgrade behavior (historical: an `upgrade` suite installed a prior release, then upgraded to the current build; there is no upgrade make target or `test/e2e/upgrade/` folder at kueue@a3b839e52, although `pull-kueue-test-e2e-upgrade-main` and `pull-kueue-test-e2e-certmanager-upgrade-main` appear in the CI corpus, e.g. issue-12444.md, issue-11792.md).

Because each e2e suite spins up its own Kind cluster(s), each suite is expensive. The MultiKueue suite was ~19 min sequential / ~22 min parallel when it was last benchmarked ([issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200)).

## Suite matrix

Every target below is in `hack/make/test.mk` (formerly `Makefile-test.mk`; see [build-system](build-system.md)). All of them run via `hack/testing/e2e-test.sh` or `hack/testing/e2e-multikueue-test.sh`.

| Make target | E2E folder | What it covers |
|---|---|---|
| `test-e2e-baseline` | `test/e2e/singlecluster/baseline/` | Core singlecluster e2e: batch Job, Pod, Deployment, StatefulSet, fair sharing, kueuectl, metrics, Prometheus, visibility, provisioning, TAS, RBAC. The HA specs (`feature:ha`) are in `test/e2e/sequential/baseline/`, not in this folder[^test-e2e-sequential-baseline-ha_test.go]. |
| `test-e2e-extended` (+ `-shard-0/1/2`) | `test/e2e/singlecluster/extended/` | Job-framework integrations against real operators: AppWrapper, CapacityBuffer, JAX, JobSet, KubeRay, LeaderWorkerSet, DisaggregatedSet, PyTorch, TrainJob, MPI. The shards split KubeRay (shards 0 and 2, selected by `shard:kuberay-a` and `shard:kuberay-b`) from the other operators (shard 1). |
| `test-multikueue-e2e-baseline` | `test/e2e/multikueue/baseline/` | Manager + worker Kind clusters; [multikueue](multikueue.md) dispatch flow. |
| `test-multikueue-e2e-extended` (+ `-shard-0/1`, `-ray-autoscaling`) | `test/e2e/multikueue/extended/` | MultiKueue with external job integrations; shard 1 is KubeRay, `-ray-autoscaling` is KubeRay autoscaling. |
| `test-multikueue-e2e-sequential` (+ `-shard-0/1`) | `test/e2e/multikueue/sequential/` | Disruptive MultiKueue specs that cannot run in parallel ([issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200)). |
| `test-e2e-multikueue-dra` | `test/e2e/multikueue/dra/` | MultiKueue + DynamicResourceAllocation. |
| `test-tas-e2e-baseline` / `test-tas-e2e-extended` (+ `-shard-0/1`) | `test/e2e/singlecluster/tasapi/{baseline,extended}/` | Topology-aware scheduling end-to-end; uses `kind-cluster-tas.yaml`. `test-e2e-tas-*` are aliases; `test-e2e-was-tas-*` run the same suites with `WAS_ENABLED=true`. |
| `test-tas-e2e-deepintegration` | `test/e2e/singlecluster/tasapi/` (all of it), config `tasapi/deepintegration` | TAS deep-integration specs. The default label filter is `feature:was-deepintegration`. `test-e2e-was-deep-tas-baseline-basic-fit` uses it with `feature:tas-basic-fit`[^hack-make-test.mk]. |
| `test-e2e-dra-baseline` / `test-e2e-dra-counter` / `test-e2e-dra-capacity` / `test-e2e-dra-tas` | `test/e2e/dra/{whole-device,counter,capacity,tas}/` | DRA support path; `test-e2e-dra-tas` runs DRA together with TAS. |
| `test-e2e-certmanager` | `test/e2e/certmanager/` | cert-manager-backed webhooks. |
| `test-e2e-networkpolicy` | `test/e2e/networkpolicy/` | The opt-in NetworkPolicies (pr-14142): asserts the controller-manager policy by name, selector and exact port set, and checks that a listed port is reachable and an unlisted one denied, using a labelled listener Pod. Run with `E2E_NETWORK_POLICIES=true`. See [security-authn-authz: Opt-in NetworkPolicies (pr-14142)](security-authn-authz.md#opt-in-networkpolicies-pr-14142). |
| `test-e2e-sequential-baseline` (+ `-shard-0/1`) | `test/e2e/sequential/baseline/` | Non-default `configuration.kueue.x-k8s.io` Kueue configurations (baseline set). |
| `test-e2e-sequential-extended` (+ `-shard-0/1`) | `test/e2e/sequential/extended/` | The same, extended set. Shard 0 runs `managejobswithoutqueuename`, `workloadidentifierannotations` and `disaggregatedset`; shard 1 runs Spark. |
| `test-e2e-kueueviz` / `test-e2e-kueueviz-local` | `test/e2e/kueueviz/` | KueueViz UI end-to-end; runs Cypress against a real browser. See [dashboard](dashboard.md). |
| `test-e2e-k8s-main-was` | `test/e2e/singlecluster/wasapi/` | WAS API suite against a kind node image built from k/k `main` with `WAS_ENABLED=true`. `test-e2e-was-api` (alias `test-e2e-was`) runs the same folder on a released Kubernetes version. |

**NetworkPolicies in the baseline suites.** `run-test-e2e-baseline-%` and `run-test-e2e-sequential-baseline-%` set `E2E_NETWORK_POLICIES=true`, so admission, metrics and visibility run under the policies. With kustomize, `kueue_deploy` applies `config/networkpolicy` after Kueue; with Helm, the chart's `networkPolicy.enabled` is set. kind's default CNI enforces NetworkPolicy, so no extra agent is installed. The baseline run also sets `E2E_EXTRA_TARGET_FOLDER=networkpolicy`, so `e2e-test.sh` runs `test/e2e/networkpolicy/...` after the main suite. That second run clears `GINKGO_ARGS` and writes `networkpolicy.json`. A change that adds a Kueue listener port, or moves one in the e2e configs, must update the policy too. pr-14142 had to do this for the sequential-baseline visibility-port test[^pr-14142][^hack-make-test.mk][^hack-testing-e2e-test.sh][^hack-testing-e2e-common.sh].

There is no `test-e2e`, `test-multikueue-e2e-main`, `test-tas-e2e`, `test-e2e-dra`, `test-e2e-upgrade`, `test-e2e-certmanager-upgrade` or `test-e2e-customconfigs` target at kueue@a3b839e52; use the baseline/extended targets above.

Add `-helm` to any supported target (`test-e2e-baseline-helm`, `test-e2e-extended-helm`, `test-tas-e2e-baseline-helm`, `test-tas-e2e-extended-helm`, `test-e2e-sequential-baseline-helm`, `test-e2e-sequential-extended-helm`) to install via Helm instead of kustomize. Or set `E2E_USE_HELM=true`. MultiKueue has its own Helm variants: `test-multikueue-e2e-baseline-helm`, `-extended-helm`, `-sequential-helm`, `-extended-ray-autoscaling-helm` and `test-e2e-multikueue-dra-helm`. The old `test-multikueue-e2e-helm` target, which depended on an undefined target, no longer exists[^hack-make-test.mk]. **Helm is built on demand** (pr-17882): `setup-e2e-env` no longer depends on `helm` unless `E2E_USE_HELM=true`, and these targets list `helm` themselves: the `-helm` targets (`test-e2e-multikueue-dra-helm` gets it through `test-e2e-multikueue-dra`, and the `test-e2e-tas-*-helm` aliases through their targets), `test-e2e-sequential-extended` (and `-shard-1`, Spark operator), `test-multikueue-e2e-extended` (and `-shard-0`), and the DRA targets (`test-e2e-dra-baseline`, `-counter`, `-capacity`, `-tas`, `test-e2e-multikueue-dra`, DRA example driver)[^hack-make-test.mk]. A new target that installs a chart must do the same, or it fails with `helm` missing on a fresh checkout.

**Helm and kustomize e2e now test the same configuration.** The Helm path used to carry its own copy of the manager configuration in `test/e2e/config/{default,certmanager}/values.yaml`. Nobody kept it in sync, so Helm e2e ran with **no feature gates enabled** and some settings missing. `helm_install` in `hack/testing/e2e-common.sh` now takes the kustomization directory as a third argument (`test/e2e/config/${E2E_CONFIG_FOLDER:-default}` or `test/e2e/config/certmanager`), runs `kustomize build`, and derives the manager configuration and replica count from it. Edit only the kustomize config[^pr-16348]. It also sets the chart's `enableAlphaAPIs` to `true` exactly when the kustomize build contains a CRD from `config/components/crd/alpha`. Without this, the 4 PreemptionConfig RBAC specs failed under Helm because the chart skipped the alpha CRDs[^pr-17050].

**WAS deep-integration TAS targets.** `test-e2e-was-deep-tas-*` (baseline, extended, and two shards) run the `singlecluster/tasapi` suites with `SchedulerLibraryIntegration=true` and `SchedulerLibraryDeepIntegration=true` passed via `E2E_EXTRA_KUEUE_FEATURE_GATES`[^pr-16753]. The extended target and its two shards also pass `GenericWorkload=true`[^hack-make-test.mk] (part of [#15333](https://github.com/kubernetes-sigs/kueue/issues/15333)).

**When to write an e2e test at all.** Per the writing-tests guide, only when the behaviour needs real kubelets, kube-scheduler, kube-controller-manager or a real operator. Specs that change shared Kueue configuration belong in a sequential suite[^pr-16723] (see [testing: Community test-writing guidelines](testing.md#community-test-writing-guidelines)).

## Running an e2e suite

Typical first-time singlecluster run:

```shell
make kind-image-build   # build the controller image with the current source
make test-e2e-baseline  # creates cluster, runs tests, deletes cluster
```

Pick a k8s version (from `E2E_K8S_VERSIONS` — currently `1.35.8 1.36.4 1.37.0` after pr-17807 dropped 1.34 at its EOL; default `E2E_K8S_VERSION=1.36`):

```shell
E2E_K8S_FULL_VERSION=1.35.8 make test-e2e-baseline
```

Use a released image instead of rebuilding:

```shell
IMAGE_TAG=registry.k8s.io/kueue/kueue:v0.16.0 make test-e2e-baseline
# or a staging image from a PR
IMAGE_TAG=us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:main make test-e2e-baseline
```

To reproduce a bug against an exact release, also `git checkout v0.16.0` first — CRDs and deployment manifests come from the checkout, only the controller image is overridden by `IMAGE_TAG`.

Focus a subset:

```shell
GINKGO_ARGS="--label-filter=feature:jobset" make test-e2e-extended
GINKGO_ARGS="--label-filter=feature:jobset,feature:trainjob" make test-e2e-extended
GINKGO_ARGS="--focus='Creating a Pod requesting TAS'" make test-tas-e2e-baseline
GINKGO_ARGS="--label-filter=feature:admissionfairsharing" make test-e2e-sequential-baseline
GINKGO_ARGS="--label-filter=feature:spark" make test-e2e-sequential-extended
```

### E2E singlecluster label taxonomy

- Baseline (`test-e2e-baseline`): the taxonomy comment in `test.mk` lists `certs, deployment, job, fairsharing, kueuectl, metrics, pod, statefulset, visibility, ha`. The specs in `test/e2e/singlecluster/baseline/` do not use `certs` or `ha`. They also use `capacitybuffer`, `cohort`, `concurrent-admission`, `prometheus`, `provisioning`, `rbac` and `tas`.
- Extended (`test-e2e-extended`): `appwrapper, capacitybuffer, jaxjob, jobset, kuberay, leaderworkerset, disaggregatedset, pytorchjob, trainjob, mpijob`. The taxonomy comment in `test.mk` lists only eight of them; the shard label filters are the full list.

[^hack-make-test.mk]

### E2E customconfigs label taxonomy

- Baseline (`test-e2e-sequential-baseline`): the taxonomy comment in `test.mk` lists `admissionfairsharing, certs, failurerecoverypolicy, localqueuemetrics, managejobswithoutqueuename, objectretentionpolicies, podintegrationautoenablement, reconcile, visibility, waitforpodsready`. No spec uses `certs` or `reconcile`: `reconcile_test.go` uses `feature:managedjobsnamespaceselectoralwaysrespected`. The specs also use `ha`, `pod`, `configurablepreemption`, `configurablepreemptionlimits`, `dqolocalcapacityprovider`, `quotacheckstrategy` and `workloadpriorityclassdefaulting`.
- Extended (`test-e2e-sequential-extended`): `managejobswithoutqueuename, workloadidentifierannotations, disaggregatedset, spark`.

### What `e2e-test.sh` does, in order (and how to read its timing)

Since pr-17822 (main, 2026-10-28) the singlecluster script starts `ginkgo build ./test/e2e/<E2E_TARGET_FOLDER>` **in the background** as soon as it starts. It then builds the kind node image, creates the cluster (in the background) while preparing images, deploys Kueue, waits for the compile, and runs all compiled `*.test` binaries under the target folder (sorted) instead of `ginkgo run` compiling from source. Compilation used to start only after Kueue was ready, while most of the job's CPU sat idle during cluster bring-up. In CI this cut about 42–44 s from time-to-first-spec on the baseline and extended jobs[^pr-17822][^hack-testing-e2e-test.sh]. `e2e-multikueue-test.sh` now also starts `ginkgo build -ldflags="-w -s" -r` in the background. It does not run the binaries: it runs `ginkgo run` on `./test/e2e/<E2E_TARGET_FOLDER>/...` from source, and the compile only warms the build cache[^hack-testing-e2e-multikueue-test.sh].

Every setup step is wrapped in `e2e_timed <label> <cmd>` (`hack/testing/e2e-common.sh`, pr-17704, fixes issue-17702), which logs a line in the same format as the `make-timing` lines:

```
e2e-timing: started=2026-10-24T05:47:19Z finished=2026-10-24T05:48:01Z status=0 duration=42s step=kind/install_jobset
```

Steps include `compile_e2e`, `build_kind_node_image`, `create_cluster`, `prepare_docker_images`, `wait_for_cluster`, `kueue_deploy`, per-cluster `<cluster>/load_images`, `<cluster>/install_<operator>` and `kueue_wait_ready`, `wait_for_compile` (how long the run still waited for the compile; 0 s means the compile was hidden) and `ginkgo`. A step that fails or times out is logged with its real exit status by `e2e_timed_log_unfinished` from the `cleanup` EXIT trap. `grep e2e-timing build-log.txt` gives the time breakdown of a slow job. **Gotcha for script authors:** call `e2e_timed` as a plain command under `errexit`, never inside `if`, `&&` or `||`. Bash disables `errexit` for the whole function in those contexts, so a failing step would keep running and be logged as `status=0`. The helper is covered by `hack/testing/e2e-common_test.sh`, run by `make verify`.

## E2E_MODE — cluster lifecycle

`E2E_MODE` controls whether the suite runner creates, reuses, and/or deletes Kind clusters (defined in `hack/testing/e2e-common.sh`).

| `E2E_MODE` | Before the test | After the test |
|---|---|---|
| `ci` (default) | Create Kind cluster(s). | Delete Kind cluster(s). |
| `dev` | Create if missing, **reuse if existing**. | **Keep running.** |

`dev` is the mode contributors use locally. The canonical dev loop:

```shell
# First time — builds image, creates cluster, runs tests, keeps cluster
E2E_MODE=dev make kind-image-build test-e2e-baseline

# Subsequent iterations — rebuild image, redeploy Kueue, rerun tests, keep cluster
E2E_MODE=dev make kind-image-build test-e2e-baseline

# Repeat the run until it fails (for flake-hunting)
E2E_MODE=dev GINKGO_ARGS="--until-it-fails" make kind-image-build test-e2e-baseline

# Focus one spec, fast iteration
E2E_MODE=dev GINKGO_ARGS="--focus='MultiKueue should dispatch'" make kind-image-build test-multikueue-e2e-baseline
```

### Dev-mode-only speedups

These env vars are ignored in `ci` mode. They only take effect with `E2E_MODE=dev`:

- **`E2E_SKIP_REINSTALL=true`** — if the Kueue controller Deployment already exists in the cluster, skip reinstalling it. Useful when you're only changing test code and the controller image is fine as-is. Does not skip reinstall if the Deployment is missing.
- **`E2E_SKIP_IMAGE_RELOAD=true`** — skip `docker pull` for dependency images (JobSet controller, KubeRay, etc.) that are already in your local Docker cache, and skip loading an image into Kind worker nodes when the image reference is already present in the node's containerd store. Big speedup on multi-node clusters.
- **`E2E_ENFORCE_OPERATOR_UPDATE=true`** — invert the usual behavior: force re-installing external operators (MPI, KubeRay, JobSet, Kubeflow Trainer, LeaderWorkerSet, AppWrapper, cert-manager) on every run. By default, dev mode skips the install of an operator that is already in the cluster with the requested version. It installs again when the version is different[^hack-testing-e2e-common.sh].

Note: the Kueue controller image *is* always reloaded into the cluster unless `E2E_SKIP_REINSTALL=true`, because you may rebuild it with `make kind-image-build` under the same tag.

### Tear down dev-mode clusters

```shell
# Regular e2e
kind delete clusters kind

# MultiKueue (manager + two workers)
kind delete clusters kind kind-manager kind-worker1 kind-worker2
```

### Avoid deleting your default `kind` cluster

If you use `kind` for other work, set `KIND_CLUSTER_NAME=kueue-dev` (or similar) so the suite doesn't manage your default cluster.

```shell
KIND_CLUSTER_NAME=kueue-dev E2E_MODE=dev make kind-image-build test-e2e-baseline
```

### Debugging metrics

To bring up a Kind cluster with Prometheus already wired in for metrics debugging:

```shell
E2E_MODE=dev GINKGO_ARGS="--label-filter=feature:prometheus" make kind-image-build test-e2e-baseline
```

See [metrics](metrics.md) for what's exposed.

### Legacy (historical): interactive attach mode

Before `E2E_MODE=dev`, the way to keep a cluster for manual investigation was the following. This is historical: neither `E2E_RUN_ONLY_ENV` nor `test-multikueue-e2e-main` is wired up at kueue@a3b839e52.

```shell
E2E_RUN_ONLY_ENV=true make kind-image-build test-multikueue-e2e-main
# ...wait for "Do you want to cleanup? [Y/n]" prompt to appear...
# Now, from another terminal, run the specs you care about:
./bin/ginkgo --json-report ./ginkgo.report \
    -focus "MultiKueue when Creating a multikueue admission check Should run a jobSet on worker if admitted" \
    -r ./test/e2e/multikueue
```

`E2E_RUN_ONLY_ENV` is still documented in the site guide but is not read by any `hack/testing` script at kueue@a3b839e52; use `E2E_MODE=dev`.

## The full MultiKueue invocation

`make test-multikueue-e2e-baseline` / `-extended` expand (via `run-test-multikueue-e2e-baseline-%` / `run-test-multikueue-e2e-extended-%` in `hack/make/test.mk`) into `hack/testing/e2e-multikueue-test.sh` with a specific environment; today the recipe also passes `E2E_TARGET_FOLDER` and `E2E_CONFIG_FOLDER` (e.g. `multikueue/baseline`). The exact invocation at the time of [issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200), when MultiKueue was still one suite:

```shell
E2E_KIND_VERSION="kindest/node:v1.35.0" KIND_CLUSTER_NAME=kind \
  ARTIFACTS="/logs/artifacts/run-test-multikueue-e2e-1.35.0" \
  IMAGE_TAG=us-central1-docker.pkg.dev/k8s-staging-images/kueue/kueue:v0.18.0-devel-6-gf973c9168 \
  GINKGO_ARGS="" \
  E2E_MODE=ci \
  E2E_SKIP_REINSTALL=false \
  E2E_ENFORCE_OPERATOR_UPDATE=false \
  APPWRAPPER_VERSION=v1.2.0 \
  JOBSET_VERSION=v0.11.1 KUBEFLOW_VERSION=v1.9.3 \
  KUBEFLOW_MPI_VERSION=v0.8.0 \
  KUBERAY_VERSION=v1.6.0 RAY_VERSION=2.41.0 RAYMINI_VERSION=0.0.1 USE_RAY_FOR_TESTS="raymini" \
  KUBEFLOW_TRAINER_VERSION=v2.2.0 \
  LEADERWORKERSET_VERSION=v0.8.0 \
  CLUSTERPROFILE_VERSION=v0.0.0-20251124125836-445319b6307a \
  CLUSTERPROFILE_PLUGIN_IMAGE_VERSION=0.0.1 \
  TEST_LOG_LEVEL=-3 \
  E2E_RUN_ONLY_ENV=false \
  E2E_USE_HELM=false \
  ./hack/testing/e2e-multikueue-test.sh
```

At that time, the script ran this command:

```shell
./bin/ginkgo run --junit-report=junit.xml --json-report=e2e.json \
  --output-dir=/logs/artifacts/run-test-multikueue-e2e-1.35.0 \
  -v ./test/e2e/multikueue/...
```

Today the script runs `ginkgo run <GINKGO_ARGS> --json-report=e2e.json --output-dir=$ARTIFACTS -v ./test/e2e/<E2E_TARGET_FOLDER>/...`, without a JUnit report[^hack-testing-e2e-multikueue-test.sh].

In practice you don't call the script directly. The `test-multikueue-e2e-extended*` targets export the operator versions from `hack/make/deps.mk`. `test-multikueue-e2e-baseline` exports no operator version, so it installs no external job operator. `test-multikueue-e2e-sequential` passes only `CLUSTERPROFILE_VERSION`[^hack-make-test.mk]. Reach for the raw invocation when you need to pin a non-default version of a dependency (e.g. reproduce a bug with JobSet `v0.10.x`).

## Parallelization

`E2E_NPROCS` controls Ginkgo `-procs`. Defaults in `hack/make/test.mk`:

- `test-e2e-baseline` / `test-e2e-extended`: `E2E_NPROCS=4` (`test-e2e-extended-shard-2`: 2).
- `test-multikueue-e2e-baseline` / `-extended`: `E2E_NPROCS=5` (`-extended-ray-autoscaling`: 3).
- Everything else: `E2E_NPROCS=1` (sequential).

Cluster-scoped object names are suffixed per parallel worker; namespaces are created per spec. Tests that *cannot* safely run in parallel (disruptive operator restarts, controller re-deploys) live under `test/e2e/multikueue/sequential/` and run via `make test-multikueue-e2e-sequential` ([issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200)).

## Extra images for MultiKueue suites

The MultiKueue `ClusterProfile` plugin specs use the **upstream** secretreader image, `registry.k8s.io/cluster-inventory-api/secretreader:${CLUSTERPROFILE_VERSION}`. It is mounted directly into the Kueue manager Pod (`hack/testing/e2e-common.sh`). pr-17686 (fixes #10390) removed Kueue's custom build of the plugin, the `kind-secretreader-plugin-image-build` dependency of `test-multikueue-e2e-sequential` and `CLUSTERPROFILE_PLUGIN_IMAGE_VERSION`. The custom build existed only for Kubernetes 1.34, which pr-17807 dropped first. The PR verified the specs with `GINKGO_ARGS=--focus=ClusterProfile.*plugins make test-multikueue-e2e-sequential` on 1.35, 1.36 and 1.37. The Ray-mini image is built by `kind-ray-project-mini-image-build` (top-level `Makefile`). There is no `test-multikueue-e2e-parallel-builds` target at kueue@a3b839e52.

## Flake patterns

### 10-second `Eventually` too tight

The e2e analogue of the integration pattern. [issue #6525](https://github.com/kubernetes-sigs/kueue/issues/6525) — "MultiKueue when Incremental mode Should run a job on worker if admitted" flaked on a 10-s timeout for an `AdmissionCheckState` transition. Fix: bump to `LongTimeout` (90 s). Quote from the incident: *"This failed on 10s timeout, which often isn't enough for e2e tests when the machines are under load. So, I would probably suggest to just bump timeout to LongTimeout and see if this repeats."*

### Visibility server race on small polls

[issue #3044](https://github.com/kubernetes-sigs/kueue/issues/3044) — `pull-kueue-test-e2e-main-1-31`: "Should allow fetching information about pending workloads in LocalQueue" timed out on a 5-s `Eventually`. Visibility API has its own latency profile; assertions on it should use `MediumTimeout` at minimum.

### Disruptive specs in a parallel suite

[issue #10200](https://github.com/kubernetes-sigs/kueue/issues/10200) — When new MultiKueue specs were added to the parallel suite without awareness of disruptive ones, total runtime climbed and flake rate rose. Disruptive specs go to `test/e2e/multikueue/sequential/`. Mark a new spec with `Disruptive` (and add a label filter) if it restarts operators, reconfigures webhooks, or otherwise mutates shared state.

### Waiting for webhooks after a restart or `caBundle` change

Sequential specs that restart Kueue or restore the webhook `caBundle` must wait until the **apiserver can actually call the webhooks**, not just for ready Pods or EndpointSlices, which do not mean stale connections have been dropped. Use `e2e.WaitForWebhookDataPath(ctx, k8sClient)`: a dry-run `ResourceFlavor` create retried for `LongTimeout`. `WaitForKueueAvailability` already calls it, after the webhook endpoint check. Then it also waits for leader election and for the garbage collector to watch Workloads[^test-util-behavioral-e2e-components.go]. pr-17847 removed `SetLocalQueueStopPolicyWithTimeout`, whose long timeout had been hiding exactly this wait in `default_config_test.go` (fixes issue-17819).

### Teardown order

Delete ClusterQueues **before** their LocalQueues in `AfterEach` when Variants or other quota-less Workloads can be recreated during teardown (ConcurrentAdmission). Otherwise the ClusterQueue can keep its `resource-in-use` finalizer and the cleanup times out (pr-17629; see [testing: Debugging flakes](testing.md#debugging-flakes)).

## Reproducing CI failures locally

1. **Copy the CI invocation.** Open the Prow URL (`https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/<PR>/<job>/<run>`) and scroll down to find the exact env vars passed to `./hack/testing/e2e-*.sh`. Reproduce locally with the same versions.
2. **Collect controller logs.** The replica count of the Kueue controller depends on the e2e config. The `baseline` and `extended` configs use 1 replica. The `default`, DRA and `multikueue/sequential` configs use 2 replicas[^test-e2e-config-baseline-kustomization.yaml][^test-e2e-config-default-kustomization.yaml]. The site testing guide says that e2e always runs 2 replicas; the code differs[^site-content-en-community-contribution_guidelines-testing.md]. Logs are at `kind-worker/pods/kueue-system_kueue-controller-manager*/manager/` and `kind-worker2/...`. Each log line includes `file:line`, e.g. `core/clusterqueue_controller.go:341`.
3. **Add CPU pressure.** `sudo apt install stress && /usr/bin/stress --cpu 80` alongside the test emulates Prow's resource pressure and surfaces timeout issues faster.
4. **Repeat.** `GINKGO_ARGS="--repeat=10"` or `--until-it-fails`.

Bot rerun commands (in the PR):

- `/test pull-kueue-test-e2e-main-1-35` — rerun one job ([PR #5414](https://github.com/kubernetes-sigs/kueue/pull/5414)).
- `/retest` — rerun all failed required.
- `/retest-required` — same, gated.

## Related pages

- [testing](testing.md) — the landing page.
- [testing-integration](testing-integration.md) — the cheaper tier.
- [multikueue](multikueue.md) — the feature exercised by the multikueue e2e suites.
- [topology-aware-scheduling](topology-aware-scheduling.md) — exercised by `test-tas-e2e-baseline` / `test-tas-e2e-extended`.
- [dashboard](dashboard.md) — the KueueViz UI exercised by `test-e2e-kueueviz`.
- [feature-gates](feature-gates.md) — what the sequential (customconfigs) suites toggle.

[^pr-14142]: [PR #14142](https://github.com/kubernetes-sigs/kueue/pull/14142)
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/make/test.mk)
[^hack-testing-e2e-test.sh]: [`hack/testing/e2e-test.sh`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/testing/e2e-test.sh)
[^hack-testing-e2e-common.sh]: [`hack/testing/e2e-common.sh`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/testing/e2e-common.sh)
[^pr-16348]: [PR #16348](https://github.com/kubernetes-sigs/kueue/pull/16348)
[^pr-17050]: [PR #17050](https://github.com/kubernetes-sigs/kueue/pull/17050)
[^pr-16753]: [PR #16753](https://github.com/kubernetes-sigs/kueue/pull/16753)
[^pr-16723]: [PR #16723](https://github.com/kubernetes-sigs/kueue/pull/16723)
[^pr-17822]: [PR #17822](https://github.com/kubernetes-sigs/kueue/pull/17822)
[^hack-testing-e2e-multikueue-test.sh]: [`hack/testing/e2e-multikueue-test.sh`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/hack/testing/e2e-multikueue-test.sh#L118-L154)
[^test-util-behavioral-e2e-components.go]: [`test/util/behavioral/e2e/components.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/util/behavioral/e2e/components.go#L244-L251)
[^test-e2e-sequential-baseline-ha_test.go]: [`test/e2e/sequential/baseline/ha_test.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/sequential/baseline/ha_test.go#L38)
[^test-e2e-config-baseline-kustomization.yaml]: [`test/e2e/config/baseline/kustomization.yaml`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/config/baseline/kustomization.yaml#L7-L9)
[^test-e2e-config-default-kustomization.yaml]: [`test/e2e/config/default/kustomization.yaml`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/test/e2e/config/default/kustomization.yaml#L11-L13)
[^site-content-en-community-contribution_guidelines-testing.md]: [Kueue testing guide](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/site/content/en/community/contribution_guidelines/testing.md)
