---
type: Concept
title: Workload priority
description: "A workload's priority is the integer used by the queueing-strategy heap and by preemption. It comes from either a stock `scheduling.k8s.io/PriorityClass` (via the Pod template) or, more commonly for Kueue, a `kueue.x-k8s.io/WorkloadPriorityClass` — the latter decouples \"how does this job queue?\" from \"how does the Pod preempt other Pods on the node?\""
tags: [admission-and-scheduling]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-13775
    resource: https://github.com/kubernetes-sigs/kueue/pull/13775
  - id: pr-13719
    resource: https://github.com/kubernetes-sigs/kueue/pull/13719
  - id: pr-16422
    resource: https://github.com/kubernetes-sigs/kueue/pull/16422
  - id: pr-14411
    resource: https://github.com/kubernetes-sigs/kueue/pull/14411
  - id: pr-16474
    resource: https://github.com/kubernetes-sigs/kueue/pull/16474
  - id: pr-17309
    resource: https://github.com/kubernetes-sigs/kueue/pull/17309
  - id: pr-17313
    resource: https://github.com/kubernetes-sigs/kueue/pull/17313
  - id: issue-16333
    resource: https://github.com/kubernetes-sigs/kueue/issues/16333
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: pkg-controller-jobs-deployment-deployment_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/deployment/deployment_webhook.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17991
    resource: https://github.com/kubernetes-sigs/kueue/pull/17991
  - id: pr-18127
    resource: https://github.com/kubernetes-sigs/kueue/pull/18127
  - id: pr-18287
    resource: https://github.com/kubernetes-sigs/kueue/pull/18287
  - id: pr-18329
    resource: https://github.com/kubernetes-sigs/kueue/pull/18329
  - id: pr-18758
    resource: https://github.com/kubernetes-sigs/kueue/pull/18758
  - id: issue-13982
    resource: https://github.com/kubernetes-sigs/kueue/issues/13982
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go
  - id: pr-15851
    resource: https://github.com/kubernetes-sigs/kueue/pull/15851
  - id: pr-15997
    resource: https://github.com/kubernetes-sigs/kueue/pull/15997
  - id: pr-20561
    resource: https://github.com/kubernetes-sigs/kueue/pull/20561
  - id: pr-20564
    resource: https://github.com/kubernetes-sigs/kueue/pull/20564
  - id: pkg-util-priority-priority.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go
  - id: pr-19177
    resource: https://github.com/kubernetes-sigs/kueue/pull/19177
  - id: pr-20215
    resource: https://github.com/kubernetes-sigs/kueue/pull/20215
  - id: issue-13779
    resource: https://github.com/kubernetes-sigs/kueue/issues/13779
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md#L136
  - id: pkg-controller-core-workloadpriorityclass_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workloadpriorityclass_controller.go#L98-L133
  - id: pkg-util-parallelize-parallelize.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/parallelize/parallelize.go#L27-L37
  - id: pkg-controller-jobframework-defaults.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/defaults.go#L127-L133
  - id: pkg-controller-jobframework-workload_priority_class_handler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/workload_priority_class_handler.go#L61-L95
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L346
  - id: issue-19946
    resource: https://github.com/kubernetes-sigs/kueue/issues/19946
  - id: pkg-controller-jobframework-reconciler.go-updateprio-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/reconciler.go#L1820-L1841
  - id: pkg-workload-workload.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/workload/workload.go#L417-L425
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/apis/kueue/v1beta2/workload_types.go#L1361-L1364
  - id: pkg-controller-core-workloadpriorityclass_controller.go-6fb1
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/core/workloadpriorityclass_controller.go
  - id: pkg-controller-jobframework-validation.go-6fb1
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/validation.go#L315-L339
  - id: pkg-controller-jobs-statefulset-statefulset_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L388-L391
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L80-L102
  - id: pr-13846
    resource: https://github.com/kubernetes-sigs/kueue/pull/13846
