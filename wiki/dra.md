---
type: Feature
title: Dynamic Resource Allocation (DRA)
description: "Kueue's beta integration (`KueueDRAIntegration`, on by default since v0.18) with Kubernetes Dynamic Resource Allocation (DRA) enables quota management, borrowing, and preemption for workloads that request devices via ResourceClaimTemplates or extended resources backed by DRA DeviceClasses."
tags: [advanced-scheduling]
sources:
  - id: pr-19988
    resource: https://github.com/kubernetes-sigs/kueue/pull/19988
  - id: pr-19989
    resource: https://github.com/kubernetes-sigs/kueue/pull/19989
  - id: keps-2941-DRA-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/2941-DRA/README.md
  - id: keps-2941-DRA-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/2941-DRA/kep.yaml
  - id: pkg-dra-claims.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/claims.go
  - id: pkg-dra-extended_resources.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/extended_resources.go
  - id: pr-14951
    resource: https://github.com/kubernetes-sigs/kueue/pull/14951
  - id: issue-14964
    resource: https://github.com/kubernetes-sigs/kueue/issues/14964
  - id: pr-14200
    resource: https://github.com/kubernetes-sigs/kueue/pull/14200
  - id: pr-14367
    resource: https://github.com/kubernetes-sigs/kueue/pull/14367
  - id: pr-15577
    resource: https://github.com/kubernetes-sigs/kueue/pull/15577
  - id: pr-15888
    resource: https://github.com/kubernetes-sigs/kueue/pull/15888
  - id: pr-15961
    resource: https://github.com/kubernetes-sigs/kueue/pull/15961
  - id: pr-15983
    resource: https://github.com/kubernetes-sigs/kueue/pull/15983
  - id: pr-16081
    resource: https://github.com/kubernetes-sigs/kueue/pull/16081
  - id: pr-16098
    resource: https://github.com/kubernetes-sigs/kueue/pull/16098
  - id: pr-16169
    resource: https://github.com/kubernetes-sigs/kueue/pull/16169
  - id: pr-16317
    resource: https://github.com/kubernetes-sigs/kueue/pull/16317
  - id: issue-14393
    resource: https://github.com/kubernetes-sigs/kueue/issues/14393
  - id: issue-15769
    resource: https://github.com/kubernetes-sigs/kueue/issues/15769
  - id: pr-13642
    resource: https://github.com/kubernetes-sigs/kueue/pull/13642
  - id: pr-16469
    resource: https://github.com/kubernetes-sigs/kueue/pull/16469
  - id: issue-13599
    resource: https://github.com/kubernetes-sigs/kueue/issues/13599
  - id: issue-14035
    resource: https://github.com/kubernetes-sigs/kueue/issues/14035
  - id: pr-16625
    resource: https://github.com/kubernetes-sigs/kueue/pull/16625
  - id: pr-16652
    resource: https://github.com/kubernetes-sigs/kueue/pull/16652
  - id: pr-17141
    resource: https://github.com/kubernetes-sigs/kueue/pull/17141
  - id: pr-17434
    resource: https://github.com/kubernetes-sigs/kueue/pull/17434
  - id: pr-14562
    resource: https://github.com/kubernetes-sigs/kueue/pull/14562
  - id: pr-17208
    resource: https://github.com/kubernetes-sigs/kueue/pull/17208
  - id: pr-17211
    resource: https://github.com/kubernetes-sigs/kueue/pull/17211
  - id: issue-14535
    resource: https://github.com/kubernetes-sigs/kueue/issues/14535
  - id: pr-17093
    resource: https://github.com/kubernetes-sigs/kueue/pull/17093
  - id: pr-17294
    resource: https://github.com/kubernetes-sigs/kueue/pull/17294
  - id: pr-17445
    resource: https://github.com/kubernetes-sigs/kueue/pull/17445
  - id: pr-17447
    resource: https://github.com/kubernetes-sigs/kueue/pull/17447
  - id: pr-17314
    resource: https://github.com/kubernetes-sigs/kueue/pull/17314
  - id: pr-17368
    resource: https://github.com/kubernetes-sigs/kueue/pull/17368
  - id: pr-17424
    resource: https://github.com/kubernetes-sigs/kueue/pull/17424
  - id: pr-17443
    resource: https://github.com/kubernetes-sigs/kueue/pull/17443
  - id: pr-17444
    resource: https://github.com/kubernetes-sigs/kueue/pull/17444
  - id: issue-17422
    resource: https://github.com/kubernetes-sigs/kueue/issues/17422
  - id: issue-14372
    resource: https://github.com/kubernetes-sigs/kueue/issues/14372
  - id: pr-17649
    resource: https://github.com/kubernetes-sigs/kueue/pull/17649
  - id: pr-17706
    resource: https://github.com/kubernetes-sigs/kueue/pull/17706
  - id: pr-17751
    resource: https://github.com/kubernetes-sigs/kueue/pull/17751
  - id: issue-14573
    resource: https://github.com/kubernetes-sigs/kueue/issues/14573
  - id: pr-17803
    resource: https://github.com/kubernetes-sigs/kueue/pull/17803
  - id: pr-17864
    resource: https://github.com/kubernetes-sigs/kueue/pull/17864
  - id: pr-17867
    resource: https://github.com/kubernetes-sigs/kueue/pull/17867
  - id: pr-16857
    resource: https://github.com/kubernetes-sigs/kueue/pull/16857
  - id: issue-16855
    resource: https://github.com/kubernetes-sigs/kueue/issues/16855
  - id: pkg-dra-counters.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/counters.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.19.md
  - id: pkg-cache-queue-manager.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-cache-scheduler-dra
    resource: https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/dra
  - id: pkg-cache-scheduler-tas_dra.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_dra.go
  - id: issue-17705
    resource: https://github.com/kubernetes-sigs/kueue/issues/17705
  - id: issue-17769
    resource: https://github.com/kubernetes-sigs/kueue/issues/17769
  - id: issue-18171
    resource: https://github.com/kubernetes-sigs/kueue/issues/18171
  - id: pr-17916
    resource: https://github.com/kubernetes-sigs/kueue/pull/17916
  - id: pr-18133
    resource: https://github.com/kubernetes-sigs/kueue/pull/18133
  - id: pr-18632
    resource: https://github.com/kubernetes-sigs/kueue/pull/18632
  - id: pr-18749
    resource: https://github.com/kubernetes-sigs/kueue/pull/18749
  - id: pr-18809
    resource: https://github.com/kubernetes-sigs/kueue/pull/18809
  - id: pr-19620
    resource: https://github.com/kubernetes-sigs/kueue/pull/19620
  - id: pr-19634
    resource: https://github.com/kubernetes-sigs/kueue/pull/19634
  - id: pkg-dra-extended_resource_cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/extended_resource_cache.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.18.md
  - id: pr-17090
    resource: https://github.com/kubernetes-sigs/kueue/pull/17090
  - id: pr-19172
    resource: https://github.com/kubernetes-sigs/kueue/pull/19172
  - id: pr-19169
    resource: https://github.com/kubernetes-sigs/kueue/pull/19169
  - id: pr-19296
    resource: https://github.com/kubernetes-sigs/kueue/pull/19296
  - id: pr-19158
    resource: https://github.com/kubernetes-sigs/kueue/pull/19158
  - id: issue-19161
    resource: https://github.com/kubernetes-sigs/kueue/issues/19161
  - id: issue-18996
    resource: https://github.com/kubernetes-sigs/kueue/issues/18996
  - id: pr-19695
    resource: https://github.com/kubernetes-sigs/kueue/pull/19695
  - id: pr-19702
    resource: https://github.com/kubernetes-sigs/kueue/pull/19702
  - id: pr-19703
    resource: https://github.com/kubernetes-sigs/kueue/pull/19703
  - id: pr-19710
    resource: https://github.com/kubernetes-sigs/kueue/pull/19710
  - id: pr-19729
    resource: https://github.com/kubernetes-sigs/kueue/pull/19729
  - id: pr-19829
    resource: https://github.com/kubernetes-sigs/kueue/pull/19829
  - id: issue-19728
    resource: https://github.com/kubernetes-sigs/kueue/issues/19728
  - id: pr-20632
    resource: https://github.com/kubernetes-sigs/kueue/pull/20632
  - id: pr-20635
    resource: https://github.com/kubernetes-sigs/kueue/pull/20635
  - id: pr-17636
    resource: https://github.com/kubernetes-sigs/kueue/pull/17636
  - id: apis-config-v1beta2-configuration_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go
  - id: pkg-controller-core-indexer-indexer.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/indexer/indexer.go
  - id: issue-20866
    resource: https://github.com/kubernetes-sigs/kueue/issues/20866
  - id: issue-17583
    resource: https://github.com/kubernetes-sigs/kueue/issues/17583
  - id: pkg-controller-core-resourceslice_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/resourceslice_controller.go
  - id: pkg-cache-scheduler-cache.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/cache.go
  - id: issue-14206
    resource: https://github.com/kubernetes-sigs/kueue/issues/14206
  - id: pkg-dra-claims.go-68f4
    resource: https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/dra/claims.go
  - id: issue-21042
    resource: https://github.com/kubernetes-sigs/kueue/issues/21042
  - id: pkg-cache-scheduler-tas_non_tas_pod_cache.go-owns
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_non_tas_pod_cache.go#L497
  - id: issue-21091
    resource: https://github.com/kubernetes-sigs/kueue/issues/21091
  - id: pkg-controller-core-workload_controller.go-handledra-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/workload_controller.go#L156-L200
  - id: site-data-featuregates-removed_feature_list.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/data/featuregates/removed_feature_list.yaml#L126-L145
  - id: pkg-controller-core-workload_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L2686-L2820
  - id: pr-14822
    resource: https://github.com/kubernetes-sigs/kueue/pull/14822
  - id: pkg-dra-extended_resources.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/dra/extended_resources.go#L44-L73
  - id: pkg-workload-effective_resources.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/effective_resources.go#L201-L206
  - id: pkg-dra-pools.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/dra/pools.go#L47-L148
  - id: pkg-cache-queue-manager.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go#L900-L926
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: pr-17642
    resource: https://github.com/kubernetes-sigs/kueue/pull/17642
  - id: pr-20443
    resource: https://github.com/kubernetes-sigs/kueue/pull/20443
  - id: issue-21472
    resource: https://github.com/kubernetes-sigs/kueue/issues/21472
  - id: issue-19215
    resource: https://github.com/kubernetes-sigs/kueue/issues/19215
  - id: pkg-config-validation.go-sources-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/config/validation.go#L745-L835
  - id: pkg-dra-capacity.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/dra/capacity.go#L189-L251
  - id: pkg-controller-core-workload_controller.go-handlers-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L2625-L2750
  - id: issue-18780
    resource: https://github.com/kubernetes-sigs/kueue/issues/18780
  - id: issue-21197
    resource: https://github.com/kubernetes-sigs/kueue/issues/21197
  - id: pkg-dra-capacity.go-processcap-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/dra/capacity.go#L137-L187
  - id: pkg-config-validation.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/config/validation.go#L632-L637
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Dynamic Resource Allocation (DRA)

Kueue charges quota for devices that Pods request through Kubernetes Dynamic Resource Allocation (DRA). The base gate `KueueDRAIntegration` is Beta and on by default since v0.18. Some sub-features are still alpha (see *Feature gates*).[^pkg-features-kube_features.go]

History: in v0.17 the gates were alpha and off, with the names `DynamicResourceAllocation` and `DRAExtendedResources`. Kueue renamed them in v0.18 to avoid a collision with the upstream Kubernetes `DynamicResourceAllocation` gate. The old names were deprecated in v0.18 only. They are removed on main: `pkg/features/kube_features.go` does not register them, and the site lists them as removed features.[^site-data-featuregates-removed_feature_list.yaml] See [feature-gates](feature-gates.md).

