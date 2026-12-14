---
type: Reference
title: "API versions: v1beta1 → v1beta2"
description: "Kueue's `kueue.x-k8s.io`, visibility and Configuration APIs moved from `v1beta1` to `v1beta2`: v0.15 served v1beta2, v0.16 stored it, v0.20 stopped serving v1beta1, and v0.21.0 deleted v1beta1 (pr-16485), so every stored object must be at v1beta2 and `status.storedVersions` trimmed before that upgrade; the page also covers the alpha APIs and the generated client-go."
tags: [start-here]
sources:
  - id: pr-14558
    resource: https://github.com/kubernetes-sigs/kueue/pull/14558
  - id: pr-14720
    resource: https://github.com/kubernetes-sigs/kueue/pull/14720
  - id: pr-13224
    resource: https://github.com/kubernetes-sigs/kueue/pull/13224
  - id: pr-15913
    resource: https://github.com/kubernetes-sigs/kueue/pull/15913
  - id: pr-16300
    resource: https://github.com/kubernetes-sigs/kueue/pull/16300
  - id: pr-16168
    resource: https://github.com/kubernetes-sigs/kueue/pull/16168
  - id: pr-16485
    resource: https://github.com/kubernetes-sigs/kueue/pull/16485
  - id: issue-13957
    resource: https://github.com/kubernetes-sigs/kueue/issues/13957
  - id: pr-16489
    resource: https://github.com/kubernetes-sigs/kueue/pull/16489
  - id: pr-16984
    resource: https://github.com/kubernetes-sigs/kueue/pull/16984
  - id: issue-16983
    resource: https://github.com/kubernetes-sigs/kueue/issues/16983
  - id: pr-15371
    resource: https://github.com/kubernetes-sigs/kueue/pull/15371
  - id: pr-14445
    resource: https://github.com/kubernetes-sigs/kueue/pull/14445
  - id: pr-14449
    resource: https://github.com/kubernetes-sigs/kueue/pull/14449
  - id: hack-migrate-to-v1beta2.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/migrate-to-v1beta2.sh
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-17159
    resource: https://github.com/kubernetes-sigs/kueue/pull/17159
  - id: pr-17528
    resource: https://github.com/kubernetes-sigs/kueue/pull/17528
  - id: issue-17498
    resource: https://github.com/kubernetes-sigs/kueue/issues/17498
  - id: pr-17121
    resource: https://github.com/kubernetes-sigs/kueue/pull/17121
  - id: issue-17120
    resource: https://github.com/kubernetes-sigs/kueue/issues/17120
  - id: pr-16035
    resource: https://github.com/kubernetes-sigs/kueue/pull/16035
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go
  - id: pr-18411
    resource: https://github.com/kubernetes-sigs/kueue/pull/18411
  - id: CHANGELOG-CHANGELOG-0.15.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.15.md
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-7304
    resource: https://github.com/kubernetes-sigs/kueue/pull/7304
  - id: pr-7318
    resource: https://github.com/kubernetes-sigs/kueue/pull/7318
  - id: pr-7490
    resource: https://github.com/kubernetes-sigs/kueue/pull/7490
  - id: pr-7540
    resource: https://github.com/kubernetes-sigs/kueue/pull/7540
  - id: pr-7793
    resource: https://github.com/kubernetes-sigs/kueue/pull/7793
  - id: apis-kueue-v1beta2-localqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/apis/kueue/v1beta2/localqueue_types.go
  - id: pr-7527
    resource: https://github.com/kubernetes-sigs/kueue/pull/7527
  - id: pr-8020
    resource: https://github.com/kubernetes-sigs/kueue/pull/8020
  - id: apis-kueue-v1alpha1
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1alpha1
  - id: config-components-crd-alpha-kustomization.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/crd/alpha/kustomization.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: charts-kueue-templates-manager-_config.tpl
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/charts/kueue/templates/manager/_config.tpl
  - id: client-go
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go
  - id: hack-tools-code-generator-generate.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/tools/code-generator/generate.sh
  - id: client-go-clientset-versioned-clientset.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go/clientset/versioned/clientset.go
  - id: client-go-informers-externalversions-factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go/informers/externalversions/factory.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T16:24:05Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# API versions: v1beta1 → v1beta2

