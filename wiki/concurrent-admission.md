---
type: Feature
title: Concurrent Admission
description: An alpha feature that lets a Workload simultaneously pursue admission on multiple ResourceFlavors in parallel, enabling flavor migration and racing long-running AdmissionChecks across different accelerator types.
tags: [admission-and-scheduling]
sources:
  - id: keps-8691-concurrent-admission-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8691-concurrent-admission/README.md
  - id: keps-8691-concurrent-admission-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8691-concurrent-admission/kep.yaml
  - id: pr-15553
    resource: https://github.com/kubernetes-sigs/kueue/pull/15553
  - id: pr-15781
    resource: https://github.com/kubernetes-sigs/kueue/pull/15781
  - id: pr-15949
    resource: https://github.com/kubernetes-sigs/kueue/pull/15949
  - id: pr-16282
    resource: https://github.com/kubernetes-sigs/kueue/pull/16282
  - id: issue-15500
    resource: https://github.com/kubernetes-sigs/kueue/issues/15500
  - id: issue-15547
    resource: https://github.com/kubernetes-sigs/kueue/issues/15547
  - id: issue-15838
    resource: https://github.com/kubernetes-sigs/kueue/issues/15838
  - id: pr-15000
    resource: https://github.com/kubernetes-sigs/kueue/pull/15000
  - id: pr-17144
    resource: https://github.com/kubernetes-sigs/kueue/pull/17144
  - id: pr-17337
    resource: https://github.com/kubernetes-sigs/kueue/pull/17337
  - id: pr-17338
    resource: https://github.com/kubernetes-sigs/kueue/pull/17338
  - id: issue-16872
    resource: https://github.com/kubernetes-sigs/kueue/issues/16872
  - id: pr-17157
    resource: https://github.com/kubernetes-sigs/kueue/pull/17157
  - id: pkg-controller-concurrentadmission-controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/concurrentadmission/controller.go
  - id: pr-14954
    resource: https://github.com/kubernetes-sigs/kueue/pull/14954
  - id: pr-17946
    resource: https://github.com/kubernetes-sigs/kueue/pull/17946
  - id: pr-18222
    resource: https://github.com/kubernetes-sigs/kueue/pull/18222
  - id: pr-18086
    resource: https://github.com/kubernetes-sigs/kueue/pull/18086
  - id: pr-17012
    resource: https://github.com/kubernetes-sigs/kueue/pull/17012
  - id: pr-17176
    resource: https://github.com/kubernetes-sigs/kueue/pull/17176
  - id: pr-18797
    resource: https://github.com/kubernetes-sigs/kueue/pull/18797
  - id: pr-20180
    resource: https://github.com/kubernetes-sigs/kueue/pull/20180
  - id: pr-20189
    resource: https://github.com/kubernetes-sigs/kueue/pull/20189
  - id: pr-19075
    resource: https://github.com/kubernetes-sigs/kueue/pull/19075
  - id: issue-17944
    resource: https://github.com/kubernetes-sigs/kueue/issues/17944
  - id: issue-18079
    resource: https://github.com/kubernetes-sigs/kueue/issues/18079
  - id: issue-18093
    resource: https://github.com/kubernetes-sigs/kueue/issues/18093
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: apis-kueue-v1beta2-clusterqueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/clusterqueue_types.go
  - id: pr-19787
    resource: https://github.com/kubernetes-sigs/kueue/pull/19787
  - id: pr-19860
    resource: https://github.com/kubernetes-sigs/kueue/pull/19860
  - id: pkg-scheduler-scheduler.go-findadmittedsibling-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/scheduler/scheduler.go#L1816-L1833
  - id: pkg-controller-core-workload_controller.go-syncadmitted-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/core/workload_controller.go#L837-L873
  - id: pkg-controller-concurrentadmission-controller.go-deactivate-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/concurrentadmission/controller.go#L572-L640
  - id: pkg-controller-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go
  - id: pkg-cache-queue-cluster_queue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go
  - id: pr-19114
    resource: https://github.com/kubernetes-sigs/kueue/pull/19114
  - id: pkg-cache-queue-variant_pending_resources.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/variant_pending_resources.go#L34
  - id: issue-21083
    resource: https://github.com/kubernetes-sigs/kueue/issues/21083
  - id: pr-21084
    resource: https://github.com/kubernetes-sigs/kueue/pull/21084
  - id: pkg-controller-concurrentadmission-controller.go-watch-2d1f
    resource: https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/concurrentadmission/controller.go#L123-L158
  - id: pkg-scheduler-scheduler.go-ismigrationallowed
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1828-L1868
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1368-L1371
  - id: pkg-controller-concurrentadmission-controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L282-L323
  - id: pkg-controller-concurrentadmission-controller.go-generatevariant-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L454-L469
  - id: pkg-controller-concurrentadmission-controller.go-syncvarianteviction-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L492-L526
  - id: pkg-controller-concurrentadmission-controller.go-firstcandidate-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L949-L971
  - id: CHANGELOG-CHANGELOG-0.20.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-11872
    resource: https://github.com/kubernetes-sigs/kueue/pull/11872
  - id: pkg-controller-concurrentadmission-controller.go-gate-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/concurrentadmission/controller.go#L464-L465
  - id: pkg-controller-concurrentadmission-controller.go-cleanup-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/concurrentadmission/controller.go#L290-L323
  - id: issue-21433
    resource: https://github.com/kubernetes-sigs/kueue/issues/21433
generated: { by: kueue-llm-wiki/claude, at: "2026-12-25T09:35:40Z" }
x-code-commit: "48134195f871750f3274c47794605e682c3b5000"
---

# Concurrent Admission

> **Stage: Alpha** — Feature gate `ConcurrentAdmission`, disabled by default.[^keps-8691-concurrent-admission-kep.yaml]

## Problem

Kueue's current admission model evaluates one [resource-flavor](resource-flavor.md) at a time. A workload picks a flavor and pursues it until admitted. This prevents two useful scenarios:

