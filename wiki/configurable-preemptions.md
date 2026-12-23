---
type: Feature
title: Configurable preemptions (PreemptionConfig)
description: "`PreemptionConfig` (KEP-13396, `kueue.x-k8s.io/v1alpha1`, cluster-scoped) lets an administrator declare extra preemption rules with triggers and candidate selectors; a cluster-queue opts in through an annotation. **Alpha, feature gate `ConfigurablePreemptions`, off by default, new in v0.20.** Rules add *fallback candidates* on top of the classical and fair-sharing algorithms; they never replace them."
tags: [admission-and-scheduling]
sources:
  - id: pr-15889
    resource: https://github.com/kubernetes-sigs/kueue/pull/15889
  - id: pr-15913
    resource: https://github.com/kubernetes-sigs/kueue/pull/15913
  - id: pr-15992
    resource: https://github.com/kubernetes-sigs/kueue/pull/15992
  - id: pr-16062
    resource: https://github.com/kubernetes-sigs/kueue/pull/16062
  - id: pr-16124
    resource: https://github.com/kubernetes-sigs/kueue/pull/16124
  - id: pr-16130
    resource: https://github.com/kubernetes-sigs/kueue/pull/16130
  - id: pr-16139
    resource: https://github.com/kubernetes-sigs/kueue/pull/16139
  - id: pr-16202
    resource: https://github.com/kubernetes-sigs/kueue/pull/16202
  - id: pr-16208
    resource: https://github.com/kubernetes-sigs/kueue/pull/16208
  - id: pr-16269
    resource: https://github.com/kubernetes-sigs/kueue/pull/16269
  - id: pr-16324
    resource: https://github.com/kubernetes-sigs/kueue/pull/16324
  - id: issue-15892
    resource: https://github.com/kubernetes-sigs/kueue/issues/15892
  - id: issue-15893
    resource: https://github.com/kubernetes-sigs/kueue/issues/15893
  - id: issue-16295
    resource: https://github.com/kubernetes-sigs/kueue/issues/16295
  - id: apis-kueue-v1alpha1-preemptionconfig_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1alpha1/preemptionconfig_types.go
  - id: pkg-scheduler-preemption-config
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config
  - id: keps-13396-configurable-preemptions-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/13396-configurable-preemptions/README.md
  - id: pr-16374
    resource: https://github.com/kubernetes-sigs/kueue/pull/16374
  - id: pr-16390
    resource: https://github.com/kubernetes-sigs/kueue/pull/16390
  - id: pr-16598
    resource: https://github.com/kubernetes-sigs/kueue/pull/16598
  - id: pr-17091
    resource: https://github.com/kubernetes-sigs/kueue/pull/17091
  - id: pr-16695
    resource: https://github.com/kubernetes-sigs/kueue/pull/16695
  - id: pr-16343
    resource: https://github.com/kubernetes-sigs/kueue/pull/16343
  - id: pr-17216
    resource: https://github.com/kubernetes-sigs/kueue/pull/17216
  - id: pr-17128
    resource: https://github.com/kubernetes-sigs/kueue/pull/17128
  - id: pr-16684
    resource: https://github.com/kubernetes-sigs/kueue/pull/16684
  - id: pr-17019
    resource: https://github.com/kubernetes-sigs/kueue/pull/17019
  - id: pr-17746
    resource: https://github.com/kubernetes-sigs/kueue/pull/17746
  - id: pkg-scheduler-preemption-config-filters-priority_filters.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/filters/priority_filters.go
  - id: pkg-scheduler-preemption-config-filters-factory.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/filters/factory.go
  - id: pkg-scheduler-preemption-config-evaluator.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/evaluator.go
  - id: pr-18271
    resource: https://github.com/kubernetes-sigs/kueue/pull/18271
  - id: pr-19011
    resource: https://github.com/kubernetes-sigs/kueue/pull/19011
  - id: pr-17600
    resource: https://github.com/kubernetes-sigs/kueue/pull/17600
  - id: pr-19673
    resource: https://github.com/kubernetes-sigs/kueue/pull/19673
  - id: pr-19686
    resource: https://github.com/kubernetes-sigs/kueue/pull/19686
  - id: pkg-cache-scheduler-clusterqueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue.go
  - id: pkg-scheduler-preemption-preemption.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go
  - id: pkg-scheduler-preemption-config-filters-numeric_label_filters.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/filters/numeric_label_filters.go
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go
  - id: issue-16147
    resource: https://github.com/kubernetes-sigs/kueue/issues/16147
  - id: pkg-cache-scheduler-snapshot.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/snapshot.go
  - id: pkg-scheduler-preemption-fair_strategy.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go
  - id: pr-20608
    resource: https://github.com/kubernetes-sigs/kueue/pull/20608
  - id: issue-20137
    resource: https://github.com/kubernetes-sigs/kueue/issues/20137
  - id: pr-20138
    resource: https://github.com/kubernetes-sigs/kueue/pull/20138
  - id: pkg-scheduler-preemption-limits-tracker.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/limits/tracker.go#L183-L194
  - id: issue-21079
    resource: https://github.com/kubernetes-sigs/kueue/issues/21079
  - id: pr-21031
    resource: https://github.com/kubernetes-sigs/kueue/pull/21031
  - id: pkg-scheduler-preemption-config-evaluator.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/config/evaluator.go#L301-L380
  - id: pkg-scheduler-scheduler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go
  - id: pkg-controller-core-preemptionconfig_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/preemptionconfig_controller.go#L73-L84
  - id: pkg-scheduler-preemption-partial_preemption.go-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/scheduler/preemption/partial_preemption.go#L156-L257
  - id: pkg-scheduler-preemption-classical_strategy.go-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/scheduler/preemption/classical_strategy.go#L91-L100
  - id: issue-20730
    resource: https://github.com/kubernetes-sigs/kueue/issues/20730
  - id: pkg-controller-core-clusterqueue_controller.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/clusterqueue_controller.go#L425-L453
  - id: issue-21489
    resource: https://github.com/kubernetes-sigs/kueue/issues/21489
  - id: pkg-scheduler-preemption-config-filters-numeric_label_filters.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/config/filters/numeric_label_filters.go#L37-L84
  - id: pr-19951
    resource: https://github.com/kubernetes-sigs/kueue/pull/19951
  - id: pr-19952
    resource: https://github.com/kubernetes-sigs/kueue/pull/19952
  - id: pr-20069
    resource: https://github.com/kubernetes-sigs/kueue/pull/20069
  - id: pr-20628
    resource: https://github.com/kubernetes-sigs/kueue/pull/20628
  - id: pr-20737
    resource: https://github.com/kubernetes-sigs/kueue/pull/20737
  - id: pr-21144
    resource: https://github.com/kubernetes-sigs/kueue/pull/21144
  - id: pkg-controller-core-preemptionconfig_controller.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/preemptionconfig_controller.go#L65-L134
  - id: pkg-scheduler-preemption-preemption.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/preemption.go#L426-L471
  - id: pkg-scheduler-scheduler.go-candidatesearch-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L335-L354
  - id: apis-kueue-v1alpha1-preemptionconfig_types.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1alpha1/preemptionconfig_types.go
  - id: apis-kueue-v1alpha1-preemptionlimit_types.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1alpha1/preemptionlimit_types.go#L90-L110
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/CHANGELOG/CHANGELOG-0.21.md#L268
generated: { by: kueue-llm-wiki/claude, at: "2026-12-23T09:43:53Z" }
x-code-commit: "2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d"
---

