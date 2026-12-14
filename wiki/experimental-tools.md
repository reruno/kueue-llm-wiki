---
type: Reference
title: Experimental and developer tools
description: "A list of the tools in the Kueue repository outside the main binary: experimental controllers, developer tools in `hack/`, and the agent skills and AI-agent files, with the status and path of each."
tags: [operator-tooling]
sources:
  - id: cmd-experimental-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/README.md
  - id: cmd-experimental-kueue-populator-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-populator/README.md
  - id: cmd-experimental-kueue-priority-booster-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-priority-booster/README.md
  - id: cmd-experimental-kueue-priority-booster-pkg-config-config.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-priority-booster/pkg/config/config.go#L41-L52
  - id: cmd-experimental-kueue-populator-Dockerfile
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-populator/Dockerfile#L6-L12
  - id: pkg-features-kube_features.go-L1394
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1394
  - id: cmd-experimental-webhook-conversion-repro-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/webhook-conversion-repro/README.md
  - id: Makefile-L300
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L300
  - id: Makefile-L346
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L346
  - id: Makefile-L615
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L615-L639
  - id: Makefile-L182
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L182
  - id: Makefile-L228
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L228
  - id: Makefile-L492
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L492
  - id: hack-make-test.mk-L191
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/make/test.mk#L191
  - id: hack-make-test.mk-L1153
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/make/test.mk#L1153
  - id: hack-infra-stats-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/infra/stats/README.md
  - id: hack-dump_cache.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/dump_cache.sh
  - id: pkg-debugger-debugger.go-L41
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/debugger/debugger.go#L41
  - id: hack-migrate-to-v1beta2.sh
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/migrate-to-v1beta2.sh
  - id: cmd-experimental-skills-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/skills/README.md
  - id: cmd-experimental-skills-OWNERS
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/skills/OWNERS
  - id: hack-make-verify.mk-L466
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/make/verify.mk#L466
  - id: AGENTS.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/AGENTS.md
  - id: .coderabbit.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.coderabbit.yaml
  - id: pr-10744
    resource: https://github.com/kubernetes-sigs/kueue/pull/10744
  - id: pr-10819
    resource: https://github.com/kubernetes-sigs/kueue/pull/10819
  - id: pr-11067
    resource: https://github.com/kubernetes-sigs/kueue/pull/11067
  - id: pr-11160
    resource: https://github.com/kubernetes-sigs/kueue/pull/11160
  - id: pr-11550
    resource: https://github.com/kubernetes-sigs/kueue/pull/11550
  - id: pr-11971
    resource: https://github.com/kubernetes-sigs/kueue/pull/11971
  - id: pr-12511
    resource: https://github.com/kubernetes-sigs/kueue/pull/12511
  - id: pr-15760
    resource: https://github.com/kubernetes-sigs/kueue/pull/15760
  - id: pr-16258
    resource: https://github.com/kubernetes-sigs/kueue/pull/16258
  - id: issue-20938
    resource: https://github.com/kubernetes-sigs/kueue/issues/20938
  - id: pr-20939
    resource: https://github.com/kubernetes-sigs/kueue/pull/20939
  - id: cmd-experimental-kueue-populator-pkg-controller-controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-populator/pkg/controller/controller.go#L106-L201
  - id: pr-21129
    resource: https://github.com/kubernetes-sigs/kueue/pull/21129
  - id: pr-21131
    resource: https://github.com/kubernetes-sigs/kueue/pull/21131
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T14:02:10Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Experimental and developer tools

The Kueue repository has more than the `kueue-controller-manager`. This page lists the other tools: what each tool does, its status, and its path. Paths are relative to the repository root.

The user-facing tools have their own pages: [kueuectl](kueuectl.md), [KueueViz](dashboard.md) and the [importer](importer.md).

## Experimental controllers (`cmd/experimental/`)

The README of `cmd/experimental/` gives the rules for these tools[^cmd-experimental-README.md]:

- The project does not promise to maintain them for a long time. They are also samples for custom integrations.
- Each tool has its own `go.mod` and an `OWNERS` file. It can import `sigs.k8s.io/kueue` at a fixed version.
  - The code differs from this rule. `kueue-populator` and `kueue-priority-booster` have no `go.mod`. They are part of the root `sigs.k8s.io/kueue` module, and their images build from the repository root. Only `webhook-conversion-repro` has its own `go.mod`[^cmd-experimental-kueue-populator-Dockerfile][^cmd-experimental-kueue-priority-booster-README.md].
- If a tool breaks and its owners do not answer, the maintainers mark it stale for at most 2 releases. Then they remove it.
- The maintainers can move a tool into the main binary, based on user feedback.