1. **Flavor migration**: a workload starts on `spot` but should upgrade to `reservation` when it becomes available, without being manually re-queued.
2. **Racing AdmissionChecks**: a workload could try `nvidia-a100` and `nvidia-h100` simultaneously and take whichever checks pass first.

[^keps-8691-concurrent-admission-README.md]

## Core concepts

### Parent and Variant Workloads

Concurrent Admission introduces two new Workload roles:

- **Parent Workload**: the original Workload. It is excluded from Kueue's scheduling loop; it acts only as an owner and status aggregator.
- **Variant Workload**: a clone of the parent that can use only one ResourceFlavor. The annotation `kueue.x-k8s.io/workload-allowed-resource-flavors` names this flavor. The Workload API has no `AdmissionConstraints` field: that field is a KEP alternative only.[^pkg-controller-concurrentadmission-controller.go-generatevariant-a3b8] Variants are scheduled independently by Kueue's regular scheduling loop.

A Parent has a 1:N relationship with its Variants. Each Variant is a distinct Kubernetes object in etcd.[^keps-8691-concurrent-admission-README.md]

### Variant controller

The ConcurrentAdmission controller (`variantReconciler`, name `concurrent-admission-controller`) runs on every replica (`NeedLeaderElection` false). It does these tasks:

- **Creation**: it creates one Variant from the Parent for each flavor of the first effective ResourceGroup of the ClusterQueue, when `spec.concurrentAdmissionPolicy` is set[^pkg-controller-concurrentadmission-controller.go].
- **Activation and deactivation**: it deactivates (`spec.active: false`) the Variants that must not compete, and activates them again when no Variant is admitted. See [Migration policy](#migration-policy-how-an-admitted-variant-moves-to-a-better-flavor).
- **Aggregation**: it copies the admission of the admitted Variant to the Parent, and evicts the Parent when no Variant is admitted.
- **Preemption gates**: it opens the preemption gate of one Variant at a time.

The controller does not evict an admitted Variant to migrate it. The Kueue scheduler does that (`issueMigration`) when a more favorable Variant fits.

## ClusterQueue API extension

The [cluster-queue](cluster-queue.md) spec gains `concurrentAdmissionPolicy` (`migration.mode`, `migration.constraints.lastAcceptableFlavorName`; see below). Variants are not listed explicitly: Kueue creates one per flavor, in `resourceGroups[0].flavors` order, and that order is the flavor preference[^apis-kueue-v1beta2-clusterqueue_types.go][^pkg-controller-concurrentadmission-controller.go].

## Workload API extension

Each Variant carries the annotation `kueue.x-k8s.io/workload-allowed-resource-flavors` naming its flavor[^pkg-controller-concurrentadmission-controller.go]. A `spec.admissionConstraints` field exists only as a KEP alternative for Beta[^keps-8691-concurrent-admission-README.md].

KEP-8691 says that only one Variant per Parent may be admitted at a time.[^keps-8691-concurrent-admission-README.md] The code keeps this rule only without AdmissionChecks. The scheduler examines only the siblings that are `Admitted` (`findAdmittedSiblingMatching`).[^pkg-scheduler-scheduler.go-findadmittedsibling-4813] Without AdmissionChecks, the scheduler does not admit a Variant while a more favorable sibling is `Admitted` (`skipForAdmittedVariant`), and it migrates from a less favorable sibling with `issueMigration`. With AdmissionChecks, a sibling with a quota reservation and pending checks is not `Admitted`. Thus two Variants can have a quota reservation at the same time. The Workload controller sets `Admitted` on a Variant when its checks are `Ready`, and it does not examine the siblings.[^pkg-controller-core-workload_controller.go-syncadmitted-4813] Thus two Variants can be `Admitted`. The Variant controller then copies the first `Admitted` Variant in flavor order to the Parent (`getAdmittedVariant`), and deactivates the other Variants by the migration mode.[^pkg-controller-concurrentadmission-controller.go-deactivate-4813]

## Key use cases

**Story 1 — Flavor upgrade**: A workload starts on `spot`. When `reservation` quota becomes available, the `reservation` Variant can be admitted, the `spot` Variant is evicted, and the job migrates.

**Story 2 — Racing admission checks**: Two Variants target different GPU types. Each runs its [provisioning-request](provisioning-request.md) or custom [admission-check](admission-check.md) independently. The Variant whose checks pass first is admitted. With `RetainFirstAdmission`, the controller deactivates the other Variants. With `TryPreferredFlavors`, it deactivates only the less preferred Variants. A more preferred Variant keeps its checks, and it can also become `Admitted` (see [Workload API extension](#workload-api-extension)).[^pkg-controller-concurrentadmission-controller.go-deactivate-4813]

**Story 3 — Delay fallback** (KEP story): give the preferred flavor time to free up before a less preferred flavor is used. The code has no field for this timeout. The only delay is the fixed 5-minute `preemptionTimeout` between the preemption gates of two Variants (see [How it works in the code](#how-it-works-in-the-code)).

[^keps-8691-concurrent-admission-README.md]

## Constraints

- Only works with job types that can tolerate pod recreation (migration involves pod deletion and restart).
- **`StrictFIFO` queueing strategy is rejected at the webhook layer** when ConcurrentAdmission is enabled on a CQ — the [cluster-queue](cluster-queue.md) validation webhook now returns an error if both are configured ([PR #11022](https://github.com/kubernetes-sigs/kueue/pull/11022); per the KEP, ConcurrentAdmission cannot be combined with StrictFIFO because Variants migrating in and out of admission would violate strict ordering).
- Increases API object count in etcd (one Variant per flavor per pending workload).

[^keps-8691-concurrent-admission-README.md]

## Migration policy: how an admitted Variant moves to a better flavor

The ClusterQueue's `spec.concurrentAdmissionPolicy` controls what happens once one Variant is admitted. The field is immutable. The policy has two modes (`migration.mode`). The controller (`deactivateVariants`, `activateVariants`) and the scheduler (`isMigrationAllowed`, `issueMigration`) implement them:

- **`TryPreferredFlavors`** (default): the Variants of more favorable flavors stay active and keep trying. The controller deactivates only the Variants of less favorable flavors than the admitted one, and, if `lastAcceptableFlavorName` is set, the Variants below that flavor. When a more favorable Variant fits, the scheduler evicts the admitted Variant (`issueMigration`, `Evicted` reason `FlavorMigration`) and requeues the more favorable Variant with reason `PendingMigration`. The more favorable Variant is admitted in a later cycle, after the old Variant releases its quota.
- **`RetainFirstAdmission`** ([PR #11236](https://github.com/kubernetes-sigs/kueue/pull/11236), fixes [issue #10911](https://github.com/kubernetes-sigs/kueue/issues/10911)) — once **any** Variant is admitted, deactivate **every other** Variant and never migrate. The workload is pinned to its first admitted flavor permanently, even if a more-preferred flavor frees up later. Useful when migration churn (pod recreation) is more expensive than running on a sub-optimal flavor. (The mode was implemented as `HoldFirstAdmission` and renamed to `RetainFirstAdmission` just before merge.)

### Flavor floor: `lastAcceptableFlavorName` (renamed from `minPreferredFlavorName`)

`spec.concurrentAdmissionPolicy.migration.constraints.lastAcceptableFlavorName` (a `ResourceFlavorReference`, optional) names the **lowest-ordered flavor that is still acceptable to migrate to**. Under `TryPreferredFlavors`, when a sibling Variant is already running, the scheduler's `isMigrationAllowed` check ([PR #11125](https://github.com/kubernetes-sigs/kueue/pull/11125)) **blocks** migrating the workload to any flavor ranked *below* (higher index in `resourceGroups[0].flavors`) this floor. With the field unset, migration is unconstrained. With the field set, `isMigrationAllowed` must find the flavor of the target Variant in `resourceGroups[0].flavors`. If the Variant has no flavor annotation, or its flavor is not in that list, it logs "Workload migration failed" and blocks the migration[^pkg-scheduler-scheduler.go-ismigrationallowed]. The ClusterQueue webhook makes sure that `lastAcceptableFlavorName` itself is in the flavor list.

> **Field rename.** This field was originally introduced as `minPreferredFlavorName` and renamed to `lastAcceptableFlavorName` across the codebase in [PR #11317](https://github.com/kubernetes-sigs/kueue/pull/11317) (no remaining references to the old name). Use `lastAcceptableFlavorName`.

A validation webhook rule ([PR #11126](https://github.com/kubernetes-sigs/kueue/pull/11126), `validateConcurrentAdmissionPolicy` in `clusterqueue_webhook.go`) rejects a ClusterQueue whose `lastAcceptableFlavorName` does not name a flavor that actually exists in the ResourceGroup's flavor list. This sits alongside the rule that a ConcurrentAdmission ClusterQueue must have a single ResourceGroup with **at most 32 resource flavors** (raised from 16 in v0.20; see below).

## How it works in the code

Key names (Alpha gate `ConcurrentAdmission`, off by default since v0.18):

| Name | Value | Where |
| :--- | :--- | :--- |
| Parent label | `kueue.x-k8s.io/concurrent-admission-parent: "true"` | The Workload controller sets it (`setConcurrentAdmissionParentLabel`) on a Workload of a ClusterQueue with the policy that is not a Variant. Kueue never copies it from a job. |
| Variant flavor annotation | `kueue.x-k8s.io/workload-allowed-resource-flavors` | Set on each Variant. The `FlavorAssigner` skips every other flavor (`IsFlavorAllowedForVariant`). |
| Variant to Parent link | A controller owner reference of kind `Workload` | `IsVariant` and `GetParentWorkloadUID` read it ([`pkg/workload/concurrentadmission/concurrentadmission.go:44`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/concurrentadmission/concurrentadmission.go#L44)). |
| Preemption gate | `kueue.x-k8s.io/concurrent-admission` | Each Variant starts with this closed gate in `spec.preemptionGates`. |
| `preemptionTimeout` | 5 minutes | The minimum time between two opened preemption gates ([`controller.go:71`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L71)). |
| Events | `CreatedVariant`, `DeletedVariant`, `ActivatedVariant`, `DeactivatedVariant`, `PreemptionUngatedVariant` | Recorded by the controller. |

[^pkg-controller-constants-constants.go]

The Parent never enters the scheduling loop. `ClusterQueue.PushOrUpdate` and `AddFromLocalQueue` do not push a Parent onto the heap, and the scheduler cache does not add a Parent as a Workload that uses quota. Only the Variants compete for quota[^pkg-cache-queue-cluster_queue.go].

`variantReconciler.Reconcile` ([`controller.go:192`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L192)) runs these steps for a Parent:

1. If the ClusterQueue has no policy, it runs `cleanupParentAndVariants` and stops.
2. If the Parent is finished, it runs `syncFinished` on the Variants and stops. If the Parent is being deleted, it stops.
3. `createVariants` ([line 375](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L375)) creates the missing Variants with `generateVariant` ([line 454](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L454)). A Variant copies the spec, labels, annotations and status of the Parent, removes the Parent label, adds the closed preemption gate and sets the flavor annotation.
4. `deleteStaleVariants` deletes the Variants of flavors that the ClusterQueue no longer has, and stale reserved Variants of a queued Parent that changed (pr-18797).
5. `syncVariantEvictionStatus` ([line 492](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L492)): if a Variant has the `Evicted` condition and still has a quota reservation, and the Parent has a quota reservation, it evicts the Parent (`Evicted` reason `VariantEvicted`) and stops the reconcile. When the Parent has no quota reservation, it clears the admission of the Variant.[^pkg-controller-concurrentadmission-controller.go-syncvarianteviction-a3b8]
6. `deactivateVariants` ([line 572](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L572)) and `activateVariants` ([line 642](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L642)) apply the migration mode.
7. `syncAdmissionStatus` ([line 760](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L760)) copies `status.admission`, `Admitted` and the AdmissionChecks of the admitted Variant to the Parent. If no Variant is admitted and the Parent is admitted, it evicts the Parent (`Evicted` reason `ConcurrentAdmission`, message "No variant is running").
8. `selectVariantToOpenPreemptionGate` ([line 912](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/concurrentadmission/controller.go#L912)) examines the admissible Variants in flavor order and skips the Variants with an open gate. It picks the first Variant that needs preemption (it has the `BlockedOnPreemptionGates` condition). It skips a Variant that the scheduler evaluated and that needs no preemption. If it finds a Variant that the scheduler did not evaluate yet (no `QuotaReserved` condition, or reason `PendingEvaluation`), it picks no Variant.[^pkg-controller-concurrentadmission-controller.go-firstcandidate-a3b8] It opens the gate of that Variant only when no gate opened in the last 5 minutes, and only when every more favorable flavor has a Variant that is not being deleted. The reconcile requeues itself after the remaining wait.

History: PR #11872 (fixes #10920) added the `kueue.x-k8s.io/concurrent-admission` preemption gate. Its goal is that at most one Variant issues preemptions at a time. The PR also made the scheduler treat a closed gate of this name as preemption-gated when Concurrent Admission is enabled. Its description says that it backfilled the gate on old Variants. The current code adds the gate only in `generateVariant` (`EnsurePreemptionGateOnSpec`), so a backfill is not confirmed in the code[^pr-11872][^pkg-controller-concurrentadmission-controller.go-gate-354e].

In the scheduler, three places handle Variants ([scheduler-internals: Phase 5](scheduler-internals.md#phase-5-process-each-entry)):

- `skipForAdmittedVariant` skips a Variant when a more favorable sibling is admitted, or when a less favorable sibling is admitted and `isMigrationAllowed` is false.
- `blockPreempt` stops a Variant in `Preempt` mode while its preemption gate is closed (reason `PreemptionGated`).
- Before `admit`, if a less favorable sibling is admitted, `issueMigration` evicts that sibling instead of admitting.

The refill pass of fair sharing stops after it admits a Variant, because the snapshot does not show the admissions of this cycle, and a refill could admit a second Variant of the same Parent.

```mermaid
sequenceDiagram
    participant WC as Workload controller
    participant VC as concurrent-admission-controller
    participant S as Kueue scheduler
    WC->>WC: set Parent label on the new Workload
    VC->>VC: create one Variant per flavor (closed preemption gate)
    S->>S: Variant "spot" fits: admit it
    VC->>VC: copy admission of "spot" to the Parent
    VC->>VC: deactivate Variants below "spot"
    Note over S: later, Variant "reservation" fits
    S->>S: issueMigration: evict "spot" (FlavorMigration)
    VC->>VC: Variant evicted: evict the Parent (VariantEvicted)
    S->>S: next cycle: admit "reservation"
    VC->>VC: copy admission of "reservation" to the Parent
```

## Implementation details (v0.18 hardening)

### Variant scheduling-equivalence hash

Kueue's scheduler skips re-evaluating Workloads whose **scheduling hash** matches one already determined inadmissible in the same cycle (the `SchedulingEquivalenceHashing` optimization — **Beta since v0.17** with the default off, and **default on since v0.18** via [PR #11097](https://github.com/kubernetes-sigs/kueue/pull/11097)[^pkg-features-kube_features.go]; see [feature-gates](feature-gates.md)). Variants of the same Parent share PodSets and most spec fields, so without an extra disambiguator they would all hash to the same value and only the first Variant's NoFit decision would matter — a pessimistic same-flavor result on Variant A would suppress Variant B even though B targets a different ResourceFlavor.

[PR #10910](https://github.com/kubernetes-sigs/kueue/pull/10910) adds the Workload annotation `WorkloadAllowedResourceFlavorAnnotation` (its value in the tree is `kueue.x-k8s.io/workload-allowed-resource-flavors`; the older `allowed-resource-flavor` spelling no longer matches the code). The parser accepts a comma-separated list, but the controller writes one flavor for each Variant into the scheduling-hash computation, so each Variant gets its own bucket and is evaluated independently.

### Indexer for parent → Variant lookup

[PR #10921](https://github.com/kubernetes-sigs/kueue/pull/10921) swaps the ConcurrentAdmission controller's manual scan over Workloads for the existing `OwnerReferenceUID` indexer, so finding all Variants of a given Parent is an O(1) hash lookup. Closes [issue #10904](https://github.com/kubernetes-sigs/kueue/issues/10904).

### Skipping less-favorable Variants while a more-favorable one is running

Without this guard, the scheduler can admit a less-favorable Variant (e.g. `spot`) while a more-favorable Variant (e.g. `reservation`) is already running — typically because the more-favorable Variant's evaluation took longer in the same cycle. [PR #10917](https://github.com/kubernetes-sigs/kueue/pull/10917) makes the scheduler skip admission of a less-favorable Variant when **any** more-favorable Variant of the same Parent is already running; the ConcurrentAdmission controller subsequently deactivates the skipped Variant. Fixes [issue #10913](https://github.com/kubernetes-sigs/kueue/issues/10913).

### Events on Variant lifecycle

The ConcurrentAdmission controller now emits Kubernetes Events on Variant **creation, activation, and deactivation** ([PR #10951](https://github.com/kubernetes-sigs/kueue/pull/10951)), making the migration lifecycle visible via `kubectl describe`. These events are Kubernetes Events, not metrics[^pkg-controller-concurrentadmission-controller.go-a3b8].

### Comma-separated annotation parsing cleanup

[PR #10957](https://github.com/kubernetes-sigs/kueue/pull/10957) consolidates the parsing of comma-separated annotation values used by the controller (e.g. for the allowed-flavor list).

### Preemption.Target wrapping removed

[PR #10954](https://github.com/kubernetes-sigs/kueue/pull/10954) removes a redundant `preemption.Target` wrapping around `workload.Info` in the ConcurrentAdmission scheduler path; no behaviour change but cleaner internal types.

### Flavor count limit raised from 16 to 32 (v0.20)

The ClusterQueue webhook (`clusterqueue_webhook.go`) rejects a ClusterQueue with `concurrentAdmissionPolicy` whose single ResourceGroup lists more than **32** flavors ("cannot have more than 32 resource flavors in the ResourceGroup when ConcurrentAdmissionPolicy is defined"). It was 16; pr-15949 raised it after a user with 14 flavors asked for headroom (issue-15500.md, who intended to race on at most three at a time). Every flavor becomes a Variant Workload that goes through the scheduler, so cost grows with flavors times ClusterQueues; the docs and the API comments on `flavors` (pr-16282) now warn about the performance implications of many flavors, especially with very many ClusterQueues. The gate stays **Alpha** (`ConcurrentAdmission`, since 0.18, off by default).

### Preemption gate must not open on a less favorable Variant (pr-15553, cherry-picked to 0.19 as pr-15639)

`firstCandidateVariant` chooses which Variant may have its preemption gate opened. It must distinguish "scheduler evaluated this Variant and it needs no preemption" from "not evaluated yet". A `WorkloadQuotaReserved` condition with reason `PendingEvaluation` means *not evaluated*; the earlier check only tested for the condition's presence, so after an eviction (`clearWorkloadAdmission` stamps `PendingEvaluation`) or on a Variant's first reconcile the controller could ungate a less favorable Variant and pin the choice for `preemptionTimeout` (5 minutes; `latestOpenGateTime`), while the preferred Variant was locked out. Sibling Variants are created within the same second, so their timestamps tie after RFC3339 truncation and ordering falls back to UID comparison: gate selection has to be right for any arrival order. The `PendingEvaluation` distinction only exists with `UnadmittedWorkloadsObservability` on (default in v0.20); see [unadmitted-workloads-observability](unadmitted-workloads-observability.md). Related event: `PreemptionUngatedVariant`.

### Panic on parent names without a dash (pr-15781, backport pr-15850)

Kueue-generated Workload names always end in `-<hash>`, but a user-created (e.g. prebuilt) parent may have any DNS-subdomain name. `getWorkloadBaseName` sliced at the last `-` unconditionally, so a parent named `wl` panicked (`slice bounds out of range [:-1]`); controller-runtime recovered it, so the reconcile retried forever and the parent never got Variants. It now returns the whole name when there is no `-`.

### Removing a flavor from the ClusterQueue evicts the parent admitted on it (pr-17144)

Current behaviour of `variantReconciler.syncAdmissionStatus` when a flavor is removed from a ClusterQueue with `concurrentAdmissionPolicy`[^pkg-controller-concurrentadmission-controller.go][^pr-17144]:

- `deleteStaleVariants` deletes the Variant of the removed flavor (behaviour since #12501). If that Variant was the admitted one, no admitted Variant is left, and the parent is evicted with `Evicted` reason `ConcurrentAdmission`, message "No variant is running". This is the case reported in issue-15838 (against v0.20.0-rc.1; a reviewer of pr-17144 described the eviction as existing behaviour covered by the integration test "Should evict the parent when the admitted variant's flavor is removed").
- **New branch (pr-17144, fixes the flake issue-16872).** If the scheduler had already admitted **another** Variant (for example `spot`) before the Variant reconciler saw the ClusterQueue update, the controller took the "Parent and Variant admitted" branch, which only syncs `PodsReady`, so the parent stayed admitted on a flavor the ClusterQueue no longer offers. Now, when `admittedVariant != nil`, the parent is admitted, and `hasRemovedAdmissionFlavor(parent, flavorOrder)` finds a `status.admission.podSetAssignments[].flavors` value missing from the ClusterQueue's flavor order, the parent gets `Evicted` reason `ConcurrentAdmission`, message "The admitted flavor is no longer in the ClusterQueue" (V(3) log "Evicted parent because its admitted flavor is no longer in the ClusterQueue"[^pkg-controller-concurrentadmission-controller.go-a3b8]). An existing eviction is preserved while the parent releases quota. The parent can then be re-admitted on a remaining flavor.

Note that this differs from non-ConcurrentAdmission ClusterQueues, where removing a flavor does not evict running Workloads; a maintainer raised this in review. Release note: "ConcurrentAdmission: Fixed a bug where a parent `Workload` could remain admitted on a flavor removed from its `ClusterQueue` when a surviving variant was already admitted..." The fix is in v0.21.0. The backports are in v0.20.3 (pr-17337) and v0.19.10 (pr-17338)[^pr-17144][^pr-17337][^pr-17338][^CHANGELOG-CHANGELOG-0.20.md-a3b8][^CHANGELOG-CHANGELOG-0.19.md-a3b8].

### Preemption gate states are no longer written as `Closed` (pr-17157)

ConcurrentAdmission readers of `status.preemptionGates` (`HasOpenPreemptionGate`, `latestOpenGateTime`) already treat a gate with no recorded state as closed, so the pr-17157 change that stops writing `Closed` states for never-opened gates does not change Variant gating ([multikueue-orchestrated-preemption: Gate states are written only when a gate opens (pr-17157)](multikueue-orchestrated-preemption.md#gate-states-are-written-only-when-a-gate-opens-pr-17157)).

### Policy removed from the ClusterQueue: parents and variants are cleaned up (pr-14954; v0.20.5 / v0.19.12)

`variantReconciler.Reconcile` used to keep treating leftover Parent/Variant Workloads as active after `spec.concurrentAdmissionPolicy` was removed (it had an unimplemented TODO), running `createVariants`/`deleteStaleVariants`/`syncVariantEvictionStatus` against a policy that no longer existed and leaving quota held. When `cq.Spec.ConcurrentAdmissionPolicy == nil`, the reconciler calls `cleanupParentAndVariants`[^pkg-controller-concurrentadmission-controller.go-a3b8][^pr-14954][^CHANGELOG-CHANGELOG-0.20.md]:

1. It runs `syncAdmissionStatus` with the reason `ConcurrentAdmissionDisabled`. If a Variant is admitted and the Parent is not, the admission of the Variant moves to the Parent. Thus the running job is not interrupted.
2. In the same step, if the Parent is admitted and no Variant is admitted, it evicts the Parent (`PatchAdmissionStatus` + `SetEvictedCondition`). The Parent returns to `Pending` as a normal single Workload.
3. It removes `ConcurrentAdmissionParentLabelKey` from the Parent. Thus `IsParent()` is false, and the reconciler stops touching it.
4. It deletes all Variants. It records a `DeletedVariant` event for each deleted Variant.

The reconciler does not deactivate the Variants. It deletes them. PR #14954 already deleted them.

**Known limitation ([issue #21433](https://github.com/kubernetes-sigs/kueue/issues/21433)):** step 3 runs before step 4. `cleanupParentAndVariants` updates the Parent without the label first, and then deletes the Variants in a loop. The loop returns at the first delete error that is not `NotFound`[^pkg-controller-concurrentadmission-controller.go-cleanup-354e]. After that error, the Parent has no label, so `IsParent()` is false and the next reconcile does not clean up the remaining Variants. A Variant that stays can hold quota[^issue-21433]. PR #21447 and PR #21490 propose a fix: delete the Variants before the label is removed.

### Finished or deleting Parents get no new Variants (pr-18086, fixes issue-18079; v0.20.7 / v0.19.14)

Adding a flavor to a ClusterQueue enqueues all its Parents; `Reconcile` created a Variant for each **finished** Parent too and the scheduler could admit it. The workload controller then set `Evicted` on the finished Parent and returned before `syncFinished`, so the Variant never got `Finished`. For a Parent with a `deletionTimestamp`, Variants deleted first were recreated and re-collected by GC. `Reconcile` now returns before `createVariants` for a finished or deleting Parent; for a finished Parent it first runs `syncFinished` on existing Variants. Both checks sit **after** the policy-removed cleanup above, so that cleanup still runs. A finished Parent also skips `deleteStaleVariants`, `deactivateVariants`, `activateVariants` and opening the preemption gate[^pr-18086].

### `generateVariant` must not alias parent metadata (pr-17946, fixes issue-17944; v0.20.5 / v0.19.12)

`generateVariant` assigned the Parent's `Labels`/`Annotations` maps to the Variant and then edited them, so removing `ConcurrentAdmissionParentLabelKey` from a Variant also removed it from the Parent, and setting the allowed-flavor annotation (`workload-allowed-resource-flavors`) on one Variant changed it on the Parent and every sibling built from it. Both maps are now cloned (like `Spec.PreemptionGates` already was). No evidence the mutated Parent was written back to the API server[^pr-17946].

### Migration must not re-evict an already evicted Variant (pr-18222, fixes issue-18093; v0.20.5 / v0.19.12)

`issueMigration` evicted the migration victim on every scheduling cycle even if it was already `Evicted`. Each eviction is a loose SSA apply built from the scheduler snapshot (no `resourceVersion`) that bumps `schedulingStats.evictions`, so the controller's "Parent has no quota, clearing variant admission" write conflicted, and when it landed the next stale-snapshot eviction restored `status.admission` (about 80 times per second); the Parent was never re-admitted and `EvictedDueToFlavorMigration` events and `kueue_evicted_workloads_total` spammed. It now returns before `Evict` when the victim is already evicted, as `IssuePreemptions` does for evicted targets. The entry still gets `RequeueReasonPendingMigration` / "Pending the migration"[^pr-18222].

### `migration.mode` defaults to `TryPreferredFlavors` in the CRD (pr-17012)

The webhook and controller already treated an empty `Mode` as `TryPreferredFlavors`, but the Go field was `+required` without a default, so the CRD rejected `concurrentAdmissionPolicy.migration` without `mode`. `ConcurrentAdmissionMigration.Mode` is now `*ConcurrentAdmissionMigrationMode` with `+kubebuilder:default=TryPreferredFlavors`. ACTION REQUIRED for Go consumers of `apis/kueue/v1beta2`: pass a pointer and handle nil when reading[^pr-17012].

### Admission checks of the admitted Variant are mirrored onto the Parent (pr-17176, v0.21.0; release-0.20 pick pr-20180, v0.20.10)

Admission checks run on Variants, but the job starts from the Parent, which had no checks, so pod set updates (e.g. ProvisioningRequest `consume-provisioning-request` / `provisioning-class-name` annotations, node selectors) never reached the pods (pods unschedulable on DWS pools). `syncAdmissionStatus` now copies the admitted Variant's admission checks onto the Parent in the same patch that gives it its quota reservation and `Admitted`; stale checks from a Variant on another flavor are replaced, and they are reset when the Parent is evicted. The job reconciler reads the Parent's own checks. The workload controller already skips Parents when syncing/evicting on checks, and the **ProvisioningRequest controller now skips Parents** too (the requests belong to Variants; otherwise deleting the ProvisioningRequestConfig would flip the Parent's mirrored check to Pending and create a second request)[^pr-17176].

### Stale reserved Variants are replaced when a queued Parent changes (pr-18797; v0.20 pick pr-20189)

A Variant can reserve quota while an AdmissionCheck is still Pending. If the **queued Parent** (no quota reservation yet) then changes its request, the old reservation used to survive: when the check turned Ready, the old admission was copied to the Parent. Example: a Variant reserved 100m for 1 Pod, the Parent became 3 Pods / 300m, and the Parent was admitted with count 1 and only 100m in its admission and ClusterQueue usage (issue-18794).

- The controller treats a reserved candidate as stale when its `PodSets` or `QueueName` differ from a Parent that has no quota reservation. Comparison is exact equality first, `equality.Semantic` as fallback (equivalent CPU quantity spellings are not stale).
- The stale Variant is **deleted** with UID and `resourceVersion` preconditions (a conflict returns to reconcile, never a forced delete). Existing delete handlers release the reservation from the cache and queues, and the existing watch plus `createVariants` recreate the candidate from the current Parent, so it gets fresh quota and a **fresh** admission check. There is no synchronous barrier between cache cleanup and re-creation, and no new deactivate/reactivate state machine.
- Variants that are being deleted are excluded from activation/promotion (finalizer cleanup for removed flavors is kept), and the admission-transfer entry point (including its ClusterQueue-policy-removal caller) rejects mismatched or deleting candidates. Matching reservations and Parents that already hold quota are untouched; the scope is *queued* Parent mutation only.
- The same PR (and so the 0.20 pick) also: the ProvisioningRequest controller selects requests only when an **owner UID matches the current Workload**, so a request left by a previous same-name Workload is replaced instead of marking the new one Ready; and the controller **defers opening the preemption gate of a lower-preference flavor** while an earlier desired flavor has no non-deleting Variant. In pr-20189 a reviewer noted the second commit was a separate fix folded into the pick[^pr-18797][^pr-20189].

### Pending counts count each Parent once (pr-19075 and cherry-picks; v0.20.7 / v0.19.14)

ClusterQueue `status.pendingWorkloads` / `kueue_pending_workloads` and LocalQueue `status.pendingWorkloads` / `kueue_local_queue_pending_workloads` counted a pending Workload once per Variant. `PendingWorkloads.Pending()` now subtracts the extra Variants; the LocalQueue count also stops counting the Parent after a Kueue restart or eviction.[^pr-19075][^CHANGELOG-CHANGELOG-0.20.md].

### Interaction with AdmissionFairSharing

Each reservation obtained by a more-preferred Variant can settle another entry penalty; deduplication per Workload and LocalQueue is not implemented ([admission-fair-sharing: Accounting anchor: quota reservation, not admission (v0.20, Beta)](admission-fair-sharing.md#accounting-anchor-quota-reservation-not-admission-v020-beta)).

## v0.21 fixes: queue move and `RetainFirstAdmission` (pr-19070, pr-19860)

- **Moving a pending Workload into a ConcurrentAdmission queue (pr-19070; cherry-picks pr-19787 to 0.20, pr-19789 to 0.19).** If a pending Workload was moved to a LocalQueue whose ClusterQueue has `concurrentAdmissionPolicy`, it stayed queued in its previous LocalQueue and ClusterQueue (`pkg/cache/queue/manager.go`). The previous ClusterQueue could admit it and briefly start the Job before Kueue evicted it. The Workload is now removed from the old queue on the move[^pr-19787].
- **`RetainFirstAdmission` must never migrate (pr-19860, fixes issue-19809).** `isMigrationAllowed` in the scheduler checked only `LastAcceptableFlavorName` and never `Migration.Mode`; `RetainFirstAdmission` does not set `LastAcceptableFlavorName`, so migration looked allowed. When a less preferred Variant was admitted first and the scheduler picked up a more preferred sibling before `concurrent-admission-controller` had deactivated it, the scheduler evicted the admitted Variant with `EvictedDueToFlavorMigration` while the controller deactivated the other, and neither stayed admitted. `isMigrationAllowed` now returns false for this mode and the check runs earlier in `processEntry`; the entry stays `notNominated` in `inadmissibleWorkloads`[^pr-19860].
- **Known limitation ([issue #19794](https://github.com/kubernetes-sigs/kueue/issues/19794)):** a `waitForPodsReady` timeout evicts only the parent Workload, so the Job restarts immediately. [PR #20727](https://github.com/kubernetes-sigs/kueue/pull/20727) proposes a fix.

### Pending resources count each Parent once (pr-19114)

The pending Workload counts count each Parent once (see above). Before pr-19114, the pending resources still added the requests of each Variant. For one Job with a 100 CPU request and two flavors, `kueue_pending_workloads` was 1, but `kueue_cluster_queue_resource_pending` was 200 CPU.[^pr-19114]

Now `variantPendingResources` (`pkg/cache/queue/variant_pending_resources.go`) keeps the pending and inflight Variants of each Parent. The Variants copy the spec of their Parent, so the total holds the requests of one Variant for each Parent:[^pkg-cache-queue-variant_pending_resources.go]

- The total holds the requests of the pending Variant that the queue added last. When the queue adds or updates another Variant of the same Parent, its requests replace the old requests. Thus an update of the requests shows in the metric.
- When the last pending Variant of a Parent leaves the queue, the queue subtracts the same requests.
- The queue adds an inflight Variant only when its Parent has no pending Variant and no other inflight Variant.
- Workloads that are not Variants keep the accounting for each Workload. With the `ConcurrentAdmission` gate (Alpha, off) disabled, the queue counts each Workload, as before.

An admitted Parent whose Variants wait for a migration to a better flavor counts one time, as in the pending Workload counts. Issue #18747 discusses whether such a Parent is pending at all.[^pr-19114]

## Known limitation: a re-created ClusterQueue does not reconcile old parents (issue-21083)

`spec.concurrentAdmissionPolicy` of a ClusterQueue is immutable. Thus, to turn off Concurrent Admission or to change the flavors across a re-create, you delete the ClusterQueue and make it again. The `variantReconciler` watches ClusterQueues with an `UpdateFunc` handler only, and the `clusterQueueFlavorsChanged` predicate returns `false` for create events[^pkg-controller-concurrentadmission-controller.go-watch-2d1f]. Thus, the create event of the new ClusterQueue does not enqueue the existing parent Workloads. When the new ClusterQueue has no `concurrentAdmissionPolicy`, `cleanupParentAndVariants` does not run. The `concurrent-admission-parent` label and the Variant Workloads stay until another event reconciles the parent[^issue-21083]. [PR #21084](https://github.com/kubernetes-sigs/kueue/pull/21084) proposed a fix that handles create events.[^pr-21084] The code on main does not have this fix: the predicate still ignores create events[^pkg-controller-concurrentadmission-controller.go-watch-2d1f].

## Related pages

- [admission](admission.md)
- [resource-flavor](resource-flavor.md)
- [cluster-queue](cluster-queue.md)
- [workload](workload.md)
- [admission-check](admission-check.md)
- [provisioning-request](provisioning-request.md)
- [elastic-jobs](elastic-jobs.md)
- [feature-gates](feature-gates.md)

[^keps-8691-concurrent-admission-kep.yaml]: [`keps/8691-concurrent-admission/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8691-concurrent-admission/kep.yaml)
[^keps-8691-concurrent-admission-README.md]: [`keps/8691-concurrent-admission/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/8691-concurrent-admission/README.md)
[^pkg-controller-concurrentadmission-controller.go]: [`pkg/controller/concurrentadmission/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/concurrentadmission/controller.go)
[^apis-kueue-v1beta2-clusterqueue_types.go]: [`apis/kueue/v1beta2/clusterqueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/clusterqueue_types.go)
[^pr-17144]: [PR #17144](https://github.com/kubernetes-sigs/kueue/pull/17144)
[^pr-17337]: [PR #17337](https://github.com/kubernetes-sigs/kueue/pull/17337)
[^pr-17338]: [PR #17338](https://github.com/kubernetes-sigs/kueue/pull/17338)
[^pr-14954]: [PR #14954](https://github.com/kubernetes-sigs/kueue/pull/14954)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-18086]: [PR #18086](https://github.com/kubernetes-sigs/kueue/pull/18086)
[^pr-17946]: [PR #17946](https://github.com/kubernetes-sigs/kueue/pull/17946)
[^pr-18222]: [PR #18222](https://github.com/kubernetes-sigs/kueue/pull/18222)
[^pr-17012]: [PR #17012](https://github.com/kubernetes-sigs/kueue/pull/17012)
[^pr-17176]: [PR #17176](https://github.com/kubernetes-sigs/kueue/pull/17176)
[^pr-18797]: [PR #18797](https://github.com/kubernetes-sigs/kueue/pull/18797)
[^pr-20189]: [PR #20189](https://github.com/kubernetes-sigs/kueue/pull/20189)
[^pr-19075]: [PR #19075](https://github.com/kubernetes-sigs/kueue/pull/19075)
[^pr-19787]: [PR #19787](https://github.com/kubernetes-sigs/kueue/pull/19787)
[^pr-19860]: [PR #19860](https://github.com/kubernetes-sigs/kueue/pull/19860)
[^pkg-scheduler-scheduler.go-findadmittedsibling-4813]: [`findAdmittedSiblingMatching` in `pkg/scheduler/scheduler.go#L1816-L1833`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/scheduler/scheduler.go#L1816-L1833)
[^pkg-controller-core-workload_controller.go-syncadmitted-4813]: [`syncAdmittedCondition` in `pkg/controller/core/workload_controller.go#L837-L873`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/core/workload_controller.go#L837-L873)
[^pkg-controller-concurrentadmission-controller.go-deactivate-4813]: [`deactivateVariants` in `pkg/controller/concurrentadmission/controller.go#L572-L640`](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/concurrentadmission/controller.go#L572-L640)
[^pr-11872]: [PR #11872](https://github.com/kubernetes-sigs/kueue/pull/11872)
[^pkg-controller-concurrentadmission-controller.go-cleanup-354e]: [`cleanupParentAndVariants` in `pkg/controller/concurrentadmission/controller.go#L290-L323`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/concurrentadmission/controller.go#L290-L323)
[^issue-21433]: [issue #21433](https://github.com/kubernetes-sigs/kueue/issues/21433)
[^pkg-controller-concurrentadmission-controller.go-gate-354e]: [`pkg/controller/concurrentadmission/controller.go#L464-L465`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/concurrentadmission/controller.go#L464-L465)
[^pkg-controller-constants-constants.go]: [`pkg/controller/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go)
[^pkg-cache-queue-cluster_queue.go]: [`pkg/cache/queue/cluster_queue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/cluster_queue.go)
[^pr-19114]: [PR #19114](https://github.com/kubernetes-sigs/kueue/pull/19114)
[^pkg-cache-queue-variant_pending_resources.go]: [`pkg/cache/queue/variant_pending_resources.go#L34`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/queue/variant_pending_resources.go#L34)
[^issue-21083]: [Issue #21083](https://github.com/kubernetes-sigs/kueue/issues/21083)
[^pr-21084]: [PR #21084](https://github.com/kubernetes-sigs/kueue/pull/21084)
[^pkg-controller-concurrentadmission-controller.go-watch-2d1f]: [`pkg/controller/concurrentadmission/controller.go#L123-L158`](https://github.com/kubernetes-sigs/kueue/blob/2d1f9f681f8c8a7885b485c7655e7d7224f7beca/pkg/controller/concurrentadmission/controller.go#L123-L158)
[^pkg-scheduler-scheduler.go-ismigrationallowed]: [`pkg/scheduler/scheduler.go#L1828-L1868`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/scheduler/scheduler.go#L1828-L1868)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go#L1368-L1371`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1368-L1371)
[^pkg-controller-concurrentadmission-controller.go-a3b8]: [`pkg/controller/concurrentadmission/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L282-L323)
[^pkg-controller-concurrentadmission-controller.go-generatevariant-a3b8]: [`generateVariant` in `pkg/controller/concurrentadmission/controller.go#L454-L469`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L454-L469)
[^pkg-controller-concurrentadmission-controller.go-syncvarianteviction-a3b8]: [`syncVariantEvictionStatus` in `pkg/controller/concurrentadmission/controller.go#L492-L526`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L492-L526)
[^pkg-controller-concurrentadmission-controller.go-firstcandidate-a3b8]: [`firstCandidateVariant` in `pkg/controller/concurrentadmission/controller.go#L949-L971`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/concurrentadmission/controller.go#L949-L971)
[^CHANGELOG-CHANGELOG-0.20.md-a3b8]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md-a3b8]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/CHANGELOG/CHANGELOG-0.19.md)
