---
type: Feature
title: Dynamic Quota Orchestration (DQO, CapacityProvider)
description: "Dynamic Quota Orchestration (KEP-12382) lets an external source of capacity (autoscaler, node inventory, cloud reservation) drive cluster-queue and cohort nominal quota through two alpha cluster-scoped APIs, `CapacityProvider` and `DynamicQuotaOrchestrator` (DQO). **Alpha, feature gate `DynamicQuotaOrchestration`, off by default, new in v0.20.**"
tags: [admission-and-scheduling]
sources:
  - id: pr-20270
    resource: https://github.com/kubernetes-sigs/kueue/pull/20270
  - id: pr-19978
    resource: https://github.com/kubernetes-sigs/kueue/pull/19978
  - id: pr-15505
    resource: https://github.com/kubernetes-sigs/kueue/pull/15505
  - id: pr-16168
    resource: https://github.com/kubernetes-sigs/kueue/pull/16168
  - id: pr-15040
    resource: https://github.com/kubernetes-sigs/kueue/pull/15040
  - id: pr-15107
    resource: https://github.com/kubernetes-sigs/kueue/pull/15107
  - id: pr-15199
    resource: https://github.com/kubernetes-sigs/kueue/pull/15199
  - id: pr-15283
    resource: https://github.com/kubernetes-sigs/kueue/pull/15283
  - id: pr-15286
    resource: https://github.com/kubernetes-sigs/kueue/pull/15286
  - id: pr-16349
    resource: https://github.com/kubernetes-sigs/kueue/pull/16349
  - id: issue-16356
    resource: https://github.com/kubernetes-sigs/kueue/issues/16356
  - id: pkg-util-resourcegroups-effective.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/resourcegroups/effective.go
  - id: keps-12382-dynamic-quota-orchestration-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/12382-dynamic-quota-orchestration/README.md
  - id: apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go
  - id: apis-kueue-v1alpha1-capacityprovider_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/capacityprovider_types.go
  - id: pkg-controller-core-dqo
    resource: https://github.com/kubernetes-sigs/kueue/tree/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo
  - id: pr-16767
    resource: https://github.com/kubernetes-sigs/kueue/pull/16767
  - id: pkg-controller-core-dqo-discovery.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/discovery.go
  - id: pr-17698
    resource: https://github.com/kubernetes-sigs/kueue/pull/17698
  - id: issue-17697
    resource: https://github.com/kubernetes-sigs/kueue/issues/17697
  - id: pr-17523
    resource: https://github.com/kubernetes-sigs/kueue/pull/17523
  - id: pr-17709
    resource: https://github.com/kubernetes-sigs/kueue/pull/17709
  - id: issue-17522
    resource: https://github.com/kubernetes-sigs/kueue/issues/17522
  - id: pkg-controller-core-dqo-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/reconciler.go
  - id: pr-18111
    resource: https://github.com/kubernetes-sigs/kueue/pull/18111
  - id: pr-18314
    resource: https://github.com/kubernetes-sigs/kueue/pull/18314
  - id: pr-18552
    resource: https://github.com/kubernetes-sigs/kueue/pull/18552
  - id: pr-18578
    resource: https://github.com/kubernetes-sigs/kueue/pull/18578
  - id: pr-18594
    resource: https://github.com/kubernetes-sigs/kueue/pull/18594
  - id: pr-16080
    resource: https://github.com/kubernetes-sigs/kueue/pull/16080
  - id: pr-18501
    resource: https://github.com/kubernetes-sigs/kueue/pull/18501
  - id: pr-18502
    resource: https://github.com/kubernetes-sigs/kueue/pull/18502
  - id: pr-18382
    resource: https://github.com/kubernetes-sigs/kueue/pull/18382
  - id: pr-18482
    resource: https://github.com/kubernetes-sigs/kueue/pull/18482
  - id: pr-18534
    resource: https://github.com/kubernetes-sigs/kueue/pull/18534
  - id: pr-18666
    resource: https://github.com/kubernetes-sigs/kueue/pull/18666
  - id: pr-18112
    resource: https://github.com/kubernetes-sigs/kueue/pull/18112
  - id: pr-18437
    resource: https://github.com/kubernetes-sigs/kueue/pull/18437
  - id: issue-18424
    resource: https://github.com/kubernetes-sigs/kueue/issues/18424
  - id: issue-18570
    resource: https://github.com/kubernetes-sigs/kueue/issues/18570
  - id: pkg-controller-core-localcapacity-capacity.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/localcapacity/capacity.go
  - id: pkg-controller-admissionchecks-multikueue-capacityprovider-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/multikueue/capacityprovider/reconciler.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: pkg-util-dqo-effective.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/dqo/effective.go
  - id: pkg-controller-core-dqo-distribution.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go
  - id: pr-19936
    resource: https://github.com/kubernetes-sigs/kueue/pull/19936
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go
  - id: apis-kueue-v1alpha1-multikueuecapacityproviderconfig_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/multikueuecapacityproviderconfig_types.go
  - id: pkg-controller-core-indexer-indexer.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go
  - id: pkg-controller-core-core.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go
  - id: issue-21262
    resource: https://github.com/kubernetes-sigs/kueue/issues/21262
  - id: pkg-controller-core-dqo-distribution.go-354e002
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution.go#L306-L388
  - id: pr-21271
    resource: https://github.com/kubernetes-sigs/kueue/pull/21271
  - id: pr-21368
    resource: https://github.com/kubernetes-sigs/kueue/pull/21368
  - id: pkg-controller-core-dqo-distribution_update_plan.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution_update_plan.go
  - id: pkg-controller-core-dqo-reconciler.go-354e002
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/reconciler.go#L219-L278
  - id: pkg-controller-core-dqo-distribution.go-owns
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution.go#L237-L240
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Dynamic Quota Orchestration (DQO, CapacityProvider)

Dynamic Quota Orchestration lets an external source of capacity set the nominal quota of ClusterQueues and Cohorts. The feature is alpha. The `DynamicQuotaOrchestration` feature gate is alpha since v0.20 and is off by default.[^pkg-features-kube_features.go] If the gate is off, Kueue does not start the DQO controller and does not add the DQO field indexes.[^pkg-controller-core-core.go][^pkg-controller-core-indexer-indexer.go]

