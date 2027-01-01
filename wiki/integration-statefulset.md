---
type: Integration
title: "Integration: StatefulSet"
description: "Kueue can manage `apps/v1 StatefulSet` jobs through queue-based admission, using per-pod scheduling gates rather than a top-level `spec.suspend` field, and supports MultiKueue dispatch."
tags: [integrations]
sources:
  - id: pkg-controller-jobs-statefulset-statefulset_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_controller.go
  - id: pkg-controller-jobs-statefulset-statefulset_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/statefulset/statefulset_multikueue_adapter.go
  - id: pkg-controller-jobs-statefulset-statefulset_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_webhook.go
  - id: pr-13316
    resource: https://github.com/kubernetes-sigs/kueue/pull/13316
  - id: pr-16399
    resource: https://github.com/kubernetes-sigs/kueue/pull/16399
  - id: pr-16401
    resource: https://github.com/kubernetes-sigs/kueue/pull/16401
  - id: issue-14013
    resource: https://github.com/kubernetes-sigs/kueue/issues/14013
  - id: pr-16705
    resource: https://github.com/kubernetes-sigs/kueue/pull/16705
  - id: pr-16710
    resource: https://github.com/kubernetes-sigs/kueue/pull/16710
  - id: pr-16751
    resource: https://github.com/kubernetes-sigs/kueue/pull/16751
  - id: pr-16770
    resource: https://github.com/kubernetes-sigs/kueue/pull/16770
  - id: pr-13775
    resource: https://github.com/kubernetes-sigs/kueue/pull/13775
  - id: pr-12948
    resource: https://github.com/kubernetes-sigs/kueue/pull/12948
  - id: pr-16044
    resource: https://github.com/kubernetes-sigs/kueue/pull/16044
  - id: pr-17540
    resource: https://github.com/kubernetes-sigs/kueue/pull/17540
  - id: pr-17541
    resource: https://github.com/kubernetes-sigs/kueue/pull/17541
  - id: issue-16043
    resource: https://github.com/kubernetes-sigs/kueue/issues/16043
  - id: issue-14266
    resource: https://github.com/kubernetes-sigs/kueue/issues/14266
  - id: pr-17255
    resource: https://github.com/kubernetes-sigs/kueue/pull/17255
  - id: pr-16474
    resource: https://github.com/kubernetes-sigs/kueue/pull/16474
  - id: pr-17309
    resource: https://github.com/kubernetes-sigs/kueue/pull/17309
  - id: pr-17313
    resource: https://github.com/kubernetes-sigs/kueue/pull/17313
  - id: issue-16333
    resource: https://github.com/kubernetes-sigs/kueue/issues/16333
  - id: pr-15142
    resource: https://github.com/kubernetes-sigs/kueue/pull/15142
  - id: pr-15412
    resource: https://github.com/kubernetes-sigs/kueue/pull/15412
  - id: pkg-controller-jobs-statefulset-statefulset_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go
  - id: pkg-controller-jobframework-validation.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go
  - id: pkg-controller-core-workload_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-17937
    resource: https://github.com/kubernetes-sigs/kueue/pull/17937
  - id: pr-18412
    resource: https://github.com/kubernetes-sigs/kueue/pull/18412
  - id: pr-18868
    resource: https://github.com/kubernetes-sigs/kueue/pull/18868
  - id: issue-18867
    resource: https://github.com/kubernetes-sigs/kueue/issues/18867
  - id: pr-18783
    resource: https://github.com/kubernetes-sigs/kueue/pull/18783
  - id: pr-15857
    resource: https://github.com/kubernetes-sigs/kueue/pull/15857
  - id: pr-16039
    resource: https://github.com/kubernetes-sigs/kueue/pull/16039
  - id: pr-16270
    resource: https://github.com/kubernetes-sigs/kueue/pull/16270
  - id: pr-15609
    resource: https://github.com/kubernetes-sigs/kueue/pull/15609
  - id: issue-15563
    resource: https://github.com/kubernetes-sigs/kueue/issues/15563
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go
  - id: pr-14578
    resource: https://github.com/kubernetes-sigs/kueue/pull/14578
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go
  - id: pkg-controller-jobs-pod-pod_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_controller.go
  - id: pkg-controller-jobframework-utils.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/utils.go
  - id: pkg-controller-core-indexer-indexer.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: issue-3279
    resource: https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2934074953
  - id: pr-13846
    resource: https://github.com/kubernetes-sigs/kueue/pull/13846
  - id: pkg-controller-jobframework-reconciler.go-priority
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L1812
generated: { by: kueue-llm-wiki/claude, at: "2027-01-01T09:41:00Z" }
x-code-commit: "7baadf04d934f0f6dc6862cbd63ba953c5fb85da"
---