The README says that releases contain no binaries or images for these tools. The `Makefile` does push staging images of the populator and the priority booster in the postsubmit job, and points their release-branch configs at those images[^Makefile-L300][^Makefile-L346]. Thus, staging images exist, but the release artifacts do not include them.

| Tool | Path | Status | What it does |
|---|---|---|---|
| kueue-populator | `cmd/experimental/kueue-populator` | Experimental; Helm chart and kustomize config | Creates a LocalQueue in each namespace that matches the `namespaceSelector` of a ClusterQueue[^cmd-experimental-kueue-populator-README.md] |
| kueue-priority-booster | `cmd/experimental/kueue-priority-booster` | Experimental; needs the Alpha `PriorityBoost` gate (off by default) | Time-sharing for Workloads of the same priority (KEP-7990). It leaves `spec.priorityBoost` unset for the time in the `timeSharing.interval` config field. Then it sets a negative boost (`-timeSharing.negativeBoost`), so pending Workloads of the same base priority can preempt with `withinClusterQueue: LowerPriority`[^cmd-experimental-kueue-priority-booster-README.md][^cmd-experimental-kueue-priority-booster-pkg-config-config.go][^pkg-features-kube_features.go-L1394] |
| webhook-conversion-repro | `cmd/experimental/webhook-conversion-repro` | Test tool; not in the README list | A populator and the `repro.sh` script. They flood the cluster with large `v1beta1` Workloads to reproduce the API server relist and compaction storm of the conversion webhook when `ConcurrentWatchObjectDecode` is off[^cmd-experimental-webhook-conversion-repro-README.md] |

The populator and the booster have make targets for tests and verification in `hack/make/kueue-populator.mk` and `hack/make/kueue-priority-booster.mk`.

**kueue-populator and a nil `namespaceSelector` (pr-20939, fixes issue-20938).** Kueue treats a nil `namespaceSelector` on a ClusterQueue as a selector that matches no namespace, and an empty selector as one that matches all namespaces. The populator used to map nil to `labels.Everything()`. Thus, it made LocalQueues for a ClusterQueue that rejects each Workload of the namespace. In the default `Static` name mode, that ClusterQueue could also take the `default` LocalQueue name before the correct ClusterQueue, and Jobs then stayed pending[^issue-20938]. Now `mapClusterQueueToNamespaces` maps a ClusterQueue with a nil selector to no namespace, and both `Reconcile` and the mapper use `metav1.LabelSelectorAsSelector`, which returns a selector that matches nothing for nil, as Kueue does[^pr-20939][^cmd-experimental-kueue-populator-pkg-controller-controller.go]. Backports: PR #21129 (release-0.21) and PR #21131 (release-0.20)[^pr-21129][^pr-21131].

## Developer tools (`hack/` and `cmd/kueuectl-docs`)

### Code and documentation generators

| Tool | Path | Make target | What it does |
|---|---|---|---|
| metricsdoc | `hack/tools/metricsdoc` | `generate-metrics-tables` | Reads `pkg/metrics` and writes the metric tables of `site/content/en/docs/reference/metrics.md`. See [metrics](metrics.md)[^Makefile-L615] |
| compatibility-lifecycle | `hack/tools/compatibility-lifecycle` | `generate-featuregates` | Generates the feature-gate YAML and the site data from the gate specs[^Makefile-L615] |
| kueuectl-docs | `cmd/kueuectl-docs` | `generate-kueuectl-docs` | Generates the `kubectl-kueue` command reference from templates[^Makefile-L615] |
| genref | `hack/genref` | `generate-apiref` | Generates the API reference pages[^Makefile-L615] |
| code-generator | `hack/tools/code-generator` | `generate-code` | Runs the Kubernetes code generators (clients, listers, applyconfigurations) |
| yaml-processor | `hack/tools/yaml-processor` | `update-helm` | Generates the Helm chart templates from the kustomize manifests (`hack/processing-plan.yaml`)[^Makefile-L182] |
| mdtoc | `hack/tools/mdtoc` | `toc-update` | Updates the tables of contents in Markdown files, for example KEPs[^Makefile-L228] |
| ruleguard | `hack/tools/ruleguard` | lint | Project-specific `go-ruleguard` rules for the linter |

### Test and CI tools