generated: { by: kueue-llm-wiki/claude, at: "2027-01-02T09:33:20Z" }
x-code-commit: "6fb14d21a590e0f8c0c0eaa94795cedf06e2947d"
---

# Workload priority

## Two priority classes, two concerns

Kubernetes has `PriorityClass` for Pod-level preemption (node-level). Kueue needed a separate concept because job-queueing priority is a different problem from per-node Pod preemption — they answer different questions and may legitimately differ.

`WorkloadPriorityClass` is the Kueue version: cluster-scoped, with the same shape (name, integer value). Only Kueue uses it, for queueing and preemption.

## How Kueue resolves the priority of a job

`jobframework.ExtractPriority` ([`pkg/controller/jobframework/reconciler.go:2499`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L2499)) sets `spec.priority` and `spec.priorityClassRef` when it builds the Workload. It uses the first rule that applies:

1. The job has the label `kueue.x-k8s.io/priority-class`: Kueue reads that WorkloadPriorityClass. If the class does not exist, Kueue records a `WorkloadPriorityClassNotFound` event and does not create the Workload.
2. The integration names a PriorityClass (for example `.spec.runPolicy.schedulingPolicy.priorityClass` of MPIJob and the Kubeflow jobs), or a Pod template has `priorityClassName`: Kueue reads that `scheduling.k8s.io` PriorityClass. If it does not exist, Kueue records a `PriorityClassNotFound` event.
3. Else Kueue uses the PriorityClass with `globalDefault: true`. If there are several, it uses the one with the lowest value.
4. Else the priority is `constants.DefaultPriority`, which is `0`.

[^pkg-util-priority-priority.go]

## Effective priority

