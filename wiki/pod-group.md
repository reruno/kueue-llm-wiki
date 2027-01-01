---
type: Integration
title: "Pod groups"
description: "How the Pod integration admits a set of Pods as one Workload: the group labels and annotations, the group Workload on the ComposableJob path, finalizers, failed-Pod replacement and excess-Pod removal."
tags: [integrations]
sources:
  - id: pr-15154
    resource: https://github.com/kubernetes-sigs/kueue/pull/15154
  - id: CHANGELOG-CHANGELOG-0.18.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: issue-18154
    resource: https://github.com/kubernetes-sigs/kueue/issues/18154
  - id: pkg-controller-jobframework-reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go
  - id: pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go
  - id: pkg-controller-jobs-pod-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/constants/constants.go
  - id: pkg-controller-jobs-pod-event_handlers.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/event_handlers.go
  - id: pkg-controller-jobs-pod-pod_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_multikueue_adapter.go
  - id: pkg-controller-jobs-pod-pod_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go
  - id: pkg-controller-jobs-statefulset-statefulset_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/statefulset/statefulset_reconciler.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: pkg-util-pod-pod.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/pod/pod.go
  - id: pr-13014
    resource: https://github.com/kubernetes-sigs/kueue/pull/13014
  - id: pr-13945
    resource: https://github.com/kubernetes-sigs/kueue/pull/13945
  - id: pr-14578
    resource: https://github.com/kubernetes-sigs/kueue/pull/14578
  - id: pr-15628
    resource: https://github.com/kubernetes-sigs/kueue/pull/15628
  - id: pr-16156
    resource: https://github.com/kubernetes-sigs/kueue/pull/16156
  - id: pr-16358
    resource: https://github.com/kubernetes-sigs/kueue/pull/16358
  - id: pr-17123
    resource: https://github.com/kubernetes-sigs/kueue/pull/17123
  - id: pr-17124
    resource: https://github.com/kubernetes-sigs/kueue/pull/17124
  - id: pr-17454
    resource: https://github.com/kubernetes-sigs/kueue/pull/17454
  - id: pr-17501
    resource: https://github.com/kubernetes-sigs/kueue/pull/17501
  - id: pr-17505
    resource: https://github.com/kubernetes-sigs/kueue/pull/17505
  - id: pr-18195
    resource: https://github.com/kubernetes-sigs/kueue/pull/18195
  - id: pr-18266
    resource: https://github.com/kubernetes-sigs/kueue/pull/18266
  - id: pr-19266
    resource: https://github.com/kubernetes-sigs/kueue/pull/19266
  - id: pr-20076
    resource: https://github.com/kubernetes-sigs/kueue/pull/20076
  - id: pr-20077
    resource: https://github.com/kubernetes-sigs/kueue/pull/20077
  - id: pr-17743
    resource: https://github.com/kubernetes-sigs/kueue/pull/17743
  - id: issue-17485
    resource: https://github.com/kubernetes-sigs/kueue/issues/17485
  - id: pkg-controller-jobs-pod-pod_controller.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_controller.go#L530
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L111
  - id: pr-21038
    resource: https://github.com/kubernetes-sigs/kueue/pull/21038
  - id: pr-21039
    resource: https://github.com/kubernetes-sigs/kueue/pull/21039
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_pods.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_pods.go#L301
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_controller.go#L50
  - id: pkg-features-kube_features.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1693
  - id: pkg-controller-jobs-pod-pod_webhook.go-0d9e
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_webhook.go#L337
  - id: issue-14533
    resource: https://github.com/kubernetes-sigs/kueue/issues/14533
  - id: pkg-controller-jobs-pod-pod_controller.go-load-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_controller.go#L874-L905
  - id: pkg-controller-jobs-pod-pod_controller.go-sort-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_controller.go#L1299
  - id: pkg-controller-jobs-pod-pod_controller.go-verify-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_controller.go#L1051
  - id: pkg-controller-jobs-pod-pod_multikueue_adapter.go-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L65
  - id: pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L127
  - id: CHANGELOG-CHANGELOG-0.19.md-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.19.md
  - id: CHANGELOG-CHANGELOG-0.20.md-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.20.md
  - id: pr-15666
    resource: https://github.com/kubernetes-sigs/kueue/pull/15666
  - id: pr-17588
    resource: https://github.com/kubernetes-sigs/kueue/pull/17588
  - id: pr-18281
    resource: https://github.com/kubernetes-sigs/kueue/pull/18281
  - id: pr-18282
    resource: https://github.com/kubernetes-sigs/kueue/pull/18282
  - id: pr-21594
    resource: https://github.com/kubernetes-sigs/kueue/pull/21594
generated: { by: kueue-llm-wiki/claude, at: "2027-01-01T09:37:45Z" }
x-code-commit: "7baadf04d934f0f6dc6862cbd63ba953c5fb85da"
---

# Pod groups

A pod group is a set of Pods that Kueue admits, evicts and finishes as one Workload. The Pod integration in `pkg/controller/jobs/pod` handles both single Pods and pod groups. This page covers pod groups. [integration-plain-pod](integration-plain-pod.md) covers single Pods, the Pod webhook gate and MultiKueue for single Pods.

Four users make pod groups[^pkg-controller-jobs-pod-pod_controller.go]:

- A person who sets the group name and the total-count annotation on plain Pods.
- The [StatefulSet integration](integration-statefulset.md): one group for each StatefulSet.
- The [LeaderWorkerSet integration](integration-leaderworkerset.md): one group for each LWS replica (one leader and its workers).
- The DisaggregatedSet integration: one group for each slice. The `DisaggregatedSetIntegration` gate (Alpha, off) controls it. `setPodDefaults` sets the group name, the prebuilt Workload name, the total count and the role hash on each Pod[^pkg-controller-jobs-disaggregatedset-disaggregatedset_pods.go][^pkg-features-kube_features.go-0d9e].

A Deployment does not make a group. Each Deployment Pod gets its own single-Pod Workload.

## Code map

All links are at commit `272f3f31`.