| Tool | Path | Make target | What it does |
|---|---|---|---|
| ginkgo-top | `hack/tools/ginkgo-top` | part of `test-integration` | Reads the Ginkgo JSON report and writes the slowest specs to `integration-top.yaml`[^hack-make-test.mk-L191] |
| prow-runtimes | `hack/tools/prow-runtimes` | `verify-ci-build-times` | Reads recent Prow presubmit runs. It fails if the second-longest successful run is more than 14 minutes[^hack-make-test.mk-L1153] |
| CI right-sizing stats | `hack/infra/stats` | none | Python scripts that read Prow Prometheus data, plot it, and recommend `requests` and `limits` for CI jobs[^hack-infra-stats-README.md] |

### Operations and release tools

| Tool | Path | What it does |
|---|---|---|
| dump_cache.sh | `hack/dump_cache.sh` | Finds the leader Pod from the Lease. It runs `kubectl debug` with the debug image and sends `SIGUSR2` to the manager. The manager then logs a dump of the scheduler cache and the queues (`pkg/debugger`)[^hack-dump_cache.sh][^pkg-debugger-debugger.go-L41] |
| debugpod | `hack/debugpod` | The Dockerfile of the debug image. `make debug-image-push` builds and pushes it[^Makefile-L492] |
| migrate-to-v1beta2.sh | `hack/migrate-to-v1beta2.sh` | Rewrites the stored Kueue objects to the `v1beta2` storage version. See [api-versions](api-versions.md)[^hack-migrate-to-v1beta2.sh] |
| releasing | `hack/releasing/` | Release automation: release-actor checks, branch and promotion PRs, release notes, krew manifests, image waits. See [release-process](release-process.md) |
| cherry-pick scripts | `hack/cherry_pick_pull.sh` | Opens cherry-pick PRs to release branches |

## Agent skills and AI-agent files

### `AGENTS.md`

The root `AGENTS.md` is the instruction file for AI agents. It has these sections: a canary marker, the contribution workflow, the AI contribution policy, skills, code review and coding guidelines[^AGENTS.md]. The AI policy follows the Kubernetes AI tool policy:

- Disclose AI use in PR descriptions, comments and issues.
- Do not add AI co-author or similar trailers to commits.
- Do not write auto-close keywords or `#` mentions in commit messages. Prow adds `do-not-merge/invalid-commit-message` for them.

The file imports `cmd/experimental/skills/README.md` and the reviewer README with `@` lines. The repository has no `.claude/`, `.agents/`, `CLAUDE.md` or `GEMINI.md`. `AGENTS.md` says that the skills are plain Markdown guides, not plugins of an agent tool.

### Skills (`cmd/experimental/skills/`)

The folder has 18 skills. The README lists each skill with its trigger phrases[^cmd-experimental-skills-README.md]:

| Group | Skills |
|---|---|
| Code and tests | `kueue-go-lint`, `kueue-verify`, `kueue-test-writing`, `kueue-flake-debugger` |
| PRs, issues and releases | `kueue-pr-issue-workflow`, `kueue-release-notes`, `kueue-pr-evidence-common`, `kueue-pr-evidence-state-diff`, `kueue-pr-evidence-red-green` |
| Review | `reviewer/` (code review rules) |
| KEPs and docs | `kep-review`, `kep-writing`, `kueue-doc-writing` |
| Cluster debugging | `kueue-who-preempted`, `kueue-lineage` |
| Test clusters | `kueue-e2e-cluster-singlecluster`, `kueue-e2e-cluster-multikueue`, `was-cluster` |

- `make verify-skills-lint` checks the skills with skillsaw against the agentskills.io specification. The config is `cmd/experimental/skills/.skillsaw.yaml`[^hack-make-verify.mk-L466].
- The `OWNERS` file uses the aliases `agent-approvers` and `agent-reviewers`[^cmd-experimental-skills-OWNERS].
- `.coderabbit.yaml` uses `AGENTS.md` as code guidelines for all files, and the KEP skills for `keps/**`. Its PR summary follows the `kueue-release-notes` skill[^.coderabbit.yaml].

### History

| Date (merged) | PR | Change |
|---|---|---|
| 2026-04-24 | pr-10744 | First skills: Workload UID lookup[^pr-10744] |
| 2026-05-11 | pr-11067 | Skills converted to one directory for each skill[^pr-11067] |
| 2026-05-15 | pr-11160 | Skills moved out of the `agent` folder to `cmd/experimental/skills`[^pr-11160] |
| 2026-05-18 | pr-10819 | Reviewer skill[^pr-10819] |
| 2026-06-01 | pr-11550 | AI contribution policy in `AGENTS.md`[^pr-11550] |
| 2026-06-12 | pr-11971 | CodeRabbit configuration[^pr-11971] |
| 2026-06-25 | pr-12511 | Canary marker in `AGENTS.md`[^pr-12511] |
| 2026-09-22 | pr-15760 | KEP review skill[^pr-15760] |
| 2026-09-28 | pr-16258 | Reviewer rule: verify that new tests run in CI[^pr-16258] |

