---
type: Integration
title: "Integration: plain Pods"
description: "The Pod integration gates single Pods with a scheduling gate at creation, makes one Workload for each Pod, and removes the gate when the Workload is admitted; pod groups have their own page."
tags: [integrations]
sources:
  - id: pkg-controller-jobs-pod-pod_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_multikueue_adapter.go
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: issue-14255
    resource: https://github.com/kubernetes-sigs/kueue/issues/14255
  - id: issue-16517
    resource: https://github.com/kubernetes-sigs/kueue/issues/16517
  - id: issue-16901
    resource: https://github.com/kubernetes-sigs/kueue/issues/16901
  - id: pkg-controller-jobs-deployment-deployment_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/deployment/deployment_controller.go
  - id: pkg-controller-jobs-pod
    resource: https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod
  - id: pkg-controller-jobs-pod-pod_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pr-15641
    resource: https://github.com/kubernetes-sigs/kueue/pull/15641
  - id: pr-15734
    resource: https://github.com/kubernetes-sigs/kueue/pull/15734
  - id: pr-16033
    resource: https://github.com/kubernetes-sigs/kueue/pull/16033
  - id: pr-16047
    resource: https://github.com/kubernetes-sigs/kueue/pull/16047
  - id: pr-17053
    resource: https://github.com/kubernetes-sigs/kueue/pull/17053
  - id: pr-17420
    resource: https://github.com/kubernetes-sigs/kueue/pull/17420
  - id: pr-17738
    resource: https://github.com/kubernetes-sigs/kueue/pull/17738
  - id: pr-17743
    resource: https://github.com/kubernetes-sigs/kueue/pull/17743
  - id: pkg-controller-jobs-pod-pod_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_controller.go#L530
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L93
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_controller.go#L50
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L131
  - id: pkg-features-kube_features.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1348
  - id: pkg-controller-jobframework-reconciler.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1177
  - id: pkg-controller-jobs-deployment-deployment_controller.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/deployment/deployment_controller.go#L42
  - id: CHANGELOG-CHANGELOG-0.18.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.18.md
  - id: CHANGELOG-CHANGELOG-0.19.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.20.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.21.md-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md
  - id: pkg-controller-jobs-pod-pod_controller.go-start-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/pod/pod_controller.go#L347-L356
  - id: pkg-podset-podset.go-permanent-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/podset/podset.go#L290-L305
  - id: pr-21186
    resource: https://github.com/kubernetes-sigs/kueue/pull/21186
generated: { by: kueue-llm-wiki/claude, at: "2026-12-21T09:44:51Z" }
x-code-commit: "0d9e89905562e440c7d9bd2e6c784a57ea82238d"
---

# Integration: plain Pods

The Pod integration lets Kueue manage Pods that no other enabled integration owns. Kueue gates each Pod at creation, makes a Workload, and removes the gate when the Workload is admitted. This page covers single Pods. A set of Pods with the `kueue.x-k8s.io/pod-group-name` label (or annotation) is a pod group, which [pod-group](pod-group.md) covers.

## Code map

All links are at commit `272f3f31`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/pod` (framework name `pod`, [`RegisterIntegration`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L108)) |
| Feature gate | None for the integration. It is not in the default `integrations.frameworks` list (only `batch/job` is). The StatefulSet, LeaderWorkerSet, Deployment and DisaggregatedSet integrations enable it implicitly[^pkg-controller-jobs-disaggregatedset-disaggregatedset_controller.go-0d9e]. |
| Job type | [`Pod`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L180). It also implements `ComposableJob`, so the generic reconciler uses the composable path for single Pods too. |
| Webhook | [`PodWebhook.Default`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go#L110), [`ValidateCreate`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go#L215), [`ValidateUpdate`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go#L234) |
| PodSets | [`constructPodSet`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L967): one PodSet `main`, `count: 1`, the Pod spec as template |
| Workload name | [`GetWorkloadNameForPod`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1961): from the Pod name, UID and GVK, or the prebuilt Workload name |
| Suspend | No suspend field. `IsSuspended` is true while the Pod has the `kueue.x-k8s.io/admission` gate or is terminated ([`podSuspended`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L289)). |
| Resume | [`Run`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L334) calls [`prepare`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1980): merge the PodSetInfo, then remove the gate. `RunWithPodSetsInfo` is not used. |
| Stop | [`Stop`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L617): set `TerminationTarget=True`, then delete the Pod. A Pod cannot go back to gated, so `RestorePodSetsInfo` does nothing. |
| Finished | [`Finished`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L445): the Pod is `Succeeded` or `Failed`. Success means `Succeeded`. |
| PodsReady | [`PodsReady`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L575): `PodReady=True`, or `Succeeded` with `PodIntegrationCountSucceededPodsAsReady` |
| Finalizer | `kueue.x-k8s.io/managed`. The webhook adds it. [`Finalize`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L698) removes it. |
| Skip | [`Skip`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L718): the Pod has no `kueue.x-k8s.io/managed: "true"` label, or the integration is only implicitly enabled and the Pod has no parent annotation |
| MultiKueue | [`multiKueueAdapter.SyncJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L48) |

