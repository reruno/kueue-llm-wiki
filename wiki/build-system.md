---
type: Guide
title: Build system
description: "The Kueue make targets for build, code generation, lint, verify, tests, images, Helm and release, with the hack/make fragments and the tool pins."
tags: [developer-workflow]
sources:
  - id: Makefile
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile
  - id: hack-make-deps.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/make/deps.mk
  - id: hack-make-test.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/make/test.mk
  - id: hack-make-verify.mk
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/make/verify.mk
  - id: hack-tools-installer-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools-installer/README.md
  - id: hack-processing-plan.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/processing-plan.yaml
  - id: pr-14127
    resource: https://github.com/kubernetes-sigs/kueue/pull/14127
  - id: pr-18137
    resource: https://github.com/kubernetes-sigs/kueue/pull/18137
  - id: pr-18066
    resource: https://github.com/kubernetes-sigs/kueue/pull/18066
  - id: pr-21265
    resource: https://github.com/kubernetes-sigs/kueue/pull/21265
  - id: pr-21370
    resource: https://github.com/kubernetes-sigs/kueue/pull/21370
  - id: hack-tools-go.mod
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools/go.mod#L24-L49
  - id: hack-tools-installer-data.json
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools-installer/data.json
  - id: hack-tools-mdtoc-generate.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools/mdtoc/generate.sh#L28-L30
  - id: hack-helm-chart-package.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/helm-chart-package.sh#L25-L27
  - id: Makefile-include
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L148-L156
  - id: Makefile-help
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L131-L146
  - id: Makefile-vars
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L24-L126
  - id: Makefile-dev
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L128-L380
  - id: Makefile-gen
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L158-L239
  - id: Makefile-img
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L251-L335
  - id: Makefile-rel
    resource: https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L382-L475
  - id: pr-21333
    resource: https://github.com/kubernetes-sigs/kueue/pull/21333
  - id: hack-make-verify.mk-L146
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk#L146-L147
  - id: hack-make-verify.mk-L410
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk#L410-L416
  - id: hack-testing-verify-commit-subjects.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/testing/verify-commit-subjects.sh#L33-L57
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "71dbd206ee043505f32cd83987c363a1836dc69b"
---

# Build system

Kueue builds, generates, tests and releases through GNU Make. This page lists the targets that a developer uses and the files that they write. All line references are at commit `71dbd206e`.

## The Makefile and its fragments

The top-level `Makefile` defines the build, generation, image, deployment and release targets. It includes four fragments from `hack/make/`[^Makefile-include]:

| Fragment | Content |
|---|---|
| `hack/make/deps.mk` | The tool targets (`controller-gen`, `ginkgo`, `kind`, `helm`, ...), the `dep-crds` target that copies CRDs of other projects into `dep-crds/`, and the version variables of tools and operators. |
| `hack/make/test.mk` | Unit, fuzz, integration, e2e and performance targets. See [testing](testing.md). |
| `hack/make/kueue-priority-booster.mk` | Targets of the experimental `kueue-priority-booster` component. |
| `hack/make/verify.mk` | `make verify`, the lint targets and the checks that it runs. |