The design has two steps:

1. A provider controller writes the capacity of each flavor into the status of a `CapacityProvider`.
2. The DQO controller adds the capacity of its providers and splits it over a subtree of ClusterQueues and Cohorts. It writes the result into `status.effectiveQuotas` of each object. It does not change the `spec` of these objects.

## How it landed (all v0.20.0, Alpha)

The feature arrived as a PR stack: scheduler/cache/controller support for `status.effectiveQuotas` on ClusterQueues (pr-15040) and Cohorts (pr-15107); Phase 1 capacity discovery reconciler (pr-15199); field indexers (#15260); Phase 2 distribution logic, largest-remainder math and soft validation with 22 table-driven tests (pr-15283); watches and envtest integration tests (pr-15286); then the bug fixes pr-15505/pr-16168 and API-comment clarifications (pr-16349, docs only: capacity synchronization, flavor coverage, zero-capacity flavors)[^pr-15040][^pr-15107][^pr-15199][^pr-15283][^pr-15286][^pr-16349].

## Alpha APIs

`CapacityProvider`, `DynamicQuotaOrchestrator` and `MultiKueueCapacityProviderConfig` are cluster-scoped kinds in `kueue.x-k8s.io/v1alpha1`. Kueue has no validating webhook for them. The CRD schema and its CEL rules do all the validation. The `effectiveQuotas` field is in the `v1beta2` status of ClusterQueue and Cohort.

### CapacityProvider (short name `cp`)

| Field | Type and limits | Meaning |
| :--- | :--- | :--- |
| `spec.controllerName` | string, 1 to 253 characters, immutable (CEL `self == oldSelf`) | The controller that publishes the capacity. The built-in values are `kueue.x-k8s.io/local-capacity` and `kueue.x-k8s.io/multikueue`. |
| `spec.orchestratedFlavors[].name` | list map, 1 to 64 entries | The ResourceFlavors that the provider owns. DQO ignores capacity for other flavors. The provider owns all resources of each listed flavor. |
| `spec.parameters` | optional `{apiGroup, kind, name}` | A reference to configuration for the provider. DQO does not read it. |
| `status.conditions` | at most 16 | The `CapacitySynchronized` condition, with reason `Synchronized`, `SourceUnavailable`, `InvalidCapacity` or `Misconfigured`. |
| `status.capacity.flavors[]` | list map, 1 to 64 flavors; `resources` has at most 64 entries | The capacity of each flavor and resource. A resource that is not in the map has zero capacity. |

DQO uses the capacity of a provider only when `CapacitySynchronized` is `True` and its `observedGeneration` is equal to `metadata.generation` (see *Stale CapacityProvider status is not ready*).[^apis-kueue-v1alpha1-capacityprovider_types.go]

### DynamicQuotaOrchestrator (short name `dqo`)

| Field | Type and limits | Meaning |
| :--- | :--- | :--- |
| `spec.capacityDiscovery.providers[].name` | list map, 1 to 8 entries | The CapacityProviders that the DQO adds together. |
| `spec.capacityDiscovery.providers[].effectiveCapacityMultiplier` | Quantity, default `1`, CEL rule: not negative | DQO multiplies each resource of this provider by this value. |
| `spec.capacityDistribution` | optional | If this field is not set, the DQO is discovery-only. |
| `spec.capacityDistribution.subtreeRootQuotaRef` | `kind` (`ClusterQueue` or `Cohort`) and `name` | The root of the quota subtree that gets the effective quota. |
| `spec.capacityDistribution.effectiveQuotasTTLSeconds` | `*int32`, 60 to 604800, no default | The time that the written effective quota stays valid without renewal. |
| `status.conditions` | at most 16 | `EffectiveCapacityComputed` and `Distributed`. |
| `status.effectiveCapacity.flavors[]` | list map, 1 to 128 flavors; `resources` has at most 64 entries | The sum of the capacity of all providers, after the multipliers. |

The table shows the fields at the fixed commit.[^apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go]

The conditions of a DQO and the code that sets them:[^pkg-controller-core-dqo-discovery.go][^pkg-controller-core-dqo-distribution.go][^pkg-controller-core-dqo-reconciler.go]

| Condition | Status | Reason | Cause |
| :--- | :--- | :--- | :--- |
| `EffectiveCapacityComputed` | `True` | `Computed` | All providers are ready and the sum is in the limits. |
| `EffectiveCapacityComputed` | `False` | `Misconfigured` | A referenced CapacityProvider does not exist. |
| `EffectiveCapacityComputed` | `False` | `ProviderNotReady` | A provider has no `CapacitySynchronized=True` for its current generation. |
| `EffectiveCapacityComputed` | `False` | `AggregationFailed` | The sum has more than 128 flavors, or more than 64 resources for one flavor. |
| `Distributed` | `False` | `EffectiveCapacityNotComputed` | Discovery failed, so `status.effectiveCapacity` is empty. |
| `Distributed` | `False` | `Misconfigured` | The root object does not exist, or the root kind is not supported. |
| `Distributed` | `False` | `ConflictingDynamicQuotaOrchestrator` | A DQO on an ancestor root, or an older DQO on the same root, has precedence. |
| `Distributed` | `False` | `EffectiveQuotasConflict` | A target has an effective quota that another owner manages. |
| `Distributed` | `Unknown` | `DistributionIncomplete` | The status update of one or more targets failed. |
| `Distributed` | `True` | `QuotasDistributed` | DQO wrote the effective quota of all targets. |

The `Distributed` condition is present only when `spec.capacityDistribution` is set. The API comment of `AggregationFailed` also names multiplier errors and overflow, but the code sets this reason only for the two size limits.

### EffectiveQuotaStatus on ClusterQueue and Cohort

| Field | Meaning |
| :--- | :--- |
| `status.effectiveQuotas.orchestratorRef` | The owner: `apiGroup`, `kind` and `name`. DQO writes `kueue.x-k8s.io`, `DynamicQuotaOrchestrator` and its own name. |
| `status.effectiveQuotas.resourceGroups` | The quota that the scheduler uses, at most 16 groups. An empty list is valid and replaces `spec.resourceGroups` fully. |
| `status.effectiveQuotas.expirationTime` | Optional. After this time, Kueue uses `spec.resourceGroups` again. |
| `status.conditions[EffectiveQuotaActive]` | Set by the ClusterQueue and Cohort controllers, with reason `Issued`, `Renewed` or `Expired`. |

The Cohort status has the same  field and the same condition.[^apis-kueue-v1beta2-clusterqueue_types.go]

### MultiKueueCapacityProviderConfig

The object has one field, `spec.managerSubtreeRootRef` (`kind` and `name`). A CEL rule allows only the `ClusterQueue` kind. CEL rules also limit the object name to 63 characters without dots, so that `CapacityProvider.spec.parameters.name` can refer to it. Only the MultiKueue provider reads it (see *Built-in capacity providers*).[^apis-kueue-v1alpha1-multikueuecapacityproviderconfig_types.go]

## Code map

| Code | Role |
| :--- | :--- |
| [`Reconciler.SetupWithManager`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/reconciler.go#L100) | Registers the watches (see below). |
| [`Reconciler.Reconcile`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/reconciler.go#L240) | Runs discovery, then distribution, then writes the DQO status. |
| [`reconcileDiscovery`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/discovery.go#L62) | Phase 1. Reads each provider, checks readiness and limits, and writes `status.effectiveCapacity`. |
| [`providerNotReadyMessage`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/discovery.go#L49) | The readiness check of one provider. |
| [`aggregateProviderCapacity`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/discovery.go#L137) | Adds one provider, with its multiplier, to the sum. |
| [`reconcileDistribution`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L47) | Phase 2. Checks conflicts, resolves the subtree and writes the effective quota. |
| [`findConflictingDistributingDQO`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L112) | Precedence between DQOs (ancestor root, or older DQO on the same root). |
| [`checkManagedConflict`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L174) | Ownership check of one target, with the takeover rules. |
| [`resolveSubtree`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L566) | A ClusterQueue root gives one target. A Cohort root gives a breadth-first walk over the `spec.cohortName` and `spec.parentName` indexes. |
| [`calculateAllocations`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L272) | Splits each `(flavor, resource)` pair over the participants. |
| [`distributeCapacityProportionally`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L440) | The largest-remainder method. |
| [`buildEffectiveQuotas`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L515) | Copies `spec.resourceGroups` and puts in the allocated `nominalQuota`. |
| [`applyEffectiveQuotas`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution.go#L323) | Writes the status of each target in the order increases, mixed, decreases (see *Write order of a redistribution*), and returns the renewal time. |
| [`nextExpirationTime`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go#L368) | Keeps or renews `expirationTime`. |
| [`resourcegroups.EffectiveResourceGroups`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/resourcegroups/effective.go#L27) | The switch between effective and spec quota for all consumers. |
| [`dqo.SetActiveCondition`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/dqo/effective.go#L51) | Sets `EffectiveQuotaActive` on a ClusterQueue or Cohort. |

The DQO controller watches these objects:[^pkg-controller-core-dqo-reconciler.go][^pkg-controller-core-indexer-indexer.go]

- The DQO itself.
- CapacityProvider. An event enqueues each DQO that lists the provider, through the index `spec.capacityDiscovery.providers.name`.
- ClusterQueue and Cohort. The filter `participantUpdatePredicate` passes a generation change. It also passes a change of `status.effectiveQuotas.orchestratorRef`: the field appears, goes away, or names a different owner. A Cohort event enqueues all distributing DQOs (index `spec.capacityDistribution.isDistributing`). A ClusterQueue create, delete or generic event also enqueues all distributing DQOs. A ClusterQueue update enqueues only the affected DQOs (see *Scoped ClusterQueue update events*).

### Scoped ClusterQueue update events

Before [PR #21368](https://github.com/kubernetes-sigs/kueue/pull/21368), each ClusterQueue update that passed the filter enqueued every distributing DQO. Unrelated quota trees then also reconciled.[^pr-21368] Now `clusterQueueEventHandler` maps an update through `mapClusterQueueUpdate`:[^pkg-controller-core-dqo-reconciler.go-354e002]

1. It lists the distributing DQOs from the index. If the list fails, it logs the error and enqueues nothing. If the list is empty, it enqueues nothing.
2. If the old and the new ClusterQueue have different UIDs, it enqueues all distributing DQOs.
3. It walks the Cohort ancestors of the old `spec.cohortName` with `walkCohortAncestors`. If `spec.cohortName` changed, it also walks the new path, and stops at the first Cohort that it saw before. A Cohort without an object ends the walk as an implicit root.
4. If a walk fails (a cycle, or a read error other than `NotFound`), it enqueues all distributing DQOs.
5. Else it enqueues a DQO when one of these is true: the DQO root is this ClusterQueue; the DQO root is a Cohort on the old or the new path; or `ownsEffectiveQuotas` reports that the DQO wrote the old or the new `status.effectiveQuotas`. `ownsEffectiveQuotas` compares the owner name, kind and API group.[^pkg-controller-core-dqo-distribution.go-owns]

The owner check keeps the handoff of [PR #18594](https://github.com/kubernetes-sigs/kueue/pull/18594) and the takeover of [PR #19936](https://github.com/kubernetes-sigs/kueue/pull/19936) working: the previous owner and the new root DQO both get the event.[^pr-21368]
- Other DQOs. An event enqueues the other distributing DQOs. The filter `otherDQOUpdatePredicate` passes a generation change, the start of deletion, and a change of `Distributed=False`.

## Reconcile flow

`Reconcile` stops at once when the gate is off or the DQO has a deletion timestamp. Kueue does not clean up the effective quota of a deleted DQO.[^pkg-controller-core-dqo-reconciler.go]

```mermaid
flowchart TD
  start[Reconcile] --> disc[reconcileDiscovery]
  disc -->|API error| fail[Write status, return error]
  disc --> hasDist{spec.capacityDistribution set?}
  hasDist -->|no| rm[Remove Distributed condition]
  hasDist -->|yes| hasCap{status.effectiveCapacity set?}
  hasCap -->|no| notComp[Distributed=False EffectiveCapacityNotComputed]
  hasCap -->|yes| kind{Root kind valid?}
  kind -->|no| mis1[Distributed=False Misconfigured]
  kind -->|yes| prec{DQO with precedence?}
  prec -->|yes| confl[Distributed=False ConflictingDynamicQuotaOrchestrator]
  prec -->|no| root{Root object found?}
  root -->|no| mis2[Distributed=False Misconfigured]
  root -->|yes| own{Target owned by another owner?}
  own -->|yes| eqc[Distributed=False EffectiveQuotasConflict]
  own -->|no| apply[calculateAllocations and applyEffectiveQuotas]
  apply -->|update error| inc[Distributed=Unknown DistributionIncomplete]
  apply -->|ok| ok[Distributed=True QuotasDistributed, requeue for renewal]
```

## Two phases

The `DynamicQuotaOrchestrator` reconciler (`pkg/controller/core/dqo`) runs two phases per DQO[^pkg-controller-core-dqo-reconciler.go]:

1. **Capacity discovery** (`spec.capacityDiscovery.providers`, 1-8 entries). For each referenced `CapacityProvider` the DQO requires the `CapacitySynchronized=True` condition **for the provider's current `metadata.generation`** (since pr-17523; see *Stale CapacityProvider status is not ready*), then adds the provider's `status.capacity` into `status.effectiveCapacity`, optionally scaled by `effectiveCapacityMultiplier` (non-negative, default 1). Only flavors listed in the provider's `spec.orchestratedFlavors` are taken. Result condition: `EffectiveCapacityComputed` with reasons `Computed`, `ProviderNotReady`, `Misconfigured` (provider missing), `AggregationFailed`. On each failure, DQO clears `status.effectiveCapacity`.[^pkg-controller-core-dqo-discovery.go]
2. **Quota distribution** (only when `spec.capacityDistribution.subtreeRootQuotaRef` is set; otherwise the DQO is *discovery-only* and the `Distributed` condition is removed). The DQO resolves the subtree under a `ClusterQueue` or `Cohort` root and writes `status.effectiveQuotas` on every ClusterQueue and Cohort in it, with an `orchestratorRef` back to the DQO. Condition `Distributed` with reasons `QuotasDistributed`, `EffectiveCapacityNotComputed`, `ConflictingDynamicQuotaOrchestrator`, `EffectiveQuotasConflict`, `Misconfigured`, and `Unknown`/`DistributionIncomplete`.

## Effective quota is the source of truth for the scheduler

When the gate is on and `status.effectiveQuotas` is set, Kueue components use `status.effectiveQuotas.resourceGroups` instead of `spec.resourceGroups`; an empty list is a valid complete override (no fallback to spec). `EffectiveQuotaStatus` is on the ClusterQueue and Cohort status. The scheduler cache records the owning orchestrator name (`dqo.EffectiveOrchestrator`)[^pkg-util-dqo-effective.go][^keps-12382-dynamic-quota-orchestration-README.md].

The switch is centralized in `resourcegroups.EffectiveResourceGroups(cq)` and `EffectiveCohortResourceGroups(cohort)` (`pkg/util/resourcegroups/effective.go`). They return the effective groups when three things are true: the gate is on, `status.effectiveQuotas != nil`, and the `EffectiveQuotaActive` condition is not `False`. In all other cases they return `spec.resourceGroups`. So **clearing** `status.effectiveQuotas`, or its expiry, falls back to spec.[^pkg-util-resourcegroups-effective.go]

Consumers at the fixed commit: the scheduler cache for ClusterQueues and Cohorts, the pending-workloads view, the ClusterQueue metrics, the update filters of the ClusterQueue, Cohort and ResourceFlavor controllers (a change in effective groups starts a reconcile), the AdmissionCheck flavor lists, ConcurrentAdmission, the `workload` flavor lookup, and the MultiKueue capacity provider (for worker ClusterQueues).[^pkg-util-resourcegroups-effective.go] The webhooks still read `spec`, because they validate spec and the effective quota is status. The importer also reads `spec`.[^pr-15040][^pr-15107] When pr-15040 merged, the MultiKueue manager quota automation (KEP-9988) also stayed on `spec`. PR #18382 later removed that automation and added the MultiKueue capacity provider in its place.[^pr-18382]

How the quota is built[^pkg-controller-core-dqo-distribution.go] (KEP README):

- Start from a copy of `spec.resourceGroups` and overlay `nominalQuota` for every `(flavor, resource)` pair of each flavor present in `status.effectiveCapacity`. A participant with empty `spec.resourceGroups` gets an empty `resourceGroups` list.
- Capacity is split among the participants proportionally to their spec nominal quota using the **largest-remainder method** (CPU in milli units, other resources as integers; ties broken by object UID) so the sum equals the capacity exactly. If the spec nominal quotas of all participants add up to zero, each participant gets zero.
- `borrowingLimit` is copied unchanged. A non-nil `lendingLimit` is copied unchanged for Cohorts. For ClusterQueues, DQO sets it to the smaller of the spec `lendingLimit` and the effective `nominalQuota`.
- DQO does not apply resource transformations or DRA mappings: providers publish normalized `(flavor, resource)` tuples and the scheduler applies transformations afterwards ([resource-transformer](resource-transformer.md)).
- Stale effective quota (DQO deleted, distribution disabled, or a foreign controller stops managing it) **remains in force** until an administrator intervenes, **unless** the DQO sets `effectiveQuotasTTLSeconds` (opt-in expiry, see *Effective quota expiration*).

## Providers own all resources of their flavors (pr-16168)

A provider used to be unable to say "this flavor now has no capacity": CEL demanded 1-64 entries in `resources`, and pairs missing from the aggregate silently kept their `spec.resourceGroups` value. Now[^pr-16168]:

- Discovery adds **every** flavor in `spec.orchestratedFlavors` to `status.effectiveCapacity`, with `resources: {}` if nothing was reported.
- Distribution treats any declared `(flavor, resource)` pair of a flavor present in the aggregate but missing from its `resources` as **0**.
- The CEL rule on `resources` (CapacityProvider status and DQO effective capacity) is relaxed to `size <= 64`; empty `spec.orchestratedFlavors` is still rejected (1-64 entries).
- Pairs of flavors no provider orchestrates keep their spec value.
- Partial orchestration of a flavor (only some resources) is not supported.

## Ownership and precedence between DQOs (pr-15505)

Overlapping DQOs are not rejected by webhook; the controller does "soft validation"[^pkg-controller-core-dqo-distribution.go]:

- A DQO whose root is a *strict descendant* of another distributing DQO's root is deactivated (`Distributed=False`, `ConflictingDynamicQuotaOrchestrator`); the ancestor wins and may take over queues already owned by a descendant.
- Two DQOs on the same root: the older wins, UID breaks ties.
- A target queue whose `effectiveQuotas.orchestratorRef` is a foreign controller (not `DynamicQuotaOrchestrator` in the kueue group) or an active non-descendant DQO yields `EffectiveQuotasConflict`.
- Takeover is allowed when the previous owner is being deleted, has no `capacityDistribution`, has `Distributed=False`, or no longer covers the target (see *Handoff after subtree changes*).

**Bug fixed by pr-15505**: a waiting DQO stayed blocked after the previous owner flipped to `Distributed=False` because the DQO watch filtered out that status-only update. The watch predicate (`otherDQOUpdatePredicate`) now also passes updates where `Distributed=False` appears or disappears, so waiting DQOs retry the takeover. The reconciler also watches CapacityProvider (via an index of DQO -> provider), and ClusterQueue/Cohort. The ClusterQueue/Cohort filter was `GenerationChangedPredicate` until pr-19936 (see *Requeue after an external release of effective quota*).

## Discovery-only mode

Omit `capacityDistribution` to validate what capacity a DQO computes (`status.effectiveCapacity`) before it starts writing quotas. Aggregated capacity is capped at 128 flavors in DQO status vs 64 per provider (KEP README, raw/kueue/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go).

**Correction (2026-10-21)**: this page said exceeding the limits deactivates the DQO. That is the KEP intent, but per issue-16356 discovery could aggregate more than 128 distinct flavors from valid providers (e.g. 64 + 64 + 1), and the `status.effectiveCapacity.flavors` update (`MaxItems=128`) was then **rejected by the API server**, leaving effective capacity unavailable[^issue-16356].

**Fixed on main by pr-16767 (released in v0.21.0; the release-0.20 cherry-pick [PR #18293](https://github.com/kubernetes-sigs/kueue/pull/18293) is in v0.20.5).**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.21.md] `reconcileDiscovery` aggregates provider capacity, then, if the number of distinct flavors exceeds `maxEffectiveCapacityFlavors = 128` (a constant that must match the `MaxItems` marker on `EffectiveCapacity.Flavors`), sets `EffectiveCapacityComputed=False` with reason **`AggregationFailed`** and message "Aggregated capacity covers N distinct flavors, which exceeds the supported limit of 128", clears `status.effectiveCapacity`, and returns without attempting the invalid status update. Exactly 128 flavors is accepted. The maintainers chose this soft validation over raising `MaxItems`; the API comment and generated CRDs now describe the limit. Release note: "DQO: when the referenced CapacityProviders orchestrate more than 128 distinct flavors in total, the DQO now sets EffectiveCapacityComputed=False with reason AggregationFailed instead of failing to update its status."[^pr-16767][^pkg-controller-core-dqo-discovery.go][^apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go]

**Per-flavor resource limit (pr-17698, fixes issue-17697; released in v0.20.6 and v0.21.0).**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.21.md] The same overflow existed one level down. Each provider may report up to 64 resources per flavor, but the DQO sums providers per flavor, and `status.effectiveCapacity.flavors[].resources` has a CEL size rule of 64. Example (issue-17697.md): provider A reports `example.com/r-00` to `r-63` for `f1`, and provider B switches from `r-00` to `example.com/extra`, giving 65 resources. The API server rejected the status update (`resource capacity must have at most 64 entries`) and the reconciler kept retrying. Meanwhile the DQO kept its old `effectiveCapacity` with `EffectiveCapacityComputed=True`, so it looked healthy while its capacity was stale. Now `reconcileDiscovery` checks each flavor, in sorted order and after the 128-flavor check, against `maxEffectiveCapacityResourcesPerFlavor = 64`. This constant must match the CEL rule on `EffectiveCapacityFlavor.Resources`. On overflow it sets `EffectiveCapacityComputed=False`, reason `AggregationFailed`, message `Aggregated capacity for flavor "<f>" covers N distinct resources, which exceeds the supported limit of 64`, and clears `status.effectiveCapacity`. Exactly 64 is accepted. The KEP had named a `TooManyResourcesInAggregatedCapacity` reason for this case; `AggregationFailed` was chosen to match pr-16767. Release note: "DQO: when the referenced CapacityProviders together report more than 64 distinct resources for a flavor, the DQO now sets EffectiveCapacityComputed=False with reason AggregationFailed instead of failing to update its status."[^pr-17698][^issue-17697][^pkg-controller-core-dqo-discovery.go]

## Stale CapacityProvider status is not ready (pr-17523)

Source: pr-17523.md (fixes issue-17522.md); manual backport pr-17709 (release-0.20), released in v0.20.4. The main fix is in v0.21.0.[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.21.md] Release note: "DynamicQuotaOrchestrator: Fixed a bug where stale CapacityProvider status could drive effective-capacity computation after a provider specification update. DQO now waits for current-generation synchronization."

A CapacityProvider spec update bumps `metadata.generation` but does not clear the previous `CapacitySynchronized` condition or `status.capacity`. Discovery accepted any `CapacitySynchronized=True`, so capacity published for the old spec drove effective capacity until the provider caught up. Now `providerNotReadyMessage(cp)` (`pkg/controller/core/dqo/discovery.go`) reports a provider as not ready in two cases:

- the condition is missing or not `True`: `CapacityProvider "<name>" is not synchronized`;
- `cond.ObservedGeneration != cp.Generation`: `CapacityProvider "<name>" synchronization is stale (observedGeneration=X, currentGeneration=Y)`.

Either case sets `EffectiveCapacityComputed=False` with reason `ProviderNotReady` and clears `status.effectiveCapacity`. Distribution then sets `Distributed=False` with reason `EffectiveCapacityNotComputed` ("Capacity discovery not ready") and leaves already-applied `effectiveQuotas` in force; they are not revoked automatically[^pkg-controller-core-dqo-reconciler.go]. Discovery resumes once the provider reports `True` for the current generation.

**Contract for provider implementations** (API comment on the CapacityProvider status, KEP README): when publishing capacity for the current spec, set the `CapacitySynchronized` condition's `ObservedGeneration` to `metadata.generation`. DQO treats a missing, zero or mismatched value as not ready for any nonzero current generation, even when the condition is `True`. So a provider that never sets `ObservedGeneration` now keeps every DQO that references it in `ProviderNotReady`. The release-0.20 backport pr-17709 did not include the capacity-limit checks of pr-16767 and pr-17698.[^pr-17709] These checks came to release-0.20 later, in v0.20.5 and v0.20.6.[^CHANGELOG-CHANGELOG-0.20.md]

## Effective quota expiration (opt-in; main / v0.21)

Source: pr-18314.md (implements the KEP-12382 update pr-18111.md). Problem: after a DQO is deleted, `capacityDistribution` is removed, or a provider stops reporting (`Distributed` goes False), the last `status.effectiveQuotas` stayed in force indefinitely.

- **API.** `spec.capacityDistribution.effectiveQuotasTTLSeconds` on the DQO (`*int32`, no default, 60 to 604800 = 7 days; a seconds integer because `make lint-api` rejects `Duration` fields). `status.effectiveQuotas.expirationTime` on ClusterQueue and Cohort. `status.conditions` is **new on CohortStatus**.
- **DQO side.** With the TTL set, every successful distribution sets `expirationTime = now + TTL`, truncated to whole seconds. It keeps the current value while the quota is unchanged and more than half the TTL (and at most the TTL) remains. The DQO requeues when half the TTL remains before the earliest `expirationTime` of the subtree.[^pkg-controller-core-dqo-distribution.go] Without the TTL the DQO writes no `expirationTime` and **removes** an existing one. If one target's status update fails the DQO returns the error and retries with backoff; targets already written keep their new `expirationTime`.
- **Condition.** The ClusterQueue and Cohort controllers set `EffectiveQuotaActive`: `True` with reason `Issued` or `Renewed`, or `False` with reason `Expired` once `expirationTime` passes, and requeue at `expirationTime`. A condition is used (not a clock check in the cache) because the DQO watches ClusterQueues/Cohorts only for generation changes and `orchestratorRef` changes (not for the passing of time)[^pkg-controller-core-dqo-reconciler.go], and the Cohort update handler skips events unless spec or effective groups change, so nothing would fire when the time passes.
- **Consumers.** The scheduler cache, queue manager, metrics and MultiKueue capacity provider fall back to `spec.resourceGroups` **only when the condition is `False`**; they read the condition, not the clock. An effective quota without `expirationTime` never expires, so external writers keep today's behaviour.
- **Gotchas.** Falling back to spec after an outage can grant more quota than the last reported capacity; leave the TTL unset or long to avoid that. The Cohort update filter now also passes an orchestrator change (fixes a skipped cache refresh when another orchestrator takes over an equal quota). Expiration is off by default; a Beta item re-evaluates a default TTL.

## Distribution condition reporting

- **`DistributionIncomplete` ([PR #18552](https://github.com/kubernetes-sigs/kueue/pull/18552); v0.20.6 via pr-18675).** If a participant's status update fails mid-redistribution, the reconcile errors but used to keep `Distributed=True` although persisted quotas were a mix of old and new. It now sets `Distributed=Unknown` with reason `DistributionIncomplete` (Unknown, not False, so DQO ownership/takeover rules, which key off `Distributed=False`, are unaffected) and restores `True/QuotasDistributed` after a successful reconcile. This does **not** make redistribution atomic or admission-safe: briefly, reservations can exceed discovered capacity. This is a known limitation on main ([issue #18548](https://github.com/kubernetes-sigs/kueue/issues/18548)).
- **Write order of a redistribution ([PR #21271](https://github.com/kubernetes-sigs/kueue/pull/21271), fixes [issue #21262](https://github.com/kubernetes-sigs/kueue/issues/21262)).** The DQO writes `status.effectiveQuotas` one object at a time, and the scheduler cache sees each write separately. Before the fix, the DQO wrote all ClusterQueues and then all Cohorts in list order. If a decrease came before its compensating increase, the sum of nominal quota in the subtree went below the usage for a short time. The scheduler then saw a negative available capacity at the root and preempted more Workloads than necessary. The issue example preempts 576 units for a 64-unit Workload.[^issue-21262] Now `applyEffectiveQuotas` puts each target in one of three groups and writes them in this order: targets with only increases, targets with increases and decreases, and targets with only decreases or renewals. If an update that has an increase fails, the DQO does no more quota changes in this reconcile. It continues only the renewals of `expirationTime`, and retries the rest at the next reconcile.[^pkg-controller-core-dqo-distribution.go-354e002] A failed update without an increase does not stop the other updates.[^pr-21271]
  - **How DQO classifies a target.** `planEffectiveQuotasUpdate` compares the new quota with the quota that the scheduler uses now: the active `status.effectiveQuotas`, else `spec.resourceGroups`. It compares only `nominalQuota`, for the object as a whole, not for each flavor and resource. A flavor or resource with a positive quota that the new quota does not list counts as a decrease, and sets `removesQuota`.[^pkg-controller-core-dqo-distribution_update_plan.go]
  - **Renew-only mode.** After a failed increase, `renewableQuotas` gives a copy of the current effective quota with only a new `expirationTime`. It gives nothing, so DQO does not write the object, when the effective quota is not set, has `EffectiveQuotaActive=False`, has a different `orchestratorRef`, or `removesQuota` is true.[^pkg-controller-core-dqo-distribution_update_plan.go]
  - **Cases that the order does not protect.** Two or more targets with mixed changes: DQO writes them in list order, so the sum can drop for a short time. An expired effective quota. Quota that moves between a ClusterQueue and a Cohort: the scheduler cache gets the two kinds from separate watches.[^pr-21271]
  - The order accepts a short overcommit, so it does not fix [issue #18548](https://github.com/kubernetes-sigs/kueue/issues/18548). The redistribution is still not atomic.[^issue-21262]
- **Message truncation ([PR #18578](https://github.com/kubernetes-sigs/kueue/pull/18578), fixes issue-18570; v0.20.6).** `setDistributionCondition` passes messages through `api.TruncateConditionMessage`; messages over 32 KiB were rejected by the API server. `setDiscoveryCondition` was not changed in that PR.

## Handoff after subtree changes ([PR #18594](https://github.com/kubernetes-sigs/kueue/pull/18594))

A ClusterQueue or Cohort moved between two active DQO subtrees kept its `orchestratorRef`, so the destination DQO reported `EffectiveQuotasConflict` and blocked updates for **every** participant of its subtree. Now the destination can take over once the previous owner's **resolved subtree no longer covers the target**, and also when the previous owner changes its root. Foreign owners are protected; missing owner roots, missing targets and cycles are treated conservatively (no takeover); a referenced Cohort without an object is an implicit root and does not block a handoff elsewhere; hierarchy read errors **retry** instead of surfacing a conflict. Precedence between overlapping DQOs is unchanged. The membership check uses the controller cache, so an in-flight reconcile may briefly see an older subtree. An object moved outside every eligible DQO's subtree **keeps its last effective quota** (not cleared)[^pr-18594] ([issue #18593](https://github.com/kubernetes-sigs/kueue/issues/18593)). PR #18594 is in v0.21.0. It was backported to release-0.20 as pr-19978, released in v0.20.10[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.21.md] (+836/-54 over 5 files; release note: "DynamicQuotaOrchestrator: Fixed a bug where moving a ClusterQueue or Cohort between managed subtrees could block effective quota updates for the destination subtree.")[^pr-19978].

## Requeue after an external release of effective quota (pr-19936; v0.20.10, and v0.21.1 via pr-20270)

An orchestrator that was blocked with `EffectiveQuotasConflict` stayed blocked after an external controller released the `status.effectiveQuotas` ownership of a [cluster-queue](cluster-queue.md) or [cohort](cohort.md) in its subtree, because nothing re-enqueued it. The ClusterQueue and Cohort watches passed only generation changes, and a status update does not change the generation. PR #19936 (fixes issue #19935) replaced the filter with `participantUpdatePredicate`. It also passes an update where `status.effectiveQuotas.orchestratorRef` appears, goes away or changes. A renewal by the same owner stays filtered. In PR #19936, the event enqueued all distributing DQOs, so the conflict is evaluated again and distribution continues. Since PR #21368, a ClusterQueue update enqueues only the affected DQOs. The DQO that the old or the new `orchestratorRef` names is one of them (see *Scoped ClusterQueue update events*).[^pr-21368][^pr-19936][^pr-20270][^pkg-controller-core-dqo-reconciler.go]

## Built-in capacity providers (Alpha, v0.21)

Both are `CapacityProvider`s selected by `spec.controllerName`, require `DynamicQuotaOrchestration`, and are off by default.

### Local capacity (`kueue.x-k8s.io/local-capacity`, gate `DQOLocalCapacityProvider`)

Source: pr-16080.md (KEP-10270), raw/kueue/pkg/controller/core/localcapacity/capacity.go. For each flavor in `spec.orchestratedFlavors` it sums `status.allocatable` of eligible Nodes: matching all the flavor's `nodeLabels`, having a label for every level of the flavor's Topology (if TAS), `Ready`, not `unschedulable`, not being deleted. **Taints are ignored** (workloads may tolerate them). A flavor with no eligible Nodes is published with empty `resources`, so DQO distributes 0 instead of falling back to spec. `CapacitySynchronized=False` (last capacity kept) with `SourceUnavailable` when Nodes cannot be listed, and `Misconfigured` when: a flavor or its Topology is missing; a flavor is listed by more than one local-capacity provider; a Node matches more than one orchestrated flavor (checked before eligibility, regardless of Node health); a flavor has more than 64 resources; or `spec.parameters` is set (reserved). Node events enqueue only providers owning a flavor the Node matches in its old or new state, using the same `nodeMatchesFlavor` as the computation; a failed ResourceFlavor/Topology lookup other than NotFound enqueues all providers (pr-18501). `computeCapacity` was split into phases without behaviour change (pr-18502).

### MultiKueue (`kueue.x-k8s.io/multikueue`, gate `DQOMultiKueueCapacityProvider`, also needs `MultiKueue`)

Source: pr-18382.md (KEP-17401), raw/kueue/pkg/controller/admissionchecks/multikueue/capacityprovider/reconciler.go (moved to its own sub-package by pr-18666). It replaces the removed KEP-9988 quota automation ([multikueue](multikueue.md)).

- **Setup objects.** A cluster-scoped `MultiKueueCapacityProviderConfig` (v1alpha1; `spec.managerSubtreeRootRef`, kind must be `ClusterQueue`; name <= 63 chars, no dots) referenced from `CapacityProvider.spec.parameters`; a `CapacityProvider` with `controllerName: kueue.x-k8s.io/multikueue`; and a `DynamicQuotaOrchestrator` rooted at the manager ClusterQueue.
- **Alpha constraints (reported as `CapacitySynchronized=False`, reason `Misconfigured`).** `spec.orchestratedFlavors` has exactly one flavor; the manager ClusterQueue has a MultiKueue AdmissionCheck with a valid MultiKueueConfig, exactly one ResourceGroup with exactly one flavor, and that flavor equals the orchestrated flavor; worker quota exists only for resources in the manager's `coveredResources` ("manager-side coveredResources is missing resources configured on workers").
- **Aggregation.** For every cluster in `MultiKueueConfig.spec.clusters` that is connected: take manager LocalQueues pointing at the ClusterQueue, find worker LocalQueues with the **same namespace/name**, and sum the nominal quota of their worker ClusterQueues across **all** resource groups and flavors (manager flavor assignment is not propagated). A worker ClusterQueue's own `status.effectiveQuotas` is used when set (`EffectiveResourceGroups`). Resources covered by the manager but absent on workers are published as 0. Remote Lists go through a cache.
- **Disconnected / deleted workers.** Not-connected workers are skipped and named in the message; if none is connected, `SourceUnavailable` ("No MultiKueue worker clusters are connected") and the previous capacity is kept. A `MultiKueueCluster` that is missing or has a `deletionTimestamp` is skipped even if its client still exists (the clients reconciler removes clients asynchronously); a MultiKueueCluster starting deletion now enqueues the provider (pr-18534).
- **Status writes.** The status is patched when capacity or the condition changes, including an `ObservedGeneration`-only change, because DQO accepts capacity only when `ObservedGeneration == metadata.generation`.
- **Effect.** The manager ClusterQueue's `spec` is never modified; DQO writes `status.effectiveQuotas`. With `effectiveQuotasTTLSeconds` set, an outage expires back to spec quota.
- **Wiring.** Controller name `multikueue_capacityprovider`; events from remote LQ/CQ watchers arrive on `cqUpdateCh`, which the reconciler must consume exclusively (watchers block when its buffer fills). Follow-ups tracked in issue-18424. User docs: pr-18112/pr-18301 (DQO), pr-18437 (MultiKueue provider and migration guide).

## Related pages

- [cluster-queue](cluster-queue.md) — `status.effectiveQuotas`.
- [cohort](cohort.md)
- [multikueue](multikueue.md) — the removed manager quota automation (KEP-9988), which the MultiKueue capacity provider replaces.
- [resource-transformer](resource-transformer.md)
- [feature-gates](feature-gates.md)
- [api-versions](api-versions.md)

[^pr-15040]: [PR #15040](https://github.com/kubernetes-sigs/kueue/pull/15040)
[^pr-15107]: [PR #15107](https://github.com/kubernetes-sigs/kueue/pull/15107)
[^pr-15199]: [PR #15199](https://github.com/kubernetes-sigs/kueue/pull/15199)
[^pr-15283]: [PR #15283](https://github.com/kubernetes-sigs/kueue/pull/15283)
[^pr-15286]: [PR #15286](https://github.com/kubernetes-sigs/kueue/pull/15286)
[^pr-16349]: [PR #16349](https://github.com/kubernetes-sigs/kueue/pull/16349)
[^pkg-controller-core-dqo-reconciler.go]: [`pkg/controller/core/dqo/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/reconciler.go)
[^pkg-util-dqo-effective.go]: [`pkg/util/dqo/effective.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/dqo/effective.go)
[^keps-12382-dynamic-quota-orchestration-README.md]: [`keps/12382-dynamic-quota-orchestration/README.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/keps/12382-dynamic-quota-orchestration/README.md)
[^pkg-util-resourcegroups-effective.go]: [`pkg/util/resourcegroups/effective.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/resourcegroups/effective.go)
[^pkg-controller-core-dqo-distribution.go]: [`pkg/controller/core/dqo/distribution.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/distribution.go)
[^pr-16168]: [PR #16168](https://github.com/kubernetes-sigs/kueue/pull/16168)
[^issue-16356]: [issue #16356](https://github.com/kubernetes-sigs/kueue/issues/16356)
[^pr-16767]: [PR #16767](https://github.com/kubernetes-sigs/kueue/pull/16767)
[^pkg-controller-core-dqo-discovery.go]: [`pkg/controller/core/dqo/discovery.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/dqo/discovery.go)
[^apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go]: [`apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go)
[^pr-17698]: [PR #17698](https://github.com/kubernetes-sigs/kueue/pull/17698)
[^issue-17697]: [issue #17697](https://github.com/kubernetes-sigs/kueue/issues/17697)
[^pr-19936]: [PR #19936](https://github.com/kubernetes-sigs/kueue/pull/19936)
[^pr-18382]: [PR #18382](https://github.com/kubernetes-sigs/kueue/pull/18382)
[^apis-kueue-v1alpha1-capacityprovider_types.go]: [`apis/kueue/v1alpha1/capacityprovider_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/capacityprovider_types.go)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1beta2/clusterqueue_types.go)
[^apis-kueue-v1alpha1-multikueuecapacityproviderconfig_types.go]: [`apis/kueue/v1alpha1/multikueuecapacityproviderconfig_types.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/apis/kueue/v1alpha1/multikueuecapacityproviderconfig_types.go)
[^pkg-controller-core-indexer-indexer.go]: [`pkg/controller/core/indexer/indexer.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go)
[^pkg-controller-core-core.go]: [`pkg/controller/core/core.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/core.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go)
[^pr-17709]: [PR #17709](https://github.com/kubernetes-sigs/kueue/pull/17709)
[^pr-18594]: [PR #18594](https://github.com/kubernetes-sigs/kueue/pull/18594)
[^pr-19978]: [PR #19978](https://github.com/kubernetes-sigs/kueue/pull/19978)
[^pr-20270]: [PR #20270](https://github.com/kubernetes-sigs/kueue/pull/20270)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^issue-21262]: [issue #21262](https://github.com/kubernetes-sigs/kueue/issues/21262)
[^pkg-controller-core-dqo-distribution.go-354e002]: [`pkg/controller/core/dqo/distribution.go` L306-L388](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution.go#L306-L388)
[^pr-21271]: [PR #21271](https://github.com/kubernetes-sigs/kueue/pull/21271)
[^pr-21368]: [PR #21368](https://github.com/kubernetes-sigs/kueue/pull/21368)
[^pkg-controller-core-dqo-distribution_update_plan.go]: [`pkg/controller/core/dqo/distribution_update_plan.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution_update_plan.go)
[^pkg-controller-core-dqo-reconciler.go-354e002]: [`pkg/controller/core/dqo/reconciler.go` L219-L278](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/reconciler.go#L219-L278)
[^pkg-controller-core-dqo-distribution.go-owns]: [`ownsEffectiveQuotas` in `pkg/controller/core/dqo/distribution.go`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/dqo/distribution.go#L237-L240)
