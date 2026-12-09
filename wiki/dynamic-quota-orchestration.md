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
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/resourcegroups/effective.go
  - id: keps-12382-dynamic-quota-orchestration-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/12382-dynamic-quota-orchestration/README.md
  - id: apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go
  - id: apis-kueue-v1alpha1-capacityprovider_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1alpha1/capacityprovider_types.go
  - id: pkg-controller-core-dqo
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo
  - id: pr-16767
    resource: https://github.com/kubernetes-sigs/kueue/pull/16767
  - id: pkg-controller-core-dqo-discovery.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo/discovery.go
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo/reconciler.go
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
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/localcapacity/capacity.go
  - id: pkg-controller-admissionchecks-multikueue-capacityprovider-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/admissionchecks/multikueue/capacityprovider/reconciler.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: pkg-util-dqo-effective.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/dqo/effective.go
  - id: pkg-controller-core-dqo-distribution.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo/distribution.go
  - id: reconciler.go
    resource: "Kueue file reconciler.go; the page does not give its full path"
generated: { by: kueue-llm-wiki/agent, at: "2026-12-02T00:00:00Z" }
---

# Dynamic Quota Orchestration (DQO, CapacityProvider)

## How it landed (all v0.20.0, Alpha)

The feature arrived as a PR stack: scheduler/cache/controller support for `status.effectiveQuotas` on ClusterQueues (pr-15040) and Cohorts (pr-15107); Phase 1 capacity discovery reconciler (pr-15199); field indexers (#15260); Phase 2 distribution logic, largest-remainder math and soft validation with 22 table-driven tests (pr-15283); watches and envtest integration tests (pr-15286); then the bug fixes pr-15505/pr-16168 and API-comment clarifications (pr-16349, docs only: capacity synchronization, flavor coverage, zero-capacity flavors)[^pr-15040][^pr-15107][^pr-15199][^pr-15283][^pr-15286][^pr-16349].

## Two phases

The `DynamicQuotaOrchestrator` reconciler (`pkg/controller/core/dqo`) runs two phases per DQO[^pkg-controller-core-dqo-reconciler.go]:

1. **Capacity discovery** (`spec.capacityDiscovery.providers`, 1-8 entries). For each referenced `CapacityProvider` the DQO requires the `CapacitySynchronized=True` condition **for the provider's current `metadata.generation`** (since pr-17523; see *Stale CapacityProvider status is not ready*), then adds the provider's `status.capacity` into `status.effectiveCapacity`, optionally scaled by `effectiveCapacityMultiplier` (non-negative, default 1). Only flavors listed in the provider's `spec.orchestratedFlavors` are taken. Result condition: `EffectiveCapacityComputed` with reasons `Computed`, `ProviderNotReady`, `Misconfigured` (provider missing), `AggregationFailed`.
2. **Quota distribution** (only when `spec.capacityDistribution.subtreeRootQuotaRef` is set; otherwise the DQO is *discovery-only* and the `Distributed` condition is removed). The DQO resolves the subtree under a `ClusterQueue` or `Cohort` root and writes `status.effectiveQuotas` on every ClusterQueue and Cohort in it, with an `orchestratorRef` back to the DQO. Condition `Distributed` with reasons `QuotasDistributed`, `EffectiveCapacityNotComputed`, `ConflictingDynamicQuotaOrchestrator`, `EffectiveQuotasConflict`, `Misconfigured`.

## Effective quota is the source of truth for the scheduler

When the gate is on and `status.effectiveQuotas` is set, Kueue components use `status.effectiveQuotas.resourceGroups` instead of `spec.resourceGroups`; an empty list is a valid complete override (no fallback to spec). `EffectiveQuotaStatus` is on the ClusterQueue and Cohort status. The scheduler cache records the owning orchestrator name (`dqo.EffectiveOrchestrator`)[^pkg-util-dqo-effective.go][^keps-12382-dynamic-quota-orchestration-README.md].

The switch is centralized in `resourcegroups.EffectiveResourceGroups(cq)` and `EffectiveCohortResourceGroups(cohort)` (`pkg/util/resourcegroups/effective.go`): effective groups when the gate is on and `status.effectiveQuotas != nil`, otherwise `spec.resourceGroups` (so **clearing** `status.effectiveQuotas` falls back to spec). Consumers: scheduler cache ClusterQueue/Cohort quotas, pending-workloads view, ClusterQueue metrics, the ClusterQueue/Cohort/ResourceFlavor controllers' update predicates (a change in effective groups triggers reconciliation), admission-check flavor lists, ConcurrentAdmission and `workload` flavor lookups. Deliberately still on `spec`: webhooks (they validate spec, effective quota is status), MultiKueue manager quota automation (to be replaced by DQO), kueueviz and the importer[^pr-15040][^pr-15107][^pkg-util-resourcegroups-effective.go].

How the quota is built[^pkg-controller-core-dqo-distribution.go] (KEP README):

- Start from a copy of `spec.resourceGroups` and overlay `nominalQuota` for every `(flavor, resource)` pair of each flavor present in `status.effectiveCapacity`.
- Capacity is split among the participants proportionally to their spec nominal quota using the **largest-remainder method** (CPU in milli units, other resources as integers; ties broken by object UID) so the sum equals the capacity exactly.
- `borrowingLimit` is copied unchanged; a non-nil `lendingLimit` is copied unchanged for Cohorts but capped at the effective `nominalQuota` for ClusterQueues.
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

**Bug fixed by pr-15505**: a waiting DQO stayed blocked after the previous owner flipped to `Distributed=False` because the DQO watch filtered out that status-only update. The watch predicate (`otherDQOUpdatePredicate`) now also passes updates where `Distributed=False` appears or disappears, so waiting DQOs retry the takeover. The reconciler also watches CapacityProvider (via an index of DQO -> provider), and ClusterQueue/Cohort with `GenerationChangedPredicate`.

## Discovery-only mode

Omit `capacityDistribution` to validate what capacity a DQO computes (`status.effectiveCapacity`) before it starts writing quotas. Aggregated capacity is capped at 128 flavors in DQO status vs 64 per provider (KEP README, raw/kueue/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go).

**Correction (2026-10-21)**: this page said exceeding the limits deactivates the DQO. That is the KEP intent, but per issue-16356 discovery could aggregate more than 128 distinct flavors from valid providers (e.g. 64 + 64 + 1), and the `status.effectiveCapacity.flavors` update (`MaxItems=128`) was then **rejected by the API server**, leaving effective capacity unavailable[^issue-16356].

**Fixed on main by pr-16767 (merged 2026-10-19; no backport in this snapshot).** `reconcileDiscovery` aggregates provider capacity, then, if the number of distinct flavors exceeds `maxEffectiveCapacityFlavors = 128` (a constant that must match the `MaxItems` marker on `EffectiveCapacity.Flavors`), sets `EffectiveCapacityComputed=False` with reason **`AggregationFailed`** and message "Aggregated capacity covers N distinct flavors, which exceeds the supported limit of 128", clears `status.effectiveCapacity`, and returns without attempting the invalid status update. Exactly 128 flavors is accepted. The maintainers chose this soft validation over raising `MaxItems`; the API comment and generated CRDs now describe the limit. Release note: "DQO: when the referenced CapacityProviders orchestrate more than 128 distinct flavors in total, the DQO now sets EffectiveCapacityComputed=False with reason AggregationFailed instead of failing to update its status."[^pr-16767][^pkg-controller-core-dqo-discovery.go][^apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go]

**Per-flavor resource limit (pr-17698, fixes issue-17697; merged on main 2026-10-23; no backport in the raw files).** The same overflow existed one level down. Each provider may report up to 64 resources per flavor, but the DQO sums providers per flavor, and `status.effectiveCapacity.flavors[].resources` has a CEL size rule of 64. Example (issue-17697.md): provider A reports `example.com/r-00` to `r-63` for `f1`, and provider B switches from `r-00` to `example.com/extra`, giving 65 resources. The API server rejected the status update (`resource capacity must have at most 64 entries`) and the reconciler kept retrying. Meanwhile the DQO kept its old `effectiveCapacity` with `EffectiveCapacityComputed=True`, so it looked healthy while its capacity was stale. Now `reconcileDiscovery` checks each flavor, in sorted order and after the 128-flavor check, against `maxEffectiveCapacityResourcesPerFlavor = 64`. This constant must match the CEL rule on `EffectiveCapacityFlavor.Resources`. On overflow it sets `EffectiveCapacityComputed=False`, reason `AggregationFailed`, message `Aggregated capacity for flavor "<f>" covers N distinct resources, which exceeds the supported limit of 64`, and clears `status.effectiveCapacity`. Exactly 64 is accepted. The KEP had named a `TooManyResourcesInAggregatedCapacity` reason for this case; `AggregationFailed` was chosen to match pr-16767. Release note: "DQO: when the referenced CapacityProviders together report more than 64 distinct resources for a flavor, the DQO now sets EffectiveCapacityComputed=False with reason AggregationFailed instead of failing to update its status."[^pr-17698][^issue-17697][^pkg-controller-core-dqo-discovery.go]

## Stale CapacityProvider status is not ready (pr-17523)

Source: pr-17523.md (fixes issue-17522.md); manual backport pr-17709 (release-0.20), merged 2026-10-26, so pending the next patch release. Release note: "DynamicQuotaOrchestrator: Fixed a bug where stale CapacityProvider status could drive effective-capacity computation after a provider specification update. DQO now waits for current-generation synchronization."

A CapacityProvider spec update bumps `metadata.generation` but does not clear the previous `CapacitySynchronized` condition or `status.capacity`. Discovery accepted any `CapacitySynchronized=True`, so capacity published for the old spec drove effective capacity until the provider caught up. Now `providerNotReadyMessage(cp)` (`pkg/controller/core/dqo/discovery.go`) reports a provider as not ready in two cases:

- the condition is missing or not `True`: `CapacityProvider "<name>" is not synchronized`;
- `cond.ObservedGeneration != cp.Generation`: `CapacityProvider "<name>" synchronization is stale (observedGeneration=X, currentGeneration=Y)`.

Either case sets `EffectiveCapacityComputed=False` with reason `ProviderNotReady` and clears `status.effectiveCapacity`. Distribution then sets `Distributed=False` with reason `EffectiveCapacityNotComputed` ("Capacity discovery not ready") and leaves already-applied `effectiveQuotas` in force; they are not revoked automatically[^reconciler.go]. Discovery resumes once the provider reports `True` for the current generation.

**Contract for provider implementations** (API comment on the CapacityProvider status, KEP README): when publishing capacity for the current spec, set the `CapacitySynchronized` condition's `ObservedGeneration` to `metadata.generation`. DQO treats a missing, zero or mismatched value as not ready for any nonzero current generation, even when the condition is `True`. So a provider that never sets `ObservedGeneration` now keeps every DQO that references it in `ProviderNotReady`. The release-0.20 backport leaves out the main-only capacity-limit checks (pr-16767, pr-17698)[^pr-17709].

## Effective quota expiration (opt-in; main / v0.21)

Source: pr-18314.md (implements the KEP-12382 update pr-18111.md). Problem: after a DQO is deleted, `capacityDistribution` is removed, or a provider stops reporting (`Distributed` goes False), the last `status.effectiveQuotas` stayed in force indefinitely.

- **API.** `spec.capacityDistribution.effectiveQuotasTTLSeconds` on the DQO (`*int32`, no default, 60 to 604800 = 7 days; a seconds integer because `make lint-api` rejects `Duration` fields). `status.effectiveQuotas.expirationTime` on ClusterQueue and Cohort. `status.conditions` is **new on CohortStatus**.
- **DQO side.** With the TTL set, every successful distribution sets `expirationTime = now + TTL`; it keeps the current value while the quota is unchanged and more than half the TTL remains, and requeues for that time. Without the TTL the DQO writes no `expirationTime` and **removes** an existing one. If one target's status update fails the DQO returns the error and retries with backoff; targets already written keep their new `expirationTime`.
- **Condition.** The ClusterQueue and Cohort controllers set `EffectiveQuotaActive`: `True` with reason `Issued` or `Renewed`, or `False` with reason `Expired` once `expirationTime` passes, and requeue at `expirationTime`. A condition is used (not a clock check in the cache) because the DQO watches ClusterQueues/Cohorts only for generation changes and the Cohort update handler skips events unless spec or effective groups change, so nothing would fire when the time passes.
- **Consumers.** The scheduler cache, queue manager, metrics and MultiKueue capacity provider fall back to `spec.resourceGroups` **only when the condition is `False`**; they read the condition, not the clock. An effective quota without `expirationTime` never expires, so external writers keep today's behaviour.
- **Gotchas.** Falling back to spec after an outage can grant more quota than the last reported capacity; leave the TTL unset or long to avoid that. The Cohort update filter now also passes an orchestrator change (fixes a skipped cache refresh when another orchestrator takes over an equal quota). Expiration is off by default; a Beta item re-evaluates a default TTL.

## Distribution condition reporting

- **`DistributionIncomplete` ([PR #18552](https://github.com/kubernetes-sigs/kueue/pull/18552); v0.20.6 via pr-18675).** If a participant's status update fails mid-redistribution, the reconcile errors but used to keep `Distributed=True` although persisted quotas were a mix of old and new. It now sets `Distributed=Unknown` with reason `DistributionIncomplete` (Unknown, not False, so DQO ownership/takeover rules, which key off `Distributed=False`, are unaffected) and restores `True/QuotasDistributed` after a successful reconcile. This does **not** make redistribution atomic or admission-safe: briefly, reservations can exceed discovered capacity (issue-18548, open).
- **Message truncation ([PR #18578](https://github.com/kubernetes-sigs/kueue/pull/18578), fixes issue-18570; v0.20.6).** `setDistributionCondition` passes messages through `api.TruncateConditionMessage`; messages over 32 KiB were rejected by the API server. `setDiscoveryCondition` was not changed in that PR.

## Handoff after subtree changes ([PR #18594](https://github.com/kubernetes-sigs/kueue/pull/18594))

A ClusterQueue or Cohort moved between two active DQO subtrees kept its `orchestratorRef`, so the destination DQO reported `EffectiveQuotasConflict` and blocked updates for **every** participant of its subtree. Now the destination can take over once the previous owner's **resolved subtree no longer covers the target**, and also when the previous owner changes its root. Foreign owners are protected; missing owner roots, missing targets and cycles are treated conservatively (no takeover); a referenced Cohort without an object is an implicit root and does not block a handoff elsewhere; hierarchy read errors **retry** instead of surfacing a conflict. Precedence between overlapping DQOs is unchanged. The membership check uses the controller cache, so an in-flight reconcile may briefly see an older subtree. An object moved outside every eligible DQO's subtree **keeps its last effective quota** (not cleared)[^pr-18594] ([issue #18593](https://github.com/kubernetes-sigs/kueue/issues/18593) open). Backported to release-0.20 as pr-19978 (merged 2026-11-30, +836/-54 over 5 files; release note: "DynamicQuotaOrchestrator: Fixed a bug where moving a ClusterQueue or Cohort between managed subtrees could block effective quota updates for the destination subtree.")[^pr-19978].

## Requeue after an external release of effective quota (pr-19936, v0.21 pick pr-20270)

An orchestrator that was blocked with `EffectiveQuotasConflict` stayed blocked after an external controller released the `status.effectiveQuotas` ownership of a [cluster-queue](cluster-queue.md) or [cohort](cohort.md) in its subtree, because nothing re-enqueued it. Now the release of the effective quota of a ClusterQueue or Cohort requeues the orchestrators, so the conflict is re-evaluated and distribution resumes. The release note is the only description in the sources; the diff was not read, so the exact watch/enqueue path is unverified.[^pr-20270]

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
- [multikueue](multikueue.md) — manager quota automation (KEP-9988) is the sibling feature that keeps a manager CQ equal to worker quota.
- [feature-gates](feature-gates.md)
- [api-versions](api-versions.md)

[^pr-15040]: [PR #15040](https://github.com/kubernetes-sigs/kueue/pull/15040)
[^pr-15107]: [PR #15107](https://github.com/kubernetes-sigs/kueue/pull/15107)
[^pr-15199]: [PR #15199](https://github.com/kubernetes-sigs/kueue/pull/15199)
[^pr-15283]: [PR #15283](https://github.com/kubernetes-sigs/kueue/pull/15283)
[^pr-15286]: [PR #15286](https://github.com/kubernetes-sigs/kueue/pull/15286)
[^pr-16349]: [PR #16349](https://github.com/kubernetes-sigs/kueue/pull/16349)
[^pkg-controller-core-dqo-reconciler.go]: [`pkg/controller/core/dqo/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo/reconciler.go)
[^pkg-util-dqo-effective.go]: [`pkg/util/dqo/effective.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/dqo/effective.go)
[^keps-12382-dynamic-quota-orchestration-README.md]: [`keps/12382-dynamic-quota-orchestration/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/12382-dynamic-quota-orchestration/README.md)
[^pkg-util-resourcegroups-effective.go]: [`pkg/util/resourcegroups/effective.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/util/resourcegroups/effective.go)
[^pkg-controller-core-dqo-distribution.go]: [`pkg/controller/core/dqo/distribution.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo/distribution.go)
[^pr-16168]: [PR #16168](https://github.com/kubernetes-sigs/kueue/pull/16168)
[^issue-16356]: [issue #16356](https://github.com/kubernetes-sigs/kueue/issues/16356)
[^pr-16767]: [PR #16767](https://github.com/kubernetes-sigs/kueue/pull/16767)
[^pkg-controller-core-dqo-discovery.go]: [`pkg/controller/core/dqo/discovery.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/dqo/discovery.go)
[^apis-kueue-v1alpha1-dynamicquotaorchestrator_types.go]: [`apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1alpha1/dynamicquotaorchestrator_types.go)
[^pr-17698]: [PR #17698](https://github.com/kubernetes-sigs/kueue/pull/17698)
[^issue-17697]: [issue #17697](https://github.com/kubernetes-sigs/kueue/issues/17697)
[^reconciler.go]: [`reconciler.go`](Kueue file reconciler.go; the page does not give its full path)
[^pr-17709]: [PR #17709](https://github.com/kubernetes-sigs/kueue/pull/17709)
[^pr-18594]: [PR #18594](https://github.com/kubernetes-sigs/kueue/pull/18594)
[^pr-19978]: [PR #19978](https://github.com/kubernetes-sigs/kueue/pull/19978)
[^pr-20270]: [PR #20270](https://github.com/kubernetes-sigs/kueue/pull/20270)