# Integration: StatefulSet

> **Stage: Stable** (docs integrations table, `site/content/en/docs/overview/_index.md`) — Enable via `integrations.frameworks` in the Kueue Configuration.

## Code map

The table lists the code that implements this integration.[^pkg-controller-jobs-statefulset-statefulset_reconciler.go][^pkg-controller-jobs-statefulset-statefulset_webhook.go][^pkg-controller-jobs-statefulset-statefulset_controller.go]

All links are at commit `7baadf04`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/statefulset` (framework `statefulset`) |
| Feature gate | None for the integration. It enables the `pod` integration implicitly ([`statefulset_controller.go:51`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_controller.go#L51)). |
| Job type | No `GenericJob`. A custom reconciler ([`Reconcile`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L90)) manages the Workload, and the Pod integration manages the Pods as one pod group. See [pod-group](pod-group.md). |
| Workload | One prebuilt group Workload, named from the StatefulSet name and UID ([`constructWorkload`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L505), [`createPrebuiltWorkload`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L491)). |
| PodSets | One PodSet `main` with `count = replicas` (default 1). With TAS, the Pod index label is `apps.kubernetes.io/pod-index`. |
| Suspend | No suspend field. The webhook adds `kueue.x-k8s.io/pod-suspending-parent: statefulset` to the Pod template ([`Default`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_webhook.go#L78)). The Pod webhook then gates each Pod. |
| Pod defaulting | [`setDefault`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L214) adds the managed label, queue and priority labels, the group name, the prebuilt Workload name, the total count (`replicas`), `pod-group-fast-admission`, `pod-group-serving`, the Pod index label annotation, and the role hash `main`. |
| Resume and stop | The Pod integration ungates and deletes the Pods. When the StatefulSet is deleted, the reconciler ungates its Pods. |
| Workload name | [`findWorkload`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L264) falls back to the legacy name without the UID while `DisableStatefulSetWorkloadNameFallback` (Beta, on) is off. A `TODO(#17936)` removes the fallback when the gate is GA. |
| Scale to zero | [`putWorkloadOnHold`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L473) after the owned Pods stop ([`hasActiveOwnedPods`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go#L424)). |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_multikueue_adapter.go#L40) |
| Elastic | Not supported. For a managed StatefulSet, the webhook rejects a change of `replicas`, except a scale down to zero and a scale up from zero ([`ValidateUpdate`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_webhook.go#L168), [the `TODO(#3279)` check](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_webhook.go#L240-L248)). On a scale up from zero, the reconciler sets the PodSet count to the new `replicas` before it clears `OnHold`. Issue #3279 is closed as "completed", but no resize support was added: the maintainer closed it in 2025 because there was no use case and the work is complex. The `TODO` in the code still points to it[^issue-3279]. |

## What is StatefulSet?

`apps/v1 StatefulSet` is a built-in Kubernetes workload for stateful applications. Kueue treats it as a job type, gating its pods through quota enforcement.[^pkg-controller-jobs-statefulset-statefulset_controller.go]

## Suspend mechanism

StatefulSet has no `spec.suspend` field. Kueue uses **Pod scheduling gates** instead. The StatefulSet webhook adds the annotation `kueue.x-k8s.io/pod-suspending-parent: statefulset` to the Pod template. The Pod webhook then adds the `kueue.x-k8s.io/admission` scheduling gate to each new Pod, but not the `kueue.x-k8s.io/managed` finalizer. The StatefulSet reconciler adds the pod-group metadata to each Pod (`setDefault`). Kueue removes the gate on admission[^pkg-controller-jobs-statefulset-statefulset_webhook.go][^pkg-controller-jobs-statefulset-statefulset_reconciler.go]. **Correction (2026-12-09)**: this page said that Kueue adds the gate to the Pod template.

This means Kueue's StatefulSet integration is built on top of the [integration-plain-pod](integration-plain-pod.md) integration — the Pods form one pod group, see [pod-group](pod-group.md). The integration registers with `ImplicitlyEnabledFrameworkNames: []string{"pod"}`, so Kueue also enables the `pod` integration when you enable `statefulset`. **Correction (2026-12-14)**: this page said that the configuration requires this setting. It is set in the code, not in the configuration.[^pkg-controller-jobs-statefulset-statefulset_controller.go]

## PodSets

One PodSet `main` with `count = spec.replicas` (default 1)[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]. On admission, the Pod integration merges the ResourceFlavor node labels into each Pod when it removes the gate. Kueue does not change the Pod template. **Correction (2026-12-09)**: this page said that Kueue changes the Pod template on admission.

## MultiKueue support

**Supported** — a `multiKueueAdapter` exists. `SyncJob` creates the StatefulSet on the worker cluster when it does not exist there. It adds the prebuilt Workload name, the MultiKueue origin and the `MultiKueueOriginUIDAnnotation`. When the remote StatefulSet exists, `SyncJob` does nothing: Kueue does not copy the status from the worker cluster. The reason is that StatefulSet has no `spec.managedBy` field, so the local StatefulSet controller would overwrite the copied status at once. `IsJobManagedByKueue` always returns true.[^pkg-controller-jobs-statefulset-statefulset_multikueue_adapter.go] **Correction (2026-12-14)**: this page said that the status sync is "limited" and that the local controller "may" overwrite it. The code does no status sync.

## Namespace selector

The StatefulSet integration respects `managedJobsNamespaceSelector` (see [manage-jobs-selectively](manage-jobs-selectively.md)). The webhook and the reconciler use `WorkloadShouldBeSuspended`. A StatefulSet with a `kueue.x-k8s.io/queue-name` label is managed in all namespaces. The selector applies only to a StatefulSet without a queue name when `manageJobsWithoutQueueName=true`. Kueue does not manage such a StatefulSet in a namespace that the selector does not select.[^pkg-controller-jobs-statefulset-statefulset_webhook.go][^pkg-controller-jobframework-utils.go] **Correction (2026-12-14)**: this page said that StatefulSets in non-selected namespaces are never gated. That is not true for a StatefulSet with a queue name.

## Skipping other frameworks

If the StatefulSet's pod template annotations indicate it is already managed by another Kueue-recognized framework, the StatefulSet integration skips defaulting to avoid double-management.[^pkg-controller-jobs-statefulset-statefulset_controller.go]

## `wlName` is resolved once per reconcile

`findWorkloadName` (now `findWorkload`) ran **twice** per reconcile — once in `Reconcile` to list Pods matching the group name, and again inside `reconcileWorkload`. [PR #14721](https://github.com/kubernetes-sigs/kueue/pull/14721) propagates `wlName` from `Reconcile` into `reconcileWorkload(ctx, sts, wlName)`, removing the duplicate lookup and the API calls it made. Legacy (UID-less) workload naming compatibility is preserved. On main, `Reconcile` now gives the Workload object itself: `reconcileWorkload(ctx, sts, wl)`.[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]

Note the related hazard the pod-group fix called out but deliberately left alone: `findWorkload` falls back to the legacy `GetWorkloadName("", sts.Name)` while `DisableStatefulSetWorkloadNameFallback` is off. `reconcileWorkload` checks `HasOwnerReference`. If the Workload has no owner reference and `replicas > 0`, or the Workload is active and not finished, the reconciler adds the StatefulSet as owner and sets the job-owner annotations. So the reconciler adopts a legacy Workload that has no owner.[^pkg-controller-jobs-statefulset-statefulset_reconciler.go] The claim of the pod-group fix that this path is not exploitable is not confirmed in the code. **Correction (2026-12-14)**: this page said that the owner-reference check prevents changes to a Workload without an owner. (See [pod-group: PodGroup Workload adoption is guarded by `is-group-workload`](pod-group.md#podgroup-workload-adoption-is-guarded-by-is-group-workload).)

## Same-name replacement Pods and the managed finalizer

A StatefulSet-owned Pod that was evicted (not deleted) could keep the `kueue.x-k8s.io/managed` finalizer forever, and the API server refuses to create a replacement with the same ordinal name while the old object exists in etcd — a circular deadlock. Fixed for serving pod groups in [PR #14632](https://github.com/kubernetes-sigs/kueue/pull/14632); see [pod-group: Finalizer removal on eviction (serving pod groups)](pod-group.md#finalizer-removal-on-eviction-serving-pod-groups).

**Correction (2026-10-21)**: this page said a Pod list failure still kept the Workload reconcile from starting ([issue #14211](https://github.com/kubernetes-sigs/kueue/issues/14211)). At the snapshot that is no longer true; see the next section.

## Reconcile shape: two independent branches

`Reconciler.Reconcile` reads the StatefulSet and resolves the Workload once with `findWorkload`. It then runs two branches in a plain `errgroup.Group`. There is deliberately **no derived context**, so a failing branch cannot cancel the other[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]:

- `ungatePods` lists the Pods by owner-reference index. Each Pod then gets **one** patch with three parts: `setDefault` (managed label, queue and priority labels, pod-group annotations), ungating when the StatefulSet is gone, and `syncQueueLabel`.
- `reconcileWorkload` runs only when the StatefulSet exists.

So neither a failing Pod queue-label patch ([issue #14013](https://github.com/kubernetes-sigs/kueue/issues/14013)) nor a Pod list error stops the Workload from being reconciled. issue-14013 was closed as fixed by this restructure plus #13921, which stopped one branch's error from cancelling the other. Both shipped in v0.20.0 ("Fixed reconciliation errors in one independent branch cancelling the other branches"; the single per-Pod patch is #14597)[^issue-14013][^CHANGELOG-CHANGELOG-0.20.md].

`findWorkload` falls back to the legacy UID-less Workload name only while the `DisableStatefulSetWorkloadNameFallback` gate is off. The code has `TODO(#17936): Remove legacy fallback when DisableStatefulSetWorkloadNameFallback is GAed`.[^pkg-controller-jobs-statefulset-statefulset_reconciler.go] **Correction (2026-12-14)**: this page named the older `TODO(#9497, v0.20)`.

## Validation and label sync fixes

- **TAS metadata is validated.** The reconciler builds a topology request from `spec.template.metadata` annotations (`jobframeworktas.NewPodSetTopologyRequest(...).PodIndexLabel(...)`, package `pkg/controller/jobframework/tas`) when `TopologyAwareScheduling` is enabled, but the validating webhook did not validate them on create[^pr-15857] (backports [PR #15881](https://github.com/kubernetes-sigs/kueue/pull/15881), [PR #15882](https://github.com/kubernetes-sigs/kueue/pull/15882)) or on update[^pr-16039] (fixes [issue #15880](https://github.com/kubernetes-sigs/kueue/issues/15880); backports [PR #16104](https://github.com/kubernetes-sigs/kueue/pull/16104), [PR #16105](https://github.com/kubernetes-sigs/kueue/pull/16105)). Conflicting annotations are now rejected; corrected ones accepted; skipped when the gate is off.
- **`queue-name` is synced only onto gated Pods.** The reconciler copies the StatefulSet's `kueue.x-k8s.io/queue-name` onto its Pods, but the Pod webhook rejects queue-name changes on ungated Pods, while the StatefulSet webhook allows the change while `ReadyReplicas == 0`. Changing it after ungating but before any Pod was Ready made every reconcile fail, and could keep a Pod scheduling-gated during a rolling update. Now only Pods still gated are updated[^pr-16270] (backports [PR #16334](https://github.com/kubernetes-sigs/kueue/pull/16334), [PR #16335](https://github.com/kubernetes-sigs/kueue/pull/16335)).
- **Pod indexing.** The pod-owner index has the key `.metadata.ownerReferences[apps.StatefulSet]` (`OwnerReferenceIndexKey(gvk)`). Its value is the name of the controller owner, only when that owner is an `apps/v1` StatefulSet (`IndexPodOwner`). `podList` is scoped inside `ungatePods`[^pr-15609][^issue-15563][^pkg-controller-jobs-statefulset-statefulset_controller.go][^pkg-controller-core-indexer-indexer.go]. **Correction (2026-12-14)**: this page said that the index uses `metadata.ownerReferences.name`.
- **`WorkloadAnnotation` on Pods.** `kueue.x-k8s.io/workload` must be on every Pod of a Kueue-managed job so that `wasSimulator.TrackPod`, the TAS indexers and the workload-slice index can map Pods to Workloads. StatefulSet Pods get it from the shared write site in `getPodSetsInfoFromStatus`, applied when the Pod integration ungates a Pod. Since [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412) (shipped in v0.21.0) that write is **unconditional**[^CHANGELOG-CHANGELOG-0.21.md]. Before, it required `TopologyAwareScheduling`, `SchedulerLibraryIntegration`, or `WaitForPodsReadyUnscheduledTimeout` with pod-scheduled tracking[^pkg-controller-jobframework-reconciler.go][^pr-15412]. **Correction (2026-10-21)**: this page said the StatefulSet path was fixed by pr-15056. That PR was closed without merging. See [job-framework-interface: `kueue.x-k8s.io/workload` is always set on the PodTemplate](job-framework-interface.md#kueuex-k8sioworkload-is-always-set-on-the-podtemplate).
- Empty PodGroup eviction: see [pod-group: Empty PodGroups of StatefulSet / LeaderWorkerSet](pod-group.md#empty-podgroups-of-statefulset--leaderworkerset)[^pr-14578].

## Rollouts: current-revision Pods stay gated until admission

During a rolling update the StatefulSet and LeaderWorkerSet reconcilers removed **both** scheduling gates from Pods at the current revision without checking whether the Workload was admitted. Those Pods could run without quota. With `rollingUpdate.partition` the rollout never completes, so this lasted as long as the partition was set. In addition, a StatefulSet Pod created during the rollout stayed gated forever: its defaulting and its ungating went into one patch, and the Pod webhook rejects that patch (#16329; source: pr-16401.md, raw/kueue/CHANGELOG/CHANGELOG-0.20.md).

The fix leaves ungating of these Pods to Workload admission. It still ungates Pods whose StatefulSet is gone (Kueue stops managing them), and gated Pods receive the current queue label. On `main` it also **removed the LeaderWorkerSet StatefulSet watch**, which only served the rollout rule (see [integration-leaderworkerset](integration-leaderworkerset.md)). Shipped in **v0.20.0, v0.19.7 ([PR #16401](https://github.com/kubernetes-sigs/kueue/pull/16401)) and v0.18.11 ([PR #16399](https://github.com/kubernetes-sigs/kueue/pull/16399))**. The release-0.19 backport still has the legacy finalizer removal, so there `UngateAndFinalizePod` is split into `UngatePod` and `FinalizePod`, and the LWS StatefulSet watch remains because it still drives that removal[^pr-16401].

## Legacy parent-suspended Pod finalizer cleanup removed (v0.20)

Since v0.16 Kueue has not added the `kueue.x-k8s.io/managed` finalizer to Pods suspended by a parent integration. StatefulSet and LeaderWorkerSet kept code to remove that finalizer from older Pods for a migration window through v0.18/v0.19, because serving workloads live a long time. [PR #13316](https://github.com/kubernetes-sigs/kueue/pull/13316) (fixes #8571) completes the cleanup for v0.20[^pr-13316][^CHANGELOG-CHANGELOG-0.20.md]:

- The finalizer-removal branches are removed from the StatefulSet and LWS reconcile paths, and `utilstatefulset.ShouldFinalizePod` no longer exists. Ungating during rollouts and after the parent is deleted is kept, including Pods that carry both the standard and the topology scheduling gate.
- The locked `SkipFinalizersForPodsSuspendedByParent` gate (GA in 0.18) is removed and recorded in the removed-feature list.
- The generic Pod-group finalizer lifecycle is unchanged.
- **Upgrade note**: a Pod that still carries the legacy `kueue.x-k8s.io/managed` finalizer from a pre-v0.16 install is no longer cleaned up by Kueue. Remove the finalizer by hand before or after upgrading. (Needs verification: this is inferred from the removal and is not stated in the PR.)

A follow-up was agreed in review: fold the remaining `statefulset_pod_reconciler.go` defaulting logic into the main reconciler[^pr-13316]. On main, `statefulset_pod_reconciler.go` does not exist. The Pod defaulting is in `setDefault` of the main reconciler[^pkg-controller-jobs-statefulset-statefulset_reconciler.go].

## Queue changes are rejected while the Workload holds quota

The StatefulSet webhook rejected a queue change only when `readyReplicas > 0`. If the Workload had reserved quota but no Pod was Ready yet (images still pulling), the webhook accepted a change to another LocalQueue. The reconciler then hit the Workload CRD rule that `queueName` is immutable while quota is reserved, and retried with backoff indefinitely. The webhook now also rejects the change while the Workload (UID-derived or legacy name) holds quota. Before quota reservation the change is still allowed (#16320). Shipped in **v0.20.1 ([PR #16705](https://github.com/kubernetes-sigs/kueue/pull/16705)) and v0.19.8 ([PR #16710](https://github.com/kubernetes-sigs/kueue/pull/16710))**. The 0.19 backport uses `findWorkloadName` + `client.Get`, because that branch has no `findWorkload`[^pr-16710][^CHANGELOG-CHANGELOG-0.20.md]. [issue #14266](https://github.com/kubernetes-sigs/kueue/issues/14266), which reported the same bug, was closed on 2026-10-15 as already fixed by #16320[^issue-14266].

Since [PR #17255](https://github.com/kubernetes-sigs/kueue/pull/17255) the rule lives in the shared helper `jobframework.ValidateQueueNameUpdate(old, new, isSuspended, hasQuotaReservation)`, which the LeaderWorkerSet webhook also uses[^pkg-controller-jobframework-validation.go]:

- Same name: allowed.
- Not suspended (`status.readyReplicas > 0` on the **old** object), or new name empty: immutable.
- Otherwise the `hasQuotaReservation` callback runs. For StatefulSet it looks up the Workload with `findWorkload` and checks `workload.HasQuotaReservation`. If quota is reserved, the change is rejected. `findWorkload` checks the legacy name only while `DisableStatefulSetWorkloadNameFallback` is off[^pkg-controller-jobs-statefulset-statefulset_webhook.go].

StatefulSet behaviour did not change. The webhook reads Workloads from the informer cache, and the check is not atomic with quota reservation. A reservation made just before the update can still slip through[^pr-17255].

## `labelKeysToCopy` and custom-metric sources are copied

The StatefulSet reconciler created its prebuilt Workload with `nil` label and annotation copy sets. Labels listed in `integrations.labelKeysToCopy`, and the `CustomMetricLabels` label/annotation sources, were therefore never copied, a gap that dated from #9344, which moved Workload creation out of the pod-group path. #16187 (fixes #13277) passes the configured sets into `NewGroupWorkload`, as LWS already did. The values come from the **StatefulSet's own metadata**, not from the Pod template. Shipped in **v0.20.1 ([PR #16751](https://github.com/kubernetes-sigs/kueue/pull/16751)) and v0.19.8 ([PR #16770](https://github.com/kubernetes-sigs/kueue/pull/16770))**[^pr-16770][^CHANGELOG-CHANGELOG-0.20.md]. Kueue's internal labels are never copied; see [job-framework-interface: Internal labels and annotations are never inherited](job-framework-interface.md#internal-labels-and-annotations-are-never-inherited).

## Scale-to-zero puts the Workload `OnHold`

When a StatefulSet is scaled to zero, `putWorkloadOnHold` sets `QuotaReserved=False` with reason **`OnHold`** (`kueue.WorkloadOnHold`). This releases the quota and keeps the Workload from being requeued. Scaling back up (`clearOnHold`) moves it out of hold ("Workload no longer on hold; waiting for quota reservation")[^pkg-controller-jobs-statefulset-statefulset_reconciler.go][^apis-kueue-v1beta2-workload_types.go]. **Correction (2026-10-21)**: this page named the function `releaseScaleDownReservation`. #16044 renamed it. A pending Workload that turns `OnHold` is also removed from the scheduling queue (#12929, v0.19.0 / v0.18.3; 0.17 backport [PR #12948](https://github.com/kubernetes-sigs/kueue/pull/12948)); see [job-framework-interface: `JobWithOnHold`](job-framework-interface.md#jobwithonhold).

### Scale-to-zero keeps quota while owned Pods are active

Before [PR #16044](https://github.com/kubernetes-sigs/kueue/pull/16044) (fixes [issue #16043](https://github.com/kubernetes-sigs/kueue/issues/16043)), the reservation was released as soon as `spec.replicas` became 0, even if a Pod of the StatefulSet was still Running. Another Workload could then be admitted onto resources the old Pod still used[^issue-16043][^pr-16044].

Now `reconcileWorkload` first calls `hasActiveOwnedPods`[^pkg-controller-jobs-statefulset-statefulset_reconciler.go][^pkg-controller-jobs-pod-pod_controller.go]:

- It lists Pods through the owner-reference index and keeps only Pods whose **controller** owner matches the StatefulSet's UID, Kind and APIVersion. Pods without the `SuspendedByParentAnnotation` count too.
- Each Pod is classified with the Pod integration's `PodActivity`, so the rules match pod groups: only `Running` Pods are active; with `FastQuotaReleaseInPodIntegration` a terminating Pod is inactive at once; a terminating Pod without a recorded grace period stays active; one with a grace period is active until its `deletionTimestamp`.
- If any active Pod exists, the Workload keeps its reservation. This is logged at V(4) ("Waiting for active StatefulSet Pods before putting Workload on hold").
- When every active Pod is terminating with a known deadline, the reconcile returns `RequeueAfter` just past the latest deadline. This covers a Pod that stays Running past its deadline without another Pod event. If any active Pod has no computable deadline, Kueue relies on Pod events only. There is no polling.
- The Pod watch now wakes the StatefulSet for all its Pods, not only annotated ones. When a Pod's owner reference changes, the former owner is woken too, so it does not keep quota for a Pod it no longer owns. A management check keeps Pod events in namespaces outside `managedJobsNamespaceSelector` from defaulting Pods.
- A zero-replica Workload that has already lost its reservation moves from `PendingEvaluation` to `OnHold`.

`OnHold` is now stable against the Workload controller[^pkg-controller-core-workload_controller.go][^pr-16044]:

- With `AdmissionGatedBy`, the admission-gated condition update returns early for an `OnHold` Workload. The `kueue.x-k8s.io/admission-gated-by` annotation still blocks admission after the hold is cleared.
- On the legacy path (`UnadmittedWorkloadsObservability` off, the release-0.19 default), the queue-blocker check used to replace `OnHold` with `Inadmissible` when the LocalQueue or ClusterQueue was missing, stopped or inactive. The StatefulSet reconciler then set `OnHold` again, and the two controllers looped. An `IsOnHold` early return now prevents that. The granular path already checked `IsOnHold` first.

Releases: `main` (merged 2026-10-21). Shipped in **v0.20.3** ([PR #17540](https://github.com/kubernetes-sigs/kueue/pull/17540)) and **v0.19.10** ([PR #17541](https://github.com/kubernetes-sigs/kueue/pull/17541))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. The 0.19 backport keeps that branch's legacy Workload-name fallback and separate StatefulSet Pod reconciler, and adds the Pod-owner index that branch lacked[^pr-17541].

## Default WorkloadPriorityClass is not added on update to a running StatefulSet

With `WorkloadPriorityClassDefaulting`, the mutating webhook also runs on update. It used to add `kueue.x-k8s.io/priority-class: default` to StatefulSets created before the `default` class existed, including ones Kueue does not manage. When such a StatefulSet had Ready replicas, the validating webhook rejected the label, so **every** update to it failed. Since [PR #16474](https://github.com/kubernetes-sigs/kueue/pull/16474) the defaulting is skipped in exactly that case. Details and releases: [workload-priority: Default WorkloadPriorityClass is skipped on updates to running serving workloads](workload-priority.md#default-workloadpriorityclass-is-skipped-on-updates-to-running-serving-workloads).

## WorkloadPriorityClass on StatefulSets

The StatefulSet reconciler resolves `kueue.x-k8s.io/priority-class` in two cases[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]:

- When it creates the Workload (`PrepareWorkloadPriority` in `createPrebuiltWorkload`).
- When the label changes and the Workload exists (`UpdateWorkloadPriority` in `reconcileWorkload`). The reconciler then updates the class and the priority of the Workload.

The `WorkloadPriorityClassNotFound` Warning (v0.20.0) can appear in both cases[^pr-13775]. `UpdateWorkloadPriority` does not change these Workloads[^pkg-controller-jobframework-reconciler.go-priority]:

- A Workload whose priority comes from a Pod `PriorityClass`.
- A Workload that reserved quota without a `priorityClassRef`.

The reconciler does not call it for a MultiKueue remote StatefulSet. If the priority update fails on a scale up from zero, the Workload stays `OnHold`. On a scale down to zero, a failed priority update does not prevent the hold[^pkg-controller-jobs-statefulset-statefulset_reconciler.go].

Before [PR #13846](https://github.com/kubernetes-sigs/kueue/pull/13846) (merged 2026-12-21, fixes [issue #13827](https://github.com/kubernetes-sigs/kueue/issues/13827)), Kueue accepted the label change but ignored it for an existing Workload[^pr-13846]. See [workload-priority: Missing WorkloadPriorityClass: Warning event](workload-priority.md#missing-workloadpriorityclass-warning-event).

## `DisableStatefulSetWorkloadNameFallback` (pr-17937)

`findWorkload()` falls back to the legacy Workload name without owner UID (`GetWorkloadName("", sts.Name)`). Feature gate `DisableStatefulSetWorkloadNameFallback` (Beta, enabled by default, GA targeted for v0.22) makes it skip that fallback. Clusters upgrading with legacy Workloads that still need adoption can turn the gate off until the Workloads are migrated[^pr-17937].

## Framework check precedes the Workload lookup (pr-18412)

Pod events of LeaderWorkerSet-owned StatefulSets still reach the StatefulSet reconciler. It used to look up the Workload first and then discard the result when another framework managed the StatefulSet; a failed lookup returned an error and retried. The framework check now runs first, so those StatefulSets return without a lookup[^pr-18412].

## TAS topology request is refreshed before quota reservation (pr-18868)

A pending StatefulSet Workload retained a stale TAS request when the Pod template topology annotation changed while pending, or as the StatefulSet resumed from zero (for example required topology changed from block to hostname but the Workload still asked for the shared block). With TAS enabled, if `replicas > 0` and the Workload has no quota reservation, the Workload's topology request is re-synchronized from the current template, using the same builder as creation (including the Pod index label). On resume from zero the updated Workload spec is persisted **before** clearing `OnHold`. After quota is reserved the request is preserved. The Workload UID is retained[^pr-18868][^issue-18867].

## Create `AlreadyExists` is treated as success

The StatefulSet reconciler already treated `AlreadyExists` as created; LWS now matches it[^pr-18783].

## Related pages

- [integrations](integrations.md)
- [integration-plain-pod](integration-plain-pod.md)
- [pod-group](pod-group.md) — how the Pod integration admits the Pods of the StatefulSet.
- [job-framework-interface](job-framework-interface.md)
- [workload](workload.md)
- [admission](admission.md)
- [multikueue](multikueue.md)
- [manage-jobs-selectively](manage-jobs-selectively.md)
- [integration-leaderworkerset](integration-leaderworkerset.md)
- [workload-priority](workload-priority.md)

[^issue-3279]: [issue #3279 (closing comment)](https://github.com/kubernetes-sigs/kueue/issues/3279#issuecomment-2934074953)
[^pkg-controller-jobs-statefulset-statefulset_controller.go]: [`pkg/controller/jobs/statefulset/statefulset_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_controller.go)
[^pkg-controller-jobs-statefulset-statefulset_multikueue_adapter.go]: [`pkg/controller/jobs/statefulset/statefulset_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/statefulset/statefulset_multikueue_adapter.go)
[^pkg-controller-jobs-statefulset-statefulset_webhook.go]: [`pkg/controller/jobs/statefulset/statefulset_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_webhook.go)
[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]: [`pkg/controller/jobs/statefulset/statefulset_reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/statefulset/statefulset_reconciler.go)
[^issue-14013]: [issue #14013](https://github.com/kubernetes-sigs/kueue/issues/14013)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^pr-15857]: [PR #15857](https://github.com/kubernetes-sigs/kueue/pull/15857)
[^pr-16039]: [PR #16039](https://github.com/kubernetes-sigs/kueue/pull/16039)
[^pr-16270]: [PR #16270](https://github.com/kubernetes-sigs/kueue/pull/16270)
[^pr-15609]: [PR #15609](https://github.com/kubernetes-sigs/kueue/pull/15609)
[^issue-15563]: [issue #15563](https://github.com/kubernetes-sigs/kueue/issues/15563)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/reconciler.go)
[^pr-15412]: [PR #15412](https://github.com/kubernetes-sigs/kueue/pull/15412)
[^pr-14578]: [PR #14578](https://github.com/kubernetes-sigs/kueue/pull/14578)
[^pr-16401]: [PR #16401](https://github.com/kubernetes-sigs/kueue/pull/16401)
[^pr-13316]: [PR #13316](https://github.com/kubernetes-sigs/kueue/pull/13316)
[^pr-16710]: [PR #16710](https://github.com/kubernetes-sigs/kueue/pull/16710)
[^issue-14266]: [issue #14266](https://github.com/kubernetes-sigs/kueue/issues/14266)
[^pkg-controller-jobframework-validation.go]: [`pkg/controller/jobframework/validation.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobframework/validation.go)
[^pr-17255]: [PR #17255](https://github.com/kubernetes-sigs/kueue/pull/17255)
[^pr-16770]: [PR #16770](https://github.com/kubernetes-sigs/kueue/pull/16770)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/apis/kueue/v1beta2/workload_types.go)
[^issue-16043]: [issue #16043](https://github.com/kubernetes-sigs/kueue/issues/16043)
[^pr-16044]: [PR #16044](https://github.com/kubernetes-sigs/kueue/pull/16044)
[^pkg-controller-jobs-pod-pod_controller.go]: [`pkg/controller/jobs/pod/pod_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod/pod_controller.go)
[^pkg-controller-core-workload_controller.go]: [`pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/core/workload_controller.go)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17541]: [PR #17541](https://github.com/kubernetes-sigs/kueue/pull/17541)
[^pr-13775]: [PR #13775](https://github.com/kubernetes-sigs/kueue/pull/13775)
[^pr-13846]: [PR #13846](https://github.com/kubernetes-sigs/kueue/pull/13846)
[^pkg-controller-jobframework-reconciler.go-priority]: [`pkg/controller/jobframework/reconciler.go#L1812-L1931`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L1812-L1931)
[^pr-17937]: [PR #17937](https://github.com/kubernetes-sigs/kueue/pull/17937)
[^pr-18412]: [PR #18412](https://github.com/kubernetes-sigs/kueue/pull/18412)
[^pr-18868]: [PR #18868](https://github.com/kubernetes-sigs/kueue/pull/18868)
[^issue-18867]: [issue #18867](https://github.com/kubernetes-sigs/kueue/issues/18867)
[^pr-18783]: [PR #18783](https://github.com/kubernetes-sigs/kueue/pull/18783)
[^pkg-controller-jobframework-utils.go]: [`pkg/controller/jobframework/utils.go#L128-L154`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/utils.go#L128-L154)
[^pkg-controller-core-indexer-indexer.go]: [`pkg/controller/core/indexer/indexer.go#L71-L77`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/core/indexer/indexer.go#L71-L77)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