## Scheduling gates, not suspend

A Pod has no `spec.suspend`. The mutating webhook adds the `kueue.x-k8s.io/admission` scheduling gate when the Pod is created. `kube-scheduler` sees the Pod but does not schedule it. When the Workload is admitted, Kueue removes the gate and `kube-scheduler` places the Pod. A scheduling gate cannot be added to an existing Pod, so Kueue deletes a Pod to stop it[^pkg-controller-jobs-pod-pod_controller.go].

`PodWebhook.Default` does these steps[^pkg-controller-jobs-pod-pod_webhook.go]:

1. If the Pod has the `kueue.x-k8s.io/pod-suspending-parent` annotation, it skips steps 2 to 6. The StatefulSet, LeaderWorkerSet, Deployment and DisaggregatedSet webhooks put that annotation on their Pod templates. DisaggregatedSet needs the `DisaggregatedSetIntegration` feature gate (Alpha, off by default)[^pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go-0d9e][^pkg-features-kube_features.go-0d9e].
2. It stops if the namespace does not match `managedJobsNamespaceSelector`, or the legacy `podOptions` selectors.
3. It stops if an owner of the Pod is a job that Kueue manages (`FindAncestorJobManagedByKueue`).
4. It sets the default LocalQueue name if the namespace has a default LocalQueue.
5. It applies the default WorkloadPriorityClass.
6. It manages the Pod if the Pod has a queue name or `manageJobsWithoutQueueName` is true. Then it adds the `kueue.x-k8s.io/managed: "true"` label and the `kueue.x-k8s.io/managed` finalizer.
7. For a managed Pod, it adds the `kueue.x-k8s.io/admission` gate. With TAS on, it also adds the TAS gate and copies the Pod index label. It writes the `kueue.x-k8s.io/role-hash` annotation.

On admission, `prepare` merges the PodSetInfo (node selector, tolerations, labels, annotations) into the Pod and removes the gate. It removes the TAS gate when the PodSetInfo does not carry it. It drops the CapacityBuffer gate from the PodSetInfo, because a gate cannot be added to an existing Pod[^pkg-controller-jobs-pod-pod_controller.go].

[Elastic jobs](elastic-jobs.md) use a different gate, `kueue.x-k8s.io/elastic-job`, but the bug classes are similar.