## Timeline of the move

| Release | Change |
| :--- | :--- |
| v0.15 | The CRDs serve `v1beta2`. `v1beta1` stays the storage version (pr-7304)[^pr-7304][^CHANGELOG-CHANGELOG-0.15.md]. The Configuration and visibility APIs graduate to `v1beta2`. |
| v0.16 | `v1beta2` becomes the storage version (pr-8020)[^pr-8020]. Existing objects stay at `v1beta1` until a write, so the project ships `hack/migrate-to-v1beta2.sh`. |
| v0.20 | `v1beta1` is not served (pr-14558). See below. |
| v0.21.0 | `v1beta1` is deleted from the CRDs and the Go packages (pr-16485)[^CHANGELOG-CHANGELOG-0.21.md]. |

## What changed between v1beta1 and v1beta2

The v0.15.0 changelog lists the API changes[^CHANGELOG-CHANGELOG-0.15.md]. The ones that matter most for code and manifests:

| Object | v1beta1 | v1beta2 | PR |
| :--- | :--- | :--- | :--- |
| ClusterQueue | `spec.cohort` | `spec.cohortName` | pr-7318[^pr-7318] |
| ClusterQueue | `spec.admissionChecks` (a list of names) | removed; use `spec.admissionChecksStrategy` | pr-7490[^pr-7490] |
| ClusterQueue | `flavorFungibility` values `Borrow`, `Preempt` | `MayStopSearch` | pr-7527[^pr-7527] |
| ClusterQueue, Cohort | `status.fairSharing.admissionFairSharing` | removed (never used) | pr-7793 |
| Workload | `spec.priorityClassName`, `spec.priorityClassSource` | `spec.priorityClassRef` (`group`, `kind`, `name`) | pr-7540[^pr-7540] |
| Workload | `status.admission.podSetAssignments[].topologyAssignment` | a compact encoding with `slices`, for TAS on larger Workloads | pr-7544 |
| LocalQueue | `status.flavors` | removed; use the visibility API | pr-7449 |
| LocalQueue | `status.fairSharing` (type `FairSharingStatus`, shared with ClusterQueue) | `status.fairSharing` (type `LocalQueueFairSharingStatus`)[^apis-kueue-v1beta2-localqueue_types.go] | pr-7793[^pr-7793] |
| AdmissionCheck | `spec.retryDelayMinutes` | removed (it did nothing) | pr-7407 |
| Configuration | `fairSharing.enable`, `waitForPodsReady.enable`, `podOptions`, `queueVisibility` | removed | pr-7583, pr-7628, pr-7406, pr-7319 |
| Configuration | `waitForPodsReady.blockAdmission` default `true` | default `false` | pr-7687 |

## What changed in v0.20

