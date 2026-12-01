# AdmissionCheck

**Summary**: An AdmissionCheck is a pluggable gate that runs after QuotaReservation and before the Workload is `Admitted`. Checks can gate on capacity (ProvisioningRequest / cluster-autoscaler), dispatch ([[multikueue]]), or any custom condition. A [[cluster-queue]] lists the checks it requires; each must pass for the Workload to proceed.

**Sources**: pr-20013.md, issue-20010.md, pr-20023.md, pr-20024.md, pr-20025.md, pr-20026.md, `raw/github/kubernetes-sigs__kueue/` (this update: pr-16514.md), `raw/kueue/pkg/controller/elasticjobs/elastic_job_ungater.go`., pr-18116.md, pr-18021.md, issue-17899.md; 2026-12-01 batch: pr-19940.md, issue-19939.md

**Last updated**: 2026-12-01

---

## Shape

`AdmissionCheck` is a cluster-scoped CRD identifying a controller that will supply Ready status per Workload. Key fields:

- `spec.controllerName` — the unique name the owning controller filters on.
- `spec.parameters` — a ref to a controller-specific config object (e.g. `ProvisioningRequestConfig`).

A [[cluster-queue]]'s `spec.admissionChecksStrategy.admissionChecks[]` references AdmissionChecks by `name`; an optional `onFlavors` list applies a check only to specific ResourceFlavors (v1beta1's plain `spec.admissionChecks` list was removed in v1beta2), so a CQ can gate an `h100` flavor on a ProvisioningRequest while leaving `cpu-on-demand` ungated.

## Built-in check types

- **ProvisioningRequest** — the canonical check. Kueue creates a `ProvisioningRequest` (Cluster Autoscaler API); when `Provisioned=True`, the check passes. Used to gate admission on node availability (e.g. GPU-class nodes). See [[provisioning-request]] for the controller, `ProvisioningRequestConfig`, DWS mode, and tolerations flow-through.
- **MultiKueue** — the check that dispatches a Workload to a worker cluster. See [[multikueue]].

## Check results and retry

Each check writes to `status.admissionChecks[].state` as one of:

- `Pending` — not yet evaluated.
- `Ready` — check passed. If all checks are Ready, Workload is `Admitted`.
- `Retry` — check cannot pass right now; evict the Workload and requeue. Was motivated by "ProvisioningRequest can fail; try again in a different flavor" ([[issue-10660]] — interaction of Retry with PodsReadyTimeout is tricky). Improving the surfaced reason for Retry was tracked in [[issue-10618]].
- `Rejected` — terminal. Workload is deactivated.

## Check-applied updates

A check can populate `status.admissionChecks[].podSetUpdates` with extra labels, annotations, tolerations, or node selectors that must be merged into the job's PodTemplate at unsuspend time. This is how ProvisioningRequest injects node-affinity to the specific provisioned capacity block, and how MultiKueue labels worker-cluster workloads.

**Correction (2026-10-21)**: the updates live in the Workload **status**, at `status.admissionChecks[].podSetUpdates[]` (each entry is keyed by PodSet `name`), not in `spec`. Code reads them from `wl.Status.AdmissionChecks[*].PodSetUpdates` (source: elastic_job_ungater.go; [[topology-aware-scheduling]] NodeHotSwap section). Other consumers besides the unsuspend-time template merge:

- **Elastic Pods created before the template was stamped** get the updates directly from the elastic ungater. Since v0.20.1, *every* annotation and node-selector entry of the matching `PodSetUpdates` is copied, and conflicting values across checks are an error (source: pr-16514.md). See [[elastic-jobs]] and [[provisioning-request]].
- TAS NodeHotSwap and the WAS simulator merge `PodSetUpdates` tolerations and node selectors into the effective PodSpec they evaluate (see [[topology-aware-scheduling]]).

## Per-flavor checks

`admissionChecksStrategy` lets an admin apply a check only to specific ResourceFlavors — e.g. run ProvisioningRequest for an autoscaled flavor but not a pre-provisioned one. See [[provisioning-request]] for the canonical use case.

## A `Rejected` check during an in-flight eviction

`reconcileCheckBasedEviction` bailed out on `IsEvicted` **before** either of its branches, so an AdmissionCheck flipped to `Rejected` while an eviction was already in flight was silently dropped: no `DeactivationTarget`, no event, and the Workload kept `Admitted=True` sitting next to a `Rejected` check.