`priority.EffectivePriority` ([`pkg/util/priority/priority.go:54`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go#L54)) is `spec.priority` plus `spec.priorityBoost`. Kueue adds the boost only when the Alpha `PriorityBoost` gate is on. A nil `spec.priority` counts as `0`. Kueue uses the effective priority in these places:

- The heap order of a ClusterQueue: a higher priority comes first ([queueing-strategy](queueing-strategy.md)).
- The order of the heads in a scheduling cycle, with `PrioritySortingWithinCohort` (Beta, on) ([scheduler-internals: Phase 4](scheduler-internals.md#phase-4-order-the-entries)).
- The choice of preemption candidates ([preemption](preemption.md)).
- The scheduling equivalence hash of a Workload, when `SchedulingEquivalenceHashing` is on[^pkg-workload-workload.go].

`spec.priorityClassRef` (group/kind; `priorityClassSource` in v1beta1) on the Workload distinguishes the two ([issue #7342](https://github.com/kubernetes-sigs/kueue/issues/7342) — v1beta2 API change for `priorityClassSource`). Metrics carry only `priority_class`; a `priority_class_source` label was requested ([issue #7291](https://github.com/kubernetes-sigs/kueue/issues/7291)) but not planned.

## Mutability

`spec.priority` (int32) is mutable. `priorityClassRef` is restricted only while the Workload holds a quota reservation. Even then, the name can change from one WorkloadPriorityClass to another[^apis-kueue-v1beta2-workload_types.go] (see [workload](workload.md)). In earlier versions `priorityClassName` and `priorityClassSource` were immutable ([issue #2593](https://github.com/kubernetes-sigs/kueue/issues/2593), a user asked why). Today the WorkloadPriorityClass controller keeps `spec.priority` equal to the value of the class, except for MultiKueue remote Workloads: it updates the Workloads when the class changes, and, with `WorkloadPriorityClassWatchesWorkloads` (Beta, on), also when a user edits `spec.priority` directly (see below).

In-place updates were added for specific cases: the label-based update path ([issue #5004](https://github.com/kubernetes-sigs/kueue/issues/5004) — Update Workload priority based on update of `kueue.x-k8s.io/priority-class` label) and "mutate priority class while running without disruption" ([issue #7138](https://github.com/kubernetes-sigs/kueue/issues/7138)). Deployment-owned Pods have their own nuance ([issue #5148](https://github.com/kubernetes-sigs/kueue/issues/5148)). MultiKueue adds another wrinkle ([issue #7429](https://github.com/kubernetes-sigs/kueue/issues/7429)).

## Defaulting

Without a priority label and without a PriorityClass on the job, the Workload gets the value of the global default PriorityClass, or `0` if there is none (see [How Kueue resolves the priority of a job](#how-kueue-resolves-the-priority-of-a-job)). A label that names a missing `WorkloadPriorityClass` now produces a Warning event on the job ([issue #3439](https://github.com/kubernetes-sigs/kueue/issues/3439), shipped in v0.20.0; see [workload-priority: Missing WorkloadPriorityClass: Warning event](workload-priority.md#missing-workloadpriorityclass-warning-event)). A Workload stored with a nil `spec.priority`, such as a prebuilt Workload created when no default class existed, is read everywhere through `priority.Priority`, which resolves nil to `constants.DefaultPriority`. The visibility pending-workloads endpoints dereferenced the pointer directly; one such pending Workload made them panic and return 500 for every caller. Fixed in #14411[^pr-14411].

## Observability

`kueue_admitted_workloads_total{priority_class=...}` and similar labels are on most relevant metrics ([issue #5989](https://github.com/kubernetes-sigs/kueue/issues/5989)). See [metrics](metrics.md).

## Transitions the API server refuses while quota is reserved

Once a Workload holds a quota reservation, CEL on the Workload CRD makes `priorityClassRef` effectively immutable — no add, no remove, no group/kind change, and no name change for a Pod `PriorityClass`. Kueue skips those writes instead of retrying them forever ([PR #14565](https://github.com/kubernetes-sigs/kueue/pull/14565), fixes [issue #14482](https://github.com/kubernetes-sigs/kueue/issues/14482)); see [workload: `priorityClassRef` is frozen once quota is reserved](workload.md#priorityclassref-is-frozen-once-quota-is-reserved). The skip is logged at **`V(4)`** — it was `V(2)`, but a reserved Workload can sit in the mismatch state for the entire life of its reservation, so the line repeated on every reconcile at the default verbosity ([PR #14922](https://github.com/kubernetes-sigs/kueue/pull/14922), fixes [issue #14921](https://github.com/kubernetes-sigs/kueue/issues/14921)).

One case in the original report was already covered: #13780's `!HasNoPriority(wl) && !IsWorkloadPriorityClass(wl)` skip means a Workload already on a Pod `PriorityClass` never reaches the write.

## The WorkloadPriorityClass sweep is bounded and cancellable

`WorkloadPriorityClassReconciler.Reconcile` listed every Workload referencing the changed class and wrote them in a plain `for` loop — one `client.Update` at a time, never reading `ctx`, and accumulating one error per failure via `errors.Join`. Since `WorkloadPriorityClassDefaulting` became beta-default in v0.20, a **single** class (the default one) can cover every Workload in the cluster that does not set its own, so the set one reconcile walks is no longer bounded by opt-in.

[PR #14737](https://github.com/kubernetes-sigs/kueue/pull/14737) (fixes [issue #13982](https://github.com/kubernetes-sigs/kueue/issues/13982)) switches the sweep to `pkg/util/parallelize.Until` — the same helper the LeaderWorkerSet reconciler, the Pod controller, the elastic-job ungater and the TAS topology ungater already use. It bounds concurrency and stops a cancelled reconcile promptly. On main, the limit is 32 workers when the `HighMaxParallelismWithinReconcile` gate (Beta, on by default since v0.20) is on, and 8 workers when it is off. On main, the sweep keeps one error for each failed `Update`, ignores NotFound, and returns them together with `errors.Join`[^pkg-controller-core-workloadpriorityclass_controller.go][^pkg-util-parallelize-parallelize.go]. Backported to **release-0.19** ([PR #14945](https://github.com/kubernetes-sigs/kueue/pull/14945)) and **release-0.18** ([PR #14944](https://github.com/kubernetes-sigs/kueue/pull/14944)), both merged 2026-08-31.

The shape before the fix also explains the failure signature: the `List` is unpaginated (one reconcile holds the whole membership in memory), and because `ctx` was never read, cancelling the manager mid-sweep let the loop run to the end — every remaining `Update` failed locally and was appended, so the returned `errors.Join` carried one entry per un-swept Workload[^issue-13982].

### The sweep does not filter terminal Workloads

`WorkloadPriorityClassKey` indexes **every** Workload referencing the class, including finished ones, so an installation that retains terminal Workloads (see [workload-garbage-collection](workload-garbage-collection.md)) walks and writes them too, even though the value written can no longer affect anything — a finished Workload has already been deleted from the scheduler cache on the workload controller's `StatusFinished` branch. The sweep does **not** ask `workload.IsFinished`[^pkg-controller-core-workloadpriorityclass_controller.go-6fb1]. Many other controllers do: the concurrent-admission controller, the MultiKueue workload group, the provisioning controller, the incremental dispatcher, the Pod and StatefulSet reconcilers, the elastic-job ungater, the TAS indexer and the TAS node controller ([issue #13982](https://github.com/kubernetes-sigs/kueue/issues/13982) comment).

### Worker-cluster classes must not re-price MultiKueue remote Workloads

With [MultiKueue](multikueue.md), the manager cluster resolves `priorityClassRef` locally and copies both the ref and the resolved `spec.priority` to the worker. The remote Workload has the label `kueue.x-k8s.io/multikueue-origin`. Thus the **manager owns that priority**. The sweep and the Workload watch of the WorkloadPriorityClass controller skip Workloads with this label[^pkg-controller-core-workloadpriorityclass_controller.go-6fb1].

History: before [PR #14963](https://github.com/kubernetes-sigs/kueue/pull/14963) (v0.20.0), the sweep did not skip them. The worker cluster could have a class with the *same name but a different value*, for example `high = 100` on the manager and `high = 999` on the worker. Then the sweep of the worker wrote its own value to the remote Workload[^CHANGELOG-CHANGELOG-0.20.md].

**Known limitation: a direct edit of `spec.priority` does not last ([issue #14698](https://github.com/kubernetes-sigs/kueue/issues/14698)).** A controller restart reconciles each WorkloadPriorityClass and writes the class value again. With `WorkloadPriorityClassWatchesWorkloads` on, the controller also reverts the edit without a restart (see below). [PR #14699](https://github.com/kubernetes-sigs/kueue/pull/14699) proposed to ignore the class events of the initial list, but it was closed without a merge. In the issue, a maintainer said that a direct edit is not well supported. The maintainer recommended the priority boost, or a change of the priority label on the job.

## `WorkloadPriorityClassDefaulting` is Beta (v0.20)

[PR #13719](https://github.com/kubernetes-sigs/kueue/pull/13719) (fixes #13689) graduated the gate from Alpha (since 0.18) to **Beta, on by default in v0.20**. When a WorkloadPriorityClass named `default` exists, jobs that set no class get `kueue.x-k8s.io/priority-class: default`. The **job-webhook** defaulting approach is kept for Beta, the same as `LocalQueueDefaulting`. Moving defaulting to the Workload level is left for later, if problems show up. That item was moved to the KEP's GA criteria at the reviewer's request. In 0.18/0.19 the gate is still off unless enabled[^pr-13719][^pkg-features-kube_features.go]. This is why the sweep above can now touch every Workload in the cluster.

## Missing WorkloadPriorityClass: Warning event

A job whose `kueue.x-k8s.io/priority-class` names a class that does not exist cannot get a Workload: the reconcile fails, the job stays suspended, and nothing is queued. The only trace used to be a manager log line. [PR #13775](https://github.com/kubernetes-sigs/kueue/pull/13775) (fixes [issue #3439](https://github.com/kubernetes-sigs/kueue/issues/3439); v0.20.0) reports it on the job object:

```
Warning  WorkloadPriorityClassNotFound  WorkloadPriorityClass "low" not found
```

- `ExtractPriority` records the event (reason `WorkloadPriorityClassNotFound`) at the point where the label-driven lookup returns NotFound. The error is still returned, so the reconcile still fails and no Workload is created. One call site covers Workload creation, Workload update and a changed priority label. A Forbidden on the same lookup does **not** emit this event. A missing `scheduling.k8s.io` PriorityClass emits a different Warning event, `PriorityClassNotFound`[^pr-13775][^pkg-controller-jobframework-reconciler.go].
- Paths that never resolve the label emit nothing: a prebuilt Workload; the existing Workload of a StatefulSet that is a MultiKueue remote object; a Workload whose priority came from a Pod `PriorityClass` (deliberate, #13781); and a Workload that reserved quota without a `priorityClassRef`.
- A label change on a StatefulSet with an existing Workload resolves the new class, so a missing class emits the event[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]. Before PR #13846, Kueue ignored this label change ([issue #13827](https://github.com/kubernetes-sigs/kueue/issues/13827))[^pr-13846].
- LeaderWorkerSet resolves the class one time for each component Workload that it creates, so it emits one event for each component (folded into one event with a count). The update path resolves the class one time for all components[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go][^pkg-controller-jobframework-reconciler.go].
- **Recovery.** With `JobsWatchWorkloadPriorityClasses` (Beta, on by default), the job controllers watch WorkloadPriorityClass objects. When the missing class is created, Kueue reconciles the jobs that name it again. With the gate off, the job waits for the next backoff step. Before PR #20215 (fixes [issue #13779](https://github.com/kubernetes-sigs/kueue/issues/13779)), the backoff step was the only recovery[^pkg-controller-jobframework-workload_priority_class_handler.go][^issue-13779].
- The lookup reads through the informer cache. A job created immediately after its class can briefly see NotFound and emit a spurious warning before the retry succeeds. Maintainers accepted this rather than adding a live API read[^pr-13775].
- **Known limitation: a running job that changes to a missing class (issue-19946).** The job webhook rejects adding the label to a running job, and it rejects removing the label. A change from one class to another is allowed[^pkg-controller-jobframework-validation.go-6fb1]. `updateWorkloadPriority` then calls `ExtractPriority` for the new class. On NotFound it returns `prepare workload priority: ...`[^pkg-controller-jobframework-reconciler.go-updateprio-354e]. The error stops `ReconcileGenericJob` before it handles the finish or the eviction of the job. Thus the job can complete while its Workload never gets `Finished` and keeps its quota until the class exists. PR #19947 proposes a fix[^issue-19946].

## Defaulting respects the namespace selector

With `WorkloadPriorityClassDefaulting` (on by default since v0.20), the defaulting webhook adds `kueue.x-k8s.io/priority-class: default` when a WorkloadPriorityClass named `default` exists. It used to do so even in namespaces excluded by `managedJobsNamespaceSelector`, although `ManagedJobsNamespaceSelectorAlwaysRespected` was GA since 0.19 (v0.21 removed the gate[^CHANGELOG-CHANGELOG-0.21.md]) and the LocalQueue path was already fixed (pr-13375). Unlike the LocalQueue case this did not hang workloads (the label suspends nothing), but Kueue mutated objects in namespaces it was told to ignore, and the label would take effect if the namespace was later opted in[^pr-15851] (backports [PR #15998](https://github.com/kubernetes-sigs/kueue/pull/15998), [PR #15999](https://github.com/kubernetes-sigs/kueue/pull/15999)).

`ApplyDefaultWorkloadPriorityClass` now checks the object's namespace against the selector before setting the label:

- The namespace check runs after the existing eligibility checks, so objects that would return early cost no extra Namespace `Get`; with no selector configured no Namespace read happens.
- Every Job webhook passes the configured selector; the Pod webhook passes `nil` because it enforced the selector earlier.
- A Namespace read error is returned from the admission webhook (as `ApplyDefaultLocalQueue` does). If the default class is missing, `DefaultWorkloadPriorityClassExist` returns `false` without an error, and the webhook sets no label[^pkg-controller-jobframework-defaults.go]; the read of the default class happens before the Namespace read, so tests use a separate sentinel error per lookup[^pr-15997] (release-0.18 backport [PR #16422](https://github.com/kubernetes-sigs/kueue/pull/16422), test-only).

## Default WorkloadPriorityClass is skipped on updates to running serving workloads

This section covers the integration (webhook) side of defaulting.

**The bug ([issue #16333](https://github.com/kubernetes-sigs/kueue/issues/16333)).** The Deployment, StatefulSet and LeaderWorkerSet mutating webhooks run on **update** as well as create. On main, the DisaggregatedSet webhook does too, with the same guard as the fix below[^pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go]. With `WorkloadPriorityClassDefaulting` on, they added `kueue.x-k8s.io/priority-class: default` on every update, even to objects with no queue-name that Kueue does not manage. The validating webhooks rejected adding the label to a running object, so after someone created a WorkloadPriorityClass named `default`, every update to an older Ready Deployment, StatefulSet or LWS failed:

```
metadata.labels[kueue.x-k8s.io/priority-class]: Invalid value: "default": WorkloadPriorityClass cannot be added to a non-suspended workload
```

Batch Job and the other integrations were not affected, because their mutating webhooks run on create only[^issue-16333].

**The fix ([PR #16474](https://github.com/kubernetes-sigs/kueue/pull/16474)).** `Default` reads the old object from the admission request (`webhook.OldObjectFromContext`). It calls `ApplyDefaultWorkloadPriorityClass` only on create, or when `jobframework.CanSetWorkloadPriorityClassName(old.status.readyReplicas == 0, old)` is true. `ValidateUpdateForWorkloadPriorityClassName` uses the same helper. Defaulting is skipped for a running object (Ready replicas on the old object) that did not already have the label. For a StatefulSet and a LeaderWorkerSet, validation rejects that same case. Deployment validation no longer does (PR #18287, see below), but the Deployment webhook still skips the default. Readiness comes from the **old** object, as in the validators[^pkg-controller-jobframework-validation.go][^pkg-controller-jobs-deployment-deployment_webhook.go][^pr-16474].

Consequences:

- A running object created before the `default` class keeps no priority label. By the predicate, the next update after it has no Ready replicas (for example scaled to zero) adds the default. A user still cannot add a class to a running StatefulSet or LeaderWorkerSet. A user can add one to a running Deployment (see [below](#deployments-adding-the-priority-class-to-a-running-deployment)). A class cannot be removed once set.
- A suspended object (no Ready replicas) still gets the default on update.

Releases: `main` (merged 2026-10-16), release-0.20 ([PR #17309](https://github.com/kubernetes-sigs/kueue/pull/17309)) and release-0.19 ([PR #17313](https://github.com/kubernetes-sigs/kueue/pull/17313)). All merged after v0.20.2 / v0.19.9; shipped in **v0.20.3 (#17309) and v0.19.10 (#17313)**. On release-0.19 the gate is Alpha and off by default, so the bug only appears there if you enabled it. That backport calls `jobframework.ApplyDefaultWorkloadPriorityClassWithManagedJobsNamespaceSelector` instead of the `integrationManager` method[^pr-17313]. **Correction (2026-10-21)**: this page listed issue-16333 as an open bug.

See also [integration-statefulset](integration-statefulset.md) and [integration-leaderworkerset](integration-leaderworkerset.md).

## `WorkloadPriorityClassWatchesWorkloads` gate (Beta, on)

Since pr-16459 the WorkloadPriorityClass controller watches Workloads and rewrites a Workload whose priority differs from its class value, including after a direct `priority` edit. The watch is now gated by `WorkloadPriorityClassWatchesWorkloads`; with it off the controller does not watch Workloads and a changed priority stays until the class is reconciled again. The gate decides whether the watch is registered (like `KueueDRAIntegrationExtendedResource` for the DeviceClass watch)[^pr-18758].

## Queue and priority updated in one write

When a suspended Job changes both `queue-name` and WorkloadPriorityClass labels, the job framework used to persist the new priority first and the new queue in a second update, so watchers (and the scheduler) could see the new priority in the old queue and reserve quota there, after which `spec.queueName` is immutable. The eligible queue-name mutation is now prepared in memory and sent in the same Workload update that persists resolved priority fields (atomic per Workload, not across Workload slices; no new gate; queue changes remain illegal once quota is reserved)[^pr-18329].

## Priority boost re-evaluation

The priority boost is the `spec.priorityBoost` field of the Workload (Alpha gate `PriorityBoost`). Before PR #19177 it was the `kueue.x-k8s.io/priority-boost` annotation. Kueue no longer reads the annotation, so a boost that is set only in the annotation has no effect. With MultiKueue, the manager cluster sets the boost of the remote Workloads[^pr-19177].

A change of the boost re-evaluates pending Workloads, also for Workloads without a class and for Workloads with a Kubernetes `PriorityClass`, not only for Workloads with a WorkloadPriorityClass (pr-17991 and pr-18127 added this for the annotation). See [preemption](preemption.md) and [preemption-cost](preemption-cost.md)[^pr-17991][^pr-18127].

## Deployments: adding the priority class to a running Deployment

The Deployment webhook no longer rejects adding `kueue.x-k8s.io/priority-class` to a Deployment with ready replicas (it used to say "WorkloadPriorityClass cannot be added to a non-suspended workload"); only removing the label is rejected. Every Pod has its own Workload from the template labels, so the label change causes a normal rolling update: new Pods are admitted with the priority, running Pods keep theirs. Shared validation for Jobs, StatefulSets and LeaderWorkerSets is unchanged[^pr-18287].

## Jobs are reconciled when their WorkloadPriorityClass is created (`JobsWatchWorkloadPriorityClasses`, Beta, on)

A job can name a `WorkloadPriorityClass` (label `kueue.x-k8s.io/priority-class`) before that class exists. Then the construction of the Workload fails, and Kueue retries it with backoff. Thus, the job waited up to about 17 minutes after the class appeared. The `JobsWatchWorkloadPriorityClasses` gate is Beta and enabled by default. On main, the gate is listed under version 0.22. With the gate, the job controllers watch WorkloadPriorityClass objects. When a class is **created**, they reconcile again the jobs that name it. The handler ignores update and delete events of the class. The change covers the integrations that use the job framework, including LeaderWorkerSet and StatefulSet. On main, PR #20215 added the watch[^pr-20215][^pkg-controller-jobframework-workload_priority_class_handler.go]. PR #20561 (release-0.21) and PR #20564 (release-0.20) are its backports[^pr-20561][^pr-20564].

## Related pages

- [workload](workload.md) — where priority is stored.
- [queueing-strategy](queueing-strategy.md) — how priority affects queue order.
- [preemption](preemption.md) — priority determines candidates.
- [preemption-cost](preemption-cost.md) — **[Alpha]** dynamic priority adjustment with `spec.priorityBoost`.
- [integration-statefulset](integration-statefulset.md)
- [integration-leaderworkerset](integration-leaderworkerset.md)
- [job-framework-interface](job-framework-interface.md)

[^pr-14411]: [PR #14411](https://github.com/kubernetes-sigs/kueue/pull/14411)
[^pr-13846]: [PR #13846](https://github.com/kubernetes-sigs/kueue/pull/13846)
[^pkg-workload-workload.go]: [`pkg/workload/workload.go#L417-L425`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/workload/workload.go#L417-L425)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go#L1361-L1364`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/apis/kueue/v1beta2/workload_types.go#L1361-L1364)
[^pkg-controller-core-workloadpriorityclass_controller.go-6fb1]: [`pkg/controller/core/workloadpriorityclass_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/core/workloadpriorityclass_controller.go)
[^pkg-controller-jobframework-validation.go-6fb1]: [`pkg/controller/jobframework/validation.go#L315-L339`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/validation.go#L315-L339)
[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]: [`pkg/controller/jobs/statefulset/statefulset_reconciler.go#L388-L391`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L388-L391)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go]: [`pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L80-L102`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L80-L102)
[^issue-13982]: [issue #13982](https://github.com/kubernetes-sigs/kueue/issues/13982)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-13719]: [PR #13719](https://github.com/kubernetes-sigs/kueue/pull/13719)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/features/kube_features.go)
[^pr-13775]: [PR #13775](https://github.com/kubernetes-sigs/kueue/pull/13775)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^pr-15851]: [PR #15851](https://github.com/kubernetes-sigs/kueue/pull/15851)
[^pr-15997]: [PR #15997](https://github.com/kubernetes-sigs/kueue/pull/15997)
[^issue-16333]: [issue #16333](https://github.com/kubernetes-sigs/kueue/issues/16333)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go)
[^pkg-controller-jobs-deployment-deployment_webhook.go]: [`pkg/controller/jobs/deployment/deployment_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/deployment/deployment_webhook.go)
[^pr-16474]: [PR #16474](https://github.com/kubernetes-sigs/kueue/pull/16474)
[^pr-17313]: [PR #17313](https://github.com/kubernetes-sigs/kueue/pull/17313)
[^pr-18758]: [PR #18758](https://github.com/kubernetes-sigs/kueue/pull/18758)
[^pr-18329]: [PR #18329](https://github.com/kubernetes-sigs/kueue/pull/18329)
[^pr-17991]: [PR #17991](https://github.com/kubernetes-sigs/kueue/pull/17991)
[^pr-18127]: [PR #18127](https://github.com/kubernetes-sigs/kueue/pull/18127)
[^pr-18287]: [PR #18287](https://github.com/kubernetes-sigs/kueue/pull/18287)
[^pr-20561]: [PR #20561](https://github.com/kubernetes-sigs/kueue/pull/20561)
[^pr-20564]: [PR #20564](https://github.com/kubernetes-sigs/kueue/pull/20564)
[^pkg-util-priority-priority.go]: [`pkg/util/priority/priority.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/priority/priority.go)
[^pr-19177]: [PR #19177](https://github.com/kubernetes-sigs/kueue/pull/19177)
[^pr-20215]: [PR #20215](https://github.com/kubernetes-sigs/kueue/pull/20215)
[^issue-13779]: [issue #13779](https://github.com/kubernetes-sigs/kueue/issues/13779)
[^issue-19946]: [Issue #19946](https://github.com/kubernetes-sigs/kueue/issues/19946)
[^pkg-controller-jobframework-reconciler.go-updateprio-354e]: [`pkg/controller/jobframework/reconciler.go#L1820-L1841`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobframework/reconciler.go#L1820-L1841)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md#L136)
[^pkg-controller-core-workloadpriorityclass_controller.go]: [`pkg/controller/core/workloadpriorityclass_controller.go#L98-L133`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/workloadpriorityclass_controller.go#L98-L133)
[^pkg-util-parallelize-parallelize.go]: [`pkg/util/parallelize/parallelize.go#L27-L37`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/parallelize/parallelize.go#L27-L37)
[^pkg-controller-jobframework-defaults.go]: [`pkg/controller/jobframework/defaults.go#L127-L133`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/defaults.go#L127-L133)
[^pkg-controller-jobframework-workload_priority_class_handler.go]: [`pkg/controller/jobframework/workload_priority_class_handler.go#L61-L95`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/workload_priority_class_handler.go#L61-L95)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L346`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go#L346)