# Configurable preemptions (PreemptionConfig)

## Stage and gate

- `ConfigurablePreemptions`: Alpha, default `false`, since 0.20. It has no gate dependency on `TopologyAwareScheduling`; a topology trigger used without TAS is meant to be an error on the trigger, not a gate dependency[^pr-15889].
- The gate was first added as a no-op[^pr-15889], then the API (pr-15913), evaluator (pr-16062), selector filters (pr-16139), scheduler integration (pr-16130), eviction reasons (pr-16208) and RBAC (pr-15992, pr-16202) merged as separate PRs.
- Beta graduation is tracked in issue-15892.md. Planned for Beta: a real `ClusterQueue` field instead of the annotation, and making configurable preemption **exclusive** with classical/fair-sharing preemption so the merge code can be deleted (issue-15893.md, the `TODO(#15893)` markers in `flavorassigner.go` and `fair_strategy.go`).

## Code map

| Step | Code |
|---|---|
| Gate stages: `ConfigurablePreemptions` (Alpha, off, 0.20), `ConfigurablePreemptionLimits` (Alpha, off, 0.21, needs `ConfigurablePreemptions`) | [`kube_features.go:1609`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1609), [`kube_features.go:1707`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1707), [`kube_features.go:1181`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1181) |
| One evaluator for each preemption attempt (`Preemptor.newConfigurableEvaluator`) | [`preemption.go:445`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go#L445) |
| Read the `PreemptionConfig`; fail closed on bad limits (`NewEvaluatorForPreemptionConfig`) | [`evaluator.go:104`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/evaluator.go#L104) |
| Yield candidates trigger by trigger (`PreemptionEvaluator.FindCandidates`) | [`evaluator.go:183`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/evaluator.go#L183) |
| Match the preemptor (`matchesPreemptor`) | [`evaluator.go:473`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/evaluator.go#L473) |
| Classical: append after each borrowing attempt | [`classical_strategy.go:91`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/classical_strategy.go#L91) |
| Fair Sharing: append after the fair sharing strategies | [`fair_strategy.go:143`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go#L143) |
| Let the flavor assigner enter `Preempt` mode while borrowing (`usesConfigurablePreemption`) | [`flavorassigner.go:1401`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go#L1401) |

The candidate selection of the classical and Fair Sharing algorithms is on [preemption](preemption.md#candidate-selection-and-ordering)[^pkg-scheduler-preemption-config-evaluator.go].

## Opting a ClusterQueue in

In Alpha the link is an **annotation on the ClusterQueue**: `kueue.x-k8s.io/preemption-config-name: <PreemptionConfig name>` (`PreemptionConfigNameAnnotation`, to be removed when it becomes a field in Beta)[^pr-15913]. The cache reads it only when the gate is on and stores it as `ClusterQueueSnapshot.PreemptionConfigName`; ClusterQueue labels are also copied into the snapshot only when the gate is on, to avoid clone overhead otherwise[^pr-16139][^pkg-cache-scheduler-clusterqueue.go].

The scheduler reads the `PreemptionConfig` from its snapshot, not from the API client. The PreemptionConfig controller stores each object in the scheduler cache (`AddOrUpdatePreemptionConfig`) or removes it (`DeletePreemptionConfig`). Each `ClusterQueueSnapshot` carries `PreemptionConfig` next to `PreemptionConfigName`, so all Workloads of one scheduling cycle use one version of the rules. `Preemptor.newConfigurableEvaluator` builds the evaluator once per preemption attempt and passes the cached object to `NewEvaluatorForPreemptionConfig`. The evaluator is `nil`, and classical or Fair Sharing preemption runs unchanged, in these cases: the gate is off, the annotation is absent, or the snapshot has no object for the name[^pkg-scheduler-preemption-preemption.go-354e][^pkg-controller-core-preemptionconfig_controller.go-354e].

Before [PR #19951](https://github.com/kubernetes-sigs/kueue/pull/19951), the scheduler read the object with `client.Get` once per attempt, outside the snapshot. An edit during a cycle could make Workloads of the same cycle use different rules. The scheduler does not wait for the initial PreemptionConfigs at startup. Until the controller caches an object, the ClusterQueues that reference it skip configurable preemption. Thus the first cycles after a start can preempt later, but never with other rules[^pr-19951][^pkg-controller-core-preemptionconfig_controller.go-354e].

**Initialization errors in the Workload status (PR #20069).** A missing cached object, or an error from `NewEvaluatorForPreemptionConfig` (for example the fail-closed limits check), sets `candidateSearchFailed` on the `Preemptor`. The log has the PreemptionConfig name and the error. The scheduler reads the flag with `TakeCandidateSearchFailed`, which also clears it. If no assignment plan fits, `appendCandidateSearchMessage` adds this text to the `QuotaReserved` message and the Warning event: "an error occurred while searching for preemption candidates. If the problem persists, contact your cluster administrator." The text does not name the PreemptionConfig, because the readers of the Workload may not have access to it. If a fallback flavor fits, the Workload is admitted without the text[^pr-20069][^pkg-scheduler-scheduler.go-candidatesearch-354e][^pkg-scheduler-preemption-preemption.go-354e].

## API shape (v1alpha1)

`PreemptionConfig.spec.rules[]` (max 64, list-map keyed by `name`, name is a DNS-label of at most 63 chars). Each rule:

| Field | Meaning |
|---|---|
| `preemptorSelector` | Label selector on the *preemptor Workload*. Nil = every Workload (unlike `LabelSelectorAsSelector(nil)`, which matches nothing). The CRD default is `{}` (since PR #21144), which also matches every Workload[^pr-21144][^apis-kueue-v1alpha1-preemptionconfig_types.go-354e]. |
| `preemptorPriorityClassSelector` | (since v0.21.0, pr-16684) Priority-class selector on the preemptor, see below. AND-ed with `preemptorSelector`; nil or empty = any priority class. |
| `activationPolicy.trigger` | Required. `Always`, `InsufficientQuota`, or `QuotaFeasibleAndInsufficientTopology`. |
| `candidateSelectors[]` | Max 32. Candidates from all selectors are unioned. **No selectors = empty candidate set** (rule disallows preemption). |

Each candidate selector (`PreemptionConfigPreemptionCandidateSelector`):

- `scope` (required): `WithinLocalQueue` (same namespace and LocalQueue name), `WithinClusterQueue`, `WithinParentCohort` (same immediate Cohort **plus the preemptor's own CQ even when it has no cohort**), `WithinCohortTree` (same root Cohort, plus own CQ), `AnyClusterQueue`.
- `clusterQueueSelector`: label selector on candidate ClusterQueues. The CRD default is `{}` (PR #20628), which matches all ClusterQueues[^pr-20628].
- `labelSelector`: label selector on candidate Workloads. The CRD default is `{}` (PR #21144), which matches all Workloads.
- The same `{}` default applies to `preemptorClusterQueueSelector` and `preempteeClusterQueueSelector` of `PreemptionLimit`. `configSelector` stays required. The behavior does not change: an unset or empty selector matches all objects[^pr-21144][^apis-kueue-v1alpha1-preemptionconfig_types.go-354e][^apis-kueue-v1alpha1-preemptionlimit_types.go-354e]. A review question on PR #21144 asked if a stored `nil` and the new `{}` are different for the recorded preemption events of a limit. The PR does not answer it (not confirmed in the code)[^pr-21144].
- `numericLabels[]` (max 32, AND-ed): `key`, optional `fallbackValue` (int32), optional `comparison`, `minValue`, `maxValue`.
- `priority`: `mode` (`Base` = `spec.priority`; `Boosted` = effective priority including [preemption-cost](preemption-cost.md) boost) and `comparison` against the preemptor.
- `priorityClassSelector` (since v0.21.0, pr-16684): priority-class selector on candidates, see below[^CHANGELOG-CHANGELOG-0.21.md].

`comparison` values are `LessThan`, `GreaterThan`, `LessThanOrEqual`, `GreaterThanOrEqual`, always "candidate value compared with preemptor value".

Numeric-label semantics worth remembering[^pkg-scheduler-preemption-config-filters-numeric_label_filters.go]:

- Labels are parsed as int32 base 10. A missing or unparsable label uses `fallbackValue`; **without a fallback the candidate is excluded**. Kubernetes label values cannot start with `-`, so a negative `fallbackValue` is how you make unlabeled workloads compare smaller than every labeled one.
- If the *preemptor* lacks the label and there is no fallback, a `comparison` matches no candidate. This is logged at V(2) on v0.20.x releases; on main pr-17746 moved it to V(4), with a parse failure at V(5) and an unsupported comparison at V(1).
- Known limitation: the log line is the only signal. The preemptor Workload gets no condition message about the missing or invalid label. Users who cannot read the controller logs do not see the misconfiguration. Issue #21489 asks for a note in the no-fit message[^issue-21489][^pkg-scheduler-preemption-config-filters-numeric_label_filters.go-354e].
- Labels are not copied from the job to the Workload automatically; add them to the Kueue configuration's label-copy list first.
- With none of `comparison`/`minValue`/`maxValue`, the constraint only requires the key to exist with a valid integer.
- A CEL rule rejects `minValue > maxValue` ("minValue must be less than or equal to maxValue"); `minValue`/`maxValue` are `>= 0`[^pr-16124]. This validation is done by the API server (CRD), not a webhook.

## Priority-class selectors (`PreemptionConfigPriorityClassSelector`, pr-16684)

Merged on main 2026-10-27 (release note: "ConfigurablePreemptions: Added `preemptorPriorityClassSelector` and `priorityClassSelector` (`sourceRef` and `nameExpressions`) to `PreemptionConfig`..."), still behind `ConfigurablePreemptions` (Alpha, off). Release v0.21.0 includes it[^CHANGELOG-CHANGELOG-0.21.md]. It has no backport, so it is not in v0.20.x. The KEP text was moved from `FUTURE_WORK.md` into the KEP README by pr-17019 (docs only, release note NONE). That PR describes both selectors as top-level on the rule, but in the API `priorityClassSelector` is on each candidate selector[^pr-16684][^pr-17019][^apis-kueue-v1alpha1-preemptionconfig_types.go].

Both selectors match `Workload.spec.priorityClassRef`, which Kueue fills for WorkloadPriorityClass and Pod PriorityClass alike, so no `labelKeysToCopy` entry is needed:

- `sourceRef` (optional): `group` + `kind`, both required, enum `kueue.x-k8s.io`/`WorkloadPriorityClass` or `scheduling.k8s.io`/`PriorityClass`. Two CEL rules reject mismatched pairs. If set, a Workload without `priorityClassRef`, or with a different group/kind, does not match.
- `nameExpressions` (optional, 1-16, atomic, AND-ed): `operator` `In` / `NotIn`, and `values` (1-16 names, a set, DNS-subdomain pattern). `In` requires `priorityClassRef.name` to be in `values`, so a Workload **without** a priority class never matches. `NotIn` requires it not to be in `values`, so a Workload without a priority class **always** matches.
- `sourceRef` and `nameExpressions` are AND-ed. A selector with neither is treated as absent (`isEmptyPriorityClassSelector`, no filter built). A defaulted class (for example a `default` WorkloadPriorityClass under `WorkloadPriorityClassDefaulting`, or a `globalDefault` Pod PriorityClass) can be named in `nameExpressions` to match Workloads that did not set a class explicitly.

Code: `filters.NewPriorityClassFilter` builds a `WorkloadFilter` for candidates (`buildPriorityClassFilter` in `factory.go`). An unsupported operator yields a `FilterBuildError` with reason `ReasonUnsupportedOperator` (`FilterPriorityClassSelector`), handled by the fail-fast path below. For the preemptor, `matchesPreemptor` first checks `preemptorSelector` and then `workloadMatchesPriorityClassSelector`, whose build errors are reported as `FilterPreemptorPriorityClassSelector`[^pkg-scheduler-preemption-config-filters-priority_filters.go][^pkg-scheduler-preemption-config-filters-factory.go][^pkg-scheduler-preemption-config-evaluator.go].

```yaml
rules:
- name: prod-preempts-batch
  activationPolicy: {trigger: InsufficientQuota}
  preemptorPriorityClassSelector:
    sourceRef: {group: kueue.x-k8s.io, kind: WorkloadPriorityClass}
    nameExpressions: [{operator: In, values: [prod]}]
  candidateSelectors:
  - scope: WithinCohortTree
    priorityClassSelector:
      nameExpressions: [{operator: NotIn, values: [prod, system-critical]}]
```

## Triggers and the evaluation order

`PreemptionEvaluator.FindCandidates` yields candidates lazily in this order[^pkg-scheduler-preemption-config-evaluator.go]:

1. **`Always`** rules: contribute unconditionally. Together with the CQ's own `spec.preemption` policy they form the *baseline*.
2. **`InsufficientQuota`** rules: only if `workloadQuotaFits()` is still false after the baseline candidates were removed from the snapshot.
3. **`QuotaFeasibleAndInsufficientTopology`** rules: only if quota now fits but the workload still does not fit, i.e. topology is what blocks it (see [topology-aware-scheduling](topology-aware-scheduling.md)).

Candidates are deduplicated by Workload UID across rules and selectors of a trigger; the candidate remembers every `rule -> selector indexes` that selected it (used in the message). Each candidate must be **still admitted in the snapshot** and must **use a flavor/resource that needs preemption** (`classical.WorkloadUsesResources`). Ordering within a trigger uses the same `CandidatesOrdering` as classical preemption (priority, admission time, AFS usage). `HasRules()`/`hasConditionalRules()` inspect only the config so the expensive fit checks are skipped when no conditional rule exists.

## Integration with classical and fair-sharing preemption (pr-16130)

- **Classical** (`classicalPreemptionStrategy`): after the classical candidate iterator is exhausted (`cont == true`), the evaluator is run for each `allowBorrowing` attempt.
- **Fair sharing** (`fairPreemptionStrategy`): run after both fair-sharing strategies fail and the simulation was reverted; `noCandidates()` does not short-circuit when the config has any rule.
- The shared `getTargets` loop still applies: yielded candidates are removed from the snapshot, `workloadFits` (quota **and** topology) is checked after each, then `fillBackWorkloads` re-adds candidates that turned out unnecessary.
- **KEP aligned with the code (pr-17128, docs only, merged 2026-10-16).** KEP-13396 used to say classical/fair-sharing and `PreemptionConfig` candidates are "gathered into two separate sets, merged, deduplicated, and ordered". The actual Alpha order is sequential: (1) the classical or fair-sharing algorithm yields its candidates first, unchanged; (2) only if the preemptor still does not fit, rules are evaluated tier by tier (`Always`, `InsufficientQuota`, `QuotaFeasibleAndInsufficientTopology`), deduplicated and ordered within each tier; (3) a Workload already yielded is never selected again, because each yielded candidate is removed from the snapshot; (4) classical preemption appends configurable candidates at the end of each borrowing / non-borrowing attempt, fair sharing after all its strategies; (5) reverse-order fill-back runs over the combined sequence. Beta parity is to be defined against this behaviour[^pr-17128].
- **Flavor assignment**: `canPreemptWhileBorrowing()` returns true whenever the gate is on and the CQ references a PreemptionConfig, so `FlavorAssigner` can enter `Preempt` mode even if the CQ would borrow afterwards and the classical policies (`borrowWithinCohort: Never`) would forbid it. Whether any rule fires is decided later by the preemption algorithm[^pkg-scheduler-flavorassigner-flavorassigner.go]. This widening is scheduled for removal (issue-15893.md).

## Eviction reasons and observability (pr-16208, pr-16324)

A Workload preempted by a rule gets:

- `Evicted` condition reason `Preempted` (unchanged, so requeue logic keeps working).
- `Preempted` condition reason **`ConfigurablePreemption`** (`kueue.ConfigurablePreemptionReason`), alongside `InClusterQueue`, `InCohortReclamation`, `InCohortFairSharing`, `InCohortReclaimWhileBorrowing`.
- Message `Preempted by <ns/name> because of preemption config <config> rule <rule>/<selectorIdx>[,<idx>...]` (multiple rules joined with `; `).
- `status.schedulingStats.evictions[]` entry with `reason: Preempted` and **`underlyingCause` = the PreemptionConfig name**; `count` increments per preemption. The KEP originally said `reason: ConfigurablePreemption`; it was corrected to match the implementation[^issue-16295][^pr-16324].
- The preemption metrics use the target's reason string, so the `ConfigurablePreemption` reason appears as a label value ([metrics](metrics.md)).

If `ConfigurablePreemptionReasonData` is nil the code falls back to the generic message. Since pr-17746 (main) this is logged as a V(1) info, `Configurable preemption reason data is missing; using default message`, instead of an error, because it means a broken invariant with a safe fallback.

## Error handling for bad rules (pr-16269)

Candidate-filter compilation used to return a `rejectAll` boolean and silently skip the selector. Now `NewCandidateFilters` returns typed `FilterBuildError`s (unsupported scope, invalid label selector, unsupported comparison or priority mode) and the candidate evaluation **fails fast**: any build error for a matching rule makes that trigger return no candidates and logs the errors, consistent with an invalid `preemptorSelector`[^pr-16269][^issue-16147]. On main, `PreemptionEvaluator.candidatesFor` collects these errors, and `orderedCandidates` logs them[^pkg-scheduler-preemption-config-evaluator.go-0d9e]. The API enums block an unsupported scope, comparison, mode or operator. Thus, these errors occur only for objects that bypassed CRD validation. An invalid label selector can pass CRD validation (see the example below).

**Build errors now stop the whole evaluation (pr-16374, main 2026-09-30, release note NONE).** `orderedCandidates` still logged the error but returned `nil` candidates, so its caller could read a broken `Always` rule as "no Workloads matched" and go on to evaluate the `InsufficientQuota` / topology triggers under that wrong baseline. The error is now propagated and the configurable-preemption evaluation for that attempt stops. Example that reaches it: a `labelSelector.matchExpressions` entry with `operator: In` and `values: []`, which is detected only when the filter is built[^pr-16374]. pr-16390 only clarified the related tests (fixes issue-16386).

## RBAC

`PreemptionConfig` is cluster-scoped, so `preemptionconfig-editor-role` and `preemptionconfig-viewer-role` ClusterRoles aggregate into `kueue-batch-admin-role` (viewer also into the built-in `admin`), and carry no `batch-user` label[^pr-15992]. pr-16202 added the manager RBAC found missing on manual verification. The same wave added roles for `AdmissionCheck`, `MultiKueueCluster`, `MultiKueueConfig`, `ProvisioningRequestConfig`, `WorkloadPriorityClass` (pr-16028, fixes issue-15890) and `AppWrapper` (pr-16096), and `hack/testing/rbac/verify.sh` in `make verify` now fails when a manager resource lacks an editor and viewer role (pr-16240). `/status` get rules exist only for CRDs with a status subresource.

## Topology trigger also selects Workloads of overlapping TAS flavors (pr-16695)

With `TASHandleOverlappingFlavors`, TAS flavors whose lowest level is `kubernetes.io/hostname` count each other's usage on shared nodes, but candidate selection required the exact `{flavor, resource}` pair needing preemption, so a `QuotaFeasibleAndInsufficientTopology` rule could never evict a Workload of *another* flavor sitting on the nodes the preemptor needs. Now, for every trigger, a candidate also qualifies if `Snapshot.UsesTASNodesOf` reports that it holds TAS capacity, on a hostname-leaf flavor, on nodes of a flavor needing preemption (no resource-name match)[^pkg-scheduler-preemption-config-evaluator.go][^pkg-cache-scheduler-snapshot.go]. The PR description's topology-trigger-only `UsesOverlappingTASCapacity` design was changed in review. The removal simulation and minimality pass are unchanged. Fixes issue-16141; backport pr-16919 (0.20)[^pr-16695]. TAS side: [topology-aware-scheduling](topology-aware-scheduling.md).

## Internal API cleanups

- `PreemptionConfigReference` and `PreemptionConfigRuleReference` named types for config and rule identifiers; candidate metadata and `strings.JoinMap` (now generic over string-like keys) use them; eviction messages are unchanged. Fixes issue-16210 (pr-16598; backport pr-16605).
- `PreemptionEvaluator` binds the preemptor at construction (`NewPreemptionEvaluator` / `NewEvaluatorForPreemptionConfig`); `FindCandidates`, `orderedCandidates`, `candidatesFor` no longer take it, and the unused `clock` field was removed (pr-17091, no behaviour change; release-0.20 backport pr-17216, merged 2026-10-14).

## Interaction with fair-sharing final-target verification

Targets with reason `ConfigurablePreemption` are exempt from the `FairSharingVerifyFinalTargets` check that fair sharing applies after fill-back ([fair-sharing: Final-target verification stops the "own-workload" preemption loop (`FairSharingVerifyFinalTargets`)](fair-sharing.md#final-target-verification-stops-the-own-workload-preemption-loop-fairsharingverifyfinaltargets))[^pkg-scheduler-preemption-fair_strategy.go].

## Follow-up issues

Issue-16207 tracks the defragmentation test isolation. The umbrella issue is issue-16367. Issue-16203 (review follow-ups) is closed. Issue-16141 (overlapping TAS flavors) and issue-16210 (typed identifiers) are fixed, see above.

## Timed requeue when no candidate matches yet (pr-18271)

Part 1 of the time-based-filter work (issue-13396): plumbing so a Workload is retried at the moment skipped candidates become eligible. Pieces: `WorkloadTimeFilter` and `CandidateFilters.WLTimeFilters`; `PreemptionEvaluator.RetryAt()`; `Preemptor.TakeRetryAt()`; `NotifyRetryInadmissibleAfter` on the queue `Manager`/`workqueueRequeuer`; armed in `Scheduler.requeueAndUpdate`. On main, the requeue reasons that arm it are `PreemptionNoCandidates`, `NoFit` and `Generic` (`entry.mayNeedDelayedInadmissibleNotify`)[^pkg-scheduler-scheduler.go-0d9e].

- Within one `CandidateSelector`, `matchesWorkload` evaluates static `WLFilters` first, then takes the *latest* retry time across failing `WLTimeFilters` (all filters in a selector must hold simultaneously). A candidate that another selector of the same rule already matched is ignored. A candidate that only a different rule matched still counts[^pkg-scheduler-preemption-config-evaluator.go-0d9e]; `cmputil.EarliestTime` keeps the earliest across remaining candidates.
- The retry time is recorded only when all strategies are exhausted without the caller stopping early, so a successful preemption leaves no stale timestamp; covers oracle flavor probes, `nativePlanner` and `wasPlanner`.
- The delay is `max(delay, batchPeriod)`[^pr-18271].

## Retry inadmissible Workloads when a PreemptionConfig changes (pr-19011)

A Workload that cannot be admitted under a ClusterQueue's `PreemptionConfig` moves to the inadmissible list, and creating, deleting or editing that `PreemptionConfig` used to leave it pending until an unrelated event. A PreemptionConfig controller, registered only when `ConfigurablePreemptions` is enabled, now retries the inadmissible Workloads of the ClusterQueues that reference the config on create, on delete and on spec changes (`metadata.generation`). It only changes in-memory state, so it runs on every replica (`NeedLeaderElection: false`)[^pr-19011]. Since PR #19951, `Reconcile` first stores or removes the object in the scheduler cache, and then retries the Workloads. The predicates only decide if `Reconcile` runs. Thus the retried Workloads see the new rules[^pkg-controller-core-preemptionconfig_controller.go-354e][^pr-19951]. On main, a label-only update also triggers a retry when `ConfigurablePreemptionLimits` is enabled, because `PreemptionLimit` objects select `PreemptionConfig` objects by `configSelector`. Without this, a Workload that a `limit: 0` PreemptionLimit blocked stayed pending after the label was removed (issue #19876, fixed by PR #19952). An annotation-only update is ignored[^pkg-controller-core-preemptionconfig_controller.go-0d9e][^pr-19952].

A change on the ClusterQueue side also retries the inadmissible Workloads. The ClusterQueue `Update` handler calls `preemptionConfigChangedEffectively`. This function returns true when `ConfigurablePreemptions` is enabled and the `kueue.x-k8s.io/preemption-config-name` annotation changed (added, removed or set to a different name). The handler then calls `qManager.UpdateClusterQueue` with `requeueInadmissibleWorkloads=true`, as for a spec or quota change[^pkg-controller-core-clusterqueue_controller.go-354e]. Before [PR #20737](https://github.com/kubernetes-sigs/kueue/pull/20737), an annotation change did not cause a retry. A Workload that the new config can admit stayed pending until an unrelated event[^issue-20730][^pr-20737].

## Time constraints (`timeConstraints`, Alpha, milestone v0.21; pr-17600, pr-19673, docs pr-19686)

A candidate selector can carry `timeConstraints` with `execution` and/or `sinceCreation` (at least one is required; when both are set a candidate must satisfy both, logical AND). Each constraint takes `minSeconds`, `maxSeconds` and `comparison`. Fields inside one constraint are ANDed, and `minSeconds` must be `<= maxSeconds` when both are set. Both filters feed the `WLTimeFilters` / retry-time plumbing above (*Timed requeue*).

- **`execution`**: cumulative time in the `Admitted` state, i.e. `status.accumulatedPastExecutionTimeSeconds` plus the time since the current `Admitted` transition. Gotcha: because earlier admissions count, `execution.minSeconds` is **not** a grace period per admission. A Workload that ran for two minutes before an eviction can be preempted immediately after readmission.
- **`sinceCreation`** (`NewSinceCreationFilter`, pr-19673): age measured from `metadata.creationTimestamp` to the preemption evaluation. A candidate younger than `minSeconds` is rejected and the filter returns the time it becomes eligible, which arms the timed requeue. Unsupported `comparison` values are rejected. `comparison: LessThan` selects only candidates created more recently than the preemptor.
- Protection applies **only** to candidates selected by a config that sets `timeConstraints`. A peer ClusterQueue's rule with `scope: AnyClusterQueue` and no constraints can still pick a protected Workload, and `reclaimWithinCohort: Never` or `borrowWithinCohort.policy: Never` on the peer does not block that path. To protect across queues, every rule that can select the Workload must set the same constraints. To keep classical preemption from bypassing them, also set `spec.preemption.withinClusterQueue: Never` on the protected queue.
- When time constraints (or exhausted `PreemptionLimit` windows) are the only thing blocking candidates, the scheduler computes the earliest `retryAt` across all evaluated flavors and skipped candidates and requeues the Workload then.

The alpha CRDs need `alpha-crds.yaml` or Helm `enableAlphaAPIs=true`. `PreemptionConfig` candidates are appended tier by tier (`Always`, then `InsufficientQuota`, then `QuotaFeasibleAndInsufficientTopology`) **after** classical/fair-sharing candidates, not merged with them. The next section describes `PreemptionLimit` (`ConfigurablePreemptionLimits`)[^pr-19673][^pr-19686].

## `PreemptionLimit` wiring on main (Alpha, `ConfigurablePreemptionLimits`, off)

The runtime pieces merged on 2026-11-25..27 (KEP #16925; source: pr-19756.md, pr-19777.md, pr-19762.md, issue-19763.md, issue-19800.md, issue-19855.md). The gate is Alpha and defaults to `false`; the CRD needs the alpha CRDs as above.

- **Controller (pr-19756).** A `PreemptionLimit` reconciler syncs the objects into an in-memory tracker, prunes expired events on a periodic interval and writes per-limit event counts to status. The tracker is created in `main` and passed to both controller setup and the scheduler (`preemption.New` takes it). RBAC for `preemptionlimits` and `preemptionlimits/status` was added to the Helm chart and config manifests. **Known limitation (issue-19763):** the controller runs on the leader only, so after a leader change the new leader's in-memory state may be unpopulated and preemptions can briefly violate limits stored in the API server.
- **Evaluator and `Preemptor` (pr-19777).** `NewEvaluatorForPreemptionConfig` **fails closed** when the gate is on and the limits snapshot is nil or contains an invalid `PreemptionLimit`. `FindCandidates` shares one `PreemptionLimitBudget` across candidate iteration, attaches `ConsumedLimits` to selected targets, and records the earliest `RetryAt()` and the `BlockingLimit()` when candidates are skipped because of limits. `IssuePreemptions` records confirmed configurable preemptions in both the tracker and the cycle's snapshot. Issue-19800 reported that constructor errors reached only the logs. Since PR #20069, a Workload that cannot be scheduled gets a generic notice in its condition (see *Initialization errors in the Workload status* above). Kueue has no metric for these errors[^pr-20069].
- **Scheduler (pr-19762).** The limits are snapshotted once per scheduling cycle. When a limit blocked candidate selection and the Workload cannot fit, `BlockingPreemptionLimit.Message()` is appended to the inadmissible message while `retryAt` still drives the delayed requeue. If earlier preemptions in the same cycle exhaust a limit, `updateAssignmentIfNeeded` recomputes the entry's assignment: it can fall back to another flavor, and defers via `DeferredFit` when the recomputed fit still relies on in-flight preemptions. On main, `setDeferredFitMessage` sets the message of a deferred entry. It has a `waitingForOverlappingPreemptions` case and a `waitingForOtherPreemptionsBlockedByPreemptionLimits` case. The second case gives the message "Workload's preemption targets exceed remaining preemption limits, but it will fit after earlier preemptions complete". The `default` case keeps a caller-set `inadmissibleMsg`[^pkg-scheduler-scheduler.go-0d9e].
- Kueue has no metric for limit recomputations. `preemption_target_recomputations_total` counts only the overlap recomputations. Issue-19855 asks for a metric[^pkg-scheduler-scheduler.go-0d9e].

## The blocking `PreemptionLimit` is deterministic (pr-20336 pick pr-20608)

If several limits are exhausted at the same time, the Workload condition message names one of them (`BlockingPreemptionLimit.Message()`). Before, the named limit could change between cycles. Now the selection is deterministic. The fix is picked to release-0.21. The gate stays Alpha[^pr-20608].

## Retry time after `spec.limit` is lowered (pr-20138, fixes issue-20137)

When `spec.limit` of a `PreemptionLimit` is lowered, the tracker keeps the preemptions that it already recorded in the window. Thus, the window can hold more preemptions than the new limit. Before the fix, `nextTimeSlot` returned the expiry of the earliest recorded preemption. At that time the limit was often still exhausted, so the requeue came too early, and the `... blocked by PreemptionLimit ... until <T>` message gave a wrong time. Example from the issue: `limit: 3`, `windowSeconds: 60`, preemptions at now-40s, now-30s and now-10s, then `limit: 1`. The old retry time was now+20s. The correct time is now+50s[^issue-20137].

Now the tracker gives the snapshot the timestamp from `earliestEventAllowingPreemption`. If the window holds more events than `spec.limit`, this is the `limit`-th newest event, because all but the latest `limit - 1` events must expire. Otherwise, or if the limit is 0 or less, it is the earliest event. Preemptions that `Record` adds in the cycle stay within the allowance, so they keep the earliest-event rule[^pr-20138][^pkg-scheduler-preemption-limits-tracker.go-a3b8]. Backport: PR #21031 (release-0.21)[^pr-21031].

## Known limitation: `PartialPreemption` consumes limits twice (issue-21079)

With `PartialPreemption`, `ConfigurablePreemptions` and `ConfigurablePreemptionLimits` all on, `partialPlan.shrinkPass` walks all candidates of the strategy, also those of `configurableEvaluator.FindCandidates`. A configurable-preemption candidate is never shrunk, so `shrinkPass` puts it back in the snapshot. When `FindCandidates` then goes from the `Always` tier to the next tier, it sees the same candidate again and calls `budget.TryConsume` a second time. This can exhaust a `PreemptionLimit` falsely, and the incoming Workload gets a wrong "preemptions blocked by PreemptionLimit" message and retry time[^issue-21079]. Issue #21079 is closed, but the code on main does not have a fix. `shrinkablePodSet` still rejects `ConfigurablePreemption` candidates, and `shrinkPass` still walks all candidates of the strategy. The classical strategy still calls `FindCandidates` without a check of `shrinkingPlan`[^pkg-scheduler-preemption-partial_preemption.go-2d1f][^pkg-scheduler-preemption-classical_strategy.go-2d1f]. [PR #21080](https://github.com/kubernetes-sigs/kueue/pull/21080) proposed a fix: skip `FindCandidates` during `shrinkPass`. It did not merge.

## Related pages

- [preemption](preemption.md) — classical triggers this feature extends.
- [fair-sharing](fair-sharing.md) — the other algorithm that merges configurable candidates.
- [preemption-cost](preemption-cost.md) — `Boosted` priority mode.
- [cluster-queue](cluster-queue.md) — the annotation lives here.
- [feature-gates](feature-gates.md)
- [topology-aware-scheduling](topology-aware-scheduling.md) — `QuotaFeasibleAndInsufficientTopology`.

[^issue-20730]: [issue #20730](https://github.com/kubernetes-sigs/kueue/issues/20730)
[^pkg-controller-core-clusterqueue_controller.go-354e]: [`pkg/controller/core/clusterqueue_controller.go` L425-L453](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/clusterqueue_controller.go#L425-L453)

[^pr-15889]: [PR #15889](https://github.com/kubernetes-sigs/kueue/pull/15889)
[^pr-15913]: [PR #15913](https://github.com/kubernetes-sigs/kueue/pull/15913)
[^pr-16139]: [PR #16139](https://github.com/kubernetes-sigs/kueue/pull/16139)
[^pkg-cache-scheduler-clusterqueue.go]: [`pkg/cache/scheduler/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/clusterqueue.go)
[^pkg-scheduler-preemption-config-evaluator.go]: [`pkg/scheduler/preemption/config/evaluator.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/config/evaluator.go)
[^pkg-scheduler-preemption-preemption.go]: [`pkg/scheduler/preemption/preemption.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/preemption.go)
[^issue-21489]: [issue #21489](https://github.com/kubernetes-sigs/kueue/issues/21489)
[^pr-19951]: [PR #19951](https://github.com/kubernetes-sigs/kueue/pull/19951)
[^pr-19952]: [PR #19952](https://github.com/kubernetes-sigs/kueue/pull/19952)
[^pr-20069]: [PR #20069](https://github.com/kubernetes-sigs/kueue/pull/20069)
[^pr-20628]: [PR #20628](https://github.com/kubernetes-sigs/kueue/pull/20628)
[^pr-20737]: [PR #20737](https://github.com/kubernetes-sigs/kueue/pull/20737)
[^pr-21144]: [PR #21144](https://github.com/kubernetes-sigs/kueue/pull/21144)
[^pkg-controller-core-preemptionconfig_controller.go-354e]: [`pkg/controller/core/preemptionconfig_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/preemptionconfig_controller.go#L65-L134)
[^pkg-scheduler-preemption-preemption.go-354e]: [`pkg/scheduler/preemption/preemption.go` (`TakeCandidateSearchFailed`, `newConfigurableEvaluator`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/preemption.go#L426-L471)
[^pkg-scheduler-scheduler.go-candidatesearch-354e]: [`pkg/scheduler/scheduler.go` (`appendCandidateSearchMessage`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/scheduler.go#L335-L354)
[^apis-kueue-v1alpha1-preemptionconfig_types.go-354e]: [`apis/kueue/v1alpha1/preemptionconfig_types.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1alpha1/preemptionconfig_types.go)
[^apis-kueue-v1alpha1-preemptionlimit_types.go-354e]: [`apis/kueue/v1alpha1/preemptionlimit_types.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1alpha1/preemptionlimit_types.go#L90-L110)
[^pkg-scheduler-preemption-config-filters-numeric_label_filters.go-354e]: [`pkg/scheduler/preemption/config/filters/numeric_label_filters.go#L37-L84`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/preemption/config/filters/numeric_label_filters.go#L37-L84)
[^pkg-scheduler-preemption-config-filters-numeric_label_filters.go]: [`pkg/scheduler/preemption/config/filters/numeric_label_filters.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/filters/numeric_label_filters.go)
[^pr-16124]: [PR #16124](https://github.com/kubernetes-sigs/kueue/pull/16124)
[^pr-16684]: [PR #16684](https://github.com/kubernetes-sigs/kueue/pull/16684)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md` (v0.21.0, #16684)](https://github.com/kubernetes-sigs/kueue/blob/2e8a48c0eb2bbb1314efdc27edd6b4a30336e85d/CHANGELOG/CHANGELOG-0.21.md#L268)
[^pr-17019]: [PR #17019](https://github.com/kubernetes-sigs/kueue/pull/17019)
[^apis-kueue-v1alpha1-preemptionconfig_types.go]: [`apis/kueue/v1alpha1/preemptionconfig_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1alpha1/preemptionconfig_types.go)
[^pkg-scheduler-preemption-config-filters-priority_filters.go]: [`pkg/scheduler/preemption/config/filters/priority_filters.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/filters/priority_filters.go)
[^pkg-scheduler-preemption-config-filters-factory.go]: [`pkg/scheduler/preemption/config/filters/factory.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/scheduler/preemption/config/filters/factory.go)
[^pr-17128]: [PR #17128](https://github.com/kubernetes-sigs/kueue/pull/17128)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [`pkg/scheduler/flavorassigner/flavorassigner.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go)
[^issue-16295]: [issue #16295](https://github.com/kubernetes-sigs/kueue/issues/16295)
[^pr-16324]: [PR #16324](https://github.com/kubernetes-sigs/kueue/pull/16324)
[^pr-16269]: [PR #16269](https://github.com/kubernetes-sigs/kueue/pull/16269)
[^issue-16147]: [issue #16147](https://github.com/kubernetes-sigs/kueue/issues/16147)
[^pr-16374]: [PR #16374](https://github.com/kubernetes-sigs/kueue/pull/16374)
[^pr-15992]: [PR #15992](https://github.com/kubernetes-sigs/kueue/pull/15992)
[^pkg-cache-scheduler-snapshot.go]: [`pkg/cache/scheduler/snapshot.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/scheduler/snapshot.go)
[^pr-16695]: [PR #16695](https://github.com/kubernetes-sigs/kueue/pull/16695)
[^pkg-scheduler-preemption-fair_strategy.go]: [`pkg/scheduler/preemption/fair_strategy.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/preemption/fair_strategy.go)
[^pr-18271]: [PR #18271](https://github.com/kubernetes-sigs/kueue/pull/18271)
[^pr-19011]: [PR #19011](https://github.com/kubernetes-sigs/kueue/pull/19011)
[^pr-19673]: [PR #19673](https://github.com/kubernetes-sigs/kueue/pull/19673)
[^pr-19686]: [PR #19686](https://github.com/kubernetes-sigs/kueue/pull/19686)
[^pr-20608]: [PR #20608](https://github.com/kubernetes-sigs/kueue/pull/20608)
[^issue-20137]: [Issue #20137](https://github.com/kubernetes-sigs/kueue/issues/20137)
[^pr-20138]: [PR #20138](https://github.com/kubernetes-sigs/kueue/pull/20138)
[^pkg-scheduler-preemption-limits-tracker.go-a3b8]: [`pkg/scheduler/preemption/limits/tracker.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/preemption/limits/tracker.go#L183-L194)
[^issue-21079]: [Issue #21079](https://github.com/kubernetes-sigs/kueue/issues/21079)
[^pr-21031]: [PR #21031](https://github.com/kubernetes-sigs/kueue/pull/21031)
[^pkg-scheduler-preemption-config-evaluator.go-0d9e]: [`pkg/scheduler/preemption/config/evaluator.go#L301-L380`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/preemption/config/evaluator.go#L301-L380)
[^pkg-scheduler-scheduler.go-0d9e]: [`pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/scheduler/scheduler.go): `mayNeedDelayedInadmissibleNotify` (L369), `setDeferredFitMessage` (L690), `updateAssignmentIfNeeded` (L1102)
[^pkg-controller-core-preemptionconfig_controller.go-0d9e]: [`pkg/controller/core/preemptionconfig_controller.go#L73-L84`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/preemptionconfig_controller.go#L73-L84)
[^pkg-scheduler-preemption-partial_preemption.go-2d1f]: [`pkg/scheduler/preemption/partial_preemption.go#L156-L257`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/scheduler/preemption/partial_preemption.go#L156-L257)
[^pkg-scheduler-preemption-classical_strategy.go-2d1f]: [`pkg/scheduler/preemption/classical_strategy.go#L91-L100`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/scheduler/preemption/classical_strategy.go#L91-L100)
