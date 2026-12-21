---
type: API Object
title: ClusterQueue
description: A ClusterQueue (CQ) is a cluster-scoped resource that owns a pool of quota. It groups quota into resource groups of flavors, limits how workloads queue up, and optionally joins a cohort so unused capacity can be lent to peers.
tags: [core-api-objects]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-15633
    resource: https://github.com/kubernetes-sigs/kueue/pull/15633
  - id: pr-16140
    resource: https://github.com/kubernetes-sigs/kueue/pull/16140
  - id: pr-15949
    resource: https://github.com/kubernetes-sigs/kueue/pull/15949
  - id: pr-16282
    resource: https://github.com/kubernetes-sigs/kueue/pull/16282
  - id: pr-15913
    resource: https://github.com/kubernetes-sigs/kueue/pull/15913
  - id: pr-16168
    resource: https://github.com/kubernetes-sigs/kueue/pull/16168
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pkg-webhooks-clusterqueue_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go
  - id: pkg-cache-scheduler-clusterqueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go
  - id: apis-kueue-v1beta2-fairsharing_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/fairsharing_types.go
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pr-7490
    resource: https://github.com/kubernetes-sigs/kueue/pull/7490
  - id: pr-7318
    resource: https://github.com/kubernetes-sigs/kueue/pull/7318
  - id: pr-18382
    resource: https://github.com/kubernetes-sigs/kueue/pull/18382
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-15371
    resource: https://github.com/kubernetes-sigs/kueue/pull/15371
  - id: pr-16375
    resource: https://github.com/kubernetes-sigs/kueue/pull/16375
  - id: pr-16438
    resource: https://github.com/kubernetes-sigs/kueue/pull/16438
  - id: pr-15040
    resource: https://github.com/kubernetes-sigs/kueue/pull/15040
  - id: pr-17010
    resource: https://github.com/kubernetes-sigs/kueue/pull/17010
  - id: pr-16487
    resource: https://github.com/kubernetes-sigs/kueue/pull/16487
  - id: pr-16488
    resource: https://github.com/kubernetes-sigs/kueue/pull/16488
  - id: pr-16528
    resource: https://github.com/kubernetes-sigs/kueue/pull/16528
  - id: pr-16728
    resource: https://github.com/kubernetes-sigs/kueue/pull/16728
  - id: pr-17479
    resource: https://github.com/kubernetes-sigs/kueue/pull/17479
  - id: pr-17480
    resource: https://github.com/kubernetes-sigs/kueue/pull/17480
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/manager.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17523
    resource: https://github.com/kubernetes-sigs/kueue/pull/17523
  - id: issue-18629
    resource: https://github.com/kubernetes-sigs/kueue/issues/18629
  - id: pr-18221
    resource: https://github.com/kubernetes-sigs/kueue/pull/18221
  - id: pr-18314
    resource: https://github.com/kubernetes-sigs/kueue/pull/18314
  - id: pr-18631
    resource: https://github.com/kubernetes-sigs/kueue/pull/18631
  - id: pr-18748
    resource: https://github.com/kubernetes-sigs/kueue/pull/18748
  - id: apis-config
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/apis/config
  - id: pr-15237
    resource: https://github.com/kubernetes-sigs/kueue/pull/15237
  - id: pkg-controller-core-clusterqueue_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/clusterqueue_controller.go
  - id: pkg-util-dqo-effective.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/dqo/effective.go
  - id: pkg-util-resourcegroups-effective.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/resourcegroups/effective.go
  - id: pr-19570
    resource: https://github.com/kubernetes-sigs/kueue/pull/19570
  - id: pr-21153
    resource: https://github.com/kubernetes-sigs/kueue/pull/21153
  - id: pkg-cache-scheduler-clusterqueue.go-istasviolated-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L452-L460
  - id: issue-20667
    resource: https://github.com/kubernetes-sigs/kueue/issues/20667
  - id: pkg-scheduler-flavorassigner-flavorassigner.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/flavorassigner/flavorassigner.go#L505-L600
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# ClusterQueue

