---
type: Concept
title: Workload effective resources (LimitRange, RuntimeClass, pod-level requests)
description: "Before a workload's requests are counted against quota or validated, Kueue derives an *effective* PodSpec from external inputs (RuntimeClass overhead, limits-as-requests, namespace `LimitRange` defaults). Since pr-15284 (v0.20) this effective view is stored in `workload.Info` and constructed in one place; the old per-call `AdjustResources` on a deep-copied Workload is gone from the code. The stored API object is never rewritten."
tags: [core-api-objects]
sources:
  - id: pr-15284
    resource: https://github.com/kubernetes-sigs/kueue/pull/15284
  - id: pr-16129
    resource: https://github.com/kubernetes-sigs/kueue/pull/16129
  - id: pr-16047
    resource: https://github.com/kubernetes-sigs/kueue/pull/16047
  - id: pr-15736
    resource: https://github.com/kubernetes-sigs/kueue/pull/15736
  - id: pr-14958
    resource: https://github.com/kubernetes-sigs/kueue/pull/14958
  - id: issue-14964
    resource: https://github.com/kubernetes-sigs/kueue/issues/14964
  - id: issue-14965
    resource: https://github.com/kubernetes-sigs/kueue/issues/14965
  - id: issue-14255
    resource: https://github.com/kubernetes-sigs/kueue/issues/14255
  - id: issue-15702
    resource: https://github.com/kubernetes-sigs/kueue/issues/15702
  - id: issue-13911
    resource: https://github.com/kubernetes-sigs/kueue/issues/13911
  - id: issue-16095
    resource: https://github.com/kubernetes-sigs/kueue/issues/16095
  - id: pr-14520
    resource: https://github.com/kubernetes-sigs/kueue/pull/14520
  - id: pkg-workload-effective_resources.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/effective_resources.go
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/workload.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: pr-17354
    resource: https://github.com/kubernetes-sigs/kueue/pull/17354
  - id: pr-17424
    resource: https://github.com/kubernetes-sigs/kueue/pull/17424
  - id: pr-17443
    resource: https://github.com/kubernetes-sigs/kueue/pull/17443
  - id: pr-17444
    resource: https://github.com/kubernetes-sigs/kueue/pull/17444
  - id: issue-17422
    resource: https://github.com/kubernetes-sigs/kueue/issues/17422
  - id: pr-17090
    resource: https://github.com/kubernetes-sigs/kueue/pull/17090
  - id: pr-17803
    resource: https://github.com/kubernetes-sigs/kueue/pull/17803
  - id: pr-17864
    resource: https://github.com/kubernetes-sigs/kueue/pull/17864
  - id: pr-17867
    resource: https://github.com/kubernetes-sigs/kueue/pull/17867
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: issue-18722
    resource: https://github.com/kubernetes-sigs/kueue/issues/18722
  - id: issue-18800
    resource: https://github.com/kubernetes-sigs/kueue/issues/18800
  - id: pr-18723
    resource: https://github.com/kubernetes-sigs/kueue/pull/18723
  - id: issue-15735
    resource: https://github.com/kubernetes-sigs/kueue/issues/15735
  - id: issue-16486
    resource: https://github.com/kubernetes-sigs/kueue/issues/16486
  - id: pr-16479
    resource: https://github.com/kubernetes-sigs/kueue/pull/16479
  - id: pr-18931
    resource: https://github.com/kubernetes-sigs/kueue/pull/18931
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pkg-scheduler-flavorassigner-flavorassigner.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go
  - id: pr-14967
    resource: https://github.com/kubernetes-sigs/kueue/pull/14967
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: pkg-workload-effective_resources.go-L113
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/effective_resources.go#L113
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:37:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Workload effective resources (LimitRange, RuntimeClass, pod-level requests)

## One construction path: `workload.Info` holds the effective view (pr-15284)