**Deployments.** The Deployment integration has no reconciler of its own (`NewNoopReconcilerFactory`). Its webhook sets `kueue.x-k8s.io/pod-suspending-parent: deployment` on the Pod template ([deployment_webhook.go:115](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/deployment/deployment_webhook.go#L115)). Each Deployment Pod then becomes a single-Pod Workload. See [Deployments: `job-uid` label](#deployments-job-uid-label)[^pkg-controller-jobs-deployment-deployment_controller.go].

## Lifecycle hazards

The gate-based model has sharper edges than suspend-based integrations:

- **Finalizer leaks.** "Failure to remove finalizer for pod / podgroup workload type" ([issue #6919](https://github.com/kubernetes-sigs/kueue/issues/6919)) — Pods stuck undeletable.
- **Stuck terminating.** "Plain Pod remains in Terminating state after deleting" ([issue #1339](https://github.com/kubernetes-sigs/kueue/issues/1339)).
- **Inability to delete before completion.** "Plain Pods cannot delete before completion" ([issue #6149](https://github.com/kubernetes-sigs/kueue/issues/6149)).
- **Admission-check interactions.** "Plain Pod gets deleted once admitted via ProvisioningRequest (DWS)" ([issue #2213](https://github.com/kubernetes-sigs/kueue/issues/2213)) — DWS's reservation model conflicted with the Pod's lifecycle.
- **Externally-removed gates.** "Kueue will say a workload is admitted if its scheduling gates are removed" ([issue #9482](https://github.com/kubernetes-sigs/kueue/issues/9482)) — a third party stripping gates confuses the accounting.
- **WaitForPodsReady.** "Unexplained behavior with plain pods + waitForPodsReady" ([issue #1648](https://github.com/kubernetes-sigs/kueue/issues/1648)) — gang semantics over plain Pods differ from Jobs.

## Pod groups

A pod group is a set of Pods with the same `kueue.x-k8s.io/pod-group-name` and a `kueue.x-k8s.io/pod-group-total-count` annotation. Kueue admits, evicts and finishes the group as one Workload. This is the gang unit for plain Pods. The StatefulSet and LeaderWorkerSet integrations also make pod groups. The group labels and annotations, the group Workload, finalizers, failed-Pod replacement, excess Pods, and the history of pod-group fixes are on [pod-group](pod-group.md).

## Known-owner plain Pods

Some workflows (including custom controllers) create plain Pods with owner references to their own CRDs. "Add Support for Plain Pods with Known OwnerReferences" ([issue #4106](https://github.com/kubernetes-sigs/kueue/issues/4106)) covers the case where Kueue should treat those Pods as a PodGroup but respect the owner's lifecycle.

**No opt-in exists on main.** The Pod webhook skips a Pod if its owner chain contains a job of an enabled Kueue integration that Kueue manages, for example TrainJob → JobSet → Job → Pod. A managed job has a queue name, or `manageJobsWithoutQueueName` is true[^pkg-controller-jobframework-reconciler.go-0d9e]. [issue #16517](https://github.com/kubernetes-sigs/kueue/issues/16517) asked for an explicit opt-in such as `kueue.x-k8s.io/manage-as-standalone-pod: "true"`. The use case was a MultiKueue setup where plain Pods are the cross-cluster boundary and the worker cluster has no TrainJob/KubeRay CRDs. The issue was closed without an implementation, and no such annotation exists in the code[^issue-16517][^pkg-controller-jobs-pod].

## MultiKueue

"Support MultiKueue for Plain Pod Integration" ([issue #2341](https://github.com/kubernetes-sigs/kueue/issues/2341)) and PodGroup-specific MultiKueue ([issue #4719](https://github.com/kubernetes-sigs/kueue/issues/4719) — Support PodGroups for MultiKueue, including e2e testing & docs) extended the mechanism cross-cluster, but with caveats because mirroring gated Pods cross-cluster is non-trivial.

How the single-Pod adapter works[^pkg-controller-jobs-pod-pod_multikueue_adapter.go]:

- `SyncJob` creates the remote Pod from the local metadata and spec, with the prebuilt-workload and origin metadata (`SetMultiKueueMeta`). Once the remote Pod exists, it patches the local Pod status to the remote one. While the local Pod is gated and the remote Pod is not yet `PodScheduled=True`, the local `PodScheduled=False/SchedulingGated` condition is kept, so the manager's cluster-autoscaler does not see an `Unschedulable` Pod and scale up for it. Pod groups go through `syncPodGroup` instead.

**The copied status is reset after a requeue ([PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420)).** When the Workload was evicted on the worker and requeued, the worker Pod was deleted, but the gated manager Pod kept the copied status (phase `Running`, Pod IP, container statuses) until the next dispatch. The adapter now implements `MultiKueueLocalStatusResetter`. `ResetLocalStatus` does nothing if the Pod is missing, is not gated, is terminated, is being deleted, or carries no remote status. `hasRemoteStatus` is true if the phase is not `Pending`, `PodScheduled` is not `False/SchedulingGated`, or any of `podIP`, `hostIP`, `startTime`, container statuses or init-container statuses is set. Otherwise it replaces the status with phase `Pending`, the existing `QOSClass` and one `PodScheduled=False/SchedulingGated` condition, reusing the existing one so its `lastTransitionTime` is preserved. PR #17420 excluded pod groups, because a gated group with a copied `Running` phase counted as active, and the reset path was never reached. [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743) removes this exclusion. `PodActivity` now returns inactive for a gated Pod, so the evicted group Workload releases its quota. For a Pod of a group, `ResetLocalStatus` resets each Pod of the group with the same rules[^pr-17743][^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8][^pkg-controller-jobs-pod-pod_controller.go-a3b8]. Note: the PR description says that the reset also clears a copied `Failed` phase. In the code, `resetPodStatus` skips terminated Pods (`Failed` or `Succeeded`)[^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8]. When the reconciler calls it is described in [multikueue: Manager-side status reset after a requeue (`MultiKueueLocalStatusResetter`)](multikueue.md#manager-side-status-reset-after-a-requeue-multikueuelocalstatusresetter). PR #17420 shipped in v0.21.0. The backport [PR #17738](https://github.com/kubernetes-sigs/kueue/pull/17738) shipped in v0.20.4[^pr-17420][^pr-17738][^CHANGELOG-CHANGELOG-0.21.md-0d9e][^CHANGELOG-CHANGELOG-0.20.md-0d9e].

## When to disable

Enabling the plain-Pod integration mutates every Pod in the cluster that matches certain namespaces. "Allow usage of plain Pod owned by integrations that are disabled" ([issue #2481](https://github.com/kubernetes-sigs/kueue/issues/2481)) is a request, not a configuration field. On main, the webhook skips a Pod only when an ancestor is a job that Kueue manages. A Pod whose owner is of a disabled integration is managed as a plain Pod[^pkg-controller-jobframework-reconciler.go-0d9e].

## `PodsReady` counts Succeeded pods as ready

The kubelet sets `PodReady=False` once a pod completes, so a pod group reported `PodsReady=False` as soon as any member finished; with `waitForPodsReady.recoveryTimeout` the Workload entered `WaitForRecovery` and was evicted, deleting pods that were still running. A `Succeeded` pod now counts as ready (matching batch/Job, which counts `Status.Succeeded`). Serving pod groups still require all pods to be ready. Behind **`PodIntegrationCountSucceededPodsAsReady`** (Beta, on by default; disable to restore the old behaviour)[^pr-15734] (backports [PR #15910](https://github.com/kubernetes-sigs/kueue/pull/15910), [PR #15912](https://github.com/kubernetes-sigs/kueue/pull/15912)). Release note: in the v0.19 and v0.18 backports, the gate is Alpha and off by default[^CHANGELOG-CHANGELOG-0.19.md-0d9e][^CHANGELOG-CHANGELOG-0.18.md-0d9e].

## Deployments: `job-uid` label

A Deployment yields one Workload per Pod, each labelled `kueue.x-k8s.io/job-uid` with its own Pod UID, so nothing tied a Deployment's Workloads together and topology spreading had to use `workloadLabelSelectors`. Behind **`DeploymentJobUIDLabel`** (Beta, on by default) the Pod integration resolves the owning Deployment while building the Workload (via `FindAncestorJobManagedByKueue`; the ReplicaSet hop is metadata-only) and labels it with the **Deployment UID**, like StatefulSet and LeaderWorkerSet. Details[^pr-15641] (backports [PR #16004](https://github.com/kubernetes-sigs/kueue/pull/16004), [PR #16005](https://github.com/kubernetes-sigs/kueue/pull/16005); in these v0.19 and v0.18 backports, the gate is Alpha and off by default[^CHANGELOG-CHANGELOG-0.19.md-0d9e][^CHANGELOG-CHANGELOG-0.18.md-0d9e]):

- A Pod not managed through a Deployment keeps its own UID; a failed owner read is returned for retry, no fallback.
- Existing Workloads keep the label they were created with (never re-synced).
- The Deployment integration still registers a noop reconciler (`NewNoopReconcilerFactory`). The Pod integration reads the Deployment through the client cache[^pkg-controller-jobs-deployment-deployment_controller.go-0d9e].
- `kueuectl list workload --for deployment/foo` matched nothing before; with the gate it returns that Deployment's Workloads (see [kueuectl](kueuectl.md)).

## Failure recovery: no duplicate conditions

With `FailureRecoveryPolicy` on (Alpha, off by default)[^pkg-features-kube_features.go-0d9e], retries of forceful termination of a Pod stuck in termination added a duplicate `KueueFailureRecovery` Pod condition and a duplicate `KueueForcefullyDeleted` warning event on every reconcile. The condition is now set once and the event emitted only when the condition changes; deletion is still retried[^pr-16033] (backport [PR #16113](https://github.com/kubernetes-sigs/kueue/pull/16113), [PR #16133](https://github.com/kubernetes-sigs/kueue/pull/16133)).

## Single-Pod Workloads evicted while still gated are requeued

`SkipReassignmentForPodOwnedWorkloads` (**Beta, on by default since v0.19**) changes what happens after a Workload owned by a single Pod (`workload.OwnedBySinglePod`) is evicted by preemption or node failure. `clearAdmissionAfterEviction` sets `Requeued=False` instead of `True`. A Pod that already runs cannot use a new assignment, so the Workload is parked and finishes with its Pod. The owner (for example a ReplicaSet) creates a replacement Pod, which gets a new Workload[^issue-16901][^pkg-features-kube_features.go].

**The bug ([issue #16901](https://github.com/kubernetes-sigs/kueue/issues/16901)).** That reasoning fails while the Pod still has the `kueue.x-k8s.io/admission` scheduling gate. This happens when the Workload is preempted after `QuotaReserved` but before `Admitted`, typically while an AdmissionCheck such as a ProvisioningRequest is still `Pending`. `Pod.Stop()` skips gated Pods (`podSuspended` = terminated or gated), so the Pod is never deleted. The queue manager does not retry a Workload with `Requeued=False`, and nothing sets it back to `True` for these eviction reasons. The Workload and its Pod were stuck forever, and the Deployment stayed at 0 available replicas. The visibility API still listed the Workload as pending. A common trigger: borrow-only ClusterQueues reclaimed with `reclaimWithinCohort: Any`, combined with a TAS + ProvisioningRequest setup, where the "reserved but gated" window lasts as long as node provisioning[^issue-16901].

**The fix ([PR #17053](https://github.com/kubernetes-sigs/kueue/pull/17053)).** The parking branch now also requires `!job.IsSuspended()`. For the Pod integration, suspended means the Pod still has the admission gate, which is the same test `Stop()` uses. So[^pkg-controller-jobframework-reconciler.go]:

- A gated Pod's Workload is requeued (`Requeued=True`), as it was before the gate existed. The Pod stays in place and is ungated when the Workload is admitted again.
- An evicted Workload whose Pod was already ungated is still parked.
- **Repair on upgrade.** Some Workloads were parked by an earlier version: `Evicted=True`, `Requeued=False` with the same reason as the eviction, quota already released, Pod still gated. Reconcile now sets `Requeued=True` on them, so you do not have to delete Pods by hand. The repair is marked `TODO(#16901)` and will be removed once v0.19 and v0.20 are out of support.
- Only the Pod integration satisfies `OwnedBySinglePod`, so other integrations are not affected.
- Remaining window: `IsSuspended()` reads the Pod from the informer cache. If the eviction reconcile runs before the cache sees the ungate written by `Run()`, the Workload is requeued while its Pod already runs. Pod groups, and single Pods with the gate off, already had this window[^pr-17053].
- Also out of scope: TAS `shouldKeepExistingAssignment` still keeps the topology assignment of a pod-owned Workload on node failure even while the Pod is gated[^pr-17053].

Shipped in **v0.20.2** ([PR #17173](https://github.com/kubernetes-sigs/kueue/pull/17173)) and **v0.19.9** ([PR #17204](https://github.com/kubernetes-sigs/kueue/pull/17204))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. See [topology-aware-scheduling](topology-aware-scheduling.md) and [preemption](preemption.md).

## An invalid start finishes a single-Pod Workload (pr-21186)

`Pod.Run` starts a single Pod with one patch: it merges the PodSetInfo and removes the gate. If the API server rejects this patch with an `Invalid` error, `Run` returns `podset.PermanentStartError(err)`. The generic reconciler then finishes the Workload with reason `FailedToStart`, and the Pod stays gated. The `Finished` message is the API error. Other errors, for example `ServiceUnavailable`, are retried[^pkg-controller-jobs-pod-pod_controller.go-start-354e][^pkg-podset-podset.go-permanent-354e][^pr-21186].

Before this fix, the Workload stayed admitted and kept its quota while the start failed again and again. The generic check for `Invalid` start errors from [PR #20914](https://github.com/kubernetes-sigs/kueue/pull/20914) skips each `ComposableJob`, and the Pod type implements `ComposableJob` also for a single Pod[^pr-21186]. A pod group still retries an `Invalid` error, because some of its Pods can already run. See [job-framework-interface: A start that the API server rejects as invalid finishes the Workload](job-framework-interface.md#a-start-that-the-api-server-rejects-as-invalid-finishes-the-workload-issue-17907).

## Pod-level requests and quota

`resourcehelpers.PodRequests` let an explicit pod-level request smaller than the aggregate container request replace it, so a directly created Workload could reserve less quota than its containers ask for. A shared `PodRequests` helper (in `pkg/resources`) now keeps effective requests at least the aggregate container requests, then adds Pod overhead; valid specs are unchanged[^pr-16047][^issue-14255]. Open: pod-level CPU defaulting from limits ([issue #15702](https://github.com/kubernetes-sigs/kueue/issues/15702)).

## Webhook-side defaulting of WorkloadPriorityClass

The Pod webhook enforces `managedJobsNamespaceSelector` earlier in admission, so it passes `nil` to `ApplyDefaultWorkloadPriorityClass` (see [workload-priority: Defaulting respects the namespace selector](workload-priority.md#defaulting-respects-the-namespace-selector)).

## Queue-name changes on gated Pods are validated

The Pod webhook does not re-run create validation on update. A gated Pod could therefore switch `kueue.x-k8s.io/queue-name` to a value that is not a valid LocalQueue name, and the reconciler then failed on every retry. A changed, non-empty value is now validated. Shipped in v0.20.2 (#16972) and v0.19.9 (#16973). Details: [job-framework-interface: Queue-name format is validated on update](job-framework-interface.md#queue-name-format-is-validated-on-update)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Sections moved to pod-group

These pod-group sections are now on [pod-group](pod-group.md). The headings stay here so that old links work.

### PodGroup Workload adoption is guarded by `is-group-workload`

See [pod-group: PodGroup Workload adoption is guarded by `is-group-workload`](pod-group.md#podgroup-workload-adoption-is-guarded-by-is-group-workload).

### Finalizer removal on eviction (serving pod groups)

See [pod-group: Finalizer removal on eviction (serving pod groups)](pod-group.md#finalizer-removal-on-eviction-serving-pod-groups).

### Role-hash forgery: requests are verified before ungating

See [pod-group: Role-hash forgery: requests are verified before ungating](pod-group.md#role-hash-forgery-requests-are-verified-before-ungating).

### All-terminating groups are finalized, not re-adopted

See [pod-group: All-terminating groups are finalized, not re-adopted](pod-group.md#all-terminating-groups-are-finalized-not-re-adopted).

### Empty PodGroups of StatefulSet / LeaderWorkerSet

See [pod-group: Empty PodGroups of StatefulSet / LeaderWorkerSet](pod-group.md#empty-podgroups-of-statefulset--leaderworkerset).

### PodGroup activity at the Pod deletion deadline

See [pod-group: PodGroup activity at the Pod deletion deadline](pod-group.md#podgroup-activity-at-the-pod-deletion-deadline).

### Mixed groups: terminating Pods do not shape a new Workload

See [pod-group: Mixed groups: terminating Pods do not shape a new Workload](pod-group.md#mixed-groups-terminating-pods-do-not-shape-a-new-workload).

## Related pages

- [pod-group](pod-group.md): pod groups, the group Workload and its finalizers.
- [integrations](integrations.md): integration mechanics.
- [elastic-jobs](elastic-jobs.md): a similar scheduling-gate mechanism.
- [gang-scheduling](gang-scheduling.md)
- [webhooks](webhooks.md): the mutating webhook adds the gate.
- [multikueue](multikueue.md): MultiKueue with plain Pods.
- [security](security.md)
- [integration-statefulset](integration-statefulset.md) and [integration-leaderworkerset](integration-leaderworkerset.md): they build on the Pod integration.
- [integration-argo-workflow](integration-argo-workflow.md): Argo Workflows run through this integration.
- [wait-for-pods-ready](wait-for-pods-ready.md)

[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^issue-14255]: [issue #14255](https://github.com/kubernetes-sigs/kueue/issues/14255)
[^pkg-controller-jobs-pod-pod_controller.go-start-354e]: [`pkg/controller/jobs/pod/pod_controller.go#L347-L356`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/jobs/pod/pod_controller.go#L347-L356)
[^pkg-podset-podset.go-permanent-354e]: [`pkg/podset/podset.go#L290-L305`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/podset/podset.go#L290-L305)
[^pr-21186]: [PR #21186](https://github.com/kubernetes-sigs/kueue/pull/21186)
[^issue-16517]: [issue #16517](https://github.com/kubernetes-sigs/kueue/issues/16517)
[^issue-16901]: [issue #16901](https://github.com/kubernetes-sigs/kueue/issues/16901)
[^pkg-controller-jobs-deployment-deployment_controller.go]: [`pkg/controller/jobs/deployment/deployment_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/deployment/deployment_controller.go)
[^pkg-controller-jobs-pod]: [`pkg/controller/jobs/pod`](https://github.com/kubernetes-sigs/kueue/tree/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/jobs/pod)
[^pkg-controller-jobs-pod-pod_controller.go]: [`pkg/controller/jobs/pod/pod_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pr-15641]: [PR #15641](https://github.com/kubernetes-sigs/kueue/pull/15641)
[^pr-15734]: [PR #15734](https://github.com/kubernetes-sigs/kueue/pull/15734)
[^pr-16033]: [PR #16033](https://github.com/kubernetes-sigs/kueue/pull/16033)
[^pr-16047]: [PR #16047](https://github.com/kubernetes-sigs/kueue/pull/16047)
[^pr-17053]: [PR #17053](https://github.com/kubernetes-sigs/kueue/pull/17053)
[^pr-17420]: [PR #17420](https://github.com/kubernetes-sigs/kueue/pull/17420)
[^pr-17738]: [PR #17738](https://github.com/kubernetes-sigs/kueue/pull/17738)
[^pkg-controller-jobs-pod-pod_webhook.go]: [`pkg/controller/jobs/pod/pod_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go]: [`pkg/controller/jobs/pod/pod_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_multikueue_adapter.go)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pr-17743]: [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743)
[^pkg-controller-jobs-pod-pod_controller.go-a3b8]: [`pkg/controller/jobs/pod/pod_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_controller.go#L530)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8]: [`pkg/controller/jobs/pod/pod_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L93)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_controller.go-0d9e]: [`pkg/controller/jobs/disaggregatedset/disaggregatedset_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_controller.go#L50)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go-0d9e]: [`pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L131)
[^pkg-features-kube_features.go-0d9e]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1348) (`FailureRecoveryPolicy`; `DisaggregatedSetIntegration` is at [L1693](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1693))
[^pkg-controller-jobframework-reconciler.go-0d9e]: [`FindAncestorJobManagedByKueue`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobframework/reconciler.go#L1177)
[^pkg-controller-jobs-deployment-deployment_controller.go-0d9e]: [`pkg/controller/jobs/deployment/deployment_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/deployment/deployment_controller.go#L42)
[^CHANGELOG-CHANGELOG-0.18.md-0d9e]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.18.md)
[^CHANGELOG-CHANGELOG-0.19.md-0d9e]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.20.md-0d9e]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.21.md-0d9e]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/CHANGELOG/CHANGELOG-0.21.md)
