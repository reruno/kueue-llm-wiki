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
  - id: pr-17781
    resource: https://github.com/kubernetes-sigs/kueue/pull/17781
  - id: pr-19416
    resource: https://github.com/kubernetes-sigs/kueue/pull/19416
  - id: cmd-kueue-app-server.go-capacitybuffer-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueue/app/server.go#L598-L616
  - id: pkg-controller-admissionchecks-capacitybuffer-ungater.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/ungater.go#L37-L78
  - id: pkg-controller-admissionchecks-capacitybuffer-admissioncheck_reconciler.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/admissioncheck_reconciler.go#L40-L79
  - id: apis-kueue-v1alpha1-capacitybufferconfig_types.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1alpha1/capacitybufferconfig_types.go
  - id: pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L133-L259
  - id: pkg-controller-admissionchecks-capacitybuffer-controller.go-pending-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L261-L315
  - id: pkg-controller-admissionchecks-capacitybuffer-controller.go-release-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L391-L454
  - id: pkg-controller-jobframework-reconciler.go-capacitybuffer-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L2600-L2611
  - id: pkg-workload-admissionchecks.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/admissionchecks.go#L36-L57
  - id: pkg-controller-admissionchecks-provisioning-controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/provisioning/controller.go#L1006-L1023
  - id: pkg-controller-jobframework-reconciler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2596-L2611
  - id: pr-19570
    resource: https://github.com/kubernetes-sigs/kueue/pull/19570
  - id: pkg-cache-scheduler-clusterqueue.go-delayflavors-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go
  - id: pr-19419
    resource: https://github.com/kubernetes-sigs/kueue/pull/19419
  - id: pr-19550
    resource: https://github.com/kubernetes-sigs/kueue/pull/19550
  - id: pr-19557
    resource: https://github.com/kubernetes-sigs/kueue/pull/19557
  - id: pr-19909
    resource: https://github.com/kubernetes-sigs/kueue/pull/19909
  - id: pr-20829
    resource: https://github.com/kubernetes-sigs/kueue/pull/20829
  - id: pkg-util-admissioncheck-admissioncheck.go-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/util/admissioncheck/admissioncheck.go#L242-L270
  - id: pkg-workload-evict.go-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/workload/evict.go#L252-L288
  - id: pkg-controller-core-workload_controller.go-backoff-4813
    resource: https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/core/workload_controller.go#L1041-L1049
  - id: pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/capacitybuffer/controller.go#L133-L315