## What is DRA?

Dynamic Resource Allocation (DRA) is Kubernetes' evolution of the extended-resource model for managing devices such as GPUs, FPGAs, and network cards. Instead of opaque integer counts (`nvidia.com/gpu: 1`), DRA uses structured `ResourceClaim` and `ResourceClaimTemplate` objects that let drivers express richer allocation semantics — partitioning, time-slicing, sharing across pods — that the old extended-resource model could not represent.[^keps-2941-DRA-README.md]

## Two integration paths

**Path separation (pr-19989, docs only).** The old warning that one `DeviceClass` used on both paths "may result in incorrect quota accounting" was stale: the KEP moved from one quota per path to one logical device count. Container extended-resource requests for a `DeviceClass` with a `deviceClassMappings` entry are charged on purpose to the mapping's logical name, to unify quota with the ResourceClaimTemplate path (`pkg/dra/extended_resources.go`). If the mapping uses `counter` or `capacity` sources, Kueue **rejects** the extended-resource requests for that DeviceClass and marks the Workload inadmissible (workload controller). Pod overhead and transformation outputs under the extended resource name are still charged to that name; transformations naming a DRA-backed extended resource remain an open issue (#14160)[^pr-19989].

Kueue's DRA support (KEP-2941, beta since v0.18) handles two distinct request styles:

### Path 1 — ResourceClaimTemplates

The Pod spec refers to a `ResourceClaimTemplate`. The ResourceClaim controller of Kubernetes creates one `ResourceClaim` from the template for each Pod. Kueue reads the template, counts devices per `DeviceClass`, maps them to logical resource names through `deviceClassMappings` in the Kueue Configuration, and checks quota against those logical names.[^keps-2941-DRA-README.md][^pkg-dra-claims.go]

```yaml
# Pod references a ResourceClaimTemplate
resourceClaims:
- name: gpu
  resourceClaimTemplateName: single-gpu
```

A Pod that refers to an existing `ResourceClaim` (`resourceClaimName`) is not supported. The workload controller sets `QuotaReserved=False` with reason `Misconfigured` (or `Inadmissible` without `UnadmittedWorkloadsObservability`) and the message `KueueDRAIntegration feature does not support use of resource claims`.[^pkg-controller-core-workload_controller.go]

### Path 2 — Extended resources backed by DRA

Pods use the usual `resources.requests: {example.com/gpu: 1}` syntax. If a `DeviceClass` sets `spec.extendedResourceName`, kube-scheduler creates the `ResourceClaims` for such requests. This path needs the Kubernetes `DRAExtendedResource` feature gate. The KEP says that this gate is stable in Kubernetes 1.37.[^keps-2941-DRA-README.md] `resolveQuotaKey` selects the quota key:[^pkg-dra-extended_resources.go]

- If no DeviceClass backs the name, the request is an ordinary extended resource. DRA processing does not change it.
- If the selected DeviceClass is in `excludeDeviceClassNames`, Kueue does not charge the request.
- If the selected DeviceClass has a `deviceClassMappings` entry, Kueue charges the logical name of the mapping. If that mapping has `counter` or `capacity` sources, Kueue rejects the request.
- In all other cases, Kueue charges the extended resource name itself. No `deviceClassMappings` entry is necessary.

If two or more DeviceClasses declare the same `extendedResourceName`, `selectedDeviceClass` picks the class that kube-scheduler uses: the class created last, and for equal creation times the first name in lexical order.[^pkg-dra-extended_resources.go]

