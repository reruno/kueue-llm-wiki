---
type: API Object
title: AdmissionCheck
description: "An AdmissionCheck is a pluggable gate that runs after QuotaReservation and before the Workload is `Admitted`. Checks can gate on capacity (ProvisioningRequest / cluster-autoscaler), dispatch (multikueue), or any custom condition. A cluster-queue lists the checks it requires; each must pass for the Workload to proceed."
tags: [admission-and-scheduling]
sources:
  - id: pr-20013
    resource: https://github.com/kubernetes-sigs/kueue/pull/20013
  - id: issue-20010
    resource: https://github.com/kubernetes-sigs/kueue/issues/20010
  - id: pr-20023
    resource: https://github.com/kubernetes-sigs/kueue/pull/20023
  - id: pr-20024
    resource: https://github.com/kubernetes-sigs/kueue/pull/20024
  - id: pr-20025
    resource: https://github.com/kubernetes-sigs/kueue/pull/20025
  - id: pr-20026
    resource: https://github.com/kubernetes-sigs/kueue/pull/20026
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16514
    resource: https://github.com/kubernetes-sigs/kueue/pull/16514
  - id: pkg-controller-elasticjobs-elastic_job_ungater.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/elasticjobs/elastic_job_ungater.go
  - id: pr-18116
    resource: https://github.com/kubernetes-sigs/kueue/pull/18116
  - id: pr-18021
    resource: https://github.com/kubernetes-sigs/kueue/pull/18021
  - id: issue-17899
    resource: https://github.com/kubernetes-sigs/kueue/issues/17899
  - id: pr-19940
    resource: https://github.com/kubernetes-sigs/kueue/pull/19940
  - id: issue-19939
    resource: https://github.com/kubernetes-sigs/kueue/issues/19939
  - id: apis-kueue-v1beta2-admissioncheck_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/admissioncheck_types.go
  - id: pkg-cache-scheduler-clusterqueue.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go
  - id: apis-kueue-v1beta2-provisioningrequestconfig_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/provisioningrequestconfig_types.go
  - id: apis-kueue-v1beta2-multikueue_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/multikueue_types.go
  - id: apis-kueue-v1alpha1-capacitybufferconfig_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1alpha1/capacitybufferconfig_types.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
generated: { by: kueue-llm-wiki/claude, at: "2026-12-09T20:28:40Z" }
---

# AdmissionCheck

## Shape