generated: { by: kueue-llm-wiki/claude, at: "2026-12-25T09:33:22Z" }
x-code-commit: "48134195f871750f3274c47794605e682c3b5000"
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
3. **Admit.** When the Workload holds a quota reservation, is not evicted, and all its checks are `Ready`, the Workload controller sets `Admitted=True` with `workload.SyncAdmittedCondition`. With TAS, `SyncAdmittedCondition` also waits until no topology assignment is pending[^pkg-workload-admissionchecks.go-0d9e]. If all checks are already `Ready` when the scheduler reserves quota, the scheduler sets `Admitted` in the same write.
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
- `Retry`: the check cannot pass now. The Workload controller evicts the Workload with `Evicted` reason `AdmissionCheck`. The eviction write also sets all checks to `Pending` (`ResetChecksOnEviction`)[^pkg-workload-evict.go-4813]. Then Kueue stops the Job, releases the quota, and requeues the Workload after the backoff. If a check controller sets `Retry` again after the eviction, `reconcileBackoff` resets it to `Pending` before the requeue[^pkg-controller-core-workload_controller.go-backoff-4813]. An eviction by an AdmissionCheck also sets the queue-order timestamp to the eviction time ([queueing-strategy](queueing-strategy.md)). This state came from "ProvisioningRequest can fail; try again in a different flavor" ([issue #10660](https://github.com/kubernetes-sigs/kueue/issues/10660); the interaction of Retry with `PodsReadyTimeout` is hard). [Issue #10618](https://github.com/kubernetes-sigs/kueue/issues/10618) tracked a better reason for Retry.
- `Rejected`: terminal. The Workload controller sets the `DeactivationTarget` condition with reason `AdmissionCheck` and records an `AdmissionCheckRejected` event. Then Kueue deactivates the Workload.

The scheduler does not nominate a Workload that has a `Retry` or `Rejected` check. It requeues it with the `QuotaReserved` reason `PendingEvaluation` ([scheduler-internals: Phase 3](scheduler-internals.md#phase-3-nominate-flavor-assignment-and-preemption-targets)).

The Workload controller does not process the checks of a Concurrent Admission Parent. The Parent copies the checks of its admitted Variant ([concurrent-admission](concurrent-admission.md))[^pkg-controller-core-workload_controller.go].

## Check-applied updates

A check can populate `status.admissionChecks[].podSetUpdates` with extra labels, annotations, tolerations, or node selectors that must be merged into the job's PodTemplate at unsuspend time. The ProvisioningRequest check uses it to add the `consume-provisioning-request` and `provisioning-class-name` annotations. It also adds node selectors from `ProvisioningRequestConfig.spec.podSetUpdates`, with values from the `ProvisioningClassDetails` of the request[^pkg-controller-admissionchecks-provisioning-controller.go-0d9e]. MultiKueue does not use `podSetUpdates`. The job reconciler adds the MultiKueue worker Pod label when the Workload has the `MultiKueueOriginLabel`[^pkg-controller-jobframework-reconciler.go-0d9e].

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

## The CapacityBuffer check controller (pr-17781)

The CapacityBuffer check is Alpha. The `CapacityBufferACC` gate controls it (off by default, since 0.21). It waits for an autoscaler that implements the `CapacityBuffer` API (`autoscaling.x-k8s.io`), for example Karpenter, to report capacity before admission. Karpenter does not implement ProvisioningRequest. PR #17781 added Milestone 1 of KEP-5133[^pr-17781].

### Set-up

When the gate is on, `setupCapacityBuffers` calls `ServerSupportsCapacityBuffer`. If the API server serves the CapacityBuffer API and the alpha `CapacityBufferConfig` API, the manager starts two reconcilers: `capacitybuffer_workload` and `capacitybuffer_admissioncheck`. If not, the manager starts only `capacitybuffer_ungater`. This reconciler removes the `kueue.x-k8s.io/capacity-buffer` scheduling gate from each Pod, so that Pods gated before do not stay gated[^cmd-kueue-app-server.go-capacitybuffer-a3b8][^pkg-controller-admissionchecks-capacitybuffer-ungater.go-a3b8]. Note: the PR #17781 text says that the remover runs after the feature gate is disabled. In the code, nothing about CapacityBuffer runs when the gate is off.

The `capacitybuffer_admissioncheck` reconciler sets the `Active` condition of each AdmissionCheck with `controllerName: kueue.x-k8s.io/capacity-buffer`. If `spec.parameters` does not resolve to a `CapacityBufferConfig`, the condition is `False` with reason `BadParametersRef`. A config change requeues the checks that point to it[^pkg-controller-admissionchecks-capacitybuffer-admissioncheck_reconciler.go-a3b8].

### `CapacityBufferConfig` (`kueue.x-k8s.io/v1alpha1`, cluster-scoped)

| Field | Meaning |
| :--- | :--- |
| `managedResources` | Kueue makes a CapacityBuffer only for PodSets that request one of these resources (Pod-level, container or DRA logical resources, see `syncPendingCheck` below). Empty means all resources. If no PodSet requests one, the check is `Ready` with "the workload has no podsets requesting managed resources". |
| `timeoutSeconds` | The time from the quota reservation until the check goes to `Retry` (eviction and requeue). Unset means no limit. With TAS, it also limits the wait for the topology assignment after the check is `Ready`. That wait starts at the `Ready` transition. |
| `retryStrategy` | `backoffBaseSeconds` (default 60) and `backoffMaxSeconds` (default 1800) for the requeue after a timeout. |

[^apis-kueue-v1alpha1-capacitybufferconfig_types.go-a3b8]

### Reconcile of a Workload

`capacitybuffer_workload` reconciles Workloads. It also watches the CapacityBuffers that it owns, the AdmissionChecks, the configs, and the Pods with the `kueue.x-k8s.io/capacity-buffer-gated` annotation. It does these steps in this order[^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-a3b8]:

1. If the Workload is finished, evicted, or has no quota reservation, delete all its CapacityBuffers and stop. The autoscaler keeps capacity for a buffer until the buffer is deleted.
2. Delete the buffers of checks that the Workload no longer has.
3. For each CapacityBuffer check of the Workload:
   - If the check is `Ready` and the Workload is admitted, release the buffers (see below). The controller does not read the config in this case.
   - If the config is missing, set the check to `Pending` with "the check is not active".
   - If the check is `Ready` and TAS assignments are pending, apply the topology timeout.
   - If the check is `Pending`, run `syncPendingCheck`. A check in another state (`Retry`, or `Ready` before admission) is skipped. Kueue resets a `Retry` check to `Pending` when it evicts the Workload. The controller never sets `Rejected`.
   - If `syncPendingCheck` returns a create error, the loop does not stop. It keeps the state and goes to the next check. Thus a check whose timeout passed still goes to `Retry` while another check cannot create its buffers.
4. Write the new check states (`syncCheckStates`). Then return the joined create errors, so that the reconcile is retried with backoff.
5. If the Workload is admitted and has a CapacityBuffer check, ungate the Pods of each PodSet that has no buffer.

[^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-354e][^pr-19550] PR #19550 made the `Pending` guard explicit and moved the pending logic into `syncPendingCheck`. It did not change the behavior for the check states that the API allows.

`syncPendingCheck`[^pkg-controller-admissionchecks-capacitybuffer-controller.go-pending-a3b8]:

1. If the Workload is already admitted, the check is `Ready` with "the workload was admitted before the check was added" (`AdmittedBeforeCheckMessage`). Kueue makes no buffer and applies no timeout. Kueue adds a new check to admitted Workloads too, and a timeout would evict them. PR #19557 added this step. Before it, a timed check added to the ClusterQueue of a Workload that was admitted long ago went to `Retry` at once, and Kueue evicted the running Workload[^pr-19557]. The PR #19557 text also says that a ProvisioningRequest check added to an admitted Workload creates a request for the running Workload, and that a `Failed` request deactivates it. This is not confirmed in the code.
2. Select the PodSets with an assigned count above zero that request a managed resource. The matcher is `admissioncheck.PodUsesResources`, the same as for ProvisioningRequest. It reads the Pod-level `resources` (since PR #19909), the non-zero `ResourceUsage` of the `PodSetAssignment` (DRA logical resources, since PR #20829), and the container and init-container requests and limits. If no PodSet matches, the check is `Ready` with "the workload has no podsets requesting managed resources"[^pr-19909][^pr-20829][^pkg-util-admissioncheck-admissioncheck.go-4813].
3. `timeoutRemaining` measures `timeoutSeconds` from the quota reservation (`workload.QuotaReservedWaitTime`). If the timeout passed and some selected PodSet has no buffer that fits (`buffersReadyForPodSets`), set the check to `Retry`. This step runs before the buffers are created. Thus a Workload whose buffer cannot be created also releases its quota, for example when a foreign CapacityBuffer has the same name. The foreign buffer stays. Before PR #19419, the timeout started at the creation of the buffers and was checked only after creation. A buffer that could not be created kept the quota with no limit[^pr-19419][^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-354e]. The check covers each selected PodSet by name, not only the count of buffers. Thus a ready buffer of a PodSet that is no longer selected does not hide the timeout.
4. Create the missing buffers: one PodTemplate and one CapacityBuffer for each PodSet. The name is `CapacityBufferName(<workload>, <check>, <podset>)`. The buffer has `provisioningStrategy: buffer.x-k8s.io/active-capacity`, `replicas` equal to the assigned count, a controller owner reference to the Workload, and the labels `kueue.x-k8s.io/capacity-buffer-admission-check` and `kueue.x-k8s.io/capacity-buffer-podset`. An existing object with the same name that the Workload does not own is a `foreignObjectError`: the check stays `Pending` and Kueue records a `FailedCreate` event.
5. When each buffer has condition `Provisioning=True` with reason `FitsExistingCapacity`, set the check to `Ready`. The check also gets `podSetUpdates` that add the annotation `kueue.x-k8s.io/capacity-buffer-gated: "true"` to each selected PodSet.

### Scheduling gate and release of the buffers

A `PodSetUpdate` cannot set scheduling gates. Thus the check sets the annotation, and `addCapacityBufferGate` in `jobframework` changes it into the `kueue.x-k8s.io/capacity-buffer` scheduling gate when the job starts. It does this only when `CapacityBufferACC` is on[^pkg-controller-jobframework-reconciler.go-capacitybuffer-a3b8]. The gate stays in the Pod template while the Workload is admitted, so a replacement Pod is ungated too.

`releaseCapacityBuffers` deletes the buffer of a PodSet when the count of non-terminated Pods of the PodSet is at least the assigned count. It also deletes a buffer whose PodSet or assignment is gone. Then `ungatePods` removes the gate from the Pods of each PodSet that has no buffer. Thus the capacity stays protected while the Pods are created. A JobSet with the `InOrder` startup policy keeps the buffer of its later replicated jobs until their Pods exist. Plain Pods exist before admission and cannot get a gate, so ungated Pods count too[^pkg-controller-admissionchecks-capacitybuffer-controller.go-release-a3b8]. The autoscaler refills a buffer whose capacity Pods use, so Kueue deletes the buffer and does not keep it for the Pods.

### TAS assigns the topology after the check is `Ready` (pr-19570)

With `CapacityBufferACC` and `TopologyAwareScheduling` on, TAS delays the topology assignment on each flavor that a CapacityBuffer check covers, as for ProvisioningRequest. The scheduler reserves quota with `DelayedTopologyRequest=Pending`. The second pass assigns the topology after the check is `Ready`[^pkg-cache-scheduler-clusterqueue.go-delayflavors-354e]. Before PR #19570, TAS tried to place the Pods at quota reservation. On a flavor without nodes, the Workload failed with "no topology domains" and the check never ran[^pr-19570].

The ClusterQueue keeps CapacityBuffer checks in their own list. Thus a ClusterQueue with MultiKueue and CapacityBuffer checks does not get the `MultiKueueWithProvisioningRequest` reason[^pkg-cache-scheduler-clusterqueue.go-delayflavors-354e]. If the topology never fits after the check is `Ready`, the check goes to `Retry` after `timeoutSeconds` with "the topology was not assigned within <n>s after the check became Ready". Without `timeoutSeconds`, the Workload keeps its quota and buffers with no limit[^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-a3b8][^pr-19570].

### A deleted config does not reset an admitted Workload (pr-19416)

Before PR #19416, a deleted `CapacityBufferConfig` set each check that used it to `Pending`, also a `Ready` check of an admitted Workload. Kueue does not evict an admitted Workload for a `Pending` check. But the controller released buffers and ungated Pods only while the check was `Ready`. Thus a Workload that was still starting, for example an `InOrder` JobSet, kept its buffer, and its later Pods stayed gated until the config was created again. Now, for an admitted Workload with a `Ready` check, the controller releases the buffers before it looks up the config. A check of a Workload that is not admitted still goes back to `Pending`[^pr-19416][^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-a3b8].

The PodTemplate comparison, the shared PodTemplate fixes and the buffer names are in [provisioning-request](provisioning-request.md).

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
[^pr-17781]: [PR #17781](https://github.com/kubernetes-sigs/kueue/pull/17781)
[^pr-19416]: [PR #19416](https://github.com/kubernetes-sigs/kueue/pull/19416)
[^cmd-kueue-app-server.go-capacitybuffer-a3b8]: [`cmd/kueue/app/server.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/kueue/app/server.go#L598-L616)
[^pkg-controller-admissionchecks-capacitybuffer-ungater.go-a3b8]: [`pkg/controller/admissionchecks/capacitybuffer/ungater.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/ungater.go#L37-L78)
[^pkg-controller-admissionchecks-capacitybuffer-admissioncheck_reconciler.go-a3b8]: [`pkg/controller/admissionchecks/capacitybuffer/admissioncheck_reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/admissioncheck_reconciler.go#L40-L79)
[^apis-kueue-v1alpha1-capacitybufferconfig_types.go-a3b8]: [`apis/kueue/v1alpha1/capacitybufferconfig_types.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/apis/kueue/v1alpha1/capacitybufferconfig_types.go)
[^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-a3b8]: [`pkg/controller/admissionchecks/capacitybuffer/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L133-L259)
[^pkg-controller-admissionchecks-capacitybuffer-controller.go-pending-a3b8]: [`pkg/controller/admissionchecks/capacitybuffer/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L261-L315)
[^pkg-controller-admissionchecks-capacitybuffer-controller.go-release-a3b8]: [`pkg/controller/admissionchecks/capacitybuffer/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/admissionchecks/capacitybuffer/controller.go#L391-L454)
[^pkg-controller-jobframework-reconciler.go-capacitybuffer-a3b8]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobframework/reconciler.go#L2600-L2611)
[^pkg-workload-admissionchecks.go-0d9e]: [`pkg/workload/admissionchecks.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/admissionchecks.go#L36-L57)
[^pkg-controller-admissionchecks-provisioning-controller.go-0d9e]: [`pkg/controller/admissionchecks/provisioning/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/admissionchecks/provisioning/controller.go#L1006-L1023)
[^pkg-controller-jobframework-reconciler.go-0d9e]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2596-L2611)
[^pr-19570]: [PR #19570](https://github.com/kubernetes-sigs/kueue/pull/19570)
[^pr-19419]: [PR #19419](https://github.com/kubernetes-sigs/kueue/pull/19419)
[^pr-19550]: [PR #19550](https://github.com/kubernetes-sigs/kueue/pull/19550)
[^pr-19557]: [PR #19557](https://github.com/kubernetes-sigs/kueue/pull/19557)
[^pr-19909]: [PR #19909](https://github.com/kubernetes-sigs/kueue/pull/19909)
[^pr-20829]: [PR #20829](https://github.com/kubernetes-sigs/kueue/pull/20829)
[^pkg-util-admissioncheck-admissioncheck.go-4813]: [`pkg/util/admissioncheck/admissioncheck.go` (`PodUsesResources`)](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/util/admissioncheck/admissioncheck.go#L242-L270)
[^pkg-workload-evict.go-4813]: [`pkg/workload/evict.go` (`prepareForEviction`, `ResetChecksOnEviction`)](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/workload/evict.go#L252-L288)
[^pkg-controller-core-workload_controller.go-backoff-4813]: [`pkg/controller/core/workload_controller.go` (`reconcileBackoff`)](https://github.com/kubernetes-sigs/kueue/blob/48134195f871750f3274c47794605e682c3b5000/pkg/controller/core/workload_controller.go#L1041-L1049)
[^pkg-controller-admissionchecks-capacitybuffer-controller.go-reconcile-354e]: [`pkg/controller/admissionchecks/capacitybuffer/controller.go` (`Reconcile`, `syncPendingCheck`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/admissionchecks/capacitybuffer/controller.go#L133-L315)
[^pkg-cache-scheduler-clusterqueue.go-delayflavors-354e]: [`pkg/cache/scheduler/clusterqueue.go` (`capacityBufferAdmissionChecks`, `flavorsWithProvReqAdmissionCheck`)](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/cache/scheduler/clusterqueue.go)