**Implicit name `deviceclass.resource.kubernetes.io/<class>`**[^pr-17141] (backport [PR #17434](https://github.com/kubernetes-sigs/kueue/pull/17434)/0.20, shipped in **v0.20.3** per CHANGELOG-0.20.md; no 0.19 backport). Every DeviceClass can also be requested by this implicit extended resource name, whether or not it sets `spec.extendedResourceName`, and KEP-2941 says Kueue supports both. But the workload controller's DeviceClass handler registered only `spec.extendedResourceName` in the DRA-backed resource cache (`dra.ExtendedResourceCache`). A Pod requesting the implicit name was therefore treated as an ordinary extended resource: it never reached `ResolveDeviceClass` (which already handled the name), was not charged to the `deviceClassMappings` logical resource, and could stay pending. Now the handler adds and removes `resourcev1.ResourceDeviceClassPrefix + dc.Name` on DeviceClass create and delete, and requeues pending Workloads that request either name. Update leaves the implicit name alone, because a DeviceClass name cannot change. Because every DeviceClass now writes to the cache, `ExtendedResourceCache.Add`/`Remove` are no-ops on a nil cache, which means DRA extended resources are not configured, the same as `NeedsDRAReconcile` already assumed[^pkg-controller-core-workload_controller.go][^pkg-dra-extended_resource_cache.go].

## Feature gates

The stages at the fixed commit, from `pkg/features/kube_features.go`:[^pkg-features-kube_features.go]

| Gate | Stage and default | Depends on | Purpose |
|---|---|---|---|
| `KueueDRAIntegration` (was `DynamicResourceAllocation`) | Beta, on (v0.18) | none | ResourceClaimTemplate quota through `deviceClassMappings`. |
| `KueueDRAIntegrationExtendedResource` (was `DRAExtendedResources`) | Alpha, off (v0.18); Beta, on (v0.19) | `KueueDRAIntegration` | The extended-resource path. |
| `KueueDRAIntegrationPartitionableDevices` | Alpha, off (v0.18); Beta, on (v0.19) | `KueueDRAIntegration` | Counter-based quota (`counter` sources, `consumesCounters`, for example MIG). |
| `KueueDRAIntegrationConsumableCapacity` | Alpha, off (v0.19); Beta, on (v0.21) | `KueueDRAIntegration` | Capacity-based quota (`capacity` sources, KEP-5075 consumable capacity). |
| `KueueDRAIntegrationPrioritizedList` | Alpha, off (v0.20); Beta, on (v0.21) | `KueueDRAIntegration` | `firstAvailable` requests (see *Prioritized lists*). Also needs the Kubernetes `DRAPrioritizedList` gate. |
| `KueueDRARejectWorkloadsWhenDRADisabled` | Beta, on (v0.18) | none | Marks DRA Workloads inadmissible when `KueueDRAIntegration` is off. |
| `KueueDRADeviceFeasibility` | Alpha, off (v0.20) | `KueueDRAIntegration`, `TopologyAwareScheduling`, `TASNodeFeasibilityForAllLevels` | The per-node device check in TAS. |
| `KueueDRAIntegrationDeviceTaints` | Alpha, off (v0.20) | `KueueDRADeviceFeasibility` | Device taints in the per-node check. |
| `KueueDRAExcludeDeviceClasses` | Alpha, off (v0.21) | `KueueDRAIntegration` | `excludeDeviceClassNames`. |
| `ReservedResourceNameValidation` | Beta, on (v0.20) | none | See *The reserved `pods` resource name*. |

`KueueDRAIntegrationConsumableCapacity` became Beta in PR #17636. Its release note has an ACTION REQUIRED: if you disable `KueueDRAIntegration`, also disable `KueueDRAIntegrationConsumableCapacity`, or kueue-controller-manager does not start.[^pr-17636] The same rule applies to `KueueDRAIntegrationPrioritizedList` (pr-19158).

## Code map

Quota charge (package `pkg/dra`, called by the workload controller):

| Code | Role |
| :--- | :--- |
| [`WorkloadReconciler.reconcileDRA`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L725) | Entry point for a pending Workload. Rejects DRA Workloads when the gate is off, else calls `handleDRA` if `needsDRAReconcile` is true. |
| [`NeedsDRAReconcile`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/extended_resources.go#L44) | True if the Workload has resource claims, or a non-zero request for a DRA-backed extended resource. False for a Workload on hold. |
| [`WorkloadReconciler.handleDRA`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L156) | Runs the four charge paths in order and merges the results. |
| [`GetResourceRequestsForResourceClaimTemplates`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/claims.go#L289) | Path 1. For each PodSet and template: `chargesForClaimSpec`, then the DeviceClass check and the CEL device check. |
| [`chargesForClaimSpec`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/claims.go#L81) | Classifies each request: `ExactCount`, `firstAvailable`, `All`, AdminAccess, excluded, counter or capacity class. |
| [`validateCELSelectorsAgainstDevices`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/claims.go#L575) | Counts matching devices in eligible ResourceSlice pools, with the search in `cel_device_matcher.go`. |
| [`ResolveExtendedResourceQuota`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/extended_resources.go#L268) | Path 2. Aggregates container requests per name, then maps each name with `resolveQuotaKey`. |
| [`GetCounterResourcesForWorkload`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/counters.go#L37) | Counter-based charge for partitionable devices. |
| [`DetermineCapacityResourcesForWorkload`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/capacity.go#L40) | Capacity-based charge, with rounding to the request policy of the device. |
| [`eligibleSlices`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/pools.go#L47) | The shared pool filter: complete, valid pools at the highest generation. |
| [`ResourceMapper`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/mapper.go#L48) | `deviceClassMappings` and `excludeDeviceClassNames` from the Configuration. |
| [`ResourceSliceCache`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/dra/resourceslice_cache.go#L36) | Lists ResourceSlices once per reconcile, by driver or all. |
| [`ExtendedResourceCache`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/dra/extended_resource_cache.go#L30) | The extended resource names that a DeviceClass backs. |

The per-node device check for TAS is in `pkg/cache/scheduler/dra` (`Checker`, allocator, taints) and `pkg/cache/scheduler/tas_dra.go` (see *Per-node device feasibility*).[^pkg-cache-scheduler-dra]

## Startup safety: DeviceClass index is conditional

The manager registers a field index over `DeviceClass` objects for DRA accounting. If the cluster does not expose the DRA **v1** APIs, that index registration would fail and crash `kueue-controller-manager` at startup. [PR #11405](https://github.com/kubernetes-sigs/kueue/pull/11405) makes the registration conditional — the DeviceClass index is **skipped** (disabled) when the DRA v1 API is unavailable, so the manager starts cleanly on clusters without DRA (release note: "DRA: Disable the DeviceClass indexing when DRA v1 APIs are not available"). The cherry-pick to release-0.17 was deliberately skipped due to conflicts (DRA is alpha on 0.17). **Invariant**: DRA-dependent indexers/controllers must be wired conditionally on API discovery.

At the fixed commit, the `spec.extendedResourceName` index on DeviceClass exists only with `KueueDRAIntegrationExtendedResource`, and a "no match" error is ignored.[^pkg-controller-core-indexer-indexer.go] The workload controller adds the DeviceClass and ResourceClaimTemplate watches only when the REST mapper knows the DeviceClass kind.[^pkg-controller-core-workload_controller.go]

## Scheduling-equivalence hash and DRA

DRA preprocessing rewrites a device-class resource (e.g. `example.com/gpu`) into its `deviceClassMappings`-mapped logical resource (e.g. `gpu`) in the Workload's `TotalRequests` **without** mutating the pod spec. Because the `SchedulingEquivalenceHashing` optimization originally hashed only the PodSet *spec* shape, two DRA Workloads with different effective device requests could hash identically and wrongly share an equivalence-cache result. [PR #11399](https://github.com/kubernetes-sigs/kueue/pull/11399) folds each PodSet's effective `TotalRequests.Requests` into `computeSchedulingHash`. See [scheduler-internals](scheduler-internals.md) / [feature-gates](feature-gates.md).

## Configuration: deviceClassMappings

Cluster admins map DeviceClass names to logical quota resource names in the Kueue `Configuration` ConfigMap:

```yaml
resources:
  deviceClassMappings:
  - name: whole-gpus
    deviceClassNames:
    - gpu.example.com
  - name: shared-gpus
    deviceClassNames:
    - ts-shard-gpus.example.com
    - sp-shared-gpus.example.com
```

The logical names (`whole-gpus`, `shared-gpus`) are then used as `coveredResources` in a [cluster-queue](cluster-queue.md). Each DeviceClass may appear in at most one mapping entry — duplicate entries are rejected at configuration load time.[^keps-2941-DRA-README.md]

The fields of the DRA configuration at the fixed commit:[^apis-config-v1beta2-configuration_types.go]

| Field | Meaning |
| :--- | :--- |
| `resources.deviceClassMappings[].name` | The logical resource name in ClusterQueue quota. It must not be `pods` (see *The reserved `pods` resource name*). |
| `resources.deviceClassMappings[].deviceClassNames` | The DeviceClasses that this name represents. |
| `resources.deviceClassMappings[].sources[].counter` | `name`, `driver`, `deviceSelector`. Charges a counter from `consumesCounters` of the matching devices. Needs `KueueDRAIntegrationPartitionableDevices`. |
| `resources.deviceClassMappings[].sources[].capacity` | `name`, `driver`, `deviceSelector`. Charges a capacity dimension of devices that allow more than one allocation. Needs `KueueDRAIntegrationConsumableCapacity`. |
| `resources.excludeDeviceClassNames` | DeviceClasses that Kueue does not charge. A listed class must not be in `deviceClassMappings`. Needs `KueueDRAExcludeDeviceClasses`. |

Each `sources[]` entry sets exactly one of `counter` and `capacity`. Kueue compiles the `deviceSelector` CEL expression when it loads the Configuration.

`validateDeviceClassName` checks each entry of `deviceClassMappings[].deviceClassNames` and of `excludeDeviceClassNames` as a DNS-1123 subdomain (`IsDNS1123Subdomain`), the naming rule of a DeviceClass object.[^pkg-config-validation.go-354e] Before [PR #18990](https://github.com/kubernetes-sigs/kueue/pull/18990), both lists used label-key validation. That rejected valid DeviceClass names longer than 63 characters, for example 60 `a` characters plus `.example.com`, and the controller manager did not start with such a Configuration.[^issue-18780]

### Qualified-name validation: more than one slash is now rejected

`validateQualifiedName` (`pkg/config/validation.go`) — a port of upstream Kubernetes' DRA resource validation, and today reached only from `DeviceClassMapping.Sources[].Capacity.Name` — switched on the number of `/`-separated parts and handled **only** `len(parts) == 1` and `len(parts) == 2`. A name with two or more slashes (`a/b/c`) matched neither case, so `allErrs` stayed empty and the value was **silently accepted**, producing a mapping that could never match any device. [PR #14951](https://github.com/kubernetes-sigs/kueue/pull/14951) (fixes [issue #14846](https://github.com/kubernetes-sigs/kueue/issues/14846), cherry-picked to release-0.19 as [PR #14953](https://github.com/kubernetes-sigs/kueue/pull/14953)) adds a `default:` case emitting `field.Invalid`. **Correction to an earlier reading in this wiki**: [issue #14846](https://github.com/kubernetes-sigs/kueue/issues/14846) was previously logged as closed-not-a-bug on the assumption the `IsLabelKey` refactor already covered it; the merged fix and its release note ("Fixed config validation silently accepting capacity names with more than one slash, which produced a mapping that never matched any device") show the gap was real.

Note the ratcheting argument that made failing fast acceptable here: this field lives in Kueue's own `Configuration` file, re-validated from scratch on every controller-manager start, not in a persisted CRD — so there are no existing non-compliant stored objects to grandfather in. Contrast [feature-gates](feature-gates.md)' `ReservedResourceNameValidation`, where the same *kind* of tightening did need an escape hatch because config-validation failure calls `os.Exit`. The equivalent gap in `k8s.io/apimachinery`'s declarative-validation helper (`resourcesQualifiedName` in `strfmt.go`) was deliberately left to be fixed upstream.

## Workload processing flow

1. A job with a `ResourceClaimTemplate` reference, or with a DRA-backed extended resource, is created.
2. The job reconciler creates a [workload](workload.md) for the job.
3. For a pending Workload, `reconcileDRA` calls `handleDRA` when `NeedsDRAReconcile` is true.[^pkg-controller-core-workload_controller.go]
4. `handleDRA` runs these paths in order and merges the charges per PodSet. The first path that returns errors stops the flow and marks the Workload inadmissible (`DRAResourcesUnresolved`, or `Inadmissible` without `UnadmittedWorkloadsObservability`):
   1. ResourceClaimTemplates (`GetResourceRequestsForResourceClaimTemplates`).
   2. Extended resources, with `KueueDRAIntegrationExtendedResource` (`ResolveExtendedResourceQuota`).
   3. Counters, with `KueueDRAIntegrationPartitionableDevices` and the ResourceSlice API (`GetCounterResourcesForWorkload`).
   4. Capacity, with `KueueDRAIntegrationConsumableCapacity` and the ResourceSlice API (`DetermineCapacityResourcesForWorkload`).
5. On success, `handleDRA` sets `Requeued=True` with reason `DRAResourcesResolved` if an earlier DRA failure set `Requeued=False`. Then the controller queues the Workload with `WithPreprocessedDRAResources`. The charges go into the in-memory `TotalRequests`; the spec does not change.[^pkg-controller-core-workload_controller.go][^pkg-workload-workload.go]
6. [admission](admission.md) checks the charges against ClusterQueue quota as for any other resource.
7. After admission, Kueue starts the job. The Pods are created, and the Kubernetes ResourceClaim controller creates their `ResourceClaim` objects. kube-scheduler allocates the devices.

## Limits

- **ResourceClaims not supported** — only `ResourceClaimTemplates`. Pods with direct `ResourceClaim` references result in an inadmissible workload.[^keps-2941-DRA-README.md][^pkg-controller-core-workload_controller.go]
- **No Topology-Aware Scheduling** — this alpha limit is superseded for feasibility: `KueueDRADeviceFeasibility` runs inside the TAS placement path.[^keps-2941-DRA-README.md]
- ~~**No CEL selectors**~~ / ~~**No AdminAccess or device constraints**~~ — **Correction (2026-10-21)**: these two bullets are outdated. In the snapshot code (`pkg/dra/claims.go` at kueue@8922c563e), CEL selectors are compiled (`validateCELSelectors`) and checked against devices (`validateCELSelectorsAgainstDevices`). The CHANGELOG dates CEL support to v0.18.0 (#9742) and acceptance of `devices.constraints` / device config to v0.19 (#12451). `adminAccess: true` has been accepted with zero charge since v0.20.0 (pr-13642.md), and `firstAvailable` is supported behind `KueueDRAIntegrationPrioritizedList` (see *Prioritized lists* below). The earlier text cited the same file at an older revision[^pkg-dra-claims.go][^CHANGELOG-CHANGELOG-0.18.md][^CHANGELOG-CHANGELOG-0.19.md][^pr-13642].
- **Docs correction (pr-19988, 2026-11-30).** The concept page still listed device `constraints`, `config` and `adminAccess: true` as unsupported. `constraints` and `config` have been accepted since v0.19.0 (#12451) and are charged like any other claim: the quota check does not read constraints, and the TAS device check passes the whole claim spec to the kube-scheduler allocator (`pkg/cache/scheduler/dra/claims.go`). `adminAccess: true` requests are skipped ahead of the `allocationMode: All` check since v0.20.0 (#13642), in the counter and capacity paths too, so the exceptions to "`All` is not supported" also include `adminAccess` requests. Kueue still checks CEL selectors of an `adminAccess` request (a MultiKueue manager skips that check)[^pr-19988].
- **Capacity sources for two drivers in one mapping (known limitation).** `processCapacityCharge` walks all `capacity` sources of the mapping for each request. For each source it matches devices of that source's driver, fails when fewer devices match than `count`, and adds the charge to the quota resource.[^pkg-dra-capacity.go-processcap-354e] Thus, with sources for `driver-a` and `driver-b` in one mapping, a request that reaches only one driver fails with `insufficient matching devices for capacity driver: 0 device(s) match but 1 requested`. A request that reaches both drivers is charged two times (`921600` becomes `1843200`). The `firstAvailable` path (`servableCapacityCharge`) has the same problem.[^issue-21197]
- **AllocationMode=All not supported** — `chargesForClaimSpec` rejects it with `AllocationMode 'All' is not supported`. Two exceptions: an `adminAccess` request, and a request for a class in `excludeDeviceClassNames`. Kueue skips both before the check.[^pkg-dra-claims.go]
- **GPU time-slicing / MPS through extended resources** — not supported. Correct quota for shared devices needs consumable-capacity support in the DRA driver and in Kueue. MPS also needs KEP-5691 (restricted sharing). The KEP tracks this in issue #15550.[^keps-2941-DRA-README.md]

## TOCTOU risk for extended resources

Between Kueue admitting a workload and kube-scheduler scheduling it, a DeviceClass may be created or updated, causing the two components to pick different DeviceClasses for the same `extendedResourceName`. Mitigation: enable `waitForPodsReady` so that a scheduling failure surfaces as a timeout and triggers re-queue.[^keps-2941-DRA-README.md]

## Interaction with admission fair sharing

DRA resources participate in [admission-fair-sharing](admission-fair-sharing.md) calculations the same way extended resources do — usage is counted at quota-accounting time when the workload is admitted.[^keps-2941-DRA-README.md]

## Comparison with resource-transformer

For how DRA differs from [resource-transformer](resource-transformer.md) (and when to use each), see the canonical comparison in [resource-transformer: comparison-with-dra](resource-transformer.md#comparison-with-dra).

## The reserved `pods` resource name

`pods` is reserved for Kueue's own Pod-count accounting. The Workload webhook already refused it (`validateResourceList` in `pkg/webhooks/workload_webhook.go` returns `"the key is reserved for internal kueue use"`), but the **operator Configuration** did not: `validateDeviceClassMappings` only checked the mapping name for label-key syntax, length and uniqueness, so a DeviceClass could be mapped to a logical resource named `pods` — and a [resource-transformer](resource-transformer.md) could name it too.

**Why it is silently wrong.** `totalRequestsFromPodSets` merges the preprocessed DRA resources into the PodSet's requests without filtering reserved names, and `dropExcludedResources` only removes administrator-configured prefixes. Then flavor assignment overwrites the key:

```go
// pkg/scheduler/flavorassigner/flavorassigner.go, assignFlavors
if a.cq.RGByResource(corev1.ResourcePods) != nil {
    if podSet.Requests != nil {
        podSet.Requests.Set(corev1.ResourcePods, resources.NewAmount(int64(podSet.Count)))
    }
    // ...
}
```

`Set` **replaces** rather than adds, in `MapRequests` and `SliceRequests` alike. So on a ClusterQueue that tracks `pods` quota, one Pod claiming eight devices of a mapped class is charged **one**. This is not specific to prioritized lists — the `ExactCount` path charges through the same merge.

[PR #13989](https://github.com/kubernetes-sigs/kueue/pull/13989) (fixes [issue #13988](https://github.com/kubernetes-sigs/kueue/issues/13988); cherry-picks [PR #14756](https://github.com/kubernetes-sigs/kueue/pull/14756), [PR #14758](https://github.com/kubernetes-sigs/kueue/pull/14758)) refuses the name in the four Configuration positions that reach this accounting path:

| Position | Why |
|---|---|
| `deviceClassMappings[].name` | writes under the reserved key — the collision above |
| `resources.transformations[].outputs` key | same |
| `resources.transformations[].input` | operand — a transformation runs *before* the Pod-count request is synthesized, so it cannot denote it |
| `resources.transformations[].multiplyBy` | same |

Nothing else in the Configuration is touched: `admissionFairSharing.resourceWeights` and friends still accept `pods`, where it correctly means the Pod count.

**Where the refusal lives.** Only the *mapping-name* check moved behind `KueueDRAIntegration`: the mapper is built inside that gate check in `main.go`, so with the gate off nothing reads the name and a mapping carrying it is dormant — and Configuration validation failure is `os.Exit`, so refusing it unconditionally would have crashed an upgrade over something inert. Count limits, name syntax and length, duplicate names, device-class syntax and per-class conflicts stay **unconditional** (a mapping that is malformed while dormant is malformed the day it is switched on), following the shape #12134 already used for `sources`. The three transformation positions are also unconditional, because `main.go` installs transformations with no gate above them.

**Upgrade escape hatch.** Because no released version refused the name (verified absent from `pkg/config/validation.go` in v0.18.6 and v0.19.2), the refusal is gated behind **`ReservedResourceNameValidation`** — Alpha/off on release-0.18 and release-0.19 ([PR #14773](https://github.com/kubernetes-sigs/kueue/pull/14773), [PR #14774](https://github.com/kubernetes-sigs/kueue/pull/14774), fixes [issue #14763](https://github.com/kubernetes-sigs/kueue/issues/14763)), Beta/on from v0.20 ([PR #14778](https://github.com/kubernetes-sigs/kueue/pull/14778)). Registering the name on `main` too is mandatory: `Set`/`SetFromMap` return `unrecognized feature gate` for an unregistered name and `main.go` exits, so an operator who used the branch mitigation would crash-loop one release later. Renaming a mapping name or an `outputs` key also requires updating the matching ClusterQueue resource name.

Out of scope of this fix: `template.spec.overhead`, which `PodRequests` also adds to the charge. The Workload webhook did not reach it (#13991) until pr-17090, which now rejects negative overhead under `WorkloadValidateResourcesAreNonNegative` (v0.20.2 #17201, v0.19.9 #17202); see [workload: Negative Pod overhead is rejected (pr-17090, fixes issue-13991)](workload.md#negative-pod-overhead-is-rejected-pr-17090-fixes-issue-13991)[^pr-17090].

## Stale DRA resource names after DeviceClass deletion

A Workload kept its DRA-mapped resource names after the referenced DeviceClass was deleted, so requeue re-evaluated it against resources that no longer existed. Fixed in [PR #14085](https://github.com/kubernetes-sigs/kueue/pull/14085) (original #11927).

Known limitation: a DeviceClass **change** never reaches a Workload that has already reserved quota. `deviceClassHandler.reconcileWorkloads` requeues only Workloads with `QuotaReserved=False`.[^pkg-controller-core-workload_controller.go-0d9e] This is the intended behaviour: [PR #14822](https://github.com/kubernetes-sigs/kueue/pull/14822) closed [issue #14563](https://github.com/kubernetes-sigs/kueue/issues/14563) with a regression test and a KEP note, and no behaviour change.[^pr-14822]

## Per-node device feasibility (`KueueDRADeviceFeasibility`)

**Problem.** Quota bounds how many devices a ClusterQueue admits, not where they are. A Workload whose ResourceClaims no single node can satisfy was admitted on quota alone; Kueue ungated the Pods, kube-scheduler found no node, and the Workload sat Pending holding quota ([PR #15577](https://github.com/kubernetes-sigs/kueue/pull/15577), part of [issue #10548](https://github.com/kubernetes-sigs/kueue/issues/10548)).

**Behaviour.** Kueue evaluates device availability per node before admission and treats a node that cannot satisfy the claims as unavailable, so a Workload no node can serve stays queued with quota free. It covers `ResourceClaimTemplate`s and DRA-backed extended resources. Implementation shape[^pkg-cache-scheduler-dra][^pkg-cache-scheduler-tas_dra.go]:

- `dra.Checker` wraps a `simulator.SchedulerSimulator`: it lets the inner simulator pick feasible nodes, then drops candidates whose devices cannot satisfy the Pod's claims. It allocates with the same structured-allocation engine kube-scheduler uses (`k8s.io/dynamic-resource-allocation/structured`), so both reach the same answer. The allocator is built lazily **once per snapshot** from ResourceClaims/ResourceSlices/DeviceClasses as they stand, so device state cannot shift mid-cycle. Compiled CEL selectors live in a shared `CELCache` that outlives snapshots.
- **Extended-resource delegation** (`DRADelegation`): extended resources a DeviceClass can supply are zeroed out of the domain capacity request and left to the per-node device check (`Undelegated` keeps the original request). A leaf whose Node itself publishes a delegated resource (device plugin) counts that resource normally (originally all-or-nothing via `advertisesAll`; per resource via `advertises` since pr-19729); domains above the leaf cannot ask a node and keep the delegated request. The leader and workers each have their own delegation.
- **Preemption limitation (superseded, see *preemption, ordering, snapshot cache and mixed extended resources*)**: `Checker.PreemptWorkload` originally freed the victim's Pods but **not the devices its claims hold**; pr-19702 now releases them, except for victims owned through a child object (JobSet, TrainJob, RayJob). Releasing devices is Beta work in the KEP.
- Because TAS also uses the simulator to ask "what fits if everything is preempted", the fix in [PR #15436](https://github.com/kubernetes-sigs/kueue/pull/15436) (see [topology-aware-scheduling](topology-aware-scheduling.md)) was motivated by exactly this case, a device held by a preemption candidate.
- Leader PodSet DRA feasibility is checked when picking a domain (`TASLeaderPodSetFeasibility`, [PR #15447](https://github.com/kubernetes-sigs/kueue/pull/15447)). `TASNodeFeasibilityForAllLevels` makes per-node checks apply to Topologies whose lowest level is not `kubernetes.io/hostname`; without it "a rack of CPU-only nodes passes for a Workload requesting devices".
- TAS reports node exclusions with reasons (per-node exclusion stats) so a rejected Workload's message shows why nodes were dropped.

**Device taints** ([PR #16081](https://github.com/kubernetes-sigs/kueue/pull/16081), gate added in [PR #16169](https://github.com/kubernetes-sigs/kueue/pull/16169), fixes [issue #15621](https://github.com/kubernetes-sigs/kueue/issues/15621), [issue #16112](https://github.com/kubernetes-sigs/kueue/issues/16112)): the check ignored `DeviceTaintRule` taints, so Kueue could admit onto a device kube-scheduler rejects. `applyDeviceTaintRules` overlays matching rule taints onto the ResourceSlices (equivalent to kube-scheduler's `resourceslice/tracker`, but without a second typed-informer cache of every slice). It only applies when the `DeviceTaintRules` API is served (decided once at startup, to avoid a discovery request per list), `KueueDRAIntegrationDeviceTaints` is on **and** Kubernetes' own `DRADeviceTaintRules` gate is on. Claims that tolerate the taint may still use the device. The separate gate mirrors Kubernetes' `DRADeviceTaints` so taints graduate independently of feasibility; it covers taints in ResourceSlices as well as rules, including the rule watch.

**Requeue** ([PR #16098](https://github.com/kubernetes-sigs/kueue/pull/16098), fixes [issue #15769](https://github.com/kubernetes-sigs/kueue/issues/15769)): Workloads rejected by the check are requeued when a ResourceSlice, DeviceClass, ResourceClaim (deallocated or deleted) or DeviceTaintRule change may free devices. The ResourceSlice watch is not limited to drivers named in `deviceClassMappings`, since the check reads every slice. Alongside, the TAS ResourceFlavor reconciler now requeues only ClusterQueues using the flavor ([PR #16152](https://github.com/kubernetes-sigs/kueue/pull/16152)). Perf: a TAS+DRA scheduler-performance config measures the check's per-cycle cost ([PR #16317](https://github.com/kubernetes-sigs/kueue/pull/16317), part of [issue #14994](https://github.com/kubernetes-sigs/kueue/issues/14994)). Its pass/fail thresholds were then set from 10 CI runs[^pr-16652] (fixes [issue #16352](https://github.com/kubernetes-sigs/kueue/issues/16352), closes [issue #14994](https://github.com/kubernetes-sigs/kueue/issues/14994)).

**PodSets of one Workload now see each other's devices**[^pr-16625] (backport [PR #16809](https://github.com/kubernetes-sigs/kueue/pull/16809), shipped v0.20.1; 0.20-only). Usage recorded between PodSets used `SinglePodRequests`, where delegated extended resources are zeroed, so two PodSets could share a node's single device-plugin device, and an elastic scale-up could stay pending. Recording now goes through `TASFlavorSnapshot.RequestsForDomain`, the same rule `forLeaf` uses. Remaining gap: rack-level usage is not charged per node. (A second gap, that a node counted delegated resources only if it published all of them, is gone: pr-19729 decides each resource separately.) Details: [topology-aware-scheduling: DRA-backed extended resources counted between PodSets](topology-aware-scheduling.md#dra-backed-extended-resources-counted-between-podsets).

## AdminAccess requests are not charged

A device request with `exactly.adminAccess: true` gives shared, read-only access to devices that are already allocated, for example to a monitoring agent. Charging quota for it would count the device twice, once for the real owner and once for the monitor. kube-scheduler likewise leaves AdminAccess out of `allocatedDevices`. Since v0.20.0, such requests are accepted and **skipped** in every DRA quota path: `isAdminAccessRequest` in `claims.go`, the capacity path (`capacity.go`) and the counter path (`counters.go`). Other requests in the same claim are counted normally. This is a behaviour change, so it was not cherry-picked[^pr-13642][^pkg-dra-claims.go].

## Prioritized lists (`firstAvailable`, `KueueDRAIntegrationPrioritizedList`, Alpha in v0.20, Beta in v0.21)

With the gate off, a request with `firstAvailable` is still refused with `FirstAvailable device selection is not supported`, and the Workload is inadmissible. With the gate on, `chargeForFirstAvailable` charges the request **only when the charge equals whatever alternative kube-scheduler will pick**[^pkg-dra-claims.go][^CHANGELOG-CHANGELOG-0.20.md]:

- every alternative must map, through `deviceClassMappings`, to the **same logical resource** (otherwise `every alternative must map to "<r>", this one maps to "<r2>"`);
- every alternative must ask for the **same count** (`every alternative must have count N, this one has M`);
- each alternative must be `ExactCount` with `count > 0` and a mapped `deviceClassName` (`NotFound` otherwise), and its CEL selectors must compile;
- an alternative on a **counter-backed or capacity-backed** mapping is refused (`a counter-backed or capacity-backed DeviceClass is not supported for firstAvailable`), because those paths read only `Exactly` requests and would charge nothing;
- an empty `firstAvailable` list is refused (`must list at least one alternative`).

The request is then charged that count once, on the logical resource. The design issue (issue-13599.md) first proposed a looser **component-wise maximum envelope** over alternatives that map to different resources (e.g. a GPU alternative and a CPU alternative charge both). The shipped Alpha contract is the stricter rule above, from the KEP-2941 update in #13601, which "refuses a charge no active representation can hold exactly rather than saturating it". Treat the envelope text in the issue as historical.

User docs[^pr-16469] (docs only; website cherry-pick [PR #16523](https://github.com/kubernetes-sigs/kueue/pull/16523)). The Workload does **not** record which alternative a Pod received. Read it from the Pod's generated ResourceClaim: `status.allocation.devices.results[*].request` reads `<request>/<alternative>`, e.g. `gpu/a100`. Mismatched counts and unmapped classes are refused with `DRAResourcesUnresolved`. If **any** alternative's DeviceClass does not exist, the kube-scheduler allocator fails the whole claim even when an earlier alternative could be satisfied, and the Pod stays Pending (`device class ... does not exist`). This was verified on kind during review.

## CEL device check: backtracking search, `allowMultipleAllocations`, mode `All` (2026-11, v0.21 main)

Four changes to `pkg/dra/claims.go` since the check was greedy[^pr-19172][^pr-19169][^pr-19296][^pr-19158][^issue-19161][^issue-18996]:

- **Search instead of greedy matching (pr-19172, fixes issue-19161).** The first pass still gives each request the first matching unused devices. When a request falls short, the check now tries other device choices before reporting a shortage. It walks requests, `firstAvailable` alternatives and devices in the kube-scheduler allocator's order, tries each device set for a request only once, and drops a choice as soon as too few unused matching devices remain. Previously an earlier request that took a device a later request needed produced a false "insufficient matching devices" even when another assignment satisfied every request.
  - **Stops at the first CEL evaluation error**; the claim keeps its shortage and the error is reported.
  - **Step limit: 1,000,000 device visits** (the first pass is not counted). On reaching it the check **lets the claim through**: kube-scheduler still decides per node, and a retry would stop at the same limit.
  - A shortage is an internal error, so the workload controller retries with backoff; only the first request that falls short is reported.
  - Results with evaluation errors still depend on device order (Kueue walks the whole cluster's devices in listing order, not one node's). The check does not know the Pod's node, so it can count devices on different nodes for one claim.
  - **Known gap (issue-19258, open):** the search does not see devices that *other* requests need, so it can pass a claim that no node can place.
- **`device.allowMultipleAllocations` is now in the CEL device input (pr-19169, fixes issue-18996; also on release-0.19/0.20).** Before, `device.allowMultipleAllocations == true` matched no device and `!device.allowMultipleAllocations` matched every device, even when the ResourceSlice set the field.
- **`allocationMode: All` needs a CEL match (pr-19296; cherry-picked to release-0.20).** An `AdminAccess` request with `allocationMode: All` has count zero, and the first pass treated zero matches as satisfying it, so quota was reserved although kube-scheduler needs at least one matching device. The first pass now requires one match and otherwise reports a retryable shortage. In the search, such a request holds every matching device in the cluster and fails if nothing matches or an earlier request holds one of them.
- **`KueueDRAIntegrationPrioritizedList` is Beta, default on (pr-19158).** Kueue checks a `firstAvailable` request's CEL selectors **only when every alternative has a selector**; if any alternative has none, kube-scheduler can use it, so Kueue skips the check. Alternatives are tried in order and only the successful one reserves devices; if all fall short the Workload stays inadmissible with `DRAResourcesUnresolved` (message `insufficient matching devices for CEL selectors in every firstAvailable alternative`). Resolution, compile and evaluation errors stop that request immediately. MultiKueue is no longer listed as unsupported for `firstAvailable` (pr-19260 documents and tests workers with different devices). **ACTION REQUIRED:** if you disable `KueueDRAIntegration`, also disable `KueueDRAIntegrationPrioritizedList`, or kueue-controller-manager fails to start.

### Duplicate counter/capacity sources and DeviceClass events

- A `deviceClassMappings` entry with two counter or capacity sources for the same driver and name charged the device's quota twice. Configuration validation now rejects it, and when two mappings name the same DeviceClass every counter source is checked (pr-18921, fixes issue-18914; backported to 0.19/0.20).
- A DeviceClass **creation** requeues all pending Workloads that use ResourceClaimTemplates (before: only those DRA processing had held back); a **deletion** requeues them too, before the `KueueDRAIntegrationExtendedResource` gate check. Requeues are delayed one second (pr-18895).

### One DeviceClass, several capacity dimensions (pr-17642)

Since pr-17642 (v0.21 milestone), one DeviceClass can be in more than one `deviceClassMappings` entry. Each entry can then charge a different consumable-capacity dimension to its own quota resource, for example `memory` to one resource and `cores` to another.[^pr-17642]

The Configuration validation applies these rules (`validateDeviceClassMappingSources` and `mergeDeviceClassMapping` in `pkg/config/validation.go`):[^pkg-config-validation.go-sources-354e]

- Each mapping has a kind: device count (no `sources`), counter, or capacity. A mapping with both counter and capacity sources is invalid: `cannot mix counter and capacity sources in the same mapping`.
- Two mappings can share a DeviceClass only when both have the same kind, and that kind is counter or capacity. A device-count mapping, or a second mapping of a different kind, gives `device class already mapped to resource <name>`.
- The source names of mappings that share a DeviceClass must not overlap. Otherwise the error is `device class already has a <kind> source for <kind> "<name>"`. This check uses all sources of a mapping, not only the first.
- In one mapping, two sources with the same driver and name are a `Duplicate` error.

The capacity charge (`computeCapacityCharge` in `pkg/dra/capacity.go`) works per capacity config. For each matched device that has the dimension, Kueue takes the explicit request, the device default, or the full capacity. It rounds this value with the `RequestPolicy` of the device and keeps the maximum over the devices. If no matched device has the dimension, the result is an internal error. If no device policy can satisfy the request, the result is `capacity request cannot be satisfied by any matched device's RequestPolicy for dimension "<d>"`. When the rounded charge differs from the explicit request, Kueue logs `Capacity request rounded up to the device RequestPolicy` at V(4), with the quota resource, the dimension, the request and the charge per device.[^pkg-dra-capacity.go-354e]

Capacity sources need `KueueDRAIntegrationConsumableCapacity` (Beta, on in v0.21). With the gate off, a capacity source is invalid: `capacity sources require KueueDRAIntegrationConsumableCapacity to be enabled`.[^pkg-config-validation.go-sources-354e] A reviewer of pr-17642 also noted that, at that time, validation read only the first counter source of a mapping; the code above now checks every source.[^pr-17642]

## Extended-resource charge computation

`ResolveExtendedResourceQuota` (`pkg/dra/extended_resources.go`) charges DRA-backed extended resources to a logical `deviceClassMappings` quota key.

- **Aggregate before mapping** ([PR #14200](https://github.com/kubernetes-sigs/kueue/pull/14200); backports [PR #14396](https://github.com/kubernetes-sigs/kueue/pull/14396), [PR #14397](https://github.com/kubernetes-sigs/kueue/pull/14397)): Pod-level aggregation (max over init containers, sum over regular containers, then max of the two) is non-linear, and it used to run *after* mapping each name to its quota key, so two names mapped to one key collapsed: init `vendor.example/a: 5` plus regular `vendor.example/b: 5` charged `gpu-claims: 5` instead of 10. Now aggregation runs per original name and `charge[key] = sum(PodAggregation(R) for R mapped to key)`. Each name's mapping is resolved once per PodSet (not once per container occurrence), closing a window where a DeviceClass created/deleted between reads gave inconsistent results. The integer-quantity check on extended resources now applies only once a matching DeviceClass is found (a fractional request such as `other.example/d: 1500m` with no DeviceClass is fine on the normal quota path), and still runs per container so two fractional requests cannot sum to a whole one.
- **Negative requests dropped** ([PR #14367](https://github.com/kubernetes-sigs/kueue/pull/14367), fixes #14216): `extendedResourceRequests` skipped only zero quantities; it now skips `Sign() <= 0`, so a negative request cannot cancel a legitimate charge on the same key. Defence in depth: `WorkloadValidateResourcesAreNonNegative` (default since v0.20) already rejects negatives at write time, but the webhook is not run on reconcile, so pre-existing or gate-off objects could reach this path. `NeedsDRAReconcile` still uses `!IsZero()`, so a negative-only request triggers a reconcile that resolves to nothing.
- **Init containers** ([PR #15983](https://github.com/kubernetes-sigs/kueue/pull/15983), fixes [issue #15937](https://github.com/kubernetes-sigs/kueue/issues/15937)): collection/charge helpers were extracted and accounting corrected: restartable (sidecar) init containers *add* to regular-container requests; non-restartable ones use max-based accounting. Backports [PR #16102](https://github.com/kubernetes-sigs/kueue/pull/16102), [PR #16103](https://github.com/kubernetes-sigs/kueue/pull/16103).
- **Preprocessing trigger**: history: `NeedsDRAReconcile` read raw container `requests` before `AdjustResources` ran, so an extended resource that appeared only through a limit or a LimitRange default skipped DRA preprocessing and reached quota under its raw name ([issue #14393](https://github.com/kubernetes-sigs/kueue/issues/14393), closed). On main, `NeedsDRAReconcile` reads `wi.PodSpec(i)`, the effective PodSpec after the adjustments. The workload controller builds these effective specs when a DeviceClass backs an extended resource.[^pkg-dra-extended_resources.go-0d9e][^pkg-workload-effective_resources.go] See also [workload-resource-adjustment](workload-resource-adjustment.md).
- **DeviceClass events reach LimitRange-defaulted requests**[^pr-17803] (backports [PR #17864](https://github.com/kubernetes-sigs/kueue/pull/17864)/0.20, shipped in v0.20.4, and [PR #17867](https://github.com/kubernetes-sigs/kueue/pull/17867)/0.19, shipped in v0.19.11, per the CHANGELOGs[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]). Suppose a Workload's extended-resource request comes only from a namespace LimitRange `default` or `defaultRequest`, and no DeviceClass backs that name yet, so the raw name has no quota. Creating the DeviceClass should move the charge to the mapped logical resource. Instead the Workload stayed `Pending` until some unrelated event reprocessed it. The cause: `deviceClassHandler.reconcileWorkloads` (`pkg/controller/core/workload_controller.go`) finds affected Workloads through the `WorkloadExtendedResourceKey` index (`spec.extendedResources`) combined with `QuotaReserved=False`, and that index is built from the raw spec, so it never sees LimitRange defaults. Now the handler also calls `namespacesWithDefaultedResources`. It lists LimitRanges through the `LimitRangeHasContainerOrPodType` index and collects the namespaces with a **container**-type item whose `defaultRequest` or `default` sets a non-zero value for one of the affected names. On DeviceClass create and delete, the affected names are `spec.extendedResourceName` and the implicit `deviceclass.resource.kubernetes.io/<class>`; on update, the old and new `extendedResourceName`. For each such namespace, `resourceUpdatesHandler.queueReconcileForPending` re-reconciles pending Workloads that need DRA processing and re-queues the other admissible pending ones. Pod-type LimitRange items are not consulted. The 0.19 backport has the same production change; its tests use `spec.extendedResourceName` because the release-0.19 handler does not track implicit names[^pr-17867].
- **Per-event cost of the check**[^pr-17424] (fixes [issue #17422](https://github.com/kubernetes-sigs/kueue/issues/17422); backports [PR #17444](https://github.com/kubernetes-sigs/kueue/pull/17444)/0.20, [PR #17443](https://github.com/kubernetes-sigs/kueue/pull/17443)/0.19; shipped in **v0.20.3** ([#17444](https://github.com/kubernetes-sigs/kueue/issues/17444)) and **v0.19.10** ([#17443](https://github.com/kubernetes-sigs/kueue/issues/17443)) per the CHANGELOGs). Since #15284 the workload controller's `needsDRAReconcile` built a full `workload.Info` (LimitRange and RuntimeClass reads, effective specs, total requests, scheduling hash) on every Workload event when the DRA extended-resource gates were on. It now builds it only when a DeviceClass backs an extended resource, because otherwise `NeedsDRAReconcile` returns false anyway. `effectivePodSpecs` also compares only the fields the adjustments change (`Overhead`, container and Pod `Resources`) instead of deep-comparing whole PodSpecs. No behaviour change; in `make run-performance-scheduler`, `needsDRAReconcile` went from 3.03s to 0.05s of CPU and `Info.Update` from 8.49s to 4.98s.

## CEL feature set used to compile device selectors

Kueue compiles DRA selectors with `dracel.NewCache(..., dracel.Features{})` in `pkg/dra/claims.go` and in Configuration validation (`pkg/config/validation.go`). With `k8s.io/dynamic-resource-allocation` v0.36 that empty feature set narrowed the CEL environment, so a selector the apiserver accepted (e.g. `exists()` or `includes()` over a list attribute) could be refused by Kueue. Since v0.20.0 (Kubernetes 1.37 libraries, #15448) the stored-expressions environment uses the newest `device` type whatever `Features` says, so this no longer applies. Kueue 0.19 still uses v0.36.2 and refuses such selectors, but ResourceSlices only carry list attributes while the apiserver's alpha `DRAListTypeAttributes` gate is on, so no backport is planned[^issue-14372][^pkg-dra-claims.go] (closed).

## CEL availability checks count only complete, latest-generation pools

Source: pr-17649.md (fixes issue-14573.md); backports pr-17706 (0.20, shipped in v0.20.4) and pr-17751 (0.19, shipped in v0.19.11), per the CHANGELOGs.[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]

When a ResourceClaimTemplate request has CEL selectors, `validateCELSelectorsAgainstDevices` (`pkg/dra/claims.go`) lists ResourceSlices and checks that enough devices match each request. It lists all slices, or only the drivers of the counter- or capacity-backed mappings when every CEL request uses one. If too few devices match, the Workload is treated as unsatisfiable and does not reserve quota. `buildDeviceListFromSlices` used to flatten every listed slice. The ResourceSlice API, however, requires consumers to use only a pool's highest `spec.pool.generation` and to skip a pool that has fewer slices than `spec.pool.resourceSliceCount`. The DRA allocator does this. The resourceslice controller updates a multi-slice pool one slice at a time, so during an update Kueue could count an old-generation device together with one from an incomplete newer generation. It then charged quota for devices the allocator cannot use. Repro (issue-14573.md): a request for two devices, one generation-1 slice, and one visible slice of a two-slice generation 2. Kueue returned `gpu: 2` with no error.

Now[^pkg-dra-claims.go][^pkg-dra-counters.go]:

- Slices are grouped by driver, then by pool, with `groupSlicesByPool`. A newer generation replaces older slices of the same pool, and a pool is eligible only when its slice count equals `resourceSliceCount` (`poolInfo.validate` in `pkg/dra/pools.go`). Pools with the same name under different drivers stay separate.[^pkg-dra-pools.go]
- An incomplete pool is skipped with the log `Skipping ResourceSlice pool` (driver, pool, generation, reason) at V(5). There is no fallback to the older generation.[^pkg-dra-pools.go]
- Devices from eligible slices are emitted in the original listing order, because matching reserves devices greedily across requests.
- If too few eligible devices remain, the existing error path keeps the Workload inadmissible and retries it with backoff[^pr-17649].

## Requeue keeps charges only for the same generation

DRA charges cannot be rebuilt from the Workload object: the spec carries `resourceClaims`, not the quota keys they translate to, and only the workload controller resolves them. So `Manager.RequeueWorkload` (`pkg/cache/queue/manager.go`) re-reads the object but keeps the preprocessed `TotalRequests` (`workload.WithPreserveTotalRequests()`). Meanwhile `PushOrUpdate` drops updates for a Workload that is inflight in the scheduler. A DRA Workload whose spec changed while inflight was therefore requeued as the new object paired with the old charges, and its scheduling-equivalence hash was computed from that mix, giving at least one cycle of over- or under-admission (issue-14535.md).

Fix[^pr-14562] (fixes [issue #14535](https://github.com/kubernetes-sigs/kueue/issues/14535); backports [PR #17208](https://github.com/kubernetes-sigs/kueue/pull/17208) in v0.20.2, [PR #17211](https://github.com/kubernetes-sigs/kueue/pull/17211) in v0.19.9 per the CHANGELOGs): with `KueueDRAIntegration` on, if the requeued object's `metadata.generation` differs from the inflight `Info`'s, `requeueWorkloadLocked` does **not** requeue it. It returns a copy that `RequeueWorkload` sends to the workload controller through `draReconcileChannel` **after** releasing `m.Lock()` (as `AddLocalQueue` does), logging `Sent DRA workload to reconcile channel due to a generation change while inflight` at V(4). The controller recomputes the charges and pushes the Workload again. With the same generation, the charges are kept. If the LocalQueue holds a newer copy of the Workload, `requeueWorkloadLocked` takes the `TotalRequests` of that copy, because DRA preprocessing can refresh the charges during the checkout without a generation change.[^pkg-cache-queue-manager.go-0d9e] The gate check matters: with it off, `NeedsDRAReconcile` can still be true through `KueueDRARejectWorkloadsWhenDRADisabled`, but no channel is wired, so a send would block. Limitation: a DeviceClass change moves an extended-resource charge without bumping the generation; that case relies on the reconcile the DeviceClass change triggers. Re-running preprocessing inside requeue was rejected because it needs the client, ResourceSlice cache and DeviceClass mapper while `RequeueWorkload` holds the lock[^pkg-cache-queue-manager.go].

## Requeued condition persistence

When a DRA Workload is marked inadmissible (`Requeued=False`, reason `Inadmissible`) and the cause is later resolved, `handleDRA` used to clear the stale conditions **in memory only**, never calling `PatchAdmissionStatus`, so the Workload stayed excluded ([issue #13969](https://github.com/kubernetes-sigs/kueue/issues/13969)). [PR #15888](https://github.com/kubernetes-sigs/kueue/pull/15888) persists `Requeued=True` with reason `DRAResourcesResolved` (backports [PR #15959](https://github.com/kubernetes-sigs/kueue/pull/15959), [PR #15960](https://github.com/kubernetes-sigs/kueue/pull/15960)). [PR #15961](https://github.com/kubernetes-sigs/kueue/pull/15961) (fixes [issue #15936](https://github.com/kubernetes-sigs/kueue/issues/15936), [issue #14035](https://github.com/kubernetes-sigs/kueue/issues/14035); folds in #14791) removes the remaining in-memory-only condition mutations: the DRA reconciler preprocesses Workloads before queueing and persists `Requeued` transitions so queue/cache decisions match persisted state, including when a Workload leaves backoff. Invariant: DRA controller state changes must be written through the API, never only to the in-memory copy that is queued. Dedicated DRA reasons ([issue #15953](https://github.com/kubernetes-sigs/kueue/issues/15953), closed) exist on main: with `UnadmittedWorkloadsObservability`, `markDRAInadmissible` sets `QuotaReserved=False` and `Requeued=False` with the reason `DRAResourcesUnresolved`, else `Inadmissible`.[^pkg-controller-core-workload_controller.go-0d9e]

**`Requeued=False` is re-asserted on a repeated failure**[^pr-17093][^pr-17294][^pkg-controller-core-workload_controller.go]. The DRA paths set `Requeued=False` only when the `QuotaReserved` update itself changed something (`if updated && SetRequeuedCondition(...)`). So when the same validation error was already recorded, a Workload could keep `Requeued=True` after DRA validation failed again. The `Requeued` change is now evaluated on its own (`changed = updated || requeuedChanged`). pr-17093 also stopped error-logging DRA validation failures on every reconcile. pr-17294 then replaced the Warning/Normal events that pr-17093 had added (never released) with `V(3)` logs `Workload status updated` (reason, message) and `Updated previous inadmissible conditions after successful DRA processing`, written only after the status update succeeds. pr-17093 was backported as pr-17332/0.20 and pr-17410/0.19. Both shipped in **v0.20.3** / **v0.19.10**, as an Observability entry in each CHANGELOG that also covers the `Requeued=False` fix and the V(3) logging[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. Backports of pr-17294: pr-17445/0.20, pr-17447/0.19. To make the 0.19 cherry-pick of pr-17093 possible, the DRA reconciler refactor #13549 (pr-17314) and pr-15961 (pr-17368) were backported to release-0.19 as well, all with release note NONE.

**Warning event when DRA resources cannot be resolved**[^pr-16857] (fixes [issue #16855](https://github.com/kubernetes-sigs/kueue/issues/16855), workload_controller.go). The maintainer declined a cherry-pick because the event is new. It first shipped in v0.21.0.[^CHANGELOG-CHANGELOG-0.21.md] Before, `kubectl describe workload` showed no event when DRA preprocessing failed, for example when a ResourceClaimTemplate used a DeviceClass missing from `deviceClassMappings`. `markDRAInadmissible` now emits a `Warning` event on the Workload:

- reason: the `Requeued` reason from `draConditionReasonsWithLegacyFallback()`, i.e. `DRAResourcesUnresolved` with `UnadmittedWorkloadsObservability` (Beta, on since v0.20), otherwise `Inadmissible`;
- message: the aggregated field errors, truncated with `api.TruncateEventMessage`;
- emitted only **after** the status patch succeeds, and only when the failure is new: there is no `QuotaReserved` condition, or it is not `False` with the same reason and the same truncated message, or `Requeued` is `True` (a failure that recurs after an earlier successful DRA resolution). A Workload reconciled again with the same recorded failure gets no duplicate event.

The original PR description also made `SetRequeuedCondition` independent of `updated`. That part had already landed through pr-17093 before this PR was rebased[^pr-16857].

## `excludeDeviceClassNames` for companion devices (Alpha, `KueueDRAExcludeDeviceClasses`, off)

Configuration lists `excludeDeviceClassNames`. Kueue skips DRA requests on those DeviceClasses: no quota is charged, and they are not rejected for `allocationMode: All` or a missing mapping. An extended resource backed by a listed class is not charged either. Use it for companion devices such as RDMA NICs that ride along with accelerators charged another way. A `firstAvailable` request that mixes listed and unlisted classes is still rejected[^pr-18632] (fixes [issue #18171](https://github.com/kubernetes-sigs/kueue/issues/18171)).

## When the CEL device-availability check is skipped

The workload controller counts matching devices in ResourceSlices for CEL selectors and marks the Workload inadmissible (`QuotaReserved=False`, `DRAResourcesUnresolved`, "insufficient matching devices for CEL selector in DeviceClass ...") when too few exist. CEL compilation always runs first, so invalid selectors are always rejected. The *present-device count* is skipped when:

- the target ClusterQueue has a **MultiKueue** admission check: the manager has no worker ResourceSlices; availability is evaluated on the worker. Also applies when the check is added after the Workload was already inadmissible[^pr-17916] (fixes [issue #17769](https://github.com/kubernetes-sigs/kueue/issues/17769));

**Known limitation (issue-21091).** The MultiKueue skip covers only `GetResourceRequestsForResourceClaimTemplates`: `handleDRA` passes `skipDeviceCheck` to that function only. `GetCounterResourcesForWorkload` (partitionable devices) and `DetermineCapacityResourcesForWorkload` (consumable capacity) have no such parameter, and they always look up DeviceClasses and ResourceSlices. Thus, on a MultiKueue manager without these objects, a Workload that uses `KueueDRAIntegrationPartitionableDevices` or `KueueDRAIntegrationConsumableCapacity` becomes inadmissible[^issue-21091][^pkg-controller-core-workload_controller.go-handledra-a3b8]. [PR #21098](https://github.com/kubernetes-sigs/kueue/pull/21098) proposes a fix.

## Pool eligibility is one shared helper

CEL availability, counter and capacity paths share one pool-eligibility helper. A pool counts only when complete and valid at its highest observed generation (grouped by driver and pool name). As in the allocator (`k8s.io/dynamic-resource-allocation/structured`) a pool is invalid when two devices share a name, two counter sets share a name, or a device consumes a counter set/counter missing from the pool's `sharedCounters`. Invalid pools are skipped and logged at V(1), because they show a driver bug; incomplete pools are logged at V(5)[^pkg-dra-pools.go]; listing order is preserved so overlapping CEL requests still reserve greedily in the same order; too few eligible devices keeps the existing internal-error path (inadmissible, retry with backoff)[^pr-18133] (fixes [issue #17705](https://github.com/kubernetes-sigs/kueue/issues/17705)).

## Missing DeviceClass rejects the Workload

kube-scheduler fails a whole claim if any named class is missing (in a request or a `firstAvailable` alternative), so admitting such a Workload left Pods unscheduled while holding quota. `GetResourceRequestsForResourceClaimTemplates` now checks every DeviceClass (in `exactly` requests and `firstAvailable` alternatives, empty names skipped) before the CEL check and returns a `NotFound` field error; QuotaReserved reports `DeviceClass does not exist`. The DeviceClass watcher is now registered whenever `KueueDRAIntegration` is on (previously required `KueueDRAIntegrationExtendedResource`); on DeviceClass creation and deletion it requeues, after one second, all Workloads with claim templates and `QuotaReserved=False` (`requeuePendingWorkloadsWithClaimTemplates`)[^pkg-controller-core-workload_controller.go-0d9e]. Extended-resource processing in that handler still needs `KueueDRAIntegrationExtendedResource`[^pr-18809].

## The message for an unmapped DeviceClass

When a DeviceClass of an `exactly` request has no `deviceClassMappings` entry, `chargesForClaimSpec` returns a `NotFound` error on `...exactly.deviceClassName` with the class as the value and the origin `deviceClassNotFound`. `GetResourceRequestsForResourceClaimTemplates` replaces this error. The new error has the path `spec.podSets[i].template.spec.resourceClaims[j].resourceClaimTemplateName`, and the full sentence as its value ([`claims.go:323`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/dra/claims.go#L323-L328))[^pkg-dra-claims.go-68f4]. The Workload condition then reads:

```text
spec.podSets[0].template.spec.resourceClaims[0].resourceClaimTemplateName: Not found: "DeviceClass gpu.example.com is not mapped in DRA configuration for podset main"
```

Issue #14206 reports that the value is a sentence and that the path names a field that was found. The user docs (`setup_dra.md`) and `TestReconcileDRA` quote this string, so a change of the format must also change them[^issue-14206].

## Note on device tests and LimitRange

A LimitRange-derived device request depends on the Workload and LimitRange watches; they are unordered, so the scheduler can admit from empty requests before the LimitRange reaches the manager cache (a test flake, not a product bug)[^pr-18749].

## `KueueDRADeviceFeasibility`: per-node Pod counts and unbound devices (main, Alpha)

- **Pods per node (pr-19620, part of #17753).** The device check only said whether *one* Pod fits on a node, so TAS could place more GPU Pods on a node than it had GPUs. TAS now counts how many of a PodSet's Pods each node's devices can take and places no more than that. A PodSet group sees the devices that earlier groups of the same Workload take[^pr-19620].
- **Admitted but unbound Pods (pr-19634).** Until kube-scheduler binds an admitted Workload's Pods, their devices look free, so another Workload could be admitted onto them. The allocator, checker, snapshot and scheduler now hold those devices as taken until the Pods are bound; replacement and fit checks use the same holds[^pr-19634].

## `KueueDRADeviceFeasibility`: preemption, ordering, snapshot cache and mixed extended resources (main, Alpha, 2026-11-25..26)

Five follow-ups to the per-node check[^pr-19695][^pr-19702][^pr-19703][^pr-19710][^pr-19729][^pr-19829][^issue-19728]. All are behind `KueueDRADeviceFeasibility` (Alpha, off); part of #17753. They supersede the *Preemption limitation* bullet above and the "leaf publishes every delegated resource" wording of the *Extended-resource delegation* bullet.

- **Preemption gives devices back (pr-19702).** The preemption simulation used to keep a victim's devices taken, so a Workload needing them stayed pending even when preemption would free them. The simulation now releases the victim's devices. Limit: a JobSet, TrainJob or RayJob owns its Pods through a child object, so preempting the Workload frees no devices in the simulation yet (the KEP lists this for Beta; the docs list it as a limitation). The cause is `tasReservationOwnerIndex.owns()`: it gives a claim's devices back only when the Pod's controller (kind and UID) is an owner of the Workload[^pkg-cache-scheduler-tas_non_tas_pod_cache.go-owns]. A RayJob owns the Workload, but the RayCluster controls the Pods. This applies to the preemption simulation and to `SimulateResidualTASPodRelease`. The result: a Workload that needs the GPUs of lower-priority RayJobs stays pending with `draNoFit` and preempts nothing. Issue #21042 tracks it; PR #21043 proposes to let the Workload name on the Pod decide when no owner of the Workload has the kind of the Pod's controller[^issue-21042].
- **Devices of PodSets moved off a failed node (pr-19695).** During node replacement Kueue moves a Workload's Pods one PodSet at a time. It booked their CPU and memory but not their DRA devices, so a PodSet moved afterwards could land on the same GPU. Each moved PodSet's devices are now taken, leader first.
- **Each device is counted once when informers disagree (pr-19703).** Pods and ResourceClaims come from different informers and can be seen out of order. A Pod seen bound before its claim is seen allocated used to leave the device counted by nothing, so another Workload could be admitted onto it; a claim seen reserved before its Pod is seen bound counted the device twice. Both cases now count it once.
- **Same-name replacement Pods (pr-19829, tests only).** A Pod deleted and recreated under the same name (for example by a StatefulSet) leaves the claim's `reservedFor` listing the old Pod. Only the **UID** tells them apart, so all four Pod-to-`reservedFor` matches (`untrackedPod`, `claimWorkloads`, `podsGone`, `claimIsFreeing`) compare UIDs; a claim counts as freed only when both `podsGone` and `claimIsFreeing` agree. Do not drop the UID comparison.
- **Device counts are cached per snapshot (pr-19710).** Workloads with the same claims used to recount the same nodes in one cycle. Each count is kept for the snapshot and a node is recounted only when the devices of its pools change. Benchmark (`BenchmarkSchedulerTAS/nodes=1000/nodeGroups=8/pods=200/res=2/devices=8`, allocs per cycle): gate off 135k, gate on before 4.69M, gate on after 863k. The same PR sets the KEP-2941 Beta allocation target to 20%.
- **Extended resources are decided per resource on each node (pr-19729, fixes issue-19728; backport pr-19815 to release-0.20).** kube-scheduler decides each DRA-backed extended resource separately for every node: a resource the node publishes in allocatable (device plugin) is served from there, and only the others go into the synthesized claim (`isBackedByDRA && allocatable == 0` in its dynamicresources plugin). Kueue used to decide for all resources at once: the check dropped the synthesized claim only when the node published **every** resource it covers, and TAS counted delegated resources against a leaf only when the leaf published all of them. A Pod asking for a DRA GPU plus a device-plugin NIC was therefore rejected as `DRANoFit` on a node kube-scheduler would accept. Now `forNode` (`pkg/cache/scheduler/dra/claims.go`) keeps only the requests for resources the node does not publish, and `requestsForLeaf` (`pkg/cache/scheduler/tas_dra.go`) counts each published resource against the leaf's capacity (`leafDomain.advertisesAll` became the per-resource `leafDomain.advertises`). A node that publishes only some of the resources gets its own device-count cache key, next to the keys for the full set and for the set without the synthesized claim. Needs `KueueDRAIntegrationExtendedResource` too.

## Recreating a ResourceClaimTemplate requeues pending Workloads (pr-20443 picks pr-20632 / pr-20635)

Some jobs, for example a Job, create their Pods after admission. For a pending Workload of such a job, Kueue computes the DRA quota charge from the referenced `ResourceClaimTemplate`. Before, if a user deleted the template and created it again with the same name, Kueue did not compute the charge again. Thus, Kueue could admit the Workload with less quota than its Pods use. Or the Workload could wait for more quota than the new template needs. Now Kueue requeues the pending Workloads when their template is created again. The fix is backported to release-0.21 and release-0.20[^pr-20632][^pr-20635].

Implementation (`resourceClaimTemplateHandler` in `pkg/controller/core/workload_controller.go`, main PR pr-20443):[^pr-20443][^pkg-controller-core-workload_controller.go-handlers-354e]

- The workload controller watches ResourceClaimTemplates when `KueueDRAIntegration` (Beta, on) is enabled and the DeviceClass API is available.
- **Create** requeues the Workloads in the namespace of the template that use it and have `QuotaReserved=False`. The lookup uses the Workload index `WorkloadResourceClaimTemplateKey`. Each requeue is delayed one second.
- **Update** requeues only when the UID changes. The template spec is immutable, and after a relist the informer can report a recreated template as an update.
- **Delete** and generic events do nothing. A deleted template does not change the charge of a pending Workload.
- The handler skips Workloads whose Pods exist before admission: single Pods (`OwnedBySinglePod`), pod groups (`IsGroupWorkload`), and scaled-up WorkloadSlices (`workloadslicing.ScaledUp`). The resource claim controller does not wait for the Kueue scheduling gates, so these Pods can already have claims from the old template. A charge from the new template would not match those claims. Another reconcile trigger, for example a DeviceClass create or delete, still charges these Workloads from the new template.
- The handler cannot tell a new template from a recreated one. Thus a Workload that was submitted before its template existed is also requeued at once. Before, it waited for the controller backoff, which grows to 1000 seconds.

## ResourceSlice events and Workloads that DRA processing holds back (known limitations)

Two queues can hold a DRA Workload back. They react to a ResourceSlice event in different ways.

- **The scheduler queue.** The scheduler marks a Workload inadmissible, for example after the TAS device check. The Workload stays in the inadmissible list of its ClusterQueue.
- **The workload controller.** `handleDRA` fails, for example with too few matching devices for a CEL selector, or a counter or capacity shortage. Then `markDRAInadmissible` sets `QuotaReserved=False` and `Requeued=False` with the reason `DRAResourcesUnresolved`. With the `UnadmittedWorkloadsObservability` gate (Beta, on by default since v0.20) off, the reason is `Inadmissible`.[^pkg-features-kube_features.go] It also calls `r.queues.DeleteWorkload`, so the Workload is not in any queue.[^pkg-controller-core-workload_controller.go]

`ResourceSliceReconciler` (`pkg/controller/core/resourceslice_controller.go`) watches only ResourceSlices whose `spec.driver` is a driver of a counter or capacity source in `deviceClassMappings`. On each event it calls `qcache.NotifyRetryInadmissible` for the ClusterQueues that `ClusterQueuesForResources` returns. It does nothing else.[^pkg-controller-core-resourceslice_controller.go]

- **Known limitation: no requeue when devices come back.** `NotifyRetryInadmissible` moves only the Workloads in the inadmissible lists of the queue manager. A Workload that `markDRAInadmissible` removed is not in these lists. The workload controller watches DeviceClasses and ResourceClaimTemplates, but not ResourceSlices. Thus a new or restored ResourceSlice does not trigger a check of the Workload again. The Workload waits for the next retry with the default controller-runtime backoff, which grows to 1000s. Example: the kubelet restarts and removes the ResourceSlices of a node. The issue measured admission 1m4s after the slice returned, and 0.1s after a label update on the Workload. The CEL device check has the same gap. The reporter proposes to requeue pending `DRAResourcesUnresolved` Workloads on ResourceSlice events, as `deviceClassHandler` does for DeviceClasses.[^issue-20866]
- **Known limitation: events requeue unrelated ClusterQueues.** The reconciler passes the union of the quota resources of **all** configured drivers to `ClusterQueuesForResources`. That function returns each ClusterQueue that covers **any** of these resources. Thus a ResourceSlice event of one driver also requeues ClusterQueues that only use resources of another driver. This adds scheduling work but does not change the quota accounting.[^issue-17583][^pkg-cache-scheduler-cache.go]

## DeviceClass updates and CEL errors (known limitations)

- **A DeviceClass update does not requeue ResourceClaimTemplate Workloads (issue-21472).** `deviceClassHandler.Create` and `Delete` call `requeuePendingWorkloadsWithClaimTemplates`. `Update` does not. It returns at once when `KueueDRAIntegrationExtendedResource` is off. When the gate is on, it requeues only the pending Workloads that request the old or the new `extendedResourceName`.[^pkg-controller-core-workload_controller.go-handlers-354e] Example: a DeviceClass selector reads an attribute that a device does not have. The Workload gets `DRAResourcesUnresolved` with a CEL `no such key` error. A fix of the selector does not trigger a new check until another event.[^issue-21472] PR #21475 proposes a fix.
- **A CEL error on a device of another node rejects the Workload (issue-19215).** The CEL device check reads the devices of all eligible pools in the cluster, in listing order. It does not filter by node. If a selector reads an attribute that a device on another node does not have, the evaluation fails and the request gets an `Invalid` error, also when the node that the Pod can use has a matching device. For an `exactly` request, the result depends on the listing order. For a `firstAvailable` request, the check evaluates the preferred alternative on every device, so it fails before it tries the fallback. kube-scheduler reads only the ResourceSlices of the node that it filters, so it can allocate the device. An `Invalid` result does not get the backoff retry that an internal error gets. A `has()` guard in the selector, for example `has(device.attributes["d"].tier) && ...`, avoids the error.[^issue-19215] The search over device choices (pr-19172) does not help, because an evaluation error stops the search.

## Related pages

- [resource-flavor](resource-flavor.md)
- [cluster-queue](cluster-queue.md)
- [workload](workload.md)
- [admission](admission.md)
- [resource-transformer](resource-transformer.md)
- [provisioning-request](provisioning-request.md)
- [feature-gates](feature-gates.md)
- [admission-fair-sharing](admission-fair-sharing.md)
- [topology-aware-scheduling](topology-aware-scheduling.md)
- [workload-resource-adjustment](workload-resource-adjustment.md) — DRA detection and DRA processing can run against different (raw vs adjusted) request views.

[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^keps-2941-DRA-README.md]: [`keps/2941-DRA/README.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/2941-DRA/README.md)
[^pr-19989]: [PR #19989](https://github.com/kubernetes-sigs/kueue/pull/19989)
[^pr-17141]: [PR #17141](https://github.com/kubernetes-sigs/kueue/pull/17141)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^pkg-dra-extended_resource_cache.go]: [`pkg/dra/extended_resource_cache.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/extended_resource_cache.go)
[^keps-2941-DRA-kep.yaml]: [`keps/2941-DRA/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/2941-DRA/kep.yaml)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go)
[^pkg-dra-claims.go]: [`pkg/dra/claims.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/claims.go)
[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.18.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.19.md)
[^pr-13642]: [PR #13642](https://github.com/kubernetes-sigs/kueue/pull/13642)
[^pr-19988]: [PR #19988](https://github.com/kubernetes-sigs/kueue/pull/19988)
[^pr-17090]: [PR #17090](https://github.com/kubernetes-sigs/kueue/pull/17090)
[^pkg-cache-scheduler-dra]: [`pkg/cache/scheduler/dra`](https://github.com/kubernetes-sigs/kueue/tree/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/dra)
[^pkg-cache-scheduler-tas_dra.go]: [`pkg/cache/scheduler/tas_dra.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/tas_dra.go)
[^pr-16652]: [PR #16652](https://github.com/kubernetes-sigs/kueue/pull/16652)
[^pr-16625]: [PR #16625](https://github.com/kubernetes-sigs/kueue/pull/16625)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.20.md)
[^pr-16469]: [PR #16469](https://github.com/kubernetes-sigs/kueue/pull/16469)
[^pr-19172]: [PR #19172](https://github.com/kubernetes-sigs/kueue/pull/19172)
[^pr-19169]: [PR #19169](https://github.com/kubernetes-sigs/kueue/pull/19169)
[^pr-19296]: [PR #19296](https://github.com/kubernetes-sigs/kueue/pull/19296)
[^pr-19158]: [PR #19158](https://github.com/kubernetes-sigs/kueue/pull/19158)
[^issue-19161]: [issue #19161](https://github.com/kubernetes-sigs/kueue/issues/19161)
[^issue-18996]: [issue #18996](https://github.com/kubernetes-sigs/kueue/issues/18996)
[^pr-17803]: [PR #17803](https://github.com/kubernetes-sigs/kueue/pull/17803)
[^pr-17867]: [PR #17867](https://github.com/kubernetes-sigs/kueue/pull/17867)
[^pr-17424]: [PR #17424](https://github.com/kubernetes-sigs/kueue/pull/17424)
[^issue-14372]: [issue #14372](https://github.com/kubernetes-sigs/kueue/issues/14372)
[^pkg-dra-counters.go]: [`pkg/dra/counters.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/counters.go)
[^pr-17649]: [PR #17649](https://github.com/kubernetes-sigs/kueue/pull/17649)
[^pr-14562]: [PR #14562](https://github.com/kubernetes-sigs/kueue/pull/14562)
[^pkg-cache-queue-manager.go]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/queue/manager.go)
[^pr-17093]: [PR #17093](https://github.com/kubernetes-sigs/kueue/pull/17093)
[^pr-17294]: [PR #17294](https://github.com/kubernetes-sigs/kueue/pull/17294)
[^pr-16857]: [PR #16857](https://github.com/kubernetes-sigs/kueue/pull/16857)
[^pr-18632]: [PR #18632](https://github.com/kubernetes-sigs/kueue/pull/18632)
[^issue-18780]: [issue #18780](https://github.com/kubernetes-sigs/kueue/issues/18780)
[^issue-21197]: [issue #21197](https://github.com/kubernetes-sigs/kueue/issues/21197)
[^pkg-dra-capacity.go-processcap-354e]: [`pkg/dra/capacity.go` L137-L187](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/dra/capacity.go#L137-L187)
[^pkg-config-validation.go-354e]: [`pkg/config/validation.go` L632-L637](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/config/validation.go#L632-L637)
[^pr-17916]: [PR #17916](https://github.com/kubernetes-sigs/kueue/pull/17916)
[^pr-18133]: [PR #18133](https://github.com/kubernetes-sigs/kueue/pull/18133)
[^pr-18809]: [PR #18809](https://github.com/kubernetes-sigs/kueue/pull/18809)
[^pr-18749]: [PR #18749](https://github.com/kubernetes-sigs/kueue/pull/18749)
[^pr-19620]: [PR #19620](https://github.com/kubernetes-sigs/kueue/pull/19620)
[^pr-19634]: [PR #19634](https://github.com/kubernetes-sigs/kueue/pull/19634)
[^pr-19695]: [PR #19695](https://github.com/kubernetes-sigs/kueue/pull/19695)
[^pr-19702]: [PR #19702](https://github.com/kubernetes-sigs/kueue/pull/19702)
[^pr-19703]: [PR #19703](https://github.com/kubernetes-sigs/kueue/pull/19703)
[^pr-19710]: [PR #19710](https://github.com/kubernetes-sigs/kueue/pull/19710)
[^pr-19729]: [PR #19729](https://github.com/kubernetes-sigs/kueue/pull/19729)
[^pr-19829]: [PR #19829](https://github.com/kubernetes-sigs/kueue/pull/19829)
[^issue-19728]: [issue #19728](https://github.com/kubernetes-sigs/kueue/issues/19728)
[^pr-20632]: [PR #20632](https://github.com/kubernetes-sigs/kueue/pull/20632)
[^pr-20635]: [PR #20635](https://github.com/kubernetes-sigs/kueue/pull/20635)
[^pr-17636]: [PR #17636](https://github.com/kubernetes-sigs/kueue/pull/17636)
[^apis-config-v1beta2-configuration_types.go]: [`apis/config/v1beta2/configuration_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/config/v1beta2/configuration_types.go)
[^pkg-controller-core-indexer-indexer.go]: [`pkg/controller/core/indexer/indexer.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/indexer/indexer.go)
[^pkg-dra-extended_resources.go]: [`pkg/dra/extended_resources.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/dra/extended_resources.go)
[^issue-20866]: [issue #20866](https://github.com/kubernetes-sigs/kueue/issues/20866)
[^issue-17583]: [issue #17583](https://github.com/kubernetes-sigs/kueue/issues/17583)
[^pkg-controller-core-resourceslice_controller.go]: [`pkg/controller/core/resourceslice_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/controller/core/resourceslice_controller.go)
[^pkg-cache-scheduler-cache.go]: [`pkg/cache/scheduler/cache.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/cache/scheduler/cache.go)
[^issue-14206]: [Issue #14206](https://github.com/kubernetes-sigs/kueue/issues/14206)
[^pkg-dra-claims.go-68f4]: [`pkg/dra/claims.go`](https://github.com/kubernetes-sigs/kueue/blob/68f405c260572a8b28ed433bc545282287fe7688/pkg/dra/claims.go#L160-L164)
[^issue-21042]: [Issue #21042](https://github.com/kubernetes-sigs/kueue/issues/21042)
[^pkg-cache-scheduler-tas_non_tas_pod_cache.go-owns]: [`pkg/cache/scheduler/tas_non_tas_pod_cache.go#L497`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/cache/scheduler/tas_non_tas_pod_cache.go#L497)
[^issue-21091]: [Issue #21091](https://github.com/kubernetes-sigs/kueue/issues/21091)
[^pkg-controller-core-workload_controller.go-handledra-a3b8]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/core/workload_controller.go#L156-L200)
[^site-data-featuregates-removed_feature_list.yaml]: [`site/data/featuregates/removed_feature_list.yaml`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/site/data/featuregates/removed_feature_list.yaml#L126-L145)
[^pkg-controller-core-workload_controller.go-0d9e]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L2686-L2820)
[^pr-14822]: [PR #14822](https://github.com/kubernetes-sigs/kueue/pull/14822)
[^pkg-dra-extended_resources.go-0d9e]: [`pkg/dra/extended_resources.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/dra/extended_resources.go#L44-L73)
[^pkg-workload-effective_resources.go]: [`pkg/workload/effective_resources.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/effective_resources.go#L201-L206)
[^pkg-dra-pools.go]: [`pkg/dra/pools.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/dra/pools.go#L47-L148)
[^pkg-cache-queue-manager.go-0d9e]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/manager.go#L900-L926)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
[^pr-17642]: [PR #17642](https://github.com/kubernetes-sigs/kueue/pull/17642)
[^pr-20443]: [PR #20443](https://github.com/kubernetes-sigs/kueue/pull/20443)
[^issue-21472]: [Issue #21472](https://github.com/kubernetes-sigs/kueue/issues/21472)
[^issue-19215]: [Issue #19215](https://github.com/kubernetes-sigs/kueue/issues/19215)
[^pkg-config-validation.go-sources-354e]: [`pkg/config/validation.go#L745-L835`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/config/validation.go#L745-L835)
[^pkg-dra-capacity.go-354e]: [`pkg/dra/capacity.go#L189-L251`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/dra/capacity.go#L189-L251)
[^pkg-controller-core-workload_controller.go-handlers-354e]: [`pkg/controller/core/workload_controller.go#L2625-L2750`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/core/workload_controller.go#L2625-L2750)