| Item | Code |
| :--- | :--- |
| Package | `pkg/controller/jobs/pod` (framework name `pod`) |
| Feature gate of the integration | None. Enable `pod` in `integrations.frameworks`. The StatefulSet, LWS, Deployment and DisaggregatedSet integrations enable it implicitly (`ImplicitlyEnabledFrameworkNames`)[^pkg-controller-jobs-disaggregatedset-disaggregatedset_controller.go]. |
| Job type | [`Pod` struct](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L180) |
| Interfaces | `GenericJob`, `JobWithFinalize`, `JobWithSkip`, `ComposableJob`, `JobWithCustomWorkloadConditions`, `TopLevelJob`, `JobWithCustomQueueNameChange`, `JobWithCustomQueueNameChangePreparation` ([pod_controller.go:198](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L198)) |
| Framework contract | [`ComposableJob`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/interface.go#L192) |
| Constants | [`pkg/controller/jobs/pod/constants/constants.go:22`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/constants/constants.go#L22) |
| Group request key | [`reconcileRequestForPodGroup`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/event_handlers.go#L59) |
| Load the group | [`Load`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L828) |
| Build a new Workload | [`ConstructComposableWorkload`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1498) |
| Adopt an existing Workload | [`FindMatchingWorkloads`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1679) |
| Start (ungate) | [`Run`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L334) |
| Stop (delete Pods) | [`Stop`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L617) |
| Webhook | [`PodWebhook.Default`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go#L110) |

## Group metadata

The constants are in `pkg/controller/jobs/pod/constants`[^pkg-controller-jobs-pod-constants-constants.go]. The webhook validation is in `validatePodGroupMetadata` and `ValidateUpdate`[^pkg-controller-jobs-pod-pod_webhook.go].

| Key | Kind | Set by | Meaning |
| :--- | :--- | :--- | :--- |
| `kueue.x-k8s.io/pod-group-name` | label, or annotation | user, StatefulSet, LWS, DisaggregatedSet | The group identity and the Workload name. With `WorkloadIdentifierAnnotations` (Beta, on), Kueue reads the annotation first and then the label ([`GetPodGroupName`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/pod/pod.go#L219)). The value must be a valid object name. It is immutable after it is set. |
| `kueue.x-k8s.io/pod-group-total-count` | annotation | user, StatefulSet, LWS, DisaggregatedSet | The number of Pods in the group. It is necessary when the group name is set. It must be 1 or more. With `PodGroupValidateTotalCountAnnotation` (Beta, on), it must be at most 2147483647. All Pods that are not `Failed` must have the same value. |
| `kueue.x-k8s.io/role-hash` | annotation | user, webhook, StatefulSet, LWS, DisaggregatedSet | The name of the PodSet that the Pod belongs to. If the annotation is missing, the webhook writes a hash of the Pod scheduling shape. |
| `kueue.x-k8s.io/pod-group-fast-admission: "true"` | annotation | user, StatefulSet | Kueue builds the Workload before all Pods exist. |
| `kueue.x-k8s.io/pod-group-serving: "true"` | annotation | user, StatefulSet, LWS, DisaggregatedSet[^pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go] | A serving group. It never finishes and has no reclaimable Pods. Kueue does not move it to a new queue. Kueue removes the finalizers of terminated Pods on eviction. |
| `kueue.x-k8s.io/retriable-in-group: "false"` | annotation | user | The group finishes when no Pod is active. The webhook rejects a change from `"false"` back to retriable. |
| `kueue.x-k8s.io/pod-group-max-not-ready-count` | annotation | user | With `WaitForPodsReadyMaxNotReady` (Alpha, off), the group is `PodsReady` with this number of not-ready Pods. The lowest value in the group wins. A missing or bad value counts as 0. |
| `kueue.x-k8s.io/pod-group-pod-index-label` | annotation | user, StatefulSet | For TAS: the name of the label that holds the Pod index. The webhook copies the index to the `kueue.x-k8s.io/pod-group-pod-index` label. |
| `kueue.x-k8s.io/prebuilt-workload-name` | label, or annotation | user, StatefulSet, LWS, DisaggregatedSet | If it is set, it must be equal to the group name. |
| `kueue.x-k8s.io/pod-suspending-parent` | annotation | StatefulSet, LWS, Deployment, DisaggregatedSet webhooks | The parent manages the Pod. The Pod webhook gates the Pod but does not add the Kueue finalizer. |
| `kueue.x-k8s.io/is-group-workload: "true"` | Workload annotation | `NewGroupWorkload` | Marks a Workload that the pod group framework made. |

The role hash is the first 8 hex characters of a SHA-256 of the scheduling shape ([`GenerateRoleHash`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/pod/pod.go#L151)). The shape has the requests and ports of each container and init container, `nodeSelector`, `affinity`, `tolerations`, `runtimeClassName`, `priority`, `topologySpreadConstraints`, `overhead` and `resourceClaims`. Pod-level requests are in the shape only when they are set, so older hashes stay the same[^pkg-util-pod-pod.go]. The StatefulSet reconciler writes `main`. The LWS reconciler writes `leader` and `worker`, or `main` when the LWS has no leader template[^pkg-controller-jobs-statefulset-statefulset_reconciler.go][^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go].

## From a Pod event to the group reconcile

1. The Pod webhook gates each managed Pod. It adds the `kueue.x-k8s.io/admission` scheduling gate, the TAS gate when TAS is on, and the role hash. For a Pod without the `pod-suspending-parent` annotation, it also adds the `kueue.x-k8s.io/managed` label and the `kueue.x-k8s.io/managed` finalizer. For a Pod of a StatefulSet or an LWS, the parent reconciler adds the label later ([pod_webhook.go:180](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go#L180)).
2. `podEventHandler` maps each event of a group Pod to the request `{Name: <group name>, Namespace: "group/<namespace>"}`. A Workload event maps to the same request when the Workload has `is-group-workload`. When a foreign Workload with the group name is deleted, `queueReconcileForBlockedPodGroup` requeues the blocked group[^pkg-controller-jobs-pod-event_handlers.go].
3. `Load` sees the `group/` prefix, sets `isGroup`, and lists the Pods through the `PodGroupNameCacheKey` field index ([indexer.go:30](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/indexer.go#L30)). It checks the excess-Pod expectations before the list, so a new Pod cannot change the expectations after the list[^pkg-controller-jobs-pod-pod_controller.go].
4. `Load` returns `ShouldFinalize` when no Pod exists. With `FinalizeTerminatingPodGroups` (Beta, on), it also returns `ShouldFinalize` when all Pods are terminating and no Workload with the group name exists. A live Pod becomes the representative Pod `p.pod`.
5. A single-Pod request for a Pod that has a group name returns the unretryable `errStaleSinglePodRequest` ([pod_controller.go:100](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L100)).

The generic `JobReconciler` then uses the `ComposableJob` branch at each step: `loadJob`, `findMatchingWorkloads`, `constructWorkload`, `startJob` and `stopJob`[^pkg-controller-jobframework-reconciler.go].

```mermaid
flowchart TD
  ev["Pod or Workload event"] --> req["request: group name, group/namespace"]
  req --> load["Pod.Load lists the group Pods"]
  load -->|"no Pods, or all terminating and no Workload"| fin["finalize: remove the Pod finalizers"]
  load --> pre{"prebuilt Workload name?"}
  pre -->|yes| own["ensurePrebuiltWorkload and EnsureWorkloadOwnedByAllMembers"]
  pre -->|no| fm["Pod.FindMatchingWorkloads"]
  fm -->|"no match"| cw["Pod.ConstructComposableWorkload, then create"]
  fm -->|match| st{"Workload state"}
  own --> st
  st -->|"admitted, Pods gated"| run["Pod.Run: verify requests, ungate"]
  st -->|"evicted or deleted"| stop["Pod.Stop: delete Pods"]
```

## The group Workload

`ConstructComposableWorkload` builds a new Workload in these steps ([pod_controller.go:1498](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1498))[^pkg-controller-jobs-pod-pod_controller.go]:

1. With `FinalizeTerminatingPodGroups`, `dropTerminatingPods` removes the Pods that are deleting but still bound to a node.
2. `partitionPods` splits the Pods. A Pod is active if `IsPodRunnableOrSucceeded` is true: it is not `Failed`, and a deleting Pod has a node. A deleting, terminated Pod of a serving group is not active.
3. `finalizePods` removes the finalizer from the inactive and the dropped Pods.
4. `validatePodGroupMetadata` checks the total count and the Pod index label. Without fast admission, fewer active Pods than the total count give an `ErrWorkloadCompose` warning event and an unretryable error. All Pods must have the same queue name and the same total count.
5. If there are more active Pods than the total count, `removeExcessPods` deletes the extra Pods (see below).
6. `constructGroupPodSets` makes one PodSet for each role hash. The PodSet name is the role hash, the count is the number of active Pods with that hash, and the template is the spec of the first such Pod.
7. More than `MaxPodSets` (18) roles give the unretryable `errIncorrectGroupRoleCount`.
8. [`NewGroupWorkload`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1965) names the Workload after the group, or after the prebuilt Workload name. It adds `is-group-workload` and, with `AdmissionGatedBy`, the admission-gated-by annotation.
9. Each Pod becomes a **non-controller** owner reference of the Workload.
10. The values of `labelKeysToCopy` and of the copied annotations must be the same on all Pods. Else the build fails with a mismatch error.

**PodSet order.** With `PodGroupSchedulingShapeOrdering` (Beta, on), the PodSets are sorted by shape hash, then count, then name. Without it, they are sorted by name. When a Workload already exists, Kueue keeps its PodSet order (`reorderPodSets`).

**Fast admission.** `constructGroupPodSetsFast` takes the first runnable Pod and makes one PodSet with `count` equal to the total count. So a fast-admission group has one role[^pkg-controller-jobs-pod-pod_controller.go].

**Prebuilt Workloads.** The StatefulSet, LWS and DisaggregatedSet reconcilers create the group Workload themselves, with an owner reference to the parent. They set the prebuilt Workload name on the Pods. The generic reconciler then calls `EnsureWorkloadOwnedByAllMembers`, which adds each Pod as an owner[^pkg-controller-jobs-statefulset-statefulset_reconciler.go][^pkg-controller-jobframework-reconciler.go].

## Adoption of an existing Workload

`FindMatchingWorkloads` reads the Workload with the group name ([pod_controller.go:1679](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1679)):

1. If no Workload exists, it returns no match, and the reconciler builds a new one.
2. With `PodIntegrationValidateGroupOwner` (Beta, on), a Workload without `is-group-workload` is refused. Kueue emits a `WorkloadNameConflict` warning, removes the finalizers of inactive Pods, and returns `errNotPodGroupWorkload`. See [PodGroup Workload adoption is guarded by `is-group-workload`](#podgroup-workload-adoption-is-guarded-by-is-group-workload).
3. A different `maximumExecutionTimeSeconds` puts the Workload in the delete list.
4. For each PodSet (role), it counts the active and inactive Pods of the role. It marks the extra active Pods for removal and the replaced inactive Pods for finalization.
5. It builds the PodSets of the kept Pods in the Workload order. If they do not fit the Workload (`equivalentToWorkload`), the Workload goes to the delete list.
6. If earlier finalizer removals or deletions are not observed yet, it returns `errPendingOps`.
7. It adds the missing Pod owner references (`OwnerReferencesAdded` event), deletes the extra Pods and finalizes the replaced Pods.

## Failed Pods and replacement Pods

A `Failed` Pod is inactive. It keeps its finalizer until a replacement exists for its role. For each role, Kueue finalizes `min(inactive, inactive + active - count)` inactive Pods. `sortInactivePods` puts Pods with a finalizer first, then Pods that stopped later, then older Pods. Kueue finalizes the Pods at the end of that order. The code comment says that newer Pods are first, but the comparison puts older Pods first[^pkg-controller-jobs-pod-pod_controller.go-sort-7baa].

`absentPods` is `count - active` for each role. With fast admission, it is 1 for a role that has no active Pod. While `absentPods > 0`, `waitingForReplacementPodsCondition` sets `WaitingForReplacementPods=True` on the Workload. The reason is `PodsFailed`, or the eviction reason if the Workload is evicted. When no Pod is absent, the condition is `False` with reason `PodsReady` ([pod_controller.go:1889](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1889)).

A replacement Pod starts gated. The reconciler calls `startJob` again, and `Run` ungates the replacement with the PodSetInfo of the admission.

## Excess Pods

A group has excess Pods when it has more active Pods than the total count, or more active Pods of a role than the PodSet count. `sortActivePods` keeps Pods with a finalizer first, then ungated Pods, then older Pods. `removeExcessPods` removes the finalizer and deletes the Pods at the end of that order. It emits an `ExcessPodDeleted` event and reports the excess-Pod metric[^pkg-controller-jobs-pod-pod_controller.go].

The reconciler records the UIDs in the `finalizedPods` expectations store before it changes the Pods. The Pod event handler marks a UID as observed when the Pod has no finalizer or is deleted. Until all UIDs are observed, `FindMatchingWorkloads` returns `errPendingOps`, so Kueue does not remove more Pods on a stale cache[^pkg-controller-jobs-pod-event_handlers.go].

## Start: ungating the group

`startJob` calls `Run` for a composable job. With the `MultiKueue` gate on, `startJob` first calls `ShouldSkipLocalExecution`. If the Workload has a MultiKueue AdmissionCheck, the manager Pods stay gated ([reconciler.go:2152](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go#L2152))[^pkg-controller-jobframework-reconciler.go].

`Run` for a group does these steps ([pod_controller.go:334](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L334)):

1. With `PodIntegrationVerifyRoleRequests` (Beta, on), `validatePodsBeforeUngating` finds the gated Pods that request more than their PodSet. These Pods stay gated. See [Role-hash forgery: requests are verified before ungating](#role-hash-forgery-requests-are-verified-before-ungating).
2. For each other gated Pod, it finds the PodSetInfo whose name is the role hash. A role hash with no PodSetInfo returns `ErrInvalidPodsetInfo`.
3. `prepare` merges the node selector, tolerations, labels and annotations of the PodSetInfo into the Pod. It removes the `kueue.x-k8s.io/admission` gate. It removes the TAS gate when the PodSetInfo does not carry it.
4. It emits a `Started` event and records the gate-removal latency.

## Stop and finalizers

For a composable job, `stopJob` passes the reason `WorkloadEvictedDueTo<eviction reason>` on eviction. `Stop` then does these steps for each Pod ([pod_controller.go:617](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L617))[^pkg-controller-jobs-pod-pod_controller.go]:

1. If the Pod is already deleting, it removes the finalizer when `shouldFinalizeNow` is true. Then it goes to the next Pod.
2. It skips a gated or terminated Pod, unless the Workload is deleted.
3. It sets the Pod condition `TerminationTarget=True` with server-side apply, and deletes the Pod.
4. It removes the finalizer at once when `shouldFinalizeNow` is true.

`shouldFinalizeNow` is true for a group on Workload deletion. It is also true on the eviction of a **serving** group, after the Pod is terminated. A batch group keeps the finalizer on eviction, so a Pod that succeeds during the eviction still counts for "all Pods succeeded".

These paths remove the `kueue.x-k8s.io/managed` finalizer from group Pods:

| Path | When |
| :--- | :--- |
| `Finalize` | The reconciler finalizes the job. It removes the finalizer from all group Pods. |
| `ConstructComposableWorkload` | Inactive Pods, and terminating Pods with `FinalizeTerminatingPodGroups`. |
| `FindMatchingWorkloads` | Replaced inactive Pods, excess Pods, and inactive Pods of a refused group. |
| `Stop` | `shouldFinalizeNow` is true. |

`removePodFinalizers` patches with the resource version, so it cannot remove a finalizer that another client added later. It retries on a conflict ([pod_controller.go:1344](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L1344)).

## Status of the group

| Method | Group behaviour |
| :--- | :--- |
| `IsSuspended` | True if any Pod is gated or terminated. |
| `IsActive` | True if any Pod is active by `PodActivity`: a `Running` Pod that is not gated, before its deletion deadline. Since [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743), a gated Pod is never active[^pr-17743][^pkg-controller-jobs-pod-pod_controller.go-a3b8]. |
| `Finished` | A serving group never finishes. A batch group finishes when all Pods succeeded, or when no Pod is active and the group is unretriable. With `DeclareWorkloadFailureOnUnretriablePodGroups` (Beta, on), it succeeds only when all Pods succeeded. The message is `Pods succeeded: N/M.` |
| `PodsReady` | The number of not-ready Pods is at most the allowed number (0 by default). With `PodIntegrationCountSucceededPodsAsReady` (Beta, on), a `Succeeded` Pod of a batch group counts as ready. |
| `ReclaimablePods` | Batch groups only: the `Succeeded` Pods of each role. |

## Special cases

- **TAS.** `constructPodSet` adds a topology request with the Pod index label `kueue.x-k8s.io/pod-group-pod-index` ([pod_controller.go:967](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go#L967)). With `TASRejectInvalidPodIndexLabel` (Beta, on) and `TopologyAwareScheduling` on, the webhook rejects, on create, a Pod whose index label does not hold a valid index below the total count[^pkg-controller-jobs-pod-pod_webhook.go-0d9e].
- **MultiKueue.** `syncPodGroup` creates each remote Pod of the group. `DeleteRemoteObject` lists the local Pods of the group and deletes the remote Pod with the same name for each one[^pkg-controller-jobs-pod-pod_multikueue_adapter.go-7baa]. Since [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743) (fixes [issue #17485](https://github.com/kubernetes-sigs/kueue/issues/17485)), `ResetLocalStatus` lists all local Pods of the group (`listLocalPods`) and resets each one with `resetPodStatus`. It joins the errors of the Pods. The rules for one Pod are the same as for a single Pod (see [integration-plain-pod: MultiKueue](integration-plain-pod.md#multikueue))[^pr-17743][^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8]. Before the fix, the gated manager Pods kept the copied phase `Running` after an eviction on the worker. `PodActivity` counted them as active, so the evicted Workload kept its quota and was not requeued[^issue-17485]. Backports: PR #21038 (release-0.21) and PR #21039 (release-0.20)[^pr-21038][^pr-21039].
- **Elastic jobs.** The Pod integration does not use WorkloadSlices.
- **Queue change.** A serving group keeps its queue (`CustomQueueNameChange` and `PrepareQueueNameChange` do nothing).

## Feature gates

| Gate | State at `272f3f31` | Effect on groups |
| :--- | :--- | :--- |
| [`WorkloadIdentifierAnnotations`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1435) | Beta, on (0.18) | Group name and prebuilt name as annotations. |
| [`PodIntegrationValidateGroupOwner`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1576) | Beta, on (0.18) | Refuses foreign Workloads with the group name. |
| [`PodGroupSchedulingShapeOrdering`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1375) | Beta, on (0.20) | PodSet order by shape. |
| [`FinalizeTerminatingPodGroups`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1405) | Beta, on (0.20) | Terminating Pods do not make or shape a Workload. |
| [`PodIntegrationCountSucceededPodsAsReady`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1613) | Beta, on (0.20) | `Succeeded` Pods count as ready. |
| [`PodIntegrationVerifyRoleRequests`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1644) | Beta, on (0.21) | Oversized Pods stay gated. |
| [`DeclareWorkloadFailureOnUnretriablePodGroups`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1648) | Beta, on (0.21) | Unretriable groups with failed Pods finish as `Failed`. |
| [`PodGroupValidateTotalCountAnnotation`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1723) | Beta, on (0.21) | Total count at most 2147483647. |
| [`TASRejectInvalidPodIndexLabel`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1652) | Beta, on (0.21) | Rejects a bad Pod index label on create. |
| [`WaitForPodsReadyMaxNotReady`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1624) | Alpha, off (0.20) | Reads `pod-group-max-not-ready-count`. |
| [`FastQuotaReleaseInPodIntegration`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1402) | Alpha, off (0.17) | A terminating Pod is inactive at once. |

The gate states come from `pkg/features/kube_features.go`.[^pkg-features-kube_features.go]

## PodGroup Workload adoption is guarded by `is-group-workload`

**This was an exploitable quota-bypass.** [PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960) (re-landing #13014 plus the gap it missed; cherry-picks [PR #14617](https://github.com/kubernetes-sigs/kueue/pull/14617), [PR #14630](https://github.com/kubernetes-sigs/kueue/pull/14630)) closes it.

**The bug.** A Pod carrying `kueue.x-k8s.io/pod-group-name: <victim-workload-name>` could make Kueue finish an *unrelated* Workload:

1. `(*Pod).Load` returns `shouldFinalize = !p.isFound`, which is true whenever a reconcile of `{Name: <groupName>, Namespace: "group/<ns>"}` finds **zero** Pods with that group name. `key` is left as `{groupName, ns}`.
2. `JobReconciler.ReconcileGenericJob` calls `r.finalize` **before** the namespace-selector check, before `FindAncestorJobManagedByKueue`, before the queue-name check, and before `ensureOneWorkload`. `(*Pod).Skip` does not help — its first branch requires `p.isFound`.
3. `finalizeWorkloads` → `getWorkloads` → `ListChildWorkloads`, which resolved the Workload **by name alone**.
4. `FinalizeOrphanedWorkload` then marks the victim's Workload `Finished` with reason `OwnerNotFound` and strips the `kueue.x-k8s.io/resource-in-use` finalizer.

It never *deletes* the victim — the damage is Finish + de-finalize. The victim's quota is released from the cache while its real Pods keep running, and the victim's own Job reconciler then sees `IsFinished`, emits `FinishedWorkload`, and drops the Job finalizer, so the Job runs completely untracked. `controllerutil.HasControllerReference(wl)` makes it *worse* for a real victim: a Workload owned by a `batch/Job` has a controller reference, so `canFinish` is true and it gets Finished; a genuine pod-group Workload only has non-controller owner references and merely loses its finalizer.

**Reachability.** A *managed* attacker Pod cannot get there (it carries `podconstants.PodFinalizer`, so deleting it leaves it `Terminating`, `p.isFound` stays true, and the group wedges on `errNotPodGroupWorkload`). The reachable variants are Pods that never received the finalizer:

- a Pod with **no queue name**, with `manageJobsWithoutQueueName=false` and no default LocalQueue — the webhook adds no gate, no finalizer and no managed label, yet the Pod still carries the group-name label and `podEventHandler.Delete` enqueues `{groupName, "group/<ns>"}` unconditionally. **Creating and deleting one throwaway Pod is enough** — no queue, no quota reservation, no admission required;
- Pods with `SuspendedByParentAnnotation` (`suspendByParent` gates the Pod but deliberately skips `AddFinalizer`);
- namespace/pod-selector-excluded Pods, and Pods created while the webhook was down.

**The fix (as first landed; the marker exemption was later removed, see the follow-up below).** `ListChildWorkloads` refuses a Workload that **lacks the `kueue.x-k8s.io/is-group-workload` marker *and* carries a controller reference**. `NewGroupWorkload` always stamps the marker, and a pod group only ever adds *non-controller* owner references, so a controller reference means the Workload belongs to someone else.

Two design points worth remembering:

- It returns an **empty list**, not an error and not an event. `ListChildWorkloads` has exactly one caller chain (`getWorkloads` → `finalizeWorkloads`), so no caller can be driven into creating a duplicate Workload; an error would propagate through `finalize` and requeue the doomed request forever while short-circuiting `finalizeJob`; and an event is impossible because `p.pod` is the zero Pod when no Pods exist. The user-visible `WorkloadNameConflict` warning still fires on the `FindMatchingWorkloads` path, where a real Pod exists.
- The predicate needs **both** conditions. Checking only the marker would regress user-supplied **prebuilt pod-group Workloads**: the prebuilt branch bypasses `FindMatchingWorkloads`, and `isOrphanedWorkload` returns false while owner refs exist, so `finalizeWorkloads` is the only thing that removes their `resource-in-use` finalizer — they would leak it forever.

See [security-code-patterns](security-code-patterns.md): a client-supplied string used as a cross-object primary key is the pattern.

**Follow-up: the marker no longer exempts a foreign controller owner (pr-19266, fixes issue-15463).** The `is-group-workload` annotation can be set by whoever creates a Workload, so it is not proof of ownership. A same-named Workload carrying the annotation *and* a controller reference to another object still had its `resource-in-use` finalizer removed (and its quota released) when an emptied pod group of that name was finalized. `Pod.ListChildWorkloads` now drops the annotation exemption: **any controller-referenced Workload is treated as not owned by the pod group**, because a pod group only adds non-controller owner references (`EnsureWorkloadOwnedByAllMembers`), prebuilt Workloads included. `ComposableJob.ListChildWorkloads` is now documented as returning only Workloads the job owns, so an empty result does not mean no Workload with that name exists. Unchanged: `FindMatchingWorkloads` still adopts any Workload with the annotation, controller reference or not; `FinalizeTerminatingPodGroups` reads the Workload by name in `Load` and so still keeps the group from being finalized. Gate: `PodIntegrationValidateGroupOwner` (Beta, default on); with it off, the foreign Workload is finalized as before. Backported to release-0.21 (pr-20076) and release-0.20 (pr-20077)[^pr-19266][^pr-20076][^pr-20077].

### How the fix got there: merge, revert, re-land

The fix landed twice on `main`. Knowing why the first attempt was reverted explains why the shipped predicate has two conditions.

1. **[PR #13014](https://github.com/kubernetes-sigs/kueue/pull/13014)** (merged 2026-08-05) guarded only the **adoption** path. Inside `FindMatchingWorkloads`, a Workload found by group name without the `is-group-workload` marker was refused. Kueue emitted a `WorkloadNameConflict` Warning, returned an unretryable error, and kept the foreign Workload out of the to-delete set. The gate was described as `RefuseForeignPodGroupWorkloadAdoption` and merged as `PodIntegrationValidateGroupOwner`[^pr-13014][^pr-13945].
2. **[PR #13945](https://github.com/kubernetes-sigs/kueue/pull/13945)** reverted it two days later. The **finalization** path still resolved by name alone: `(*Pod).ListChildWorkloads` → `JobReconciler.getWorkloads` → `finalizeWorkloads` → `workload.FinalizeOrphanedWorkload`. That path could still strip the finalizer from a victim Workload and finish it. The release-0.18 cherry-pick (#13882) was closed. The gate had never been released, so removing it withdrew nothing[^pr-13945].
3. **[PR #13960](https://github.com/kubernetes-sigs/kueue/pull/13960)** re-landed a fix that covers both paths (described above). At the snapshot, `PodIntegrationValidateGroupOwner` is **Beta and on by default**, with its versioned spec at 0.18[^pkg-features-kube_features.go]. It shipped in **v0.20.0, v0.19.2 and v0.18.6**[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md].

A second attack, forging the role hash, was split out of #13014 into #13382. See [Role-hash forgery: requests are verified before ungating](#role-hash-forgery-requests-are-verified-before-ungating).

## Finalizer removal on eviction (serving pod groups)

`Stop()` used to call `Finalize()` unconditionally only for `StopReasonWorkloadDeleted`. For every other stop reason — a `waitForPodsReady.recoveryTimeout` eviction, a `spec.active` toggle, scheduler preemption — removal of the `kueue.x-k8s.io/managed` finalizer was left to a later `FindMatchingWorkloads` pass, which had two independent gaps for **serving** groups ([issue #13830](https://github.com/kubernetes-sigs/kueue/issues/13830), fixed by [PR #14632](https://github.com/kubernetes-sigs/kueue/pull/14632); cherry-picks [PR #14793](https://github.com/kubernetes-sigs/kueue/pull/14793), [PR #14795](https://github.com/kubernetes-sigs/kueue/pull/14795)):

- `isPodRunnableOrSucceeded` counted a Pod as still "active" as long as it kept its `NodeName`, even after it had actually terminated and was stuck mid-deletion. A correctly-gated **replacement** Pod for the same role could then be picked as "excess" and deleted instead of the stuck one, driving the owning controller (e.g. a Deployment) into a create/delete thrash loop.
- `finalizeablePodsCount` only cleared an inactive Pod's finalizer once a replacement already existed for its role. For a StatefulSet-owned Pod the API server refuses to create a replacement with the same ordinal name while the old object still exists in etcd — and it exists precisely because of the finalizer only this formula could remove. **Circular deadlock**, previously resolvable only by manually stripping the finalizer.

`Stop()` now removes the finalizer as soon as an evicted Pod has actually terminated. Both changes are gated on `isServing()`: **batch (non-serving) groups keep the old behaviour on purpose**, because a Pod that finishes mid-eviction must stay listed so the group can still be declared finished (`Pods succeeded: N/N`) once every member has concluded.

## `role-hash` determines the PodSet name

`getRoleHash` returns the `kueue.x-k8s.io/role-hash` annotation verbatim when the client already set it, and that value becomes the PodSet name. Two consequences:

- It fed the scheduling-equivalence hash, so a client stamping a unique role hash per Workload got one equivalence class per Workload — fixed by excluding the PodSet name from the hash (see [scheduler-internals: Scheduling-equivalence hash: what it does and does not include](scheduler-internals.md#scheduling-equivalence-hash-what-it-does-and-does-not-include), [PR #14784](https://github.com/kubernetes-sigs/kueue/pull/14784)).
- Because the client controls it, it used to control **PodSet order** as well, which changed flavor assignment and the representative mode ([issue #14802](https://github.com/kubernetes-sigs/kueue/issues/14802)). **Correction (2026-10-21)**: this page listed issue-14802 as open. It was fixed by #14809, described in the next section[^pr-16358][^CHANGELOG-CHANGELOG-0.20.md].
- It is the PodSet a Pod is **charged against**. Kueue now checks a Pod against that PodSet before ungating it. See the role-hash forgery section below.

## PodSet order comes from scheduling shape, not role-hash (`PodGroupSchedulingShapeOrdering`)

#14809 (fixes [issue #14802](https://github.com/kubernetes-sigs/kueue/issues/14802)) sorts a pod group's PodSets by a hash derived from their scheduling shape instead of by the client-supplied role-hash name. The sort key at the snapshot is: shape hash, then PodSet `count`, then PodSet name[^pkg-controller-jobs-pod-pod_controller.go]. The count tie-breaker has its own unit coverage (pr-16385, backport pr-16975). When a Workload already has a PodSet order (`referenceOrder`), reconciliation keeps that order, so existing Workloads are not reshuffled.

- Gate `PodGroupSchedulingShapeOrdering`: **Beta, on by default in v0.20.0**. The backports are **Alpha and off by default**: v0.19.7 ([PR #16358](https://github.com/kubernetes-sigs/kueue/pull/16358)) and v0.18.11 ([PR #16365](https://github.com/kubernetes-sigs/kueue/pull/16365))[^pr-16358][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^CHANGELOG-CHANGELOG-0.18.md].
- Effect: flavor assignment for a pod group is deterministic whatever role-hash values clients choose.

## Role-hash forgery: requests are verified before ungating

**This was the second pod-group quota bypass.** `getRoleHash` trusts a client-supplied `kueue.x-k8s.io/role-hash`. A tenant could copy a cheap role's hash onto an oversized Pod and run it under that role's reservation, within the role's count. #13382 (merged 2026-10-12) closes this[^pr-17124][^pkg-controller-jobs-pod-pod_controller.go].

**Design: check once, where quota starts being used.** The annotation is treated as a PodSet *name*, not a credential. The webhook does not rewrite it, and the Workload is built exactly as before. The check runs only in `Pod.Run()`, the single place where the `kueue.x-k8s.io/admission` gate is removed (through `prepare()`). Replacement Pods that join an admitted group also pass through `startJob` → `Run`, so they are checked too.

- `validatePodsBeforeUngating` takes each **still-gated** Pod and looks up the PodSet its role hash names. It compares the Pod's requests with that PodSet's **effective** spec. The effective spec comes from `workload.ResolveAdjustmentInputs` + `workload.EffectivePodSpecs`, which apply LimitRange defaults, default requests from limits, and add RuntimeClass overhead. There is one difference from the quota view. If the PodSet template has an `overhead`, the check uses that value and not a larger RuntimeClass overhead. If the template has no `overhead`, a RuntimeClass update can keep a valid Pod gated[^pr-17588][^pkg-controller-jobs-pod-pod_controller.go-verify-7baa]. The comparison covers **requests only** (`resources.NewRequestsFromPodSpec`). Full template equivalence was rejected because drift in image, env or tolerations would block ungating without affecting quota.
- A Pod that exceeds its PodSet stays **gated** and gets a Warning event `PodExceedsRoleRequests` ("Pod %q requests more %s than podset %q reserves"). The rest of the group is ungated as usual. This is not an error: the Workload stays admitted and running peers are left alone, so a Pod that anyone can create in the namespace cannot fail someone else's group. The cost: the group cannot become `PodsReady` until the oversized Pod is replaced by one that fits. With [wait-for-pods-ready](wait-for-pods-ready.md), the Workload is evicted and requeued, up to the requeue limit.
- A role hash that names no PodSet returns the permanent `podset.ErrInvalidPodsetInfo`. This check moved into the pre-pass; its behaviour did not change.
- Adjustment inputs are resolved only when the gate is on **and** the group has a gated Pod.
- Not covered: Pods that never carried Kueue's gate, for example Pods in an excluded namespace, Pods whose gate another plugin stripped, or Pods created while the webhook was down.
- Gate **`PodIntegrationVerifyRoleRequests`**: **Beta, on by default** on `main`, versioned 0.21. The backports to release-0.20 ([PR #17123](https://github.com/kubernetes-sigs/kueue/pull/17123)) and release-0.19 ([PR #17124](https://github.com/kubernetes-sigs/kueue/pull/17124)) ship it **Alpha and off by default**. The 0.19 backport uses `workload.AdjustResources` on a copy, because `EffectivePodSpecs` does not exist on that branch. The backports shipped in **v0.20.2** (#17123) and **v0.19.9** (#17124), with the gate Alpha and off[^pr-17123][^pr-17124][^pkg-features-kube_features.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].
- **Action required** (release note): if a trusted controller sets `role-hash` itself, for example to a stable per-group value so replacement Pods keep matching immutable PodSet names, check that its Pods never request more than the PodSet built from the group's first Pod of that role. Larger Pods now stay gated[^pr-17124].

Validation of owner-reference UIDs in `FindAncestorJobManagedByKueue`, raised in the same review, was moved to a separate PR (#13802) and is not part of this check.

## All-terminating groups are finalized, not re-adopted

Production incident: a pod stuck `Terminating` (kubelet-stuck teardown) whose Workload the platform had deleted regained a Workload on the next controller restart. The rebuild used the admission-mutated spec (TAS `kubernetes.io/hostname` pin), was permanently `NoFit`, and as an inadmissible head consumed ~78% of scheduling cycles of its ClusterQueue for ~16 h.

`Pod.Load` now treats a group whose **every member is terminating**, once **no Workload with the group name remains**, like a terminating job: it returns `ShouldFinalize`, so the framework removes the pods' remaining Kueue finalizers instead of creating a Workload. Design points[^pr-15154]:

- The gate keys on "no Workload remains", not on pod finalizers: finalizer removal tied to Workload deletion (`Stop` with `StopReasonWorkloadDeleted`) only runs while the Workload is observable mid-deletion.
- While a Workload with the group name exists nothing changes, so eviction/quota-release bookkeeping is still observed. `Load` reads the Workload by name only. A foreign Workload with that name also blocks the finalization, and `PodIntegrationValidateGroupOwner` does not change this[^pkg-controller-jobs-pod-pod_controller.go-load-7baa].
- It runs before pod-set composition, so it also covers fast-admission groups; the `ErrWorkloadCompose` warning event is no longer emitted for all-terminating groups.
- The removal of the reconcile-request key rewrite (`key.Name = p.pod.Name`) is an independent, ungated fix.
- The finalization is behind the gate **`FinalizeTerminatingPodGroups`**: **Beta, on by default since v0.20.0** on `main` and release-0.20; on release-0.19 and release-0.18 it is Alpha and off[^pr-15666]. With the gate off, `Load` returns the legacy result and a Workload is re-created[^pr-15628][^pr-17505][^pkg-features-kube_features.go] (backports [PR #15554](https://github.com/kubernetes-sigs/kueue/pull/15554), [PR #15555](https://github.com/kubernetes-sigs/kueue/pull/15555), [PR #15665](https://github.com/kubernetes-sigs/kueue/pull/15665), [PR #15666](https://github.com/kubernetes-sigs/kueue/pull/15666)). **Correction (2026-10-21)**: this page called the gate Alpha and off by default. That is true only for release-0.19 and release-0.18. Open question: whether finalization should also require the `pod-group-total-count` to be met.

### Mixed groups: terminating Pods do not shape a new Workload

#15154 acted only when **every** group Pod was terminating. A mixed group had the same problem. Say a group's Workload is deleted and replacement Pods arrive while the old Pods are still in their grace period. A Pod that is being deleted but is still bound to a node counts as runnable, so it could be picked as the PodSet template. Its spec carries the earlier admission (`nodeName`, flavor node labels, TAS hostname `nodeSelector`), so the new Workload fit only that node. A multi-node gang was never admitted and blocked the head of its ClusterQueue. If the old Pod still had Kueue's finalizer, the excess-Pod trim also kept it and deleted the gated replacement as `ExcessPodDeleted`[^pr-17454].

[PR #17454](https://github.com/kubernetes-sigs/kueue/pull/17454) extends `FinalizeTerminatingPodGroups` to this case[^pr-17454][^pkg-controller-jobs-pod-pod_controller.go]:

- When Kueue builds a **new** group Workload (`ConstructComposableWorkload`), `dropTerminatingPods` removes the Pods that have a non-zero `deletionTimestamp` and are still bound to a node. Kueue strips their finalizer. They do not count toward the group size, shape the PodSets, own the Workload, or receive its events. The check is for a set `deletionTimestamp`, not a comparison with now, because the bug happens inside the grace period.
- If fewer live Pods remain than the group's total count, Kueue waits for more replacements.
- `FindMatchingWorkloads` still counts terminating bound Pods, because they still hold node resources.
- An all-terminating group whose old Workload is still being deleted is now finalized, as #15154 intended, instead of getting a new Workload.
- **Not gated:** Kueue used to wait for excess Pods without a Kueue finalizer to disappear before ungating admitted replacements. It no longer waits. That wait could happen with the gate off too.

Releases: `main` and release-0.20 ([PR #17501](https://github.com/kubernetes-sigs/kueue/pull/17501)) have it on by default. On release-0.19 ([PR #17505](https://github.com/kubernetes-sigs/kueue/pull/17505)) the gated part works only if you enable the Alpha gate. All three merged 2026-10-20. The fix shipped in **v0.20.3** and **v0.19.10**[^CHANGELOG-CHANGELOG-0.20.md-7baa][^CHANGELOG-CHANGELOG-0.19.md-7baa]. The v0.19.10 release note says that the gate is Beta and on, but the release-0.19 PR says that it is Alpha and off[^pr-17501][^pr-17505].

## Empty PodGroups of StatefulSet / LeaderWorkerSet

When the last member Pod of a StatefulSet/LWS-backed PodGroup is gone, `Pod.Load()` reports an empty composable job (`jobFound=false`) and finalization ran before the normal eviction branch, so a Workload evicted by `PodsReadyTimeout` kept its admission and quota, or was finished as an orphan while the owner was still live. The empty-PodGroup path now reads the owner through the `IntegrationManager` and checks UID and deletion state; for an unfinished Workload with a live, Kueue-managed non-Pod owner it retains the Workload and finalizer and completes eviction via the same admission-clearing helper as the normal inactive-job path (which re-checks eviction and quota-reservation state inside the status patch). Deleted, terminating or UID-mismatched owners still let the Workload be finished[^pr-14578] (backports [PR #16127](https://github.com/kubernetes-sigs/kueue/pull/16127), [PR #16128](https://github.com/kubernetes-sigs/kueue/pull/16128)). Scale-to-zero of a StatefulSet with active Pods releasing quota early ([issue #16043](https://github.com/kubernetes-sigs/kueue/issues/16043)) is now fixed by [PR #16044](https://github.com/kubernetes-sigs/kueue/pull/16044), which reuses this page's Pod activity rule; see [integration-statefulset: Scale-to-zero keeps quota while owned Pods are active](integration-statefulset.md#scale-to-zero-keeps-quota-while-owned-pods-are-active). **Correction (2026-10-21)**: this section listed issue-16043 as open. The deletion-grace double count ([issue #16075](https://github.com/kubernetes-sigs/kueue/issues/16075)) is also fixed; see the next section.

## PodGroup activity at the Pod deletion deadline

`Pod.IsActive()` decides whether a group still holds quota. Only `Running` Pods count. A Running Pod with a `deletionTimestamp` used to stay active until `deletionTimestamp + deletionGracePeriodSeconds`. But for graceful deletion the API server already sets `deletionTimestamp` to the *end* of the grace period, so a Pod stuck Running past its deadline (for example on a lost node) kept the group's quota for one extra grace period (#16076, fixes [issue #16075](https://github.com/kubernetes-sigs/kueue/issues/16075); source: pr-17087.md).

Rules at the snapshot[^pkg-controller-jobs-pod-pod_controller.go]:

- A Running, terminating Pod **with** a recorded `deletionGracePeriodSeconds` is inactive once `now` is after `deletionTimestamp`. At exactly the timestamp it still counts as active.
- A terminating Pod **without** a recorded grace period still counts as active, as before.
- With `FastQuotaReleaseInPodIntegration` (Alpha, off) any terminating Pod is inactive at once.
- For pod groups, the new decision applies at the **next reconcile** after the deadline. No reconcile is scheduled at the deadline itself. The StatefulSet reconciler does schedule one recheck just after the deadline (see [integration-statefulset](integration-statefulset.md)).

Main merged 2026-10-12. Shipped in **v0.20.2** ([PR #17077](https://github.com/kubernetes-sigs/kueue/pull/17077)) and **v0.19.9** ([PR #17087](https://github.com/kubernetes-sigs/kueue/pull/17087))[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md]. The check now lives in `PodActivity(pod, now)`, which returns whether the Pod is active and, for a terminating Pod with a recorded grace period, how long until its deadline. `Pod.IsActive()` and the StatefulSet scale-to-zero path both use it (#16044). **Correction (2026-10-21)**: the "Empty PodGroups" section above listed [issue #16075](https://github.com/kubernetes-sigs/kueue/issues/16075) as open.

## Stale single-pod reconcile requests for pods that joined a group are dropped (pr-18266)

StatefulSet and LeaderWorkerSet Pods are created without `kueue.x-k8s.io/pod-group-name`; the Pod create event queues a single-pod request, and shortly after the parent's reconciler sets the group name, whose update event queues a group request. When the pod controller reached the stale single-pod request, `Load` returned a retryable error (`got a single pod reconcile request for a pod group`), so controller-runtime requeued it with backoff until the Pod was deleted. The error is now unretryable and the stale request is dropped[^pr-18266].

## `DeclareWorkloadFailureOnUnretriablePodGroups` (pr-16156, pr-18195)

A Pod group that ends because a Pod has `kueue.x-k8s.io/retriable-in-group: "false"` and no Pods are running used to be reported by `Pod.Finished()` as `success=true` even if Pods failed, so the Workload finished with reason `Succeeded` and a message like `Pods succeeded: 0/2.`. #16156 reports the group as successful only if all Pods succeeded; otherwise the Workload finishes with reason `Failed`. #18195 put the behaviour behind the `DeclareWorkloadFailureOnUnretriablePodGroups` feature gate, enabled by default on main, so that released branches can have it with the gate off; the maintainers decided not to backport the ungated change[^pr-16156][^pr-18195][^issue-18154]. The backports shipped in **v0.20.5** (#18282) and **v0.19.12** (#18281), with the gate off by default[^pr-18282][^pr-18281][^CHANGELOG-CHANGELOG-0.20.md-7baa][^CHANGELOG-CHANGELOG-0.19.md-7baa].

## Known limitation: the job identity of a group is one member Pod (issue-14533)

For a group reconcile request, `(*Pod).Load` lists the Pods of the group through the group-name index and selects one Pod as `p.pod`. With `FinalizeTerminatingPodGroups` (Beta, on), it is the first Pod in the list that is not terminating. If all Pods are terminating, or if the gate is off, it is the first item of the list. The list is not sorted.[^pkg-controller-jobs-pod-pod_controller.go-load-7baa] `(*Pod).Object()` returns that Pod, so `Object().GetUID()` is the UID of one member, not of the group. Two reads of the same group can thus give two different UIDs. `Stop` deletes Pods of the group, so a read after a stop can pick a different member than a read before it. Code that uses `Object().GetUID()` to tell "the same job" from "a job deleted and created again with the same name" can therefore treat a group that lost a member as a different job.[^issue-14533] PR #21594 replaces PR #14728, which was closed without a merge. It proposes to select the oldest Pod, in any list order. It does not propose a group identity that survives member changes.[^pr-21594]

## Related pages

- [integration-plain-pod](integration-plain-pod.md): single Pods, the webhook gate, MultiKueue for single Pods.
- [integration-statefulset](integration-statefulset.md): one serving, fast-admission group for each StatefulSet.
- [integration-leaderworkerset](integration-leaderworkerset.md): one serving group for each LWS replica.
- [gang-scheduling](gang-scheduling.md): pod groups are the gang unit for plain Pods.
- [job-framework-interface](job-framework-interface.md): the `ComposableJob` interface.
- [wait-for-pods-ready](wait-for-pods-ready.md)
- [topology-aware-scheduling](topology-aware-scheduling.md)
- [multikueue](multikueue.md)
- [security-code-patterns](security-code-patterns.md): a client-supplied name used as an object key.

[^CHANGELOG-CHANGELOG-0.18.md]: [`CHANGELOG/CHANGELOG-0.18.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.18.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^issue-18154]: [issue #18154](https://github.com/kubernetes-sigs/kueue/issues/18154)
[^pkg-controller-jobframework-reconciler.go]: [`pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobframework/reconciler.go)
[^pkg-controller-jobs-leaderworkerset-leaderworkerset_reconciler.go]: [`pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/leaderworkerset/leaderworkerset_reconciler.go)
[^pkg-controller-jobs-pod-constants-constants.go]: [`pkg/controller/jobs/pod/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/constants/constants.go)
[^pkg-controller-jobs-pod-event_handlers.go]: [`pkg/controller/jobs/pod/event_handlers.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/event_handlers.go)
[^pkg-controller-jobs-pod-pod_controller.go]: [`pkg/controller/jobs/pod/pod_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_controller.go)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go]: [`pkg/controller/jobs/pod/pod_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_multikueue_adapter.go)
[^pkg-controller-jobs-pod-pod_webhook.go]: [`pkg/controller/jobs/pod/pod_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/pod/pod_webhook.go)
[^pkg-controller-jobs-statefulset-statefulset_reconciler.go]: [`pkg/controller/jobs/statefulset/statefulset_reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/jobs/statefulset/statefulset_reconciler.go)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go)
[^pkg-util-pod-pod.go]: [`pkg/util/pod/pod.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/util/pod/pod.go)
[^pr-13014]: [PR #13014](https://github.com/kubernetes-sigs/kueue/pull/13014)
[^pr-13945]: [PR #13945](https://github.com/kubernetes-sigs/kueue/pull/13945)
[^pr-14578]: [PR #14578](https://github.com/kubernetes-sigs/kueue/pull/14578)
[^pr-15628]: [PR #15628](https://github.com/kubernetes-sigs/kueue/pull/15628)
[^pr-16156]: [PR #16156](https://github.com/kubernetes-sigs/kueue/pull/16156)
[^pr-16358]: [PR #16358](https://github.com/kubernetes-sigs/kueue/pull/16358)
[^pr-17123]: [PR #17123](https://github.com/kubernetes-sigs/kueue/pull/17123)
[^pr-17124]: [PR #17124](https://github.com/kubernetes-sigs/kueue/pull/17124)
[^pr-17454]: [PR #17454](https://github.com/kubernetes-sigs/kueue/pull/17454)
[^pr-17501]: [PR #17501](https://github.com/kubernetes-sigs/kueue/pull/17501)
[^pr-17505]: [PR #17505](https://github.com/kubernetes-sigs/kueue/pull/17505)
[^pr-18195]: [PR #18195](https://github.com/kubernetes-sigs/kueue/pull/18195)
[^pr-18266]: [PR #18266](https://github.com/kubernetes-sigs/kueue/pull/18266)
[^pr-19266]: [PR #19266](https://github.com/kubernetes-sigs/kueue/pull/19266)
[^pr-20076]: [PR #20076](https://github.com/kubernetes-sigs/kueue/pull/20076)
[^pr-20077]: [PR #20077](https://github.com/kubernetes-sigs/kueue/pull/20077)
[^pr-15154]: [PR #15154](https://github.com/kubernetes-sigs/kueue/pull/15154)
[^pr-17743]: [PR #17743](https://github.com/kubernetes-sigs/kueue/pull/17743)
[^issue-17485]: [Issue #17485](https://github.com/kubernetes-sigs/kueue/issues/17485)
[^pkg-controller-jobs-pod-pod_controller.go-a3b8]: [`pkg/controller/jobs/pod/pod_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_controller.go#L530)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go-a3b8]: [`pkg/controller/jobs/pod/pod_multikueue_adapter.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L111)
[^pr-21038]: [PR #21038](https://github.com/kubernetes-sigs/kueue/pull/21038)
[^pr-21039]: [PR #21039](https://github.com/kubernetes-sigs/kueue/pull/21039)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_pods.go]: [`pkg/controller/jobs/disaggregatedset/disaggregatedset_pods.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_pods.go#L301)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_controller.go]: [`pkg/controller/jobs/disaggregatedset/disaggregatedset_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/disaggregatedset/disaggregatedset_controller.go#L50)
[^pkg-features-kube_features.go-0d9e]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/features/kube_features.go#L1693)
[^pkg-controller-jobs-pod-pod_webhook.go-0d9e]: [`pkg/controller/jobs/pod/pod_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/controller/jobs/pod/pod_webhook.go#L337)
[^issue-14533]: [Issue #14533](https://github.com/kubernetes-sigs/kueue/issues/14533)
[^pkg-controller-jobs-pod-pod_controller.go-load-7baa]: [`pkg/controller/jobs/pod/pod_controller.go#L874-L905`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_controller.go#L874-L905)
[^pkg-controller-jobs-pod-pod_controller.go-sort-7baa]: [`sortInactivePods`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_controller.go#L1299)
[^pkg-controller-jobs-pod-pod_controller.go-verify-7baa]: [`validatePodsBeforeUngating`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_controller.go#L1051)
[^pkg-controller-jobs-pod-pod_multikueue_adapter.go-7baa]: [`DeleteRemoteObject`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/pod/pod_multikueue_adapter.go#L65)
[^pkg-controller-jobs-disaggregatedset-disaggregatedset_webhook.go]: [`stampPodTemplate`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobs/disaggregatedset/disaggregatedset_webhook.go#L127)
[^CHANGELOG-CHANGELOG-0.19.md-7baa]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.19.md)
[^CHANGELOG-CHANGELOG-0.20.md-7baa]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/CHANGELOG/CHANGELOG-0.20.md)
[^pr-15666]: [PR #15666](https://github.com/kubernetes-sigs/kueue/pull/15666)
[^pr-17588]: [PR #17588](https://github.com/kubernetes-sigs/kueue/pull/17588)
[^pr-18281]: [PR #18281](https://github.com/kubernetes-sigs/kueue/pull/18281)
[^pr-18282]: [PR #18282](https://github.com/kubernetes-sigs/kueue/pull/18282)
[^pr-21594]: [PR #21594](https://github.com/kubernetes-sigs/kueue/pull/21594)