Previously each producer had to remember to deep-copy the Workload and call `AdjustResources`; a missed entry point gave the same Workload different requests on creation, requeue or restart, and validation and DRA could consume different views (bugs #10158, #9939, #14433; umbrella issue-14964.md). Now:

- `Info.Obj` keeps the **API representation** unchanged. `Info.EffectivePodSpecs` holds full effective PodSpecs, stored **only when they differ** from the originals; `Info.PodSpec(i)` / `PodSpecByName(name)` return the effective (read-only) spec or fall back to the raw one.
- `NewInfoFromClient(ctx, client, wl, opts...)` / `Info.UpdateFromClient` resolve the inputs and build the view in one go: `ResolveAdjustmentInputs` reads the RuntimeClass (`overhead.podFixed`) of each PodSet that sets `runtimeClassName`, also when the PodSet has an explicit `overhead`, and lists the namespace's LimitRanges that have container- or pod-type items (via the `LimitRangeHasContainerOrPodType` index), then `applyAdjustmentsToPodSpec` applies, **in this order**: RuntimeClass overhead (for each resource, the larger of the class overhead and the PodSet `overhead`)[^pkg-workload-effective_resources.go-L113]; limits copied into missing requests (mirrors API-server defaulting, including pod-level `resources` when `PodLevelResources` is used); LimitRange `Default` and `DefaultRequest` for whatever is still unset (mirrors the LimitRanger plugin; pod-type items apply to pod-level resources). `NewInfo` with `WithAdjustmentInputs` is the client-free variant.
- The effective view feeds validation, DRA request detection/conversion, the scheduling hash, TAS accounting and the WAS simulation template ([dra](dra.md), [topology-aware-scheduling](topology-aware-scheduling.md), [scheduler-internals](scheduler-internals.md)). Defaults are refreshed on normal updates; the same snapshot is deliberately kept across DRA preprocessing and enqueueing (including requeue after backoff), scheduler *assume*, and TAS cache resync so a Workload cannot change requests mid-cycle.
- Reserved quota still comes from `status.admission.podSetAssignments[].resourceUsage`, not from the effective view. `resourceTransformations` stay at the existing total-request stage ([resource-transformer](resource-transformer.md)). There are no CRD changes.
- Because effective requests can change independently of the Workload object, the scheduling-equivalence hash folds `TotalRequests.Requests` in ([scheduler-internals: Scheduling-equivalence hash: what it does and does not include](scheduler-internals.md#scheduling-equivalence-hash-what-it-does-and-does-not-include), pr-14958).
- The old `AdjustResources` function is gone from the code. Only comments in `effective_resources.go` and in some integration tests still name it[^pkg-workload-effective_resources.go].
- **Release lines.** pr-15284 shipped in v0.20.0. It was backported to **release-0.19** as pr-17354 (merged 2026-10-16, after v0.19.9; release note NONE), adapted because DRA requeue pairing (#14562) and the flavorassigner TAS-usage extraction had landed there in the meantime; e.g. `requeueWorkloadLocked` now builds a fresh Info with `NewInfoFromClient` and reuses its `EffectivePodSpecs`[^pr-17354].
- **"Differs" is a narrow comparison (pr-17424).** `effectivePodSpecs` decides whether to store effective specs with `adjustedFieldsDiffer`, which compares only the fields `applyAdjustmentsToPodSpec` writes: `Overhead`, pod-level `Resources`, and each init and regular container's `Resources`. Comparing whole PodSpecs dominated the cost of building an Info (`effectivePodSpecs` 2.54 s to 0.76 s, `Info.Update` 8.49 s to 4.98 s in the performance scheduler; 5.7x faster on a pod with init container, sidecar, env and volumes). Invariant: keep `adjustedFieldsDiffer` in sync with `applyAdjustmentsToPodSpec` when adding an adjustment. The same PR makes the Workload controller's DRA check build a full Info only when a DeviceClass backs an extended resource ([dra](dra.md)). Backports pr-17444 (0.20) and pr-17443 (0.19), shipped in v0.20.3 / v0.19.10[^pr-17424][^pkg-workload-effective_resources.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].
- **Overhead sign.** Since pr-17090 the Workload webhook rejects negative `overhead` under `WorkloadValidateResourcesAreNonNegative`, so overhead can no longer offset container requests in the charge ([workload: Negative Pod overhead is rejected (pr-17090, fixes issue-13991)](workload.md#negative-pod-overhead-is-rejected-pr-17090-fixes-issue-13991)).

## Pod-level requests never undercount containers (pr-16047)

For a hand-written Workload with `PodLevelResources`, `resourcehelpers.PodRequests` let an explicit pod-level request *replace* the container total, so `resources.requests.cpu: "0"` next to a container asking for 8 CPU reserved zero quota (the apiserver rejects that shape on a Pod, but nothing checks it on `podSets[].template.spec`). The shared `PodRequests` helper now takes the effective pod-level request, keeps **at least Kubernetes' `AggregateContainerRequests`** (regular, init and restartable init containers), then adds Pod overhead. Valid PodSpecs are unaffected; already-admitted Workloads keep the usage recorded in `status.admission`[^pr-16047][^issue-14255].

Open, pre-existing: `UseLimitsAsMissingRequestsInPod` defaults a missing pod-level *request* from the pod-level *limit* even when the aggregate container request is smaller, so Kueue can charge 4 CPU where the API server would create the Pod with a pod-level request of 1 CPU[^issue-15702].

## LimitRange constraints are enforced at admission only

The scheduler validates a candidate with `workload.ValidateAdmissibility` → `ValidateLimitRange`. A Workload whose requests exceed a container `max` (or fall below `min`) is rejected with **`resources didn't satisfy LimitRange constraints`** (reason `Misconfigured` with [unadmitted-workloads-observability](unadmitted-workloads-observability.md) on). `max`/`min` are constraints, not defaults, so they leave **no trace in the effective resources**: a constraint-only LimitRange change produces a byte-identical effective spec[^issue-14965].

## LimitRange changes now wake rejected and in-flight Workloads

The earlier gotcha (relaxing `max`/`min` or deleting a LimitRange did not requeue rejected Workloads because `PushOrUpdate` only woke a parked Workload when the recomputed spec differed) is fixed. PR #14967 added the comparison of the constraint fields and closed issue #14965[^pr-14967]. pr-16129 changed it later. `resourceUpdatesHandler` on the Workload controller (watches LimitRange and RuntimeClass) now, on create/update/delete of a LimitRange, calls `notifyForLimitRangeSchedulingChange`, which compares each `LimitRangeItem`'s `Type`, `Max`, `Min`, `Default`, `DefaultRequest` and `MaxLimitRequestRatio`; if any changed it calls `retryInadmissibleForNamespace`, listing pending Workloads (index `WorkloadQuotaReservedKey=False`) in the namespace and issuing `NotifyRetryInadmissible` for each ClusterQueue that has them. It also runs `queueReconcileForPending`, which refreshes each pending Workload's `Info` (skipping DRA Workloads, which are re-reconciled instead)[^pkg-controller-core-workload_controller.go].

pr-16129 (fixes issue-16095; backports pr-16243/0.19, pr-16244/0.18) closed the remaining race: a Workload popped by the scheduler ("in flight") while a LimitRange changed could become inadmissible from a stale evaluation because nobody told the queue to retry. LimitRange create/update/delete events now go through the scheduling-change notification (the comparison includes `Default` and `DefaultRequest`) and it also records the change for Workloads currently checked out by the scheduler, so they return to the active queue instead of being parked. The flaky integration spec `Scheduling hash freshness across LimitRange changes` was the symptom.

**DeviceClass changes and LimitRange defaults (pr-17803).** The Workload extended-resource index (`WorkloadExtendedResourceKey`) is built from the raw spec, so it misses requests that exist only through a LimitRange `default` or `defaultRequest`. A DeviceClass created for such a name therefore did not wake the Workload. Now the DeviceClass handler also re-reconciles the pending Workloads (`queueReconcileForPending`) in every namespace whose **container**-type LimitRange items default one of the affected names (`namespacesWithDefaultedResources`). Backports pr-17864 (release-0.20) and pr-17867 (release-0.19) shipped in v0.20.4 and v0.19.11[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. Details: [dra](dra.md)[^pr-17803][^pkg-controller-core-workload_controller.go].

(A proposal to cache RuntimeClasses in the queue manager, issue-13911.md, is closed, but `ResolveAdjustmentInputs` in this snapshot still reads them through the client.)

## Inflight bookkeeping is per Workload (pr-15844)

The queue layer used to track a single inflight (popped) Workload per ClusterQueue. pr-15844 keys `inflight` by `workload.Reference` (`ForgetInflightByKey`, `HasInflight`, `DumpInflight`), adjusts lifecycle and scheduling-hash handling, and adds inflight state to the queue dump. Scheduling behaviour is unchanged; it is prep work so the fair-sharing refill KEP can pop several heads per cycle. See [cache-architecture: `RequeueWorkload` owns the inflight cleanup](cache-architecture.md#requeueworkload-owns-the-inflight-cleanup).

## Webhook message for non-divisible usage (pr-15736)

Validation of `admission.podSetAssignments[].resourceUsage` (must be a multiple of the assigned count) formatted the `*int32` pointer instead of the count ("is not a multiple of 21678974853132"); it now prints the actual count[^issue-15735][^pr-15736].

## Large amounts

A PodSet total is `per-pod * count`; since pr-16479 (v0.21.0)[^CHANGELOG-CHANGELOG-0.21.md] the in-memory `Requests` are exact `resources.Amount` values, not saturating `int64` (see [scheduler-internals](scheduler-internals.md)). The `Unlimited` sentinel problem that used to make a total landing exactly on `MaxInt64` corrupt usage accounting was removed by making amounts exact. See [cache-architecture: Quota amounts are exact past int64 (pr-15026)](cache-architecture.md#quota-amounts-are-exact-past-int64-pr-15026).

**Partial admission scales from the per-Pod request**[^pr-14520] (part of [issue #14371](https://github.com/kubernetes-sigs/kueue/issues/14371); shipped v0.20.1 / v0.19.8 as [#16519](https://github.com/kubernetes-sigs/kueue/issues/16519) / [#16520](https://github.com/kubernetes-sigs/kueue/issues/16520) per CHANGELOG). At the time, PodSet `Requests` was an `int64` sum that saturated at `MaxInt64`. `PodSetResources.ScaledTo` rebuilt the request for a smaller count as `total / oldCount * newCount`, which is meaningless once the total has saturated. Example: 3 Pods at 4e18 each saturate the total; against a 7e18 quota, partial admission tried 2 Pods, computed `MaxInt64/3*2 = 6148914691236517204`, saw it fit, and admitted 2 Pods that really need 8e18. The pending path now multiplies the stored per-Pod request (`PerPodRequests`) by the new count. The admitted path (`totalRequestsFromAdmission`) has no per-Pod value and still divides the admitted total. Because partial admission now depends on `PerPodRequests`, `computeSchedulingHash` and `sameHashedRequests` read it too. Otherwise two pending Workloads that differ only in per-Pod **DRA** charges (DRA charges only through the total) could share an equivalence hash once saturated, and in `BestEffortFIFO` one could drag the other to inadmissible. **Correction (2026-10-21)**: `Requests` themselves became exact when pr-16479 merged (fixes issue-16405), so the quota check now sees the real total. What remains is the API write: the admitted total is stored in `status.admission.podSetAssignments[].resourceUsage` as a `Quantity`, which caps a non-CPU total at `MaxInt64`. Before pr-17195, the webhook rejected that value when it was not a multiple of the count, and the scheduler retried without a condition[^issue-16486][^pr-16479]. pr-17195 (v0.21) fixed it. The flavor assigner ([`unrecordableUsage`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go#L793)) now returns NoFit when a `Quantity` cannot hold the total. The scheduler then sets `QuotaReserved=False` with the reason `UnrecordableResourceUsage`, and the Workload stays inadmissible. The quota check still uses the exact total[^pr-17195][^pkg-scheduler-flavorassigner-flavorassigner.go].

## LimitRange `type: Pod` max is checked against limits too (v0.21 main)

`ValidatePodSpec` compared a Pod-type LimitRange `max` only with the summed Pod *requests*; LimitRanger also checks summed Pod *limits*, so a Workload with limits above the max was admitted, took quota and then every Pod creation was forbidden. The check now uses the max of Pod requests and Pod limits, like the container branch. Pod limits come from `resourcehelpers.PodLimits` with overhead excluded (LimitRanger does not add overhead to limits); sidecar init containers are counted as LimitRanger counts them. The message stays `requests must not be above the limitRange max`; the Workload is inadmissible with the LimitRange message and reserves no quota[^pr-18723] (fixes [issue #18722](https://github.com/kubernetes-sigs/kueue/issues/18722)).

**`maxLimitRequestRatio` is now checked (pr-18931, fixes issue-18800; backported as pr-19256 to release-0.20, shipped in v0.20.8, and as pr-19257 to release-0.19, shipped in v0.19.15)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].** `limitrange.Summarize` always merged the ratio, but `ValidatePodSpec` checked only `max` and `min`, so a Workload exceeding it was admitted, took quota, and then every Pod creation was forbidden (`cpu max limit to request ratio per Container is 2, but provided ratio is 4.000000`). `ValidatePodSpec` now mirrors LimitRanger:

- `type: Container`: each container and init container, from its own requests and limits.
- `type: Pod`: summed Pod requests against summed Pod limits, overhead excluded from both (the limits are the ones the Pod `max` check already computes).
- The request, limit and maximum are first rounded **up to milli units** (whole units on overflow), as LimitRanger in Kubernetes 1.35-1.37 does, and then compared exactly on decimal quantities (`limit > request * maxLimitRequestRatio`), not with float64 division. So maximum `2.0001`, request `1`, limit `2001m` is accepted, as in the API server.
- Resources lacking a non-zero request **and** a non-zero limit are skipped, consistent with how the `max`/`min` checks treat missing keys (LimitRanger itself rejects those Pods; Kueue does not).
- A violation is a `field.Invalid` and the Workload is inadmissible with the LimitRange message[^pr-18931].

## Related pages

- [workload](workload.md) — where `Info` lives.
- [admission](admission.md) — where `ValidateAdmissibility` runs.
- [queueing-strategy](queueing-strategy.md) — why the requeue reason decides whether a rejection is a stall.
- [cache-architecture](cache-architecture.md) — queue manager caches and the quota `Amount` type.
- [dra](dra.md) — consumer of the effective view.
- [resource-transformer](resource-transformer.md) — the other rewrite of workload requests into quota units.

[^pr-17354]: [PR #17354](https://github.com/kubernetes-sigs/kueue/pull/17354)
[^pr-17424]: [PR #17424](https://github.com/kubernetes-sigs/kueue/pull/17424)
[^pkg-workload-effective_resources.go]: [`pkg/workload/effective_resources.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/effective_resources.go)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-16047]: [PR #16047](https://github.com/kubernetes-sigs/kueue/pull/16047)
[^issue-14255]: [issue #14255](https://github.com/kubernetes-sigs/kueue/issues/14255)
[^issue-15702]: [issue #15702](https://github.com/kubernetes-sigs/kueue/issues/15702)
[^issue-14965]: [issue #14965](https://github.com/kubernetes-sigs/kueue/issues/14965)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^pr-17803]: [PR #17803](https://github.com/kubernetes-sigs/kueue/pull/17803)
[^issue-15735]: [issue #15735](https://github.com/kubernetes-sigs/kueue/issues/15735)
[^pr-15736]: [PR #15736](https://github.com/kubernetes-sigs/kueue/pull/15736)
[^pr-14520]: [PR #14520](https://github.com/kubernetes-sigs/kueue/pull/14520)
[^issue-16486]: [issue #16486](https://github.com/kubernetes-sigs/kueue/issues/16486)
[^pr-17195]: [PR #17195](https://github.com/kubernetes-sigs/kueue/pull/17195)
[^pkg-scheduler-flavorassigner-flavorassigner.go]: [pkg/scheduler/flavorassigner/flavorassigner.go](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/scheduler/flavorassigner/flavorassigner.go#L793)
[^pr-16479]: [PR #16479](https://github.com/kubernetes-sigs/kueue/pull/16479)
[^pr-18723]: [PR #18723](https://github.com/kubernetes-sigs/kueue/pull/18723)
[^pr-18931]: [PR #18931](https://github.com/kubernetes-sigs/kueue/pull/18931)
[^pr-14967]: [PR #14967](https://github.com/kubernetes-sigs/kueue/pull/14967)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md#L508)
[^pkg-workload-effective_resources.go-L113]: [`pkg/workload/effective_resources.go#L113`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/effective_resources.go#L113)