[[pr-14309]] (fixes #10807; cherry-pick [[pr-14871]]) moves the `IsEvicted` guard **below** the `Rejected` branch so it only protects the `Retry` path:

| Case | Workload state | Before | After |
|---|---|---|---|
| `Rejected` check, evicted | evicting | ignored — nothing written | deactivated + event |
| `Rejected` check, not evicted | — | deactivated + event | unchanged |
| `Retry` check, evicted | evicting | skipped | unchanged — still skipped |

The guard is *moved* rather than deleted because a `Retry` must not evict a Workload that is already being evicted. Rejection is terminal, and `SetDeactivationTarget` writes a condition whose consumer flips `spec.Active=false` independently of `Evicted`; `apimeta.SetStatusCondition` makes repeat reconciles a no-op, so no extra API requests. Easiest to hit under [[multikueue]] — a worker-side eviction flips the MultiKueue check to `Retry`, which evicts the manager Workload and resets every check to `Pending` — but the handling is not MultiKueue-specific.

**`DeactivationTarget` message truncation** (source: pr-19940.md, fixes issue-19939.md; merged 2026-11-30). When checks are rejected, the workload controller builds the `DeactivationTarget` condition message from *every* rejected check's message, and each check message can already be up to 32768 bytes. `workload.SetDeactivationTarget` stored the message untruncated, so it could exceed the CRD `maxLength: 32768`; the API server then rejected the status patch on every retry and the Workload was never deactivated, staying active with its quota reserved. `SetDeactivationTarget` now passes the message through `api.TruncateConditionMessage`, like every other condition setter in `pkg/workload/workload.go`. The MultiKueue workload reconciler therefore no longer truncates its `Evicted on manager: ...` message itself (stored text unchanged). Invariant for new condition setters: truncate through `api.TruncateConditionMessage`. The rune-boundary (valid UTF-8) fix for the truncation helper shipped separately as #20013 (below).

**Truncation is rune-aware (pr-20013, fixes issue-20010; merged 2026-11-30; cherry-picked to release-0.21 as pr-20024 and release-0.20 as pr-20026).** `truncateMessage` in `pkg/util/api/api.go`, behind `api.TruncateConditionMessage` (limit 32768 bytes) and `api.TruncateEventMessage` (limit 1024 bytes), cut at the fixed byte offset `limit - len(" ...")` and appended `" ..."`. If that offset fell inside a multi-byte UTF-8 character the message ended with a partial character, which is not valid UTF-8 and became U+FFFD when serialized. Example: 10923 `€` (3 bytes each, 32769 bytes) was cut at byte 32764, inside the 10922nd `€`. The cut now moves back to the nearest rune start, so the result is valid UTF-8 and still within the limit; ASCII messages are cut exactly as before. This affects every caller (AdmissionCheck messages, ProvisioningRequest conditions and error strings, DQO conditions, DRA failure events), but only for over-limit messages with a multi-byte character at the cut. Tests: `TestTruncateConditionMessage` and `TestTruncateEventMessage` in `pkg/util/api/api_test.go`. The `DeactivationTarget` truncation fix (pr-19940) is also cherry-picked to release-0.21 (pr-20023) and release-0.20 (pr-20025) (source: pr-20013.md, issue-20010.md, pr-20023.md, pr-20024.md, pr-20025.md, pr-20026.md).

Follow-up [[pr-14874]] fixed the matching reactivation path for derived `DeactivatedDueTo<Cause>` reasons; see [[workload#Reactivation matches deactivation reasons by prefix]].

## `observedGeneration` on the `Active` condition

An AdmissionCheck reconciler that skips the status write when status/reason/message are unchanged leaves `observedGeneration` stale after a parameter change that happens to preserve the health result. Fixed for the MultiKueue check in [[pr-14838]]; see [[multikueue#AdmissionCheck `observedGeneration` is refreshed on config change]].

## Retry backoff applies only after the quota reservation is released (pr-18116)

When a check sets `Retry` with a delayed retry, the Workload controller records `requeueAt` and returns early on later reconciles until that deadline. That early return used to come **before** eviction, so the Workload kept its quota and topology reservations during the whole delay. The backoff is now applied only once the quota reservation has been released: the normal eviction path suspends the Job and releases reservations when the Job is inactive, other workloads can use the capacity while the original waits, and the original cannot reserve again until the backoff expires. This restores the ordering in KEP-3258 (source: pr-18116.md).

## Repeated `podSetUpdates` for one PodSet are rejected (pr-18021)

Job start and the TAS node controller apply only the **first** `podSetUpdates` entry for a PodSet, while TAS placement applies **all** of them, so an admission check that wrote two entries for the same PodSet could make TAS place Pods on a node whose taint the started Pods do not tolerate (issue-17899). The Workload webhook rejects more than one entry per PodSet within one check, behind the `WorkloadValidateUniquePodSetUpdates` gate (Beta, default on). On update, a list identical to the old object is still allowed so existing Workloads with repeats can be updated and finalized. Controllers writing several entries must merge them into one or the gate must be disabled (source: pr-18021.md, issue-17899.md).

## Related pages

- [[admission]] — the two-phase state machine checks live in.
- [[cluster-queue]] — where checks are declared.
- [[provisioning-request]] — the canonical capacity-gating check.
- [[multikueue]] — the canonical multi-cluster dispatch check.
- [[concurrent-admission]] — **[Alpha]** Variant Workloads can run different checks per flavor in parallel.
