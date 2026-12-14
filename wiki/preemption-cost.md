---
type: Feature
title: Preemption Cost (Priority Boost)
description: "An external controller or an admin sets `spec.priorityBoost` on a Workload to change its effective priority, which Kueue uses for queue order and for the selection of preemption candidates."
tags: [admission-and-scheduling]
sources:
  - id: keps-7990-priority-boost-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/7990-priority-boost/README.md
  - id: keps-7990-priority-boost-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/7990-priority-boost/kep.yaml
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go
  - id: pkg-util-priority-priority.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go
  - id: pr-19177
    resource: https://github.com/kubernetes-sigs/kueue/pull/19177
  - id: pr-20582
    resource: https://github.com/kubernetes-sigs/kueue/pull/20582
  - id: pr-20651
    resource: https://github.com/kubernetes-sigs/kueue/pull/20651
  - id: pr-20653
    resource: https://github.com/kubernetes-sigs/kueue/pull/20653
  - id: issue-20573
    resource: https://github.com/kubernetes-sigs/kueue/issues/20573
  - id: pr-20411
    resource: https://github.com/kubernetes-sigs/kueue/pull/20411
  - id: cmd-experimental-kueue-priority-booster-pkg-controller-controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/experimental/kueue-priority-booster/pkg/controller/controller.go#L130-L165
  - id: pr-21035
    resource: https://github.com/kubernetes-sigs/kueue/pull/21035
  - id: pr-21062
    resource: https://github.com/kubernetes-sigs/kueue/pull/21062
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1783-L1800
  - id: pkg-cache-queue-inadmissible_workloads.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/inadmissible_workloads.go#L302-L333
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2420-L2447
generated: { by: kueue-llm-wiki/claude, at: "2026-12-14T15:22:21Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Preemption Cost (Priority Boost)

> **Stage: Alpha.** Feature gate **`PriorityBoost`** (Alpha, off, since 0.17). The KEP plans Beta for v0.22.[^keps-7990-priority-boost-kep.yaml][^pkg-features-kube_features.go]

KEP-7990 started as "preemption cost" and is now "priority boost" (`keps/7990-priority-boost`).

## Motivation

The cost to preempt a Workload is not the same for all Workloads. Kueue decides preemption from the ClusterQueue, the fairness configuration, the Workload priority and recency. Without the boost, it cannot use a runtime signal, for example[^keps-7990-priority-boost-README.md]:

- A Workload was preempted many times and starves.
- A Workload is in the middle of an epoch without a checkpoint, so an interruption is expensive.
- A Workload initializes, so an interruption is cheap.

The KEP also names a supported way to change priority at runtime. Some users edit `spec.priority` by hand, and Kueue can overwrite that edit ([issue #14698](https://github.com/kubernetes-sigs/kueue/issues/14698)).

## The field `spec.priorityBoost`

```yaml
apiVersion: kueue.x-k8s.io/v1beta2
kind: Workload
spec:
  priorityBoost: 150   # signed int32; a negative value lowers the priority
```

`Workload.spec.priorityBoost` is an optional `*int32` ([`workload_types.go:66`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L66))[^apis-kueue-v1beta2-workload_types.go]. An external controller or an admin sets it on the Workload, not on the Job. A Job has no field, label or annotation that sets the boost.

**Change in v0.21 (pr-19177, ACTION REQUIRED).** From v0.17 to v0.20, the boost was the `kueue.x-k8s.io/priority-boost` annotation on the Workload. Since pr-19177 (released in v0.21.0), Kueue reads only the field and ignores the annotation. A boost that is set only in the annotation stops after the upgrade. Update each controller or script that sets the annotation, and upgrade kueue-priority-booster together with Kueue. With MultiKueue, set the boost on the Workload in the manager cluster[^pr-19177].

## Effective priority

```
effectivePriority = int64(spec.priority) + int64(spec.priorityBoost)
```

[`priority.EffectivePriority`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go#L54) computes the sum as int64, so it cannot overflow. [`priority.PriorityBoost`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go#L46) returns 0 when the field is unset or when the gate is off[^pkg-util-priority-priority.go]. The field keeps its value when the gate is off, and applies again when an admin turns the gate on.

The boost can cross priority class boundaries. A `low` (100) Workload with boost 150 has the effective priority 250, between `mid` (200) and `high` (300)[^keps-7990-priority-boost-README.md].

Kueue uses the effective priority in these places[^keps-7990-priority-boost-README.md]:

| Place | Effect of the boost |
|---|---|
| Queue order in a ClusterQueue | Order by effective priority, then by timestamp. |
| Admission Fair Sharing | LocalQueue usage compares first. The boost orders only Workloads whose LocalQueues have equal usage. |
| Cohort order in a cycle | With `PrioritySortingWithinCohort` (Beta, on), a higher effective priority goes first, after the Workloads that fit without borrowing. |
| Fair Sharing | The DRS does not change. For equal DRS, the higher effective priority goes first. |
| `withinClusterQueue`, `reclaimWithinCohort` | `LowerPriority` and `LowerOrNewerEqualPriority` compare effective priorities. |
| `borrowWithinCohort.maxPriorityThreshold` | The threshold compares with the effective priority of the candidate. |
| Preemption candidate order | A lower effective priority comes first, after the evicted, other-ClusterQueue and LocalQueue-usage rules ([preemption](preemption.md#candidate-order-candidatesordering)). |
| Configurable preemptions | `priority.mode: Boosted` uses the effective priority, `Base` uses `spec.priority`. |
| Scheduling equivalence classes | The effective priority is part of the class. |

## Validation

The API server rejects a value that is not a 32-bit integer. There is no other minimum or maximum. The field is mutable at any time, also on an admitted Workload. A value of 0 has the same effect as an unset field. Kueue does not read or validate the old annotation[^keps-7990-priority-boost-README.md].

## Re-evaluation after a boost change

A boost change on a pending Workload makes Kueue evaluate that Workload again. The workload controller updates the Workload in its queue at once (`handlePendingWorkload`)[^pkg-controller-core-workload_controller.go].

A boost change on an admitted Workload makes Kueue evaluate again the inadmissible Workloads of its ClusterQueue, or of the whole Cohort tree. Kueue delays each of these evaluations by the batch period of the inadmissible Workload requeuer and merges the notifications of that period. The default batch period is one second. With the `ConfigurableInadmissibleWorkloadRequeuer` gate (Beta, on, since 0.21), `inadmissibleWorkloadRequeuer.batchPeriod` changes it[^keps-7990-priority-boost-README.md][^pkg-cache-queue-inadmissible_workloads.go].

The workload controller detects the change in `shouldRequeueInadmissibleWorkloads`. For a Workload with a Pod PriorityClass, it uses `podPriorityBoostChanged` ([`workload_controller.go:1927`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workload_controller.go#L1927))[^pkg-controller-core-workload_controller.go]. For other Workloads, it uses `workload.PriorityChanged`, which compares the effective priorities ([`workload.go:1783`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1783))[^pkg-workload-workload.go].

## Derived Workloads

| Derived Workload | Boost at creation | Later change on the original |
|---|---|---|
| Replacement slice of an elastic job | KEP design, not confirmed in the code: the KEP says that Kueue copies it from the replaced slice. The code builds the new slice from the Job and does not copy `spec.priorityBoost`.[^pkg-controller-jobframework-reconciler.go] | Does not apply. |
| Variant under Concurrent Admission | Copied from the Parent Workload. | Not copied. |
| Remote copy under MultiKueue | Copied from the manager Workload. | The manager updates the remote copy in place. |

When Kueue deletes a Workload and creates a new one for the same Job, the new Workload has no boost[^keps-7990-priority-boost-README.md].

## RBAC

kueue-controller-manager needs no new permission. An external controller needs `get`, `list`, `watch` and `patch` on `workloads.kueue.x-k8s.io`. Anyone with `create`, `update` or `patch` on Workloads can set the boost. The batch-admin role that Kueue ships grants all three, so give these verbs only to trusted users and controllers[^keps-7990-priority-boost-README.md].

## Reference controller: `kueue-priority-booster`

`kueue-priority-booster` is an experimental controller in `cmd/experimental/kueue-priority-booster`. Admins deploy it separately. It implements time slicing[^keps-7990-priority-boost-README.md]:

1. While a Workload is admitted for less than `timeSharing.interval`, the booster leaves the boost unset.
2. After that time, it sets the boost to the negative of `timeSharing.negativeBoost`.
3. When the Workload is no longer admitted, it removes the boost.

The booster removes a boost that another client set on a Workload that it manages. For a Workload outside its `workloadSelector`, or above `maxWorkloadPriority`, it removes a negative boost and keeps a zero or positive boost.

The booster writes `spec.priorityBoost` with `clientutil.Patch`. The patch includes the `resourceVersion` that the booster read. If another client changes the Workload during the reconcile, the patch fails with a conflict, and the next reconcile reads the new object. Before PR #20411, a reconcile could overwrite a manual change. For example, an operator moved a Workload out of the `workloadSelector` and set the boost to `500` in one update, and the booster then cleared it. The booster does not use `WithRetryOnConflict`, because a retry would apply the old decision again. It records `PriorityBoostSet` and `PriorityBoostCleared` only after a successful write[^pr-20411][^cmd-experimental-kueue-priority-booster-pkg-controller-controller.go-a3b8]. Backports: PR #21035 (release-0.21) and PR #21062 (release-0.20)[^pr-21035][^pr-21062].

## Risk: preemption flapping

Two Workloads can preempt each other repeatedly: A preempts B, B gets a higher boost, B preempts A. Kueue does not limit this. The external controller sets the pace[^keps-7990-priority-boost-README.md].

## `kueue-priority-booster`: `timeSharing.negativeBoost` must be >= 0 (pr-20582; picks pr-20651 / pr-20653; issue-20573)

`timeSharing.negativeBoost` is the size of the priority decrease that the booster applies to admitted Workloads after each time-sharing interval. Before, the booster accepted a negative value and then **raised** `spec.priorityBoost`. Now the configuration loader rejects a negative value. `Parse` returns the exported `ErrInvalidNegativeBoost`, and the message includes the value. The booster then does not start. Zero and positive values do not change. The change is in v0.20.10 and v0.21.1. The release note is ACTION REQUIRED: before you upgrade to one of these releases or a later one, replace a configured `-100000` with `100000`. The `PriorityBoost` gate stays Alpha[^pr-20582][^pr-20651][^pr-20653][^issue-20573].

## Related pages

- [workload-priority](workload-priority.md)
- [preemption](preemption.md)
- [configurable-preemptions](configurable-preemptions.md) — its `priority.mode: Boosted` compares *effective* (boosted) priorities; `Base` ignores the boost.
- [fair-sharing](fair-sharing.md)
- [cluster-queue](cluster-queue.md)
- [workload](workload.md)
- [feature-gates](feature-gates.md)

[^keps-7990-priority-boost-kep.yaml]: [`keps/7990-priority-boost/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/7990-priority-boost/kep.yaml)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^keps-7990-priority-boost-README.md]: [`keps/7990-priority-boost/README.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/keps/7990-priority-boost/README.md)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go)
[^pkg-util-priority-priority.go]: [`pkg/util/priority/priority.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/core/workload_controller.go)
[^pr-19177]: [PR #19177](https://github.com/kubernetes-sigs/kueue/pull/19177)
[^pr-20582]: [PR #20582](https://github.com/kubernetes-sigs/kueue/pull/20582)
[^pr-20651]: [PR #20651](https://github.com/kubernetes-sigs/kueue/pull/20651)
[^pr-20653]: [PR #20653](https://github.com/kubernetes-sigs/kueue/pull/20653)
[^issue-20573]: [issue #20573](https://github.com/kubernetes-sigs/kueue/issues/20573)
[^pr-20411]: [PR #20411](https://github.com/kubernetes-sigs/kueue/pull/20411)
[^cmd-experimental-kueue-priority-booster-pkg-controller-controller.go-a3b8]: [`cmd/experimental/kueue-priority-booster/pkg/controller/controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/cmd/experimental/kueue-priority-booster/pkg/controller/controller.go#L130-L165)
[^pr-21035]: [PR #21035](https://github.com/kubernetes-sigs/kueue/pull/21035)
[^pr-21062]: [PR #21062](https://github.com/kubernetes-sigs/kueue/pull/21062)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go#L1783-L1800`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L1783-L1800)
[^pkg-cache-queue-inadmissible_workloads.go]: [`pkg/cache/queue/inadmissible_workloads.go#L302-L333`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/cache/queue/inadmissible_workloads.go#L302-L333)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go#L2420-L2447`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L2420-L2447)