[PR #14127](https://github.com/kubernetes-sigs/kueue/pull/14127) moved the old top-level `Makefile-deps.mk` and `Makefile-test.mk` into `hack/make/`[^pr-14127]. Old issues and PRs still use the old names.

History: an older fragment, `hack/make/kueue-populator.mk`, had the targets of the experimental `kueue-populator`. [PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370) removed the populator from this repository, because `kueue-addons` maintains it now[^pr-21370].

`make help` prints every target that has a `##` comment, grouped by the `##@` headings[^Makefile-help].

### Shell and global variables

| Variable | Value | Note |
|---|---|---|
| `SHELL`, `.SHELLFLAGS` | `/usr/bin/env bash -o pipefail`, `-ec` | A failed command or pipe stops the recipe. |
| `MAKE_TIMING` | `1` when `CI` is truthy, else `0` | With `1`, `SHELL` is `hack/make-timed-shell.sh`, which logs a `make-timing` line for each recipe. |
| `SED` | `gsed` if it exists, else `sed` | The Makefile stops if the `sed` is not GNU sed (`brew install gnu-sed` on macOS). |
| `GIT_TAG` | `git describe --tags --dirty --always` | Image tag and version string. |
| `BIN_DIR`, `ARTIFACTS`, `RELEASE_ARTIFACTS` | `bin/`, `artifacts/`, `release-artifacts/` | Tools go to `bin/`. Test reports and coverage go to `$(ARTIFACTS)`. |
| `LD_FLAGS` | `-X sigs.k8s.io/kueue/pkg/version.{GitVersion,GitCommit,BuildDate}` | Each Go binary reports the build version. |
| `RELEASE_VERSION`, `RELEASE_BRANCH` | `v0.21.2`, `main` on `main` | Edit both before `make prepare-release-branch`. `APP_VERSION` is `RELEASE_VERSION` without the `v`. |

Sources: the variables are at the top of the `Makefile`[^Makefile-vars].

## Everyday targets

| Target | What it does |
|---|---|
| `make build` | Builds `bin/manager` from `cmd/kueue/main.go`. |
| `make run` | Runs `compile-crd-manifests generate fmt vet`, then `go run cmd/kueue/main.go` against the current kubeconfig. |
| `make all` | `generate fmt vet build`. |
| `make kueuectl` | Builds `bin/kubectl-kueue` from `cmd/kueuectl/main.go`. See [kueuectl](kueuectl.md). |
| `make fmt`, `make vet` | `go fmt ./...` and `go vet ./...`. |
| `make install`, `make uninstall` | Apply or delete the CRDs (`config/components/crd`) with `kubectl apply --server-side`. `install-alpha-crds` does the same for `config/components/crd/alpha`. |
| `make deploy`, `make undeploy` | Apply or delete `config/default` in the current kubectl context, with the images of this build. See [deployment](deployment.md). |
| `make prometheus` | Applies `config/prometheus` (the `ServiceMonitor`). |
| `make site-server` | Runs the Hugo documentation site locally from `site/`. |

History: the `make importer-build` target built `bin/importer`. [PR #21265](https://github.com/kubernetes-sigs/kueue/pull/21265) removed the importer and its targets, because `kueue-addons` maintains it now[^pr-21265]. See [importer](importer.md).

Sources: `Makefile` lines 128–380 and 534–536[^Makefile-dev].

## Generated code and manifests

Most generated files are checked in. `make verify` fails when one of them is out of date (see [Verify and lint](#verify-and-lint)).

| Target | Tool | Writes |
|---|---|---|
| `make generate-code` | `controller-gen object`, then `hack/tools/code-generator/generate.sh` | `zz_generated.deepcopy.go` under `apis/`, and the typed clients, listers, informers and apply configurations in `client-go/`. |
| `make manifests` | `controller-gen` (runs `generate-code` first) | CRDs for `apis/kueue/v1beta2`, `apis/visibility` and `apis/config` into `config/components/crd/bases`; alpha CRDs (`apis/kueue/v1alpha1`) into `config/components/crd/alpha/bases`; the `manager-role` ClusterRole into `config/components/rbac`; the webhook configurations into `config/components/webhook`. The RBAC and webhook markers come from `pkg/controller`, `pkg/webhooks`, `pkg/util/cert`, `pkg/visibility` and `pkg/config`. |
| `make compile-crd-manifests` | `kubectl kustomize` | `config/components/crd/_output/crds-with-webhooks.yaml` and `crds-alpha.yaml`. envtest and `update-helm` read these files. |
| `make update-helm` | `bin/yaml-processor` with `hack/processing-plan.yaml` | The CRD, RBAC, webhook and other templates under `charts/kueue/templates/`. |
| `make generate-mocks` | `mockgen` | `internal/mocks/` for `jobframework.GenericJob` and its optional interfaces, `core.ResourceFlavorUpdateWatcher`, and the scheduler simulator types. |
| `make generate-apiref` | `genref` | The API reference under `site/content/en/docs/reference`. |
| `make generate-kueuectl-docs` | `kueuectl-docs` | `site/content/en/docs/reference/kubectl-kueue/commands`. |
| `make generate-helm-docs` | `helm-docs` | `charts/kueue/README.md` from `README.md.gotmpl` and the `# --` comments in `values.yaml`. |
| `make generate-metrics-tables` | `bin/metricsdoc` | `site/content/en/docs/reference/metrics.md` from `pkg/metrics`. |
| `make generate-featuregates` | `hack/tools/compatibility-lifecycle/generate.sh` | `test/compatibility_lifecycle/reference/versioned_feature_list.yaml` and the site copy, from `pkg/features/kube_features.go`. See [feature-gates](feature-gates.md). |
| `make generate` | — | All of the above except `manifests` and `update-helm`: `generate-mocks generate-apiref generate-code generate-kueuectl-docs generate-helm-docs generate-metrics-tables generate-featuregates`. |
| `make toc-update` | `mdtoc` | The tables of contents in the Markdown files under `keps/`. The files in `hack/tools/mdtoc/.notableofcontents` are not changed[^hack-tools-mdtoc-generate.sh]. |

Sources: `Makefile` lines 158–239 and 538–562[^Makefile-gen].

After an API change, run `make generate manifests update-helm`, in this order or together. A CRD change that skips `update-helm` leaves the Helm chart behind the kustomize manifests.

### How `update-helm` works

`hack/processing-plan.yaml` lists each input glob (for example `config/components/crd/bases/*.yaml`), its output folder in `charts/kueue/templates/`, and a list of operations. The operations insert Helm template text into the generated YAML. Examples: the CRD conversion webhook that points at `{{ include "kueue.fullname" . }}-webhook-service`, the `cert-manager.io/inject-ca-from` annotation inside `{{- if .Values.enableCertManager }}`, and the chart labels[^hack-processing-plan.yaml]. To change what the chart renders for a generated object, edit the processing plan, not the template file.

## Tools and their versions

Tools are installed into `bin/` on demand. Each tool target is a prerequisite of the targets that use it, so a fresh checkout needs only Go, Python 3, GNU Make and (for images and e2e) Docker or Podman.

`hack/make/deps.mk` reads most tool versions from `hack/tools/go.mod` with `hack/tools-installer/module_version.py`. It reads the operator versions for e2e (JobSet, Kubeflow, KubeRay, AppWrapper, LWS, Spark operator, cert-manager, ...) from the main `go.mod`[^hack-make-deps.mk]. A Dependabot bump of `go.mod` therefore also changes the operator version that e2e installs.

| Tool | Pin at `71dbd206e`[^hack-tools-go.mod] | How it is installed |
|---|---|---|
| golangci-lint | v2.16.0 | Upstream release binary with a SHA256 check (`install.py`). |
| gotestsum | v1.13.0 | Release binary. |
| kind | v0.33.0 | Release binary. |
| yq | v4.55.1 | Release binary. |
| mdtoc, helm-docs | v1.4.0, v1.15.1 | Release binary. |
| helm | v4.3.3 | Release archive from `get.helm.sh` with its `.sha256sum`[^pr-18066]. |
| controller-gen | controller-tools v0.23.0 | Built from source (`source.sh`). |
| setup-envtest | v0.25.3 | Built from source. |
| ginkgo | v2.37.0 | Built from source. |
| mockgen | go.uber.org/mock v0.6.0 | Built from source. |
| hugo | v0.172.3 | `go install -tags extended` (needs CGO). |
| kubectl | `v$(E2E_K8S_FULL_VERSION)` (1.36.4 by default) | Downloaded for the e2e Kubernetes version. |

`install.py` downloads the pinned release and checks its SHA256 against the upstream checksum file. `hack/tools-installer/data.json` gives the release assets and the checksum file of each tool[^hack-tools-installer-data.json]. If the download fails with HTTP 408, 429, 5xx or a network error, or the platform has no release, it builds the same version from source. A checksum mismatch always fails[^hack-tools-installer-README.md][^pr-18137]. `make verify-ci-tools` tests this logic without network.

`golangci-lint-kal` (the Kubernetes API linter for `make lint-api`) is a custom golangci-lint build from `hack/testing/kal-linter/.custom-gcl.yaml`. It is built with `GOTOOLCHAIN=$(go env GOVERSION)` and rebuilt only when the Go version, the golangci-lint version or the config changes.

Network steps (`go mod download`, envtest downloads, tool downloads) run through `hack/testing/retry.sh`. `ENVTEST_RETRY_ATTEMPTS` (default 7) controls the envtest download.

## Verify and lint

`make verify` is the presubmit check. It runs in three phases[^hack-make-verify.mk]:

1. **Regenerate.** `verify-tree-prereqs` runs the targets that write checked-in files: `verify-go-prereqs` (`generate-code`, `generate-mocks`), `verify-docs-prereqs` (API reference, kueuectl docs, metrics tables, feature gates, `sync-hugo-version`, `toc-update`) and `verify-helm-prereqs` (`compile-crd-manifests`, `update-helm`, `prepare-release-branch`).
2. **Check.** `verify-checks` runs the read-only checks with `make -j $(VERIFY_NPROCS)` (default 8) and `GOMAXPROCS=2`. Each check waits only for the generators of its own inputs. `hack/make-failure-summary.sh` repeats the failed targets at the end of the log.
3. **Clean tree.** `git diff --exit-code` and a check for untracked files run on `PATHS_TO_VERIFY`: `config/components apis charts/kueue client-go keps site/ netlify.toml test/compatibility_lifecycle internal/mocks`.

Lint and check targets that you can also run alone:

| Target | Check |
|---|---|
| `make ci-lint` | golangci-lint with `.golangci.yaml` on every Go module. `make lint-fix` applies the automatic fixes. |
| `make lint-api` | The Kubernetes API linter (`golangci-lint-kal`) on the API types. `make lint-api-fix` applies the fixes. |
| `make fmt-verify` | `gofmt` on the files that `git ls-files` lists. |
| `make shell-lint` | shellcheck in a container. |
| `make helm-lint`, `make helm-verify`, `make helm-unit-test` | `helm lint`, rendering with many value combinations, and the helm-unittest suites in `charts/kueue/tests`. |
| `make gomod-verify` | `go mod tidy` leaves `go.mod` and `go.sum` unchanged. |
| `make verify-skills-lint` | skillsaw on the agent skills. |
| `make verify-commit-subjects` | Fails when a commit of the pull request has `(#<number>)` in its subject. `make verify-commit-subjects-test` tests the script without network. |

To add a new check, put a generator under one of the `verify-*-prereqs` targets, and a read-only check under `verify-checks`. The comment above `verify` in `hack/make/verify.mk` gives the rules. See [code-quality](code-quality.md#11-tooling-that-enforces-the-bar) for the linters and [testing](testing.md#presubmit-verification-not-tests-but-co-gated) for the history of the verify changes.

### Commit subjects without a PR number

`make verify` runs `verify-commit-subjects` and `verify-commit-subjects-test` in its check phase[^hack-make-verify.mk-L146][^hack-make-verify.mk-L410]. The script `hack/testing/verify-commit-subjects.sh` works only in a Prow presubmit. When `PULL_BASE_SHA` or `PULL_PULL_SHA` is empty, it prints "Skipped" and exits with 0. Else it reads the non-merge commits of `PULL_BASE_SHA..PULL_PULL_SHA` and fails if a subject matches `\(#[0-9]+\)`[^hack-testing-verify-commit-subjects.sh].

The reason: GitHub adds `(#<pull>)` to the squash commit subject at merge. A subject that already has a number then has two numbers, and the release-notes tool uses the first one. This occurred in the v0.20.11 release notes. The manual cherry-pick PR #21048 reused the subject of the main commit of PR #19068, and the notes linked PR #19068 instead of PR #21048. PR #21333 added the check[^pr-21333]. A number only in the commit body, or `#123` without parentheses, passes.

## Tests

The test targets are in `hack/make/test.mk`[^hack-make-test.mk]:

| Target | Tier |
|---|---|
| `make test` | Unit tests with `-race`, `gotestsum`, JUnit and coverage. `GO_TEST_TARGET` narrows the packages. |
| `make test-fuzz` | Every `Fuzz*` function, `FUZZTIME` each. |
| `make test-integration`, `-baseline`, `-extended` | envtest suites under `test/integration/singlecluster`. |
| `make test-multikueue-integration` | envtest suites under `test/integration/multikueue`. |
| `make test-e2e-baseline`, `test-e2e-extended`, `test-multikueue-e2e-*`, `test-tas-e2e-*`, `test-e2e-sequential-*`, `test-e2e-dra-*`, ... | kind-based e2e suites. |
| `make test-performance-scheduler`, `test-tas-performance-scheduler`, ... | Scheduler performance runs. |

[testing](testing.md), [testing-integration](testing-integration.md), [testing-e2e](testing-e2e.md) and [testing-performance](testing-performance.md) give the knobs of each tier.

## Images

All images build with `docker buildx` (`DOCKER_BUILDX_CMD`). `IMAGE_BUILD_RETRY` retries a build when its output matches `REGISTRY_RETRIABLE_ERRORS` (timeouts, 5xx, `429`, stream resets).

| Target | Result |
|---|---|
| `make image-build` | The manager image for `PLATFORMS` (`linux/amd64,linux/arm64,linux/s390x,linux/ppc64le`), tagged `$(IMAGE_REPO):$(GIT_TAG)` and `$(IMAGE_REPO):$(RELEASE_BRANCH)`. The builder image comes from `hack/images/golang/Dockerfile` and the base image from `hack/images/distroless/Dockerfile`. |
| `make kind-image-build` | `image-build` for the host platform only, with `--load`. Use it before local e2e. |
| `make image-push` | `image-build` with `--push`. |
| `make kueueviz-image`, `kueue-priority-booster-image` | Host-platform images of the other components. The `*-image-build` and `*-image-push` variants build all platforms. |
| `make image-presubmit` | The presubmit images (`image-build`, `kueueviz-image`, `kueue-priority-booster-image`) in one buildx builder, with bounded Go parallelism. |
| `make image-pushing-postsubmit` | What Cloud Build runs after a merge or a tag: `image-push`, `helm-chart-push`, `kueueviz-image-push`, `kueue-priority-booster-image-push`. |

History: the `importer-image` and `kueue-populator-image` targets were removed together with the importer ([PR #21265](https://github.com/kubernetes-sigs/kueue/pull/21265)) and the populator ([PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370))[^pr-21265][^pr-21370].

`IMAGE_REGISTRY` defaults to the staging registry `us-central1-docker.pkg.dev/k8s-staging-images/kueue`. Override it to push to your own registry, for example `IMAGE_REGISTRY=ghcr.io/me make image-local-push`. Sources: `Makefile` lines 24–55, 251–335 and 477–532[^Makefile-img].

## Helm chart targets

| Target | What it does |
|---|---|
| `make update-helm` | Regenerates the chart templates from the kustomize output (see above). |
| `make generate-helm-docs` | Regenerates `charts/kueue/README.md`. |
| `make helm-chart-package` | `hack/helm-chart-package.sh`: packages the `kueue` and `kueue-priority-booster` charts with the image registry and tag of this build. |
| `make helm-chart-push` | `helm-chart-package` with `HELM_CHART_PUSH=true`: pushes the charts as OCI artifacts to `HELM_CHART_REPO`. The default is the staging registry with `/charts`. `IMAGE_REGISTRY` does not change it[^hack-helm-chart-package.sh]. |

See [deployment](deployment.md#helm-chart) for the chart values.

## Release targets

| Target | What it does |
|---|---|
| `make prepare-release-branch` | Writes `RELEASE_VERSION`, `APP_VERSION` and `RELEASE_BRANCH` into `README.md`, `site/hugo.toml`, `charts/kueue/Chart.yaml`, the image tags in `charts/kueue/values.yaml` and the kustomizations, the KueueViz `package.json` files and the experimental `kueue-priority-booster` chart. On a `release-0.X` branch it also rewrites README docs links to `/v0.X/docs/`. |
| `make artifacts` | `verify-git-tag`, then the packaged charts, the rendered manifests of each `config/` overlay and the `kubectl-kueue` binaries for `CLI_PLATFORMS`, into `$(ARTIFACTS)`. |
| `make release-artifacts` | `artifacts` with `ARTIFACTS=release-artifacts`. `/create-draft-release` uploads this folder. |
| `make update-security-insights` | Writes the release date, commit and SBOM URL into `SECURITY-INSIGHTS.yaml`. |

`make verify` runs `prepare-release-branch`, so the version strings in the tree must match the `Makefile` variables. Sources: `Makefile` lines 382–475[^Makefile-rel]. [release-process](release-process.md#from-tag-to-published-release) describes how the release workflow uses these targets.

## Related pages

- [testing](testing.md) — the test tiers and their knobs.
- [deployment](deployment.md) — the kustomize overlays and the Helm chart that the build produces.
- [release-process](release-process.md) — the release workflow and the image promotion.
- [code-quality](code-quality.md) — the review bar and the linters.
- [feature-gates](feature-gates.md) — the source of `make generate-featuregates`.

[^Makefile-include]: [`Makefile` L148-L156](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L148-L156)
[^Makefile-help]: [`Makefile` L131-L146](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L131-L146)
[^Makefile-vars]: [`Makefile` L24-L126](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L24-L126)
[^Makefile-dev]: [`Makefile` L128-L380](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L128-L380) and [L534-L536](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L534-L536)
[^Makefile-gen]: [`Makefile` L158-L239](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L158-L239) and [L538-L562](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L538-L562)
[^Makefile-img]: [`Makefile` L251-L335](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L251-L335) and [L477-L532](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L477-L532)
[^Makefile-rel]: [`Makefile` L382-L475](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/Makefile#L382-L475)
[^hack-tools-go.mod]: [`hack/tools/go.mod` L24-L49](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools/go.mod#L24-L49)
[^hack-tools-installer-data.json]: [`hack/tools-installer/data.json`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools-installer/data.json)
[^hack-tools-mdtoc-generate.sh]: [`hack/tools/mdtoc/generate.sh` L28-L30](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools/mdtoc/generate.sh#L28-L30)
[^hack-helm-chart-package.sh]: [`hack/helm-chart-package.sh` L25-L27](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/helm-chart-package.sh#L25-L27)
[^hack-processing-plan.yaml]: [`hack/processing-plan.yaml`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/processing-plan.yaml)
[^hack-make-deps.mk]: [`hack/make/deps.mk` L17-L55](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/make/deps.mk#L17-L55)
[^hack-make-test.mk]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/make/test.mk)
[^hack-make-verify.mk]: [`hack/make/verify.mk` L55-L165](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/make/verify.mk#L55-L165)
[^hack-tools-installer-README.md]: [`hack/tools-installer/README.md`](https://github.com/kubernetes-sigs/kueue/blob/71dbd206ee043505f32cd83987c363a1836dc69b/hack/tools-installer/README.md)
[^pr-14127]: [PR #14127](https://github.com/kubernetes-sigs/kueue/pull/14127)
[^pr-18137]: [PR #18137](https://github.com/kubernetes-sigs/kueue/pull/18137)
[^pr-18066]: [PR #18066](https://github.com/kubernetes-sigs/kueue/pull/18066)
[^pr-21265]: [PR #21265](https://github.com/kubernetes-sigs/kueue/pull/21265)
[^pr-21370]: [PR #21370](https://github.com/kubernetes-sigs/kueue/pull/21370)
[^pr-21333]: [PR #21333](https://github.com/kubernetes-sigs/kueue/pull/21333)
[^hack-make-verify.mk-L146]: [`hack/make/verify.mk` L146-L147](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk#L146-L147)
[^hack-make-verify.mk-L410]: [`hack/make/verify.mk` L410-L416](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/make/verify.mk#L410-L416)
[^hack-testing-verify-commit-subjects.sh]: [`hack/testing/verify-commit-subjects.sh` L33-L57](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/hack/testing/verify-commit-subjects.sh#L33-L57)