## Related pages

- [kueuectl](kueuectl.md) — the CLI.
- [dashboard](dashboard.md) — KueueViz.
- [importer](importer.md) — the Pod importer.
- [metrics](metrics.md) — the metric tables that metricsdoc generates.
- [debugging-guide](debugging-guide.md) — the cache dump and other checks.
- [release-process](release-process.md) — release automation.

[^cmd-experimental-README.md]: [`cmd/experimental/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/README.md)
[^cmd-experimental-kueue-populator-README.md]: [`cmd/experimental/kueue-populator/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-populator/README.md)
[^cmd-experimental-kueue-priority-booster-README.md]: [`cmd/experimental/kueue-priority-booster/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-priority-booster/README.md)
[^cmd-experimental-kueue-priority-booster-pkg-config-config.go]: [`cmd/experimental/kueue-priority-booster/pkg/config/config.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-priority-booster/pkg/config/config.go#L41-L52)
[^cmd-experimental-kueue-populator-Dockerfile]: [`cmd/experimental/kueue-populator/Dockerfile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-populator/Dockerfile#L6-L12)
[^pkg-features-kube_features.go-L1394]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1394)
[^cmd-experimental-webhook-conversion-repro-README.md]: [`cmd/experimental/webhook-conversion-repro/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/webhook-conversion-repro/README.md)
[^Makefile-L300]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L300)
[^Makefile-L346]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L346)
[^Makefile-L615]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L615-L639)
[^Makefile-L182]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L182)
[^Makefile-L228]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L228)
[^Makefile-L492]: [`Makefile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/Makefile#L492)
[^hack-make-test.mk-L191]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/make/test.mk#L191)
[^hack-make-test.mk-L1153]: [`hack/make/test.mk`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/make/test.mk#L1153)
[^hack-infra-stats-README.md]: [`hack/infra/stats/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/infra/stats/README.md)
[^hack-dump_cache.sh]: [`hack/dump_cache.sh`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/dump_cache.sh)
[^pkg-debugger-debugger.go-L41]: [`pkg/debugger/debugger.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/debugger/debugger.go#L41)
[^hack-migrate-to-v1beta2.sh]: [`hack/migrate-to-v1beta2.sh`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/migrate-to-v1beta2.sh)
[^cmd-experimental-skills-README.md]: [`cmd/experimental/skills/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/skills/README.md)
[^cmd-experimental-skills-OWNERS]: [`cmd/experimental/skills/OWNERS`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/skills/OWNERS)
[^hack-make-verify.mk-L466]: [`hack/make/verify.mk`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/hack/make/verify.mk#L466)
[^AGENTS.md]: [`AGENTS.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/AGENTS.md)
[^.coderabbit.yaml]: [`.coderabbit.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/.coderabbit.yaml)
[^pr-10744]: [PR #10744](https://github.com/kubernetes-sigs/kueue/pull/10744)
[^pr-10819]: [PR #10819](https://github.com/kubernetes-sigs/kueue/pull/10819)
[^pr-11067]: [PR #11067](https://github.com/kubernetes-sigs/kueue/pull/11067)
[^pr-11160]: [PR #11160](https://github.com/kubernetes-sigs/kueue/pull/11160)
[^pr-11550]: [PR #11550](https://github.com/kubernetes-sigs/kueue/pull/11550)
[^pr-11971]: [PR #11971](https://github.com/kubernetes-sigs/kueue/pull/11971)
[^pr-12511]: [PR #12511](https://github.com/kubernetes-sigs/kueue/pull/12511)
[^pr-15760]: [PR #15760](https://github.com/kubernetes-sigs/kueue/pull/15760)
[^pr-16258]: [PR #16258](https://github.com/kubernetes-sigs/kueue/pull/16258)
[^issue-20938]: [Issue #20938](https://github.com/kubernetes-sigs/kueue/issues/20938)
[^pr-20939]: [PR #20939](https://github.com/kubernetes-sigs/kueue/pull/20939)
[^cmd-experimental-kueue-populator-pkg-controller-controller.go]: [`cmd/experimental/kueue-populator/pkg/controller/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/cmd/experimental/kueue-populator/pkg/controller/controller.go#L106-L201)
[^pr-21129]: [PR #21129](https://github.com/kubernetes-sigs/kueue/pull/21129)
[^pr-21131]: [PR #21131](https://github.com/kubernetes-sigs/kueue/pull/21131)