## Purpose

A ClusterQueue is the quota pool that [workload](workload.md)s are admitted against. Tenants don't write to it directly — they submit jobs into a namespaced [local-queue](local-queue.md), which points at a ClusterQueue. That indirection keeps quota policy (platform-team-owned) separate from queue naming (tenant-owned).

A CQ models:

- The total nominal quota the tenant is guaranteed, broken down by **resource group** and within that by **flavor** — see [resource-flavor](resource-flavor.md).
- Borrowing/lending limits — see [borrowing-and-lending](borrowing-and-lending.md).
- Queueing strategy (FIFO variants) — see [queueing-strategy](queueing-strategy.md).
- Preemption policy — see [preemption](preemption.md).
- Cohort membership — see [cohort](cohort.md).
- Optional [admission-check](admission-check.md)s that must pass before admission.

## Field reference (v1beta2)

The Go type is `ClusterQueue` in `apis/kueue/v1beta2/clusterqueue_types.go`[^apis-kueue-v1beta2-clusterqueue_types.go]. The object is cluster-scoped, has the short name `cq`, and has a `status` subresource.

### Spec

| Field | Default | Meaning |
| :--- | :--- | :--- |
| [`resourceGroups`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L101) | none | At most 16 groups. Each group has `coveredResources` (1 to 64) and `flavors` (1 to 64). Each flavor lists a `nominalQuota` for each covered resource, in the same order. |
| `resourceGroups[].flavors[].resources[]` ([`ResourceQuota`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L332)) | none | `nominalQuota`, and the optional `borrowingLimit` and `lendingLimit`. See [borrowing-and-lending](borrowing-and-lending.md). |
| [`cohortName`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L116) | empty | The [cohort](cohort.md) of this ClusterQueue. If it is empty, the ClusterQueue cannot borrow or lend. |
| [`queueingStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L132) | `BestEffortFIFO` | `StrictFIFO` or `BestEffortFIFO`. See [queueing-strategy](queueing-strategy.md). |
| [`namespaceSelector`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L140) | null | The namespaces that can submit Workloads. Null selects no namespace. An empty selector `{}` selects all namespaces. |
| [`flavorFungibility`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L146) | `{}` | `whenCanBorrow` (default `MayStopSearch`), `whenCanPreempt` (default `TryNextFlavor`), and `preference`. You can set `preference` only when both policies are `TryNextFlavor`. |
| [`preemption`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L151) | `{}` | `reclaimWithinCohort` (`Never`, `LowerPriority`, `Any`), `withinClusterQueue` (`Never`, `LowerPriority`, `LowerOrNewerEqualPriority`), and `borrowWithinCohort` (`policy`, `maxPriorityThreshold`). All default to `Never`. See [preemption](preemption.md). |
| [`admissionChecksStrategy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L155) | none | 1 to 64 rules. Each rule names an AdmissionCheck and an optional `onFlavors` list. An empty `onFlavors` applies the check to all Workloads. |
| [`stopPolicy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L169) | `None` | `None`, `Hold` or `HoldAndDrain`. See [Stop policies](#stop-policies). |
| [`fairSharing.weight`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/fairsharing_types.go#L39) | `1` | The weight for [fair-sharing](fair-sharing.md). Zero gives an infinite share. A value other than zero must be greater than 10^-9[^apis-kueue-v1beta2-fairsharing_types.go]. |
| [`admissionScope.admissionMode`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L179) | none | `UsageBasedAdmissionFairSharing` or `NoAdmissionFairSharing`. See [admission-fair-sharing](admission-fair-sharing.md). |
| [`concurrentAdmissionPolicy`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L193) | none | Alpha (gate `ConcurrentAdmission`). It is immutable. See [concurrent-admission](concurrent-admission.md). |

The v1beta2 API has no `spec.admissionChecks` list. pr-7490 removed it in favour of `admissionChecksStrategy`[^pr-7490]. The v1beta1 field `spec.cohort` became `spec.cohortName` in v1beta2 (pr-7318)[^pr-7318].

### Status

| Field | Meaning |
| :--- | :--- |
| `conditions` | At most 16. The main type is `Active`. See [Active condition reasons](#active-condition-reasons). When `status.effectiveQuotas` is set and the `DynamicQuotaOrchestration` gate is on, the ClusterQueue reconciler also sets `EffectiveQuotaActive`.[^pkg-util-dqo-effective.go] |
| `flavorsReservation` | The quota that Workloads with a quota reservation hold, for each flavor and resource (`total`, `borrowed`). |
| `flavorsUsage` | The quota that admitted Workloads use, for each flavor and resource. |
| `pendingWorkloads`, `reservingWorkloads`, `admittedWorkloads` | The counts of pending Workloads, Workloads with a quota reservation, and admitted Workloads that did not finish. |
| `fairSharing.weightedShare` | The share as an `int64`. Kueue writes it only when fair sharing is on. |
| `effectiveQuotas` | Alpha. DQO writes it. The scheduler uses it instead of `spec.resourceGroups`, except when `EffectiveQuotaActive` is `False`.[^pkg-util-resourcegroups-effective.go] See [dynamic-quota-orchestration](dynamic-quota-orchestration.md). |

`kubectl get cq` shows `Cohort` and `Pending Workloads`. With `-o wide`, it also shows `Strategy`, `Admitted Workloads`, `Active` and `Reason` ([print columns](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L699)).

### Validation

The CRD and the validating webhook[^pkg-webhooks-clusterqueue_webhook.go] check these rules:

| Rule | Where |
| :--- | :--- |
| `borrowingLimit` must be null when `cohortName` is empty. | CEL on `ClusterQueueSpec` ([`clusterqueue_types.go:85`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go#L85)) |
| `borrowingLimit` and `lendingLimit` must be null when `cohortName` is empty. | Webhook `validateLimit` ([`clusterqueue_webhook.go:382`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L382)) |
| `lendingLimit` must not be greater than `nominalQuota`. | Webhook `validateLendingLimit` ([`clusterqueue_webhook.go:397`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L397)) |
| Quotas and limits must not be negative. | Webhook `validateResourceQuantity` |
| At most 256 flavors and 256 covered resources across all groups. At most 512 flavor-resource pairs in one group. | Webhook ([`clusterqueue_webhook.go:198`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L198)) |
| Each flavor lists the same resources as `coveredResources`. | CEL on `ResourceGroup` and webhook |
| `reclaimWithinCohort: Never` forbids a `borrowWithinCohort.policy` other than `Never`. | CEL and webhook |
| With `concurrentAdmissionPolicy`: exactly one resource group, at most 32 flavors, `BestEffortFIFO`, and no change after create. | Webhook ([`clusterqueue_webhook.go:242`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L242), [`clusterqueue_webhook.go:112`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L112)) |
| Each `onFlavors` entry must be a flavor of the ClusterQueue. With the gate `RejectUpdatesToCQWithInvalidOnFlavors` off (it is Beta, on), an update can keep an old invalid list that did not change. | Webhook ([`clusterqueue_webhook.go:149`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L149)) |
| A resource or a flavor can be in only one resource group. | Webhook `validateResourceGroups` ([`clusterqueue_webhook.go:316`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L316)) |

The mutating webhook adds the `kueue.x-k8s.io/resource-in-use` finalizer ([`clusterqueue_webhook.go:71`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go#L71)).

### Active condition reasons

The scheduler cache computes the `Active` condition in `clusterQueue.inactiveReason`[^pkg-cache-scheduler-clusterqueue.go] ([`clusterqueue.go:389`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go#L389)). When more than one reason applies, the condition shows the first reason and all messages.

| Reason | Cause |
| :--- | :--- |
| `Ready` | The ClusterQueue can admit Workloads. |
| `Terminating` | The ClusterQueue has a deletion timestamp. |
| `Stopped` | `stopPolicy` is not `None`. |
| `FlavorNotFound` | A referenced ResourceFlavor does not exist. |
| `AdmissionCheckNotFound`, `AdmissionCheckInactive` | A referenced AdmissionCheck does not exist or is not `Active`. |
| `MultipleMultiKueueAdmissionChecks` | More than one MultiKueue AdmissionCheck. |
| `MultiKueueAdmissionCheckAppliedPerFlavor` | A MultiKueue AdmissionCheck has `onFlavors`. |
| `MultiKueueWithProvisioningRequest` | MultiKueue and ProvisioningRequest checks on the same ClusterQueue. CapacityBuffer checks do not count for this rule[^pr-19570]. |
| `TopologyNotFound` | A TAS flavor names a Topology that does not exist (TAS gate on). Since PR #21153, this applies also to a ClusterQueue with a MultiKueue AdmissionCheck: the Topology must exist on the manager cluster. Before, such a ClusterQueue showed `Ready` but admitted nothing[^pr-21153][^pkg-cache-scheduler-clusterqueue.go-istasviolated-354e]. |
| `CohortCycleDetected` | The parent chain of the Cohort has a cycle. |
| `Unknown` | The ClusterQueue is pending for another reason. |

## Resource groups and flavors

A CQ's quota is not a single scalar. It's structured as **resource groups**, each covariant in one or more resources (e.g. CPU+memory+`nvidia.com/gpu`) and with one or more flavors (e.g. `on-demand`, `spot`, `h100`, `a100`). A Workload that asks for a combination must fit entirely within a single flavor of a group — flavors are not combined within a single PodSet. This is Kueue's answer to heterogeneous hardware.

ResourceFlavor labels are applied as node selectors on admission so `kube-scheduler` places Pods on the right nodes ([issue #425](https://github.com/kubernetes-sigs/kueue/issues/425) — the labels are not "misappropriated", they are intentionally injected).

See [resource-flavor](resource-flavor.md) for flavor mechanics.

## Cohort membership

A CQ's `spec.cohortName` field (`spec.cohort` in v1beta1) joins it into a [cohort](cohort.md). CQs in the same cohort can borrow unused nominal quota from each other subject to `borrowingLimit` and `lendingLimit` ([PR #10406](https://github.com/kubernetes-sigs/kueue/pull/10406)). Hierarchical cohorts (a CQ can point at a Cohort which itself has a parent Cohort) are supported ([issue #3644](https://github.com/kubernetes-sigs/kueue/issues/3644), [issue #3583](https://github.com/kubernetes-sigs/kueue/issues/3583)) — see [borrowing-and-lending](borrowing-and-lending.md).

## State fields to watch

`status.flavorsReservation` and `status.flavorsUsage` are the authoritative view of what's reserved and what's actually consumed. `status.pendingWorkloads`, `status.reservingWorkloads` and `status.admittedWorkloads` count pending, quota-reserving and admitted (unfinished) Workloads. `status.conditions` includes `Active`. The [Active condition reasons](#active-condition-reasons) table lists why it can be `False`.

A CQ becomes inactive if a referenced [resource-flavor](resource-flavor.md) is missing or a referenced [admission-check](admission-check.md) is not `Active` — by design ([issue #3645](https://github.com/kubernetes-sigs/kueue/issues/3645) — TAS: CQ is not deactivated when there is no Topology, which was fixed). It also becomes inactive with reason **`CohortCycleDetected`** (`ClusterQueueActiveReasonCohortCycleDetected`) when its Cohort's parent chain contains a cycle (#13774, v0.20.0, backported to 0.19.7/0.18.11); see [cohort: Cycles in the Cohort hierarchy](cohort.md#cycles-in-the-cohort-hierarchy).

`status.fairSharing.weightedShare` is an int64 view of the float share: `MaxInt64` for zero-weight borrowers and for shares at or past 2^63, and at least `1` for any positive share (pr-16487, pr-16488, pr-16528; [fair-sharing: Weighted share edge cases (v0.20.1 / v0.19.8)](fair-sharing.md#weighted-share-edge-cases-v0201--v0198)).

## `kubectl get -o wide` shows ACTIVE and REASON (v0.20)

`kubectl get clusterqueue -o wide` and `kubectl get localqueue -o wide` gained `ACTIVE` and `REASON` columns (priority-1 printer columns, so default output is unchanged) that read the existing `Active` condition; the quick-start and MultiKueue examples were updated[^pr-15633] (closes [issue #15566](https://github.com/kubernetes-sigs/kueue/issues/15566)). No schema change.

## Fields and annotations added around the ClusterQueue in v0.20

- **`kueue.x-k8s.io/preemption-config-name` annotation** (Alpha, gate `ConfigurablePreemptions`) references a cluster-scoped `PreemptionConfig`. A change to a real field in Beta is a plan, not confirmed in the code ([configurable-preemptions](configurable-preemptions.md)).
- **`status.effectiveQuotas`** (`orchestratorRef` + `resourceGroups`, max 16 groups): written by a `DynamicQuotaOrchestrator` under gate `DynamicQuotaOrchestration` (Alpha); when set, the scheduler uses it instead of `spec.resourceGroups` (via `resourcegroups.EffectiveResourceGroups`, pr-15040), and an empty list is a complete override. Webhooks still validate only `spec` ([dynamic-quota-orchestration](dynamic-quota-orchestration.md)). A CapacityProvider must set `observedGeneration` on its `CapacitySynchronized` condition; otherwise the orchestrators stay `ProviderNotReady` (pr-17523, see [dynamic-quota-orchestration](dynamic-quota-orchestration.md)).
- **`spec.concurrentAdmissionPolicy`** requires a single ResourceGroup with at most **32** flavors (was 16) ([concurrent-admission](concurrent-admission.md)).
- The API comments on `resourceGroups[].flavors` now warn that many flavors have performance implications (pr-16282).
- The manager-side `MultiKueueManagerQuotaAutomation` condition's `observedGeneration` is refreshed even when the condition itself is unchanged (pr-16140; [multikueue](multikueue.md)). **Update (2026-12-09)**: v0.21.0 removed the `MultiKueueManagerQuotaAutomation` gate and this ClusterQueue condition. A `MultiKueueCapacityProviderConfig` with Dynamic Quota Orchestration replaces it (pr-18382)[^pr-18382][^CHANGELOG-CHANGELOG-0.21.md].

## Stop policies

`spec.stopPolicy` can be set to `Hold` or `HoldAndDrain` to halt admission (and optionally evict admitted workloads). Useful for planned maintenance.

**Fixed: `HoldAndDrain` skipped Workloads of held or deleted LocalQueues (pr-16728).** Two gaps let admitted Workloads keep running after their ClusterQueue switched to `HoldAndDrain`[^pr-16728][^pkg-controller-core-workload_controller.go][^pkg-cache-queue-manager.go]:

- The Workload reconciler resolved the ClusterQueue through the queue manager, which drops held and deleted LocalQueues, so the lookup returned `""` and `reconcileOnClusterQueueActiveState` never evicted. `Manager.ClusterQueueNameForWorkloadWithoutLock` now returns `status.admission.clusterQueue` for any Workload with a quota reservation.
- For a **deleted** LocalQueue, the ClusterQueue event handler never enqueued the Workload, because `queueReconcileForWorkloadsOfClusterQueue` found Workloads only through existing LocalQueues. It now also lists Workloads by the `status.admission.clusterQueue` index (`indexer.WorkloadClusterQueueKey`) and enqueues them; a List error is only logged, since it reads the informer cache.

Release note: "Fixed a bug where setting a ClusterQueue's `stopPolicy` to `HoldAndDrain` did not evict admitted Workloads whose LocalQueue was held or deleted." The fix shipped in v0.21.0 (pr-16728), **v0.20.3** (pr-17480) and **v0.19.10** (pr-17479).[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]

## Finalizer (`kueue.x-k8s.io/resource-in-use`)

The mutating webhook adds the finalizer only when the CQ is created (`verbs=create`). The CQ reconciler adds it as a fallback when it is missing on a CQ that is not being deleted.[^pkg-controller-core-clusterqueue_controller.go] The finalizer is only removed once the CQ has no Workloads holding quota in it (the cache's `ClusterQueueEmpty`). The finalizer drop is driven by the CQ reconciler, which re-checks emptiness every time it is enqueued.

The scheduler can also create a transient race: when admission fails, the scheduler removes the assumed Workload from its in-memory cache. If it forgets to nudge the CQ reconciler after that cleanup, the CQ may stay stuck with the finalizer indefinitely after the user deletes all Workloads and LQs in a narrow window (deleting Workloads while they are evicting, then deleting the LQ shortly after). [PR #10821](https://github.com/kubernetes-sigs/kueue/pull/10821) (cherry-picked to release-0.16, release-0.17 in v0.16.7 / v0.17.2) closes the race by making the scheduler enqueue the CQ on assumed-cache cleanup so the finalizer is dropped on the next reconcile. Tracked in [issue #10759](https://github.com/kubernetes-sigs/kueue/issues/10759).

## Configuration: `quotaCheckStrategy` (Beta since v0.19)

The configuration field `resources.quotaCheckStrategy` selects how strictly Kueue checks Workload requests against the resources of the ClusterQueue. The `QuotaCheckStrategy` gate controls it. The gate was Alpha in v0.18 and is Beta, on by default, since v0.19[^pkg-features-kube_features.go] ([`kube_features.go:1426`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1426)). The values are[^apis-config-v1beta2-configuration_types.go] ([`configuration_types.go:655`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go#L655)):

- `BlockUndeclared`: Kueue checks all requested resources, except those that match `excludeResourcePrefixes`. A Workload that requests a resource that the ClusterQueue does not cover is not admitted. This is the earlier behaviour.
- `IgnoreUndeclared`: Kueue checks only the resources in the `coveredResources` of the ClusterQueue. You cannot use it together with `excludeResourcePrefixes`.

The field came in v0.18.0 ([issue #10861](https://github.com/kubernetes-sigs/kueue/issues/10861) release notes; KEP linked from PR #9808).

**Known limitation: a PodSet with only skipped requests stops flavor assignment ([issue #20667](https://github.com/kubernetes-sigs/kueue/issues/20667)).** `assignGroupFlavors` skips a resource that the ClusterQueue does not declare when its quantity is zero, or when the strategy is `IgnoreUndeclared`. But `recordGroupAssignment` counts a PodSet with requests and no assigned flavors as failed, and `AssignFlavors` then returns at once.[^pkg-scheduler-flavorassigner-flavorassigner.go-354e] Thus, the later PodSets get no assignment and their usage is not counted, but the result can still be `Fit`. The scheduler writes an Admission with fewer `podSetAssignments` than PodSets. The Workload validation rejects it, and the scheduler tries the Workload again in each cycle. Example: `IgnoreUndeclared`, a ClusterQueue with only `cpu: 10`, PodSet `head` (1 Pod, `example.com/gpu: 1`) before PodSet `workers` (3 Pods, `cpu: 2`). The Workload is never admitted. With `workers` first, it is admitted. `BlockUndeclared` has the same problem when the first PodSet requests only a zero-quantity undeclared resource.[^issue-20667] PR #20668 proposes a fix.

## Common pitfalls

- **Nominal quota versus usage.** A CQ with pending workloads in one flavor blocking borrowing across flavors within the cohort is an intentional-but-tricky behavior ([issue #1036](https://github.com/kubernetes-sigs/kueue/issues/1036)). StrictFIFO amplifies this — see [queueing-strategy](queueing-strategy.md).
- **Immutable fields.** `concurrentAdmissionPolicy` is immutable (webhook). `queueingStrategy` was historically immutable to avoid re-sorting the queue mid-flight; it was made immutable and then made mutable again in v0.7 (#1934) ([issue #1877](https://github.com/kubernetes-sigs/kueue/issues/1877), [issue #434](https://github.com/kubernetes-sigs/kueue/issues/434)).
- **Over-admission after quota change.** Removing or lowering quota on a CQ that has admitted workloads does not retroactively evict them; the CQ can be "over-nominal" until they finish ([issue #2678](https://github.com/kubernetes-sigs/kueue/issues/2678)).

## Shrinking capacity never evicts admitted Workloads

An invariant that is easy to assume but was previously untested: reducing the *effective* schedulable capacity of a cohort does **not** evict Workloads that are already admitted. [PR #14598](https://github.com/kubernetes-sigs/kueue/pull/14598) (fixes [issue #13716](https://github.com/kubernetes-sigs/kueue/issues/13716); cherry-picks [PR #14806](https://github.com/kubernetes-sigs/kueue/pull/14806), [PR #14807](https://github.com/kubernetes-sigs/kueue/pull/14807)) pins it with four integration scenarios, each reaching reduced capacity by a different path:

1. reparenting a child [cohort](cohort.md) under a smaller root;
2. reducing an ancestor Cohort's nominal quota **below current usage**;
3. tightening `lendingLimit` on a lender Cohort while a sibling subtree holds borrowed Workloads;
4. setting `borrowingLimit: 0` on a ClusterQueue that is actively borrowing.

In all four the admitted Workloads keep running; only *future* admissions see the smaller capacity. See [borrowing-and-lending](borrowing-and-lending.md).

## `RejectUpdatesToCQWithInvalidOnFlavors` is Beta

The gate that makes the validating webhook reject ClusterQueue updates referencing invalid flavors in `AdmissionCheckStrategy.OnFlavors` graduated **Alpha → Beta, on by default** ([PR #14776](https://github.com/kubernetes-sigs/kueue/pull/14776)). Fix pre-existing invalid references before upgrading. See [feature-gates](feature-gates.md).

## Configuration: `scheduling.quotaReleaseStrategy` (removed before v0.20)

**Correction (2026-10-21)**: this section described `scheduling.quotaReleaseStrategy` (`OnTermination` default, `OnTerminalBestEffort`), the Configuration field added in `v1beta1`/`v1beta2` by [PR #13224](https://github.com/kubernetes-sigs/kueue/pull/13224) for KEP-6143. **pr-15371 reverted it** (merged 2026-09-09, ahead of the v0.20 code freeze): the field, its type, defaults, validation, tests and reference docs are gone, and no `quotaReleaseStrategy` exists in `apis/config` at this snapshot. The design moved to a **per-integration** setting (`.integrations.frameworkConfigs[].quotaReleaseStrategy`, KEP-10076 / #15146). The code on main has no `quotaReleaseStrategy` in any form, so no configuration field holds quota until Pods are terminal[^pr-15371][^apis-config].

## Terminating ClusterQueues keep their metrics current (v0.21.0)

While a CQ is being deleted and admitted Workloads hold the `kueue.x-k8s.io/resource-in-use` finalizer, its `Update` handler returned early on the deletion timestamp and never refreshed resource metrics. `Reconcile` now records the CQ resource metrics in its deletion branch (when `metrics.enableClusterQueueResources` is set) and records cohort metrics for every CQ it reconciles[^pr-18631] (fixes [issue #18629](https://github.com/kubernetes-sigs/kueue/issues/18629)).

## Pending counts

`status.pendingWorkloads` counts a ConcurrentAdmission Parent once (Variants beyond the first are subtracted)[^pr-18748]. `kueue_pending_workloads`/unadmitted series are reported only if the CQ exists: when a LocalQueue still points at a deleted CQ, a Workload turning Misconfigured used to create a stale empty-label series[^pr-18221].

## Effective-quota expiration (DQO, Alpha)

`status.effectiveQuotas.expirationTime` exists on ClusterQueue and Cohort when a DQO sets `effectiveQuotasTTLSeconds`. The `EffectiveQuotaActive` condition (`Issued`/`Renewed`/`Expired`) is set whenever `status.effectiveQuotas` is set and the gate is on. Without `expirationTime`, the condition stays `True`. It becomes `False` with reason `Expired` after `expirationTime`. Consumers fall back to `spec.resourceGroups` when the condition is `False`[^pr-18314][^pkg-util-dqo-effective.go] (see [cohort](cohort.md)).

## Status writes are skipped when unchanged (pr-15237; v0.20.0, backports pr-15592, pr-15593)

The ClusterQueue, Cohort and LocalQueue reconcilers guarded `Status().Update` by comparing the status value against the pointer returned by `DeepCopy()`. `equality.Semantic.DeepEqual` returns false for differing types, so the guard never held and **every reconcile wrote status** even when nothing changed. The guard now compares pointer to pointer; unit tests count `Status().Update` calls (0 when unchanged, 1 when changed)[^pr-15237].

## Related pages

- [local-queue](local-queue.md) — the namespace-scoped handle users actually target.
- [cohort](cohort.md) — quota borrowing across peers.
- [resource-flavor](resource-flavor.md) — how flavors attach to node labels.
- [admission](admission.md) — the admission pipeline.
- [preemption](preemption.md) — what happens when a higher-priority workload needs this CQ's quota.

[^pr-15633]: [PR #15633](https://github.com/kubernetes-sigs/kueue/pull/15633)
[^pr-16728]: [PR #16728](https://github.com/kubernetes-sigs/kueue/pull/16728)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/cache/queue/manager.go)
[^pr-15371]: [PR #15371](https://github.com/kubernetes-sigs/kueue/pull/15371)
[^apis-config]: [`apis/config`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/apis/config)
[^pr-18631]: [PR #18631](https://github.com/kubernetes-sigs/kueue/pull/18631)
[^pr-18748]: [PR #18748](https://github.com/kubernetes-sigs/kueue/pull/18748)
[^pr-18221]: [PR #18221](https://github.com/kubernetes-sigs/kueue/pull/18221)
[^pr-18314]: [PR #18314](https://github.com/kubernetes-sigs/kueue/pull/18314)
[^pr-15237]: [PR #15237](https://github.com/kubernetes-sigs/kueue/pull/15237)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/clusterqueue_types.go)
[^pkg-webhooks-clusterqueue_webhook.go]: [`pkg/webhooks/clusterqueue_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/clusterqueue_webhook.go)
[^pkg-cache-scheduler-clusterqueue.go]: [`pkg/cache/scheduler/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go)
[^apis-kueue-v1beta2-fairsharing_types.go]: [`apis/kueue/v1beta2/fairsharing_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/fairsharing_types.go)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pr-7490]: [PR #7490](https://github.com/kubernetes-sigs/kueue/pull/7490)
[^pr-7318]: [PR #7318](https://github.com/kubernetes-sigs/kueue/pull/7318)
[^pr-18382]: [PR #18382](https://github.com/kubernetes-sigs/kueue/pull/18382)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pkg-controller-core-clusterqueue_controller.go]: [`pkg/controller/core/clusterqueue_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/clusterqueue_controller.go#L180-L188), and the mutating webhook marker with `verbs=create` in [`pkg/webhooks/clusterqueue_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/clusterqueue_webhook.go#L66)
[^pkg-util-dqo-effective.go]: [`pkg/util/dqo/effective.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/dqo/effective.go#L51-L78)
[^pkg-util-resourcegroups-effective.go]: [`pkg/util/resourcegroups/effective.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/resourcegroups/effective.go#L27-L35)
[^pr-19570]: [PR #19570](https://github.com/kubernetes-sigs/kueue/pull/19570)
[^pr-21153]: [PR #21153](https://github.com/kubernetes-sigs/kueue/pull/21153)
[^issue-20667]: [issue #20667](https://github.com/kubernetes-sigs/kueue/issues/20667)
[^pkg-scheduler-flavorassigner-flavorassigner.go-354e]: [`pkg/scheduler/flavorassigner/flavorassigner.go` L505-L600](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/scheduler/flavorassigner/flavorassigner.go#L505-L600)
[^pkg-cache-scheduler-clusterqueue.go-istasviolated-354e]: [`pkg/cache/scheduler/clusterqueue.go` (`isTASViolated`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go#L452-L460)