[PR #14558](https://github.com/kubernetes-sigs/kueue/pull/14558) (part of #13957) sets `served: false` on the **v1beta1** types and resources across CRDs, the runtime schemes, the visibility API, test infrastructure, upgrade workflows, configuration references and documentation. The net diff is `+42 / −9114` across 58 files — it is a removal, not a migration shim.

Concretely:

- **Deprecated `v1beta1` API versions are no longer served.** The API server rejects reads and writes at that version.
- **Deprecated `v1beta1` configuration options and the v1beta1 conversion support are removed.** There is no in-cluster conversion path left to lean on. Exception: v0.20.6 registers the `/convert` webhook again (see "v0.20.6: `/convert` restored" below)[^pr-18411].
- All examples and docs (English and Chinese) reference `v1beta2`.

Individual API changes still landed in *both* versions while v1beta1 existed — e.g. the `PodSet.minCount >= 0` relaxation ([PR #14720](https://github.com/kubernetes-sigs/kueue/pull/14720)) and the `maximumExecutionTimeSeconds` CEL message fix (pr-14449) were applied to v1beta1 and v1beta2. **Correction (2026-10-21)**: `scheduling.quotaReleaseStrategy` ([PR #13224](https://github.com/kubernetes-sigs/kueue/pull/13224)), previously cited here as such an example, was **reverted before v0.20 code freeze** by pr-15371 and never shipped in a release; KEP-10076 moved the design to a per-integration `integrations.frameworkConfigs[].quotaReleaseStrategy`, which is not in the Configuration API at kueue@0d9e89905[^pr-15371][^apis-config-v1beta2-configuration_types.go] — but new fields are increasingly added to `v1beta2` only, deliberately, to nudge migration (the MultiKueue `incrementalDispatcherConfig.stepSize` field is an earlier example).

## Alpha APIs (`kueue.x-k8s.io/v1alpha1`) added in v0.20 and v0.21

The `v1alpha1` version has six cluster-scoped, opt-in CRDs[^apis-kueue-v1alpha1]. They are built from `config/components/crd/alpha/` (not installed by default)[^config-components-crd-alpha-kustomization.yaml] and are shipped in the Helm chart only when `enableAlphaAPIs: true`:

| Kind (short name) | Purpose | Gate | Since |
|---|---|---|---|
| `PreemptionConfig` (`preempcfg`) | Configurable preemption rules, referenced from a ClusterQueue annotation ([configurable-preemptions](configurable-preemptions.md)) | `ConfigurablePreemptions` | v0.20 |
| `DynamicQuotaOrchestrator` (`dqo`) | Aggregates provider capacity, writes `status.effectiveQuotas` ([dynamic-quota-orchestration](dynamic-quota-orchestration.md)) | `DynamicQuotaOrchestration` | v0.20 |
| `CapacityProvider` (`cp`) | Capacity published by an external controller | `DynamicQuotaOrchestration` | v0.20 |
| `PreemptionLimit` (`preemplim`) | Limits on the preemptions in a sliding time window (#19348) | `ConfigurablePreemptionLimits` | v0.21 |
| `MultiKueueCapacityProviderConfig` | Sums the quota of worker ClusterQueues for DQO; replaces `MultiKueueConfig.spec.quotaManagement` (#18382) | `DQOMultiKueueCapacityProvider` | v0.21 |
| `CapacityBufferConfig` (`cbc`) | Parameters of the CapacityBuffer AdmissionCheck (#17781) | `CapacityBufferACC` | v0.21 |

The gate stages are in `pkg/features/kube_features.go`[^pkg-features-kube_features.go]. All six gates are Alpha and off by default.

Alpha means field changes without a deprecation window; for example pr-16168 relaxed the CEL on capacity `resources` from 1-64 to at most 64 entries. Editor/viewer ClusterRoles exist for `PreemptionConfig` (pr-15992); every manager-managed resource must have both roles (`hack/testing/rbac/verify.sh`, pr-16240). API linting (KAL) was extended to v1alpha1 and the existing alpha CRDs were fixed to pass (pr-16300, issue-16272.md), so new alpha fields are held to the same API-lint rules as beta ones. `PreemptionConfigNameAnnotation` on the ClusterQueue is a stop-gap that becomes a field when the API graduates.

**API reference.** Since pr-17528 (fixes issue-17498, merged 2026-10-21 to main and the `website` branch as pr-17539) the generated reference covers the alpha group at `/docs/reference/kueue.v1alpha1/` (`kueue.v1alpha1.md`, entry `kueue` in `hack/genref/config.yaml`, genref v0.28.0). Contributor impact: a PR that changes `apis/kueue/v1alpha1` must regenerate this page, and `make verify` flags a stale one[^pr-17528].

## Action required before upgrading to v0.20

Existing objects stored at `v1beta1` must be rewritten at `v1beta2` **while the conversion webhook is still available** — that is, on your current version, before the upgrade. The project ships a migration script:

```
https://raw.githubusercontent.com/kubernetes-sigs/kueue/main/hack/migrate-to-v1beta2.sh
```

It triggers a **no-op update** for every existing Kueue object, which forces the API server to pass each one through the conversion webhooks and persist it at the new storage version. Run it and verify cluster stability *before* installing v0.20.

Anything that writes Kueue objects directly also needs updating: Helm values and raw manifests, GitOps repositories, CI fixtures, custom controllers and admission checks, and any client-go/controller-runtime scheme registration that still imports the v1beta1 packages.

## v0.20.6: `/convert` restored for the unserved v1beta1 (release-0.20 only)

#14558 removed the `v1beta1` scheme registration from the manager, but the five conversion-enabled CRDs (ClusterQueue, Cohort, LocalQueue, MultiKueueCluster, Workload) and the certificate rotator still referenced the `/convert` webhook. controller-runtime registers `/convert` only when the scheme contains convertible versions, so the manager answered 404 and kube-apiserver repeatedly failed to fill its `v1beta1` watch cache. pr-18411 (release-0.20, shipped v0.20.6) registers the `v1beta1` types in the scheme during `cmd/kueue` initialisation while keeping `v1beta1` unserved; `TestSchemeConvertibleTypes` in `cmd/kueue` asserts that the real manager scheme reports those five kinds as convertible. It deliberately does not backport the larger v1beta1 removal of pr-16485 (below).[^pr-18411][^CHANGELOG-CHANGELOG-0.20.md]

## v1beta1 removed in v0.21.0 (pr-16485)

Plan from issue-13957: `served: false` in 0.20 ([PR #14558](https://github.com/kubernetes-sigs/kueue/pull/14558)), delete in 0.21. pr-16485 (merged 2026-10-02, `+1 / −52669`, 218 files) deletes `apis/kueue/v1beta1`, `apis/config/v1beta1`, `apis/visibility/v1beta1`, their generated client-go code and the v1beta1 entries of every CRD under `config/components/crd/bases` and the Helm chart. At the snapshot the tree has only `apis/kueue/{v1alpha1,v1beta2}`, `apis/config/v1beta2` and `apis/visibility/v1beta2`[^pr-16485] (raw/kueue `git ls-tree`). The change shipped in v0.21.0, as the first "Actions Required" item: run `hack/migrate-to-v1beta2.sh`, remove `v1beta1` from `status.storedVersions`, and move Go imports to `v1beta2`[^CHANGELOG-CHANGELOG-0.21.md].

**Upgrade gotcha (issue-13957):** a cluster that ever stored v1beta1 still lists `v1beta1` in each CRD's `status.storedVersions`, and the API server refuses a CRD update that removes a version still listed there. So before upgrading to a release without v1beta1 you must (1) rewrite every object at v1beta2 (the script below) and (2) trim `storedVersions` to `["v1beta2"]` — do this while on 0.20, where v1beta1 is still declared but unserved.

Docs: pr-16489 switched every documentation example to `config.kueue.x-k8s.io/v1beta2` (also cherry-picked to the `website` and `release-0.20` branches) and dropped the obsolete `e2e_v1beta1` test label.

## The migration script (`hack/migrate-to-v1beta2.sh`)

The script patches every Kueue object so the API server re-encodes it at the CRD's storage version. Two patch types: `annotate` (default; writes `kueue.x-k8s.io/storage-version=<target>`) and `apiVersion` (no marker; patches everything on every run). Other flags: `--dry-run[=client|server]`, `--namespace-regex`, `--kubectl-get-api-version` (default `v1beta1`; listing at the version most objects are stored at avoids a conversion-webhook call per object, which can time out etcd lists on large clusters), `--downgrade` (needs Kueue v0.15.x)[^hack-migrate-to-v1beta2.sh].

pr-16984 (fixes issue-16983, merged 2026-10-09, main) made it usable on large or busy clusters:

| Change | Why |
|---|---|
| **Skips objects already annotated** with the target version (read in the same LIST); `--reannotate` forces a full pass | reruns used to re-patch everything |
| **Batches** up to `--batch-size` names (default 100) per `kubectl annotate`/`patch` call; calls stay sequential | each kubectl process cost about 1 s (start, discovery, exec-credential auth) vs about 50 ms per request |
| **Keeps going** on per-object errors; counts migrated / gone (`NotFound`, deleted after the list, not a failure) / failed; derives and prints failed names (batched webhook denials do not name the object); exits non-zero at the end | the first failure used to stop the kind or namespace, e.g. a ClusterQueue whose existing spec fails the validating webhook on *any* update (`lendingLimit ... must be less than or equal to the nominalQuota`) blocked every rerun |
| **Checks the CRD storage version first** and skips a kind with an error if it is not the target | annotating would otherwise mark unmigrated objects as migrated, and skip-on-rerun would hide them |

**`--resources=LIST`** (pr-17159, main, follow-up to pr-16984): migrate only the listed kinds, given as the plural names the script knows (`cohorts`, `localqueues`, `clusterqueues`, ..., `workloads`). Selected kinds run in the script's usual order whatever the list order, and a repeated name runs once. An empty list, an empty item (`a,,b`), an unknown name, or `--resources` without `=LIST` (which other unknown-flag handling would have ignored, migrating everything) fails during flag parsing with exit 1 before any kubectl call. Unselected kinds make **no** kubectl call, so a wrong storage version on their CRDs does not fail the run. Motivation: on a cluster with about 24K Workloads and 1K other objects, the Workloads pass dominates, and Workloads are often already stored at v1beta2 because every write re-encodes them. The help text warns to check unselected kinds before removing `v1beta1` from `storedVersions`[^pr-17159].

New RBAC need: `get` on `customresourcedefinitions`; without it every kind is skipped with an error. Measured: a server-side dry run over about 5k objects took 8m53s, with 1,829 ClusterQueues patched in about 20 kubectl calls[^pr-16984][^issue-16983]. Practical consequence: objects whose current spec no longer passes validation cannot be migrated by any no-op update; fix them first.

## Generated client-go

Kueue ships a generated Go client in `client-go/`, inside the main module `sigs.k8s.io/kueue`[^client-go]. `make generate-code` runs `hack/tools/code-generator/generate.sh`, which calls `kube::codegen::gen_client` from `k8s.io/code-generator` with `--with-watch` and `--with-applyconfig`[^hack-tools-code-generator-generate.sh] ([`generate.sh:83`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/tools/code-generator/generate.sh#L83)). Do not edit the generated files. Change the types in `apis/` and run `make generate-code` again; `make verify` fails on stale output.

| Package | Content |
| :--- | :--- |
| `client-go/clientset/versioned` | `Clientset` with `KueueV1alpha1()`, `KueueV1beta2()` and `VisibilityV1beta2()`; `NewForConfig`[^client-go-clientset-versioned-clientset.go] ([`clientset.go:49`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go/clientset/versioned/clientset.go#L49)). The typed client has `Workloads(ns)` and `LocalQueues(ns)` for namespaced kinds, and `ClusterQueues()`, `Cohorts()` and so on for cluster-scoped kinds. |
| `client-go/clientset/versioned/fake` | A fake clientset for unit tests. |
| `client-go/informers/externalversions` | `NewSharedInformerFactory`, with `Kueue().V1beta2().Workloads()` and similar, and `ForResource` for a generic informer[^client-go-informers-externalversions-factory.go] ([`factory.go:112`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go/informers/externalversions/factory.go#L112)). |
| `client-go/listers` | Read-only listers over informer caches, for example `WorkloadLister`. |
| `client-go/applyconfiguration` | Builders for Server-Side Apply, for example `v1beta2.Workload(name, ns)`. |

The client covers `kueue.x-k8s.io/v1alpha1`, `kueue.x-k8s.io/v1beta2` and `visibility.kueue.x-k8s.io/v1beta2`. pr-16485 deleted the `v1beta1` client code in v0.21.0. The Kueue manager does not use this client: its controllers use the controller-runtime client. The users in the tree are `kueuectl` (`cmd/kueuectl`) and some test helpers. External controllers, for example AdmissionCheck controllers, can import it.

## Config v1beta2 default worth knowing

`clientConnection` defaults to QPS 1000 / Burst 1000 in config v1beta2 (`apis/config/v1beta2/defaults.go`; #15206, v0.20.0)[^CHANGELOG-CHANGELOG-0.20.md]. The Helm chart does not use these Go defaults: its rendered manager config sets `qps: 300` and `burst: 500`. Since v0.21.0 these chart defaults are in `charts/kueue/templates/manager/_config.tpl`, not in `values.yaml` (pr-16312)[^charts-kueue-templates-manager-_config.tpl]. See [performance-and-scale](performance-and-scale.md).

`metrics.accessControlMode` (`Delegated` | `None`) is a new v1beta2 field on main, settable only with the Alpha `MetricsAccessControl` gate (pr-16035). See [metrics](metrics.md).

## Annotation reference completeness

`site/data/labels_and_annotations.yaml` (rendered at `/docs/reference/labels_and_annotations/`) was missing two in-tree annotations: `kueue.x-k8s.io/podset-topology-spreading` (TAS topology spreading, see [topology-aware-scheduling](topology-aware-scheduling.md)) and `kueue.x-k8s.io/workload-allowed-resource-flavors` (Concurrent Admission, see [concurrent-admission](concurrent-admission.md)). pr-17121 (fixes issue-17120; backports pr-17393, pr-17399, website pr-17508) adds them, sorted by key[^pr-17121].

## Validation messages that name the wrong thing

Two small fixes that matter when you read webhook/CEL errors (backported to 0.20/0.19 as pr-16943/pr-16942 for the AFS messages and pr-16946/pr-16944 for the `maximumExecutionTimeSeconds` message):

- `admissionFairSharing.usageSamplingInterval` errors carried the value of `usageHalfLifeTime`, and a negative `resourceWeights` entry reported the whole map; both now report the value at the field path they name (`pkg/config/validation.go`)[^pr-14445].
- The Workload CEL rule on `spec.maximumExecutionTimeSeconds` keys on `Admitted=True` but its message said "while workload quota reserved"; the message is now "maximumExecutionTimeSeconds is immutable while the workload is admitted" — a `QuotaReserved` but not yet `Admitted` Workload may still change it[^pr-14449]. See [workload-max-execution-time](workload-max-execution-time.md).


## Versioning policy that governs this

The project's rule is that **deprecation and removal happen on version-promotion boundaries, not in place**: a field added in `v1beta2` stays in `v1beta2` until the API graduates, and only then can it be dropped. See [review-practices](review-practices.md#api-design) and [code-quality](code-quality.md).

## Known cross-version gotcha

CEL validation rules are attached per version, and a rule written for `v1beta1` can fail against a `v1beta2`-stored object — the reported case was `v1beta1 CEL validation fails on v1beta2-stored workloads: no such key: priorityClassSource` ([issue #10593](https://github.com/kubernetes-sigs/kueue/issues/10593)). This class of failure disappears once v1beta1 is unserved, but it is the reason a mixed-version window is worth keeping short. See [webhooks](webhooks.md).

## Related pages

- [release-process](release-process.md) — which release carries the change.
- [webhooks](webhooks.md) — conversion and CEL validation.
- [workload](workload.md), [cluster-queue](cluster-queue.md), [local-queue](local-queue.md) — the objects being converted.
- [code-quality](code-quality.md) — the API-versioning bar reviewers enforce.
- [review-practices](review-practices.md) — the review rules for API design and deprecation.
- [visibility-api](visibility-api.md) — now served only at `v1beta2`.
- [kueuectl](kueuectl.md) — the main user of the generated client-go.
- [kueue-overview](kueue-overview.md) — the API objects at a glance.
- [admission-fair-sharing](admission-fair-sharing.md) — the AFS config fields whose validation messages were fixed.

[^pr-15371]: [PR #15371](https://github.com/kubernetes-sigs/kueue/pull/15371)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/config/v1beta2/configuration_types.go)
[^pr-17528]: [PR #17528](https://github.com/kubernetes-sigs/kueue/pull/17528)
[^pr-18411]: [PR #18411](https://github.com/kubernetes-sigs/kueue/pull/18411)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-16485]: [PR #16485](https://github.com/kubernetes-sigs/kueue/pull/16485)
[^hack-migrate-to-v1beta2.sh]: [`hack/migrate-to-v1beta2.sh`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/hack/migrate-to-v1beta2.sh)
[^pr-17159]: [PR #17159](https://github.com/kubernetes-sigs/kueue/pull/17159)
[^pr-16984]: [PR #16984](https://github.com/kubernetes-sigs/kueue/pull/16984)
[^issue-16983]: [issue #16983](https://github.com/kubernetes-sigs/kueue/issues/16983)
[^pr-17121]: [PR #17121](https://github.com/kubernetes-sigs/kueue/pull/17121)
[^pr-14445]: [PR #14445](https://github.com/kubernetes-sigs/kueue/pull/14445)
[^pr-14449]: [PR #14449](https://github.com/kubernetes-sigs/kueue/pull/14449)
[^CHANGELOG-CHANGELOG-0.15.md]: [`CHANGELOG/CHANGELOG-0.15.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.15.md)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^pr-7304]: [PR #7304](https://github.com/kubernetes-sigs/kueue/pull/7304)
[^pr-7318]: [PR #7318](https://github.com/kubernetes-sigs/kueue/pull/7318)
[^pr-7490]: [PR #7490](https://github.com/kubernetes-sigs/kueue/pull/7490)
[^pr-7540]: [PR #7540](https://github.com/kubernetes-sigs/kueue/pull/7540)
[^pr-7527]: [PR #7527](https://github.com/kubernetes-sigs/kueue/pull/7527)
[^pr-7793]: [PR #7793](https://github.com/kubernetes-sigs/kueue/pull/7793)
[^apis-kueue-v1beta2-localqueue_types.go]: [`apis/kueue/v1beta2/localqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/d97b6344bf8baae7875cad5427a01dcea451d787/apis/kueue/v1beta2/localqueue_types.go#L121)
[^pr-8020]: [PR #8020](https://github.com/kubernetes-sigs/kueue/pull/8020)
[^apis-kueue-v1alpha1]: [`apis/kueue/v1alpha1`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1alpha1)
[^config-components-crd-alpha-kustomization.yaml]: [`config/components/crd/alpha/kustomization.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/config/components/crd/alpha/kustomization.yaml)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^client-go]: [`client-go`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go)
[^hack-tools-code-generator-generate.sh]: [`hack/tools/code-generator/generate.sh`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/hack/tools/code-generator/generate.sh)
[^client-go-clientset-versioned-clientset.go]: [`client-go/clientset/versioned/clientset.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go/clientset/versioned/clientset.go)
[^client-go-informers-externalversions-factory.go]: [`client-go/informers/externalversions/factory.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/client-go/informers/externalversions/factory.go)
[^charts-kueue-templates-manager-_config.tpl]: [`charts/kueue/templates/manager/_config.tpl`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/charts/kueue/templates/manager/_config.tpl#L40)
