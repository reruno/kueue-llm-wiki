---
type: Guide
title: "Security — Supply Chain"
description: "Patterns from the 8 Supply Chain CVEs in `raw/cve/`. Smallest category in the corpus, but the one whose impact scales to every Kueue deployment because a compromised release artifact affects all downstream clusters at once."
tags: [code-security]
sources:
  - id: cve-corpus
    resource: CVE records of the Kubernetes ecosystem in raw/cve of the kueue-llm-wiki repository
    title: Kubernetes ecosystem CVE corpus
  - id: CVE-2020-8564
    resource: https://nvd.nist.gov/vuln/detail/CVE-2020-8564
  - id: CVE-2026-50166
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-50166
  - id: CVE-2026-52724
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-52724
  - id: CVE-2026-100704
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100704
  - id: CVE-2026-100833
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-100833
  - id: CVE-2026-105216
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105216
  - id: CVE-2026-105223
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-105223
  - id: CVE-2026-109358
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-109358
  - id: CVE-2026-107446
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-107446
  - id: CVE-2026-47218
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-47218
  - id: CVE-2026-113709
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-113709
  - id: pr-17377
    resource: https://github.com/kubernetes-sigs/kueue/pull/17377
  - id: pr-17736
    resource: https://github.com/kubernetes-sigs/kueue/pull/17736
  - id: pr-17729
    resource: https://github.com/kubernetes-sigs/kueue/pull/17729
  - id: issue-17728
    resource: https://github.com/kubernetes-sigs/kueue/issues/17728
  - id: issue-17748
    resource: https://github.com/kubernetes-sigs/kueue/issues/17748
  - id: pr-14142
    resource: https://github.com/kubernetes-sigs/kueue/pull/14142
  - id: ".github-workflows-sync-dependabot.yaml"
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.github/workflows/sync-dependabot.yaml
  - id: pr-17981
    resource: https://github.com/kubernetes-sigs/kueue/pull/17981
  - id: pkg-controller-admissionchecks-multikueue-multikueuecluster.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1169-L1210
  - id: ".github-workflows-release-utils.yml"
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.github/workflows/release-utils.yml#L685-L742
  - id: ".github-workflows-sbom.yaml"
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.github/workflows/sbom.yaml#L1-L24
  - id: CVE-2026-120306
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-120306
  - id: CVE-2026-119115
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-119115
  - id: CVE-2026-63121
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-63121
  - id: CVE-2026-123047
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123047
  - id: CVE-2026-126802
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-126802
  - id: CVE-2026-127073
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-127073
  - id: CVE-2026-53716
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53716
  - id: CVE-2026-53717
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-53717
  - id: CVE-2026-86464
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-86464
  - id: CVE-2026-123059
    resource: https://nvd.nist.gov/vuln/detail/CVE-2026-123059
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:14:37Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Security — Supply Chain

## Why this matters for Kueue

Two pipelines define Kueue's supply chain:

1. **Build & release** — `kubernetes-sigs/kueue` → container image at `registry.k8s.io/kueue/kueue:vX.Y.Z`. The release process is described in [release-process](release-process.md).
2. **Dependencies** — `go.mod` / `go.sum` — every Kubernetes client-go, controller-runtime, and integration SDK update flows through here. The `dependency-approvers` alias approves these files (see [review-practices](review-practices.md#owners-files-and-aliases)).

A compromise in either pipeline runs Kueue's controller pod with attacker-chosen code, inheriting the manager-role ClusterRole on every cluster running Kueue.

## Patterns to flag in review

From the shared `Security Code Patterns` block in supply-chain CVE files:

- **Image references without digest pinning** (`image: foo:latest`).
- **Missing image signature verification before admission.**

For the broader supply-chain surface, the additional patterns are:

- **`go.mod` updates without justification.** Every replace directive, every direct dependency added, every major version bump deserves an explicit reason in the PR body.
- **`go.sum` mutations divorced from `go.mod` changes** — sign of tampering.
- **Build-time scripts pulled from the internet** in `Dockerfile`, `Makefile`, or CI YAML (`curl ... | sh`). None should exist; verify on review.
- **Unpinned actions in GitHub workflows** (`uses: org/repo@main` rather than a SHA). Prow + the SIG infrastructure pin to SHAs by convention.

## Specific anti-patterns by CWE

### CWE-295 — Improper certificate validation

In Kueue, the canonical instances are:

- `tls.Config{InsecureSkipVerify: true}` anywhere in `pkg/`. Must never appear outside `_test.go` files. `git grep -n 'InsecureSkipVerify' pkg/` should return nothing.
- [multikueue](multikueue.md) kubeconfigs with `insecure-skip-tls-verify: true`. The controller rejects them: `validateKubeconfig` returns an error, and `loadClientConfig` gives the reason `InsecureKubeConfig`.[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go] Keep this check in review.
- HTTP clients constructed without a custom `TLSClientConfig` — relying on Go defaults is fine for HTTPS, but any custom transport that omits cert pinning when talking to a non-API-server endpoint is suspect.

### CWE-494 — Download of code without integrity check

- Tooling installs in `hack/` scripts that `curl | sh` are the canonical case. Audit `hack/tools/go.mod` and `hack/*.sh`.
- Helm chart dependencies — if Kueue's chart ever pulls a sub-chart, pin to digest, not version range.

## Release & artifact hygiene

Items that the project already does and reviewers should preserve:

- **Multi-arch images published to `registry.k8s.io/kueue/`** — the SIG infrastructure handles signing via the GCP KMS chain.
- **Reproducible builds** — `go build` with pinned Go version via `go.mod` and the `golang:1.27` builder image in `Dockerfile`.
- **SBOM and OpenVEX** — the `create-draft-release` job (ChatOps command `/create-draft-release`) runs the `generate-openvex` and `generate-sbom` actions. They upload `kueue.vex.json` and `kueue-vX.Y.Z.spdx.json` to the GitHub release. The `sbom.yaml` and `openvex.yaml` workflows run the same actions by hand (`workflow_dispatch`).[^.github-workflows-release-utils.yml][^.github-workflows-sbom.yaml]
- **Release notes** — every release lists CVE-fix references when present (none yet for Kueue itself).

- **Opt-in NetworkPolicy manifest** — since pr-14142 every release can ship `network-policies.yaml` (`kustomize build config/networkpolicy`, emitted by the `Makefile` artifacts target) next to `manifests.yaml`. It is an optional install, not part of `manifests.yaml` ([security-authn-authz: Opt-in NetworkPolicies (pr-14142)](security-authn-authz.md#opt-in-networkpolicies-pr-14142)).

Items that aren't yet routine but should be flagged for new code:

- **SLSA build provenance** — still open. SLSA attestation for releases is tracked as a KEP issue with follow-ups on API impact and consumer verification docs (issue-17748, plus #17749 and #17750, all open at this snapshot), on top of the older [issue #1466](https://github.com/kubernetes-sigs/kueue/issues/1466). GitHub release artifacts are not signed ([issue #1477](https://github.com/kubernetes-sigs/kueue/issues/1477)).

- **Cosign signature verification example** in install docs for users who run Kueue under a strict policy controller.

## Mitigation pattern in CVE corpus

> Pin all container images to their digest (`:tag@sha256:...`). Enable image signature verification via Cosign/Sigstore. Use admission webhooks to reject unsigned or unpinned images.

Applied to Kueue itself:

- The bundled `config/components/manager/kustomization.yaml` (dev tag `main`; `prepare-manifests` sets the release image) should reference `registry.k8s.io/kueue/kueue:vX.Y.Z@sha256:...` in release builds.
- Downstream installers (Helm chart, kustomize) should preserve the digest when pinning.

## 2026-09 additions

- **TLS verification silently off when a CA file is omitted.** Kuma `kumactl` (CVE-2026-50166, CWE-295) and Universal-mode `kuma-dp` (CVE-2026-52724, CWE-295), fixed in 2.7.26, 2.9.16, 2.11.14, 2.12.11, 2.13.7 (no CVSS): connecting to an HTTPS control plane without `--ca-cert-file` disabled peer verification and sent API or dataplane tokens over the unverified connection[^CVE-2026-50166][^CVE-2026-52724]. Rule: the absence of a trust anchor must fall back to the **system trust store or refuse**, never to `InsecureSkipVerify`. Applies to [multikueue](multikueue.md) kubeconfigs that omit `certificate-authority-data`; keep the existing `InsecureSkipVerify` grep.
- **Policy exception broader than the exception.** Kyverno 1.14.0-1.19.0, CVE-2026-100704 (CWE-863, 7.7, fixed 1.19.1): the `ImageValidatingPolicy` evaluator ignored `spec.images` and `spec.allowedValues` of a `PolicyException`, so an exception for one trusted image skipped signature verification for **every** image on the matched resource[^CVE-2026-100704]. Rule: an exemption must be applied at the granularity in which it is written, and sibling policy types that read the same field differently (partial versus whole) are a bug magnet. For Kueue: a `ManagedJobsNamespaceSelector` exclusion or an AdmissionCheck exemption must not widen from "this object" to "this namespace".
- **Container image substitution in confidential computing.** Contrast CVE-2026-100833 (CWE-20, 8.2): policy accepted `image_guest_pull` storage without a digest check, so a cluster administrator could swap images[^CVE-2026-100833]. Digest pinning only helps if the verifier enforces it.
- **Untrusted image or artifact formats parsed by the node runtime.** containerd CVE-2026-53493 (crafted OCI index graph, CWE-400/770/834) and CRI-O CVE-2026-92574 (checkpoint restore keeps checkpoint credentials, CWE-250, 8.8); see [security-denial-of-service](security-denial-of-service.md) and [security-authn-authz](security-authn-authz.md).
- **Control plane of a bundle-like source.** Flux source-controller CVE-2026-47680 and Fleet CVE-2026-93537 read or write outside their working directory from Git or bucket content; see [security-injection-and-input-validation](security-injection-and-input-validation.md).
- **CWE-494-style unverified download.** Envoy Gateway CVE-2026-53716/53717 fetch tenant-specified Wasm from a URL or OCI image where the optional sha256 check is not mandatory and no operator allow-list exists[^CVE-2026-53716][^CVE-2026-53717]. If Kueue ever fetches content named in a CR, require a digest and an allow-list.
- **Insecure defaults in shipped charts.** Eclipse aeriOS CVE-2026-86464 (CWE-798/1188, no CVSS): default Keycloak and PostgreSQL passwords and NodePort exposure in Helm and Docker Compose[^CVE-2026-86464]. Fix pattern: generated random credentials in a Secret and internal-only Services.

## 2026-10 additions

None of these libraries or runtimes is a Kueue dependency: `go-micro`, `maclof/kubernetes-client`, containerd and overlaybd appear in no `go.mod`/`go.sum` under `raw/kueue/` ([security: 2026-10 wave: what the 26 new CVEs add](security.md#2026-10-wave-what-the-26-new-cves-add)).

- **Insecure TLS as a library default.** go-micro before 6.0.0, CVE-2026-105216 (CWE-295, 7.4): the shared TLS helper set `InsecureSkipVerify: true` by default. That exposed gRPC transport, HTTP and RabbitMQ broker, and Consul or etcd registry traffic, including tokens, to man-in-the-middle[^CVE-2026-105216]. Rule: when a dependency bump or new dependency brings its own TLS helper, check its default. A `git grep InsecureSkipVerify pkg/` does not see defaults inside imported helpers, so read the helper.
- **Verification dropped when the kubeconfig has no CA.** maclof kubernetes-client 0.17.0 to before 0.32.0, CVE-2026-105223 (CWE-295, 7.4): `parseKubeconfig()` turned verification off when `certificate-authority-data` was missing and ignored `insecure-skip-tls-verify`[^CVE-2026-105223]. This is the third instance of the Kuma rule above. client-go falls back to system roots in this case, and Kueue's [multikueue](multikueue.md) `validateKubeconfig` additionally rejects `insecure-skip-tls-verify: true` and CA *file* paths.
- **World-writable files from a privileged installer.** Edgeless Contrast 1.8.0 to before 1.24.1, CVE-2026-109358 (CWE-732, 7.8): the node installer wrote the containerd config with mode `0666`, so a local unprivileged user could change the `runc` path and escalate[^CVE-2026-109358]. Kueue's `pkg/` and `cmd/` contain no `os.WriteFile` calls outside `_test.go` files; webhook serving certificates are written by the vendored `open-policy-agent/cert-controller`. Rule: file modes in new code are reviewed like RBAC.
- **Untrusted image formats parsed by the runtime.** containerd overlaybd <= 1.0.18, CVE-2026-107446 (CWE-190, 6.8): an integer overflow in `do_load_index` on `index_bytes` led to an out-of-bounds heap access from an untrusted registry blob[^CVE-2026-107446]. This is a node-side issue and reinforces digest pinning of every image Kueue's charts reference, including KueueViz.

## 2026-10-21 additions

None of the 20 new entries is in a Kueue dependency ([security: 2026-10-21 wave: what the 20 new CVEs add](security.md#2026-10-21-wave-what-the-20-new-cves-add)). Two supply-chain lessons:

- **Trusted-artefact path reachable from an image.** runwasi < 0.6.1, CVE-2026-47218 (CWE-502): precompiled Wasmtime bytes in an OCI image layer were treated as the shim's own precompile cache and run as native code[^CVE-2026-47218]. Integrity decisions must depend on where bytes came from, not on their format.
- **Tooling loaded from the input repository.** Argo CD CVE-2026-113709: Helm downloader plugins loaded from a repository-controlled `configHome`[^CVE-2026-113709]. Kueue's own build pins its tools in `hack/tools` and builds the API linter with the repository's Go toolchain (`GOTOOLCHAIN=$(go env GOVERSION)`, pr-17377), so a stale local toolchain cannot silently build the linter. See [code-quality](code-quality.md).

## CI workflows that write to PR branches (2026-10)

`.github/workflows/sync-dependabot.yaml` regenerates files after a Dependabot version bump and pushes them to the PR branch. PR-head code, `make` and a write token together are the classic risky Actions pattern. Since pr-17981 the workflow keeps them apart in two jobs[^pr-17981][^.github-workflows-sync-dependabot.yaml]:

- `generate` has `contents: read` and `persist-credentials: false`. It checks out the PR head commit and runs `make sync-hugo-version` or `make manifests update-helm`. It uploads the result as a patch artifact.
- `push` has `contents: write` and runs only git. It applies the patch to the same head commit. It fails if the patch changes a file other than `netlify.toml`, `config/components/**.yaml` or `charts/kueue/templates/**`. Then it pushes to the PR branch.

pr-17736 moved the trigger from `pull_request_target` to `pull_request`. GitHub will block `pull_request_target` by default in public repositories from 2026-12-02, and GitHub recommends `pull_request` for workflows that do not serve forks. Dependabot branches are in-repo, so `pull_request` still runs[^pr-17736][^issue-17728]. The `generate` job condition is the guard: the PR author **and** the triggering actor must be `dependabot[bot]`, the PR must carry `ok-to-test`, and the PR title must name `hugo` or `sigs.k8s.io/controller-tools`. Since pr-17729 a `labeled` event counts only for `ok-to-test`. A per-PR `concurrency` group on the `generate` job lets a newer run cancel an older run. Review rule for any workflow that pushes: keep the actor checks, never widen the trigger to forks, and do not run repository code in a job that has a write token.

## 2026-11-24 additions

- **Build steps that share the worker's namespaces** (Beta9, CVE-2026-120306, CWE-269/653, Critical 9.9). Buildah ran tenant `RUN` lines with `BUILDAH_ISOLATION=chroot`, which changes only the filesystem root, as uid 0 with `CAP_DAC_OVERRIDE` inside a privileged worker pod. `/proc/1/root` gave write access to the worker's runtime binaries and ServiceAccount token. The fix (worker 0.1.756) uses OCI isolation with private PID, IPC and network namespaces[^CVE-2026-120306]. **Kueue check:** Kueue builds no tenant images, but its own `hack/` and CI jobs run untrusted PR code. They must not run privileged or share namespaces with credentialed pods.
- **Approval policy that trusts an unvalidated reference kind** (aws-privateca-issuer, CVE-2026-119115, fixed 1.10.1): require exact `issuerRef.kind` and a match with the referenced issuer[^CVE-2026-119115].
- **Reject-lists for image registries must normalise case** (Kubewarden, CVE-2026-63121, fixed 2.1.2)[^CVE-2026-63121]. Prefer allow-lists for registries and base images.
- **Helm chart secrets in ConfigMaps** (BaSyx, CVE-2026-123047) and hardcoded credentials in shipped software (NextScan, CVE-2026-126802): audit Kueue's chart and default manifests for both. One BaSyx chart (CVE-2026-123059) has no fixed release, so the remediation is to migrate charts, a reminder that chart deprecation must be communicated[^CVE-2026-123047][^CVE-2026-123059][^CVE-2026-126802].
- **Unrestricted manifests applied by a deployment tool** (BuildPiper, CVE-2026-127073, fixed 2.7.0): cluster-admin ClusterRoleBinding via an "additional manifest" field[^CVE-2026-127073].

## Related pages

- [security](security.md)
- [security-code-patterns](security-code-patterns.md)
- [release-process](release-process.md)
- [review-practices](review-practices.md)

[^CVE-2026-50166]: [CVE-2026-50166](https://nvd.nist.gov/vuln/detail/CVE-2026-50166)
[^CVE-2026-52724]: [CVE-2026-52724](https://nvd.nist.gov/vuln/detail/CVE-2026-52724)
[^CVE-2026-100704]: [CVE-2026-100704](https://nvd.nist.gov/vuln/detail/CVE-2026-100704)
[^CVE-2026-100833]: [CVE-2026-100833](https://nvd.nist.gov/vuln/detail/CVE-2026-100833)
[^CVE-2026-53716]: [CVE-2026-53716](https://nvd.nist.gov/vuln/detail/CVE-2026-53716)
[^CVE-2026-53717]: [CVE-2026-53717](https://nvd.nist.gov/vuln/detail/CVE-2026-53717)
[^CVE-2026-86464]: [CVE-2026-86464](https://nvd.nist.gov/vuln/detail/CVE-2026-86464)
[^CVE-2026-105216]: [CVE-2026-105216](https://nvd.nist.gov/vuln/detail/CVE-2026-105216)
[^CVE-2026-105223]: [CVE-2026-105223](https://nvd.nist.gov/vuln/detail/CVE-2026-105223)
[^CVE-2026-109358]: [CVE-2026-109358](https://nvd.nist.gov/vuln/detail/CVE-2026-109358)
[^CVE-2026-107446]: [CVE-2026-107446](https://nvd.nist.gov/vuln/detail/CVE-2026-107446)
[^CVE-2026-47218]: [CVE-2026-47218](https://nvd.nist.gov/vuln/detail/CVE-2026-47218)
[^CVE-2026-113709]: [CVE-2026-113709](https://nvd.nist.gov/vuln/detail/CVE-2026-113709)
[^pr-17736]: [PR #17736](https://github.com/kubernetes-sigs/kueue/pull/17736)
[^issue-17728]: [issue #17728](https://github.com/kubernetes-sigs/kueue/issues/17728)
[^pr-17981]: [PR #17981](https://github.com/kubernetes-sigs/kueue/pull/17981)
[^.github-workflows-sync-dependabot.yaml]: [.github/workflows/sync-dependabot.yaml](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.github/workflows/sync-dependabot.yaml#L6-L96)
[^pkg-controller-admissionchecks-multikueue-multikueuecluster.go]: [pkg/controller/admissionchecks/multikueue/multikueuecluster.go](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/multikueuecluster.go#L1169-L1210)
[^.github-workflows-release-utils.yml]: [.github/workflows/release-utils.yml](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.github/workflows/release-utils.yml#L685-L742)
[^.github-workflows-sbom.yaml]: [.github/workflows/sbom.yaml](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.github/workflows/sbom.yaml#L1-L24)
[^CVE-2026-120306]: [CVE-2026-120306](https://nvd.nist.gov/vuln/detail/CVE-2026-120306)
[^CVE-2026-119115]: [CVE-2026-119115](https://nvd.nist.gov/vuln/detail/CVE-2026-119115)
[^CVE-2026-63121]: [CVE-2026-63121](https://nvd.nist.gov/vuln/detail/CVE-2026-63121)
[^CVE-2026-123047]: [CVE-2026-123047](https://nvd.nist.gov/vuln/detail/CVE-2026-123047)
[^CVE-2026-123059]: [CVE-2026-123059](https://nvd.nist.gov/vuln/detail/CVE-2026-123059)
[^CVE-2026-126802]: [CVE-2026-126802](https://nvd.nist.gov/vuln/detail/CVE-2026-126802)
[^CVE-2026-127073]: [CVE-2026-127073](https://nvd.nist.gov/vuln/detail/CVE-2026-127073)