`AdmissionCheck` is a cluster-scoped object. It names a controller that sets a check state on each Workload. The spec has two fields ([`apis/kueue/v1beta2/admissioncheck_types.go:48`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/admissioncheck_types.go#L48)):

- `spec.controllerName`: the name that the owning controller filters on.
- `spec.parameters`: an optional reference (`apiGroup`, `kind`, `name`) to a configuration object of the controller, for example a `ProvisioningRequestConfig`.

The controller sets the `Active` condition on the AdmissionCheck. The scheduler cache reads it. A ClusterQueue that refers to an AdmissionCheck that is not active is inactive, with reason `AdmissionCheckInactive`[^apis-kueue-v1beta2-admissioncheck_types.go][^pkg-cache-scheduler-clusterqueue.go].

A [cluster-queue](cluster-queue.md) refers to AdmissionChecks by `name` in `spec.admissionChecksStrategy.admissionChecks[]`. An optional `onFlavors` list applies a check only to some ResourceFlavors. v1beta2 removed the plain `spec.admissionChecks` list of v1beta1. So a ClusterQueue can gate an `h100` flavor on a ProvisioningRequest and leave `cpu-on-demand` ungated.

## Built-in check controllers

| Check | `controllerName` | Package | Stage |
| :--- | :--- | :--- | :--- |
| ProvisioningRequest | `kueue.x-k8s.io/provisioning-request` | `pkg/controller/admissionchecks/provisioning` | Kueue creates a `ProvisioningRequest` (Cluster Autoscaler API). When it is `Provisioned=True`, the check is `Ready`. See [provisioning-request](provisioning-request.md). |
| MultiKueue | `kueue.x-k8s.io/multikueue` | `pkg/controller/admissionchecks/multikueue` | Dispatches the Workload to a worker cluster. See [multikueue](multikueue.md). |
| CapacityBuffer | `kueue.x-k8s.io/capacity-buffer` | `pkg/controller/admissionchecks/capacitybuffer` | Alpha, gate `CapacityBufferACC` (off, since 0.21). Uses autoscaler CapacityBuffers to make sure that the cluster has capacity before admission (KEP-5133). |

[^apis-kueue-v1beta2-provisioningrequestconfig_types.go][^apis-kueue-v1beta2-multikueue_types.go][^apis-kueue-v1alpha1-capacitybufferconfig_types.go][^pkg-features-kube_features.go]

External controllers can implement their own checks with their own `controllerName`.

## Lifecycle of a check state

1. **Add the states.** `reconcileSyncAdmissionChecks` in the Workload controller ([`pkg/controller/core/workload_controller.go:1340`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L1340)) adds a `Pending` state for each check that applies. `workload.AdmissionChecksForWorkload` decides which checks apply. Before the quota reservation, only the checks that apply to all flavors of the ClusterQueue apply. After the reservation, a check applies when its `onFlavors` intersect the assigned flavors[^pkg-workload-workload.go].
2. **Set the state.** The controller of the check sets the state.
3. **Admit.** When the Workload holds a quota reservation, is not evicted, and all its checks are `Ready`, the Workload controller sets `Admitted=True` with `workload.SyncAdmittedCondition`. If all checks are already `Ready` when the scheduler reserves quota, the scheduler sets `Admitted` in the same write.
4. **Evict or deactivate.** `reconcileCheckBasedEviction` ([line 1292](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go#L1292)) handles `Retry` and `Rejected`. See below.

Each state in `status.admissionChecks[]` has these fields ([`apis/kueue/v1beta2/workload_types.go:897`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L897)):

| Field | Meaning |
| :--- | :--- |
| `name` | The AdmissionCheck name. |
| `state` | `Pending`, `Ready`, `Retry` or `Rejected`. |
| `lastTransitionTime`, `message` | The last change and its message. |
| `requeueAfterSeconds` | For `Retry`: the delay after `lastTransitionTime` before Kueue requeues the Workload. If it is nil, Kueue requeues at once. |
| `retryCount` | Kueue increments it when it resets a `Retry` state to `Pending` after the eviction (`workload.ResetChecksOnEviction`). |
| `podSetUpdates` | Labels, annotations, tolerations and node selectors for each PodSet (see below). At most 18 entries. |

## Check results and retry

The states have these effects:

- `Pending`: the check did not decide yet.
- `Ready`: the check passed. If all checks are `Ready`, the Workload becomes `Admitted`.
- `Retry`: the check cannot pass now. The Workload controller evicts the Workload with `Evicted` reason `AdmissionCheck`. Kueue releases the quota, resets the checks to `Pending`, and requeues the Workload after the backoff. An eviction by an AdmissionCheck also sets the queue-order timestamp to the eviction time ([queueing-strategy](queueing-strategy.md)). This state came from "ProvisioningRequest can fail; try again in a different flavor" ([issue #10660](https://github.com/kubernetes-sigs/kueue/issues/10660); the interaction of Retry with `PodsReadyTimeout` is hard). [Issue #10618](https://github.com/kubernetes-sigs/kueue/issues/10618) tracked a better reason for Retry.
- `Rejected`: terminal. The Workload controller sets the `DeactivationTarget` condition with reason `AdmissionCheck` and records an `AdmissionCheckRejected` event. Then Kueue deactivates the Workload.

The scheduler does not nominate a Workload that has a `Retry` or `Rejected` check. It requeues it with the `QuotaReserved` reason `PendingEvaluation` ([scheduler-internals: Phase 3](scheduler-internals.md#phase-3-nominate-flavor-assignment-and-preemption-targets)).

The Workload controller does not process the checks of a Concurrent Admission Parent. The Parent copies the checks of its admitted Variant ([concurrent-admission](concurrent-admission.md))[^pkg-controller-core-workload_controller.go].

## Check-applied updates

A check can populate `status.admissionChecks[].podSetUpdates` with extra labels, annotations, tolerations, or node selectors that must be merged into the job's PodTemplate at unsuspend time. This is how ProvisioningRequest injects node-affinity to the specific provisioned capacity block, and how MultiKueue labels worker-cluster workloads.

**Correction (2026-10-21)**: the updates live in the Workload **status**, at `status.admissionChecks[].podSetUpdates[]` (each entry is keyed by PodSet `name`), not in `spec`. Code reads them from `wl.Status.AdmissionChecks[*].PodSetUpdates`[^pkg-controller-elasticjobs-elastic_job_ungater.go] ([topology-aware-scheduling](topology-aware-scheduling.md) NodeHotSwap section). Other consumers besides the unsuspend-time template merge:

- **Elastic Pods created before the template was stamped** get the updates directly from the elastic ungater. Since v0.20.1, *every* annotation and node-selector entry of the matching `PodSetUpdates` is copied, and conflicting values across checks are an error[^pr-16514]. See [elastic-jobs](elastic-jobs.md) and [provisioning-request](provisioning-request.md).
- TAS NodeHotSwap and the WAS simulator merge `PodSetUpdates` tolerations and node selectors into the effective PodSpec they evaluate (see [topology-aware-scheduling](topology-aware-scheduling.md)).

## Per-flavor checks

`admissionChecksStrategy` lets an admin apply a check only to specific ResourceFlavors — e.g. run ProvisioningRequest for an autoscaled flavor but not a pre-provisioned one. See [provisioning-request](provisioning-request.md) for the canonical use case.

## A `Rejected` check during an in-flight eviction

`reconcileCheckBasedEviction` bailed out on `IsEvicted` **before** either of its branches, so an AdmissionCheck flipped to `Rejected` while an eviction was already in flight was silently dropped: no `DeactivationTarget`, no event, and the Workload kept `Admitted=True` sitting next to a `Rejected` check.

[PR #14309](https://github.com/kubernetes-sigs/kueue/pull/14309) (fixes #10807; cherry-pick [PR #14871](https://github.com/kubernetes-sigs/kueue/pull/14871)) moves the `IsEvicted` guard **below** the `Rejected` branch so it only protects the `Retry` path:

| Case | Workload state | Before | After |
|---|---|---|---|
| `Rejected` check, evicted | evicting | ignored — nothing written | deactivated + event |
| `Rejected` check, not evicted | — | deactivated + event | unchanged |
| `Retry` check, evicted | evicting | skipped | unchanged — still skipped |

The guard is *moved* rather than deleted because a `Retry` must not evict a Workload that is already being evicted. Rejection is terminal, and `SetDeactivationTarget` writes a condition whose consumer flips `spec.Active=false` independently of `Evicted`; `apimeta.SetStatusCondition` makes repeat reconciles a no-op, so no extra API requests. Easiest to hit under [multikueue](multikueue.md) — a worker-side eviction flips the MultiKueue check to `Retry`, which evicts the manager Workload and resets every check to `Pending` — but the handling is not MultiKueue-specific.

**`DeactivationTarget` message truncation**[^pr-19940] (fixes [issue #19939](https://github.com/kubernetes-sigs/kueue/issues/19939); merged 2026-11-30). When checks are rejected, the workload controller builds the `DeactivationTarget` condition message from *every* rejected check's message, and each check message can already be up to 32768 bytes. `workload.SetDeactivationTarget` stored the message untruncated, so it could exceed the CRD `maxLength: 32768`; the API server then rejected the status patch on every retry and the Workload was never deactivated, staying active with its quota reserved. `SetDeactivationTarget` now passes the message through `api.TruncateConditionMessage`, like every other condition setter in `pkg/workload/workload.go`. The MultiKueue workload reconciler therefore no longer truncates its `Evicted on manager: ...` message itself (stored text unchanged). Invariant for new condition setters: truncate through `api.TruncateConditionMessage`. The rune-boundary (valid UTF-8) fix for the truncation helper shipped separately as #20013 (below).

**Truncation is rune-aware (pr-20013, fixes issue-20010; merged 2026-11-30; cherry-picked to release-0.21 as pr-20024 and release-0.20 as pr-20026).** `truncateMessage` in `pkg/util/api/api.go`, behind `api.TruncateConditionMessage` (limit 32768 bytes) and `api.TruncateEventMessage` (limit 1024 bytes), cut at the fixed byte offset `limit - len(" ...")` and appended `" ..."`. If that offset fell inside a multi-byte UTF-8 character the message ended with a partial character, which is not valid UTF-8 and became U+FFFD when serialized. Example: 10923 `€` (3 bytes each, 32769 bytes) was cut at byte 32764, inside the 10922nd `€`. The cut now moves back to the nearest rune start, so the result is valid UTF-8 and still within the limit; ASCII messages are cut exactly as before. This affects every caller (AdmissionCheck messages, ProvisioningRequest conditions and error strings, DQO conditions, DRA failure events), but only for over-limit messages with a multi-byte character at the cut. Tests: `TestTruncateConditionMessage` and `TestTruncateEventMessage` in `pkg/util/api/api_test.go`. The `DeactivationTarget` truncation fix (pr-19940) is also cherry-picked to release-0.21 (pr-20023) and release-0.20 (pr-20025)[^pr-20013][^issue-20010][^pr-20023][^pr-20024][^pr-20025][^pr-20026].

Follow-up [PR #14874](https://github.com/kubernetes-sigs/kueue/pull/14874) fixed the matching reactivation path for derived `DeactivatedDueTo<Cause>` reasons; see [workload: Reactivation matches deactivation reasons by prefix](workload.md#reactivation-matches-deactivation-reasons-by-prefix).

## `observedGeneration` on the `Active` condition

An AdmissionCheck reconciler that skips the status write when status/reason/message are unchanged leaves `observedGeneration` stale after a parameter change that happens to preserve the health result. Fixed for the MultiKueue check in [PR #14838](https://github.com/kubernetes-sigs/kueue/pull/14838); see [multikueue: AdmissionCheck `observedGeneration` is refreshed on config change](multikueue.md#admissioncheck-observedgeneration-is-refreshed-on-config-change).

## Retry backoff applies only after the quota reservation is released (pr-18116)

When a check sets `Retry` with a delayed retry, the Workload controller records `requeueAt` and returns early on later reconciles until that deadline. That early return used to come **before** eviction, so the Workload kept its quota and topology reservations during the whole delay. The backoff is now applied only once the quota reservation has been released: the normal eviction path suspends the Job and releases reservations when the Job is inactive, other workloads can use the capacity while the original waits, and the original cannot reserve again until the backoff expires. This restores the ordering in KEP-3258[^pr-18116].

## Repeated `podSetUpdates` for one PodSet are rejected (pr-18021)

Job start and the TAS node controller apply only the **first** `podSetUpdates` entry for a PodSet, while TAS placement applies **all** of them, so an admission check that wrote two entries for the same PodSet could make TAS place Pods on a node whose taint the started Pods do not tolerate (issue-17899). The Workload webhook rejects more than one entry per PodSet within one check, behind the `WorkloadValidateUniquePodSetUpdates` gate (Beta, default on). On update, a list identical to the old object is still allowed so existing Workloads with repeats can be updated and finalized. Controllers writing several entries must merge them into one or the gate must be disabled[^pr-18021][^issue-17899].

## Related pages

- [admission](admission.md) — the two-phase state machine checks live in.
- [cluster-queue](cluster-queue.md) — where checks are declared.
- [provisioning-request](provisioning-request.md) — the canonical capacity-gating check.
- [multikueue](multikueue.md) — the canonical multi-cluster dispatch check.
- [concurrent-admission](concurrent-admission.md) — **[Alpha]** Variant Workloads can run different checks per flavor in parallel.

[^pkg-controller-elasticjobs-elastic_job_ungater.go]: [`pkg/controller/elasticjobs/elastic_job_ungater.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/elasticjobs/elastic_job_ungater.go)
[^pr-16514]: [PR #16514](https://github.com/kubernetes-sigs/kueue/pull/16514)
[^pr-19940]: [PR #19940](https://github.com/kubernetes-sigs/kueue/pull/19940)
[^pr-20013]: [PR #20013](https://github.com/kubernetes-sigs/kueue/pull/20013)
[^issue-20010]: [issue #20010](https://github.com/kubernetes-sigs/kueue/issues/20010)
[^pr-20023]: [PR #20023](https://github.com/kubernetes-sigs/kueue/pull/20023)
[^pr-20024]: [PR #20024](https://github.com/kubernetes-sigs/kueue/pull/20024)
[^pr-20025]: [PR #20025](https://github.com/kubernetes-sigs/kueue/pull/20025)
[^pr-20026]: [PR #20026](https://github.com/kubernetes-sigs/kueue/pull/20026)
[^pr-18116]: [PR #18116](https://github.com/kubernetes-sigs/kueue/pull/18116)
[^pr-18021]: [PR #18021](https://github.com/kubernetes-sigs/kueue/pull/18021)
[^issue-17899]: [issue #17899](https://github.com/kubernetes-sigs/kueue/issues/17899)
[^apis-kueue-v1beta2-admissioncheck_types.go]: [`apis/kueue/v1beta2/admissioncheck_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/admissioncheck_types.go)
[^pkg-cache-scheduler-clusterqueue.go]: [`pkg/cache/scheduler/clusterqueue.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/cache/scheduler/clusterqueue.go)
[^apis-kueue-v1beta2-provisioningrequestconfig_types.go]: [`apis/kueue/v1beta2/provisioningrequestconfig_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/provisioningrequestconfig_types.go)
[^apis-kueue-v1beta2-multikueue_types.go]: [`apis/kueue/v1beta2/multikueue_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/multikueue_types.go)
[^apis-kueue-v1alpha1-capacitybufferconfig_types.go]: [`apis/kueue/v1alpha1/capacitybufferconfig_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1alpha1/capacitybufferconfig_types.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/workload/workload.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
