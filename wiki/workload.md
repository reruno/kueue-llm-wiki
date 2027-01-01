---
type: API Object
title: Workload
description: "A Workload is the namespaced Kueue object that represents one job for quota and admission: it holds the PodSets, the queue name, the priority, the admission result and the conditions, and the job usually owns it through an ownerReference."
tags: [core-api-objects]
sources:
  - id: kueue-github
    resource: https://github.com/kubernetes-sigs/kueue/issues
    title: Issues and pull requests of kubernetes-sigs/kueue
  - id: pr-16479
    resource: https://github.com/kubernetes-sigs/kueue/pull/16479
  - id: pr-14520
    resource: https://github.com/kubernetes-sigs/kueue/pull/14520
  - id: pr-13671
    resource: https://github.com/kubernetes-sigs/kueue/pull/13671
  - id: pr-16627
    resource: https://github.com/kubernetes-sigs/kueue/pull/16627
  - id: pr-13956
    resource: https://github.com/kubernetes-sigs/kueue/pull/13956
  - id: pr-17069
    resource: https://github.com/kubernetes-sigs/kueue/pull/17069
  - id: issue-16486
    resource: https://github.com/kubernetes-sigs/kueue/issues/16486
  - id: pr-16779
    resource: https://github.com/kubernetes-sigs/kueue/pull/16779
  - id: pr-16881
    resource: https://github.com/kubernetes-sigs/kueue/pull/16881
  - id: pr-17147
    resource: https://github.com/kubernetes-sigs/kueue/pull/17147
  - id: pr-17215
    resource: https://github.com/kubernetes-sigs/kueue/pull/17215
  - id: pr-17220
    resource: https://github.com/kubernetes-sigs/kueue/pull/17220
  - id: pr-17269
    resource: https://github.com/kubernetes-sigs/kueue/pull/17269
  - id: issue-14811
    resource: https://github.com/kubernetes-sigs/kueue/issues/14811
  - id: issue-17221
    resource: https://github.com/kubernetes-sigs/kueue/issues/17221
  - id: pr-17090
    resource: https://github.com/kubernetes-sigs/kueue/pull/17090
  - id: pr-17201
    resource: https://github.com/kubernetes-sigs/kueue/pull/17201
  - id: pr-17202
    resource: https://github.com/kubernetes-sigs/kueue/pull/17202
  - id: issue-13991
    resource: https://github.com/kubernetes-sigs/kueue/issues/13991
  - id: pr-17195
    resource: https://github.com/kubernetes-sigs/kueue/pull/17195
  - id: pr-17573
    resource: https://github.com/kubernetes-sigs/kueue/pull/17573
  - id: pr-17727
    resource: https://github.com/kubernetes-sigs/kueue/pull/17727
  - id: pr-17810
    resource: https://github.com/kubernetes-sigs/kueue/pull/17810
  - id: pkg-workload-podsetscounts.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/workload/podsetscounts.go
  - id: pr-16857
    resource: https://github.com/kubernetes-sigs/kueue/pull/16857
  - id: pkg-webhooks-workload_webhook.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/webhooks/workload_webhook.go
  - id: apis-kueue-v1beta2-workload_types.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go
  - id: pkg-controller-constants-constants.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go
  - id: pkg-features-kube_features.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go
  - id: CHANGELOG-CHANGELOG-0.21.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md
  - id: CHANGELOG-CHANGELOG-0.20.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md
  - id: CHANGELOG-CHANGELOG-0.19.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md
  - id: pr-18338
    resource: https://github.com/kubernetes-sigs/kueue/pull/18338
  - id: pr-18329
    resource: https://github.com/kubernetes-sigs/kueue/pull/18329
  - id: pr-18803
    resource: https://github.com/kubernetes-sigs/kueue/pull/18803
  - id: pr-18723
    resource: https://github.com/kubernetes-sigs/kueue/pull/18723
  - id: issue-18722
    resource: https://github.com/kubernetes-sigs/kueue/issues/18722
  - id: pr-19661
    resource: https://github.com/kubernetes-sigs/kueue/pull/19661
  - id: pr-15235
    resource: https://github.com/kubernetes-sigs/kueue/pull/15235
  - id: pr-19687
    resource: https://github.com/kubernetes-sigs/kueue/pull/19687
  - id: pr-19689
    resource: https://github.com/kubernetes-sigs/kueue/pull/19689
  - id: pkg-webhooks-workload_webhook.go-legacy-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/workload_webhook.go#L185-L289
  - id: pr-20824
    resource: https://github.com/kubernetes-sigs/kueue/pull/20824
  - id: pr-21036
    resource: https://github.com/kubernetes-sigs/kueue/pull/21036
  - id: pr-21033
    resource: https://github.com/kubernetes-sigs/kueue/pull/21033
  - id: pkg-features-kube_features.go-podsetmeta-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1544-L1546
  - id: pkg-webhooks-workload_webhook.go-podsetmeta-a3b8
    resource: https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/workload_webhook.go#L114-L179
  - id: pkg-controller-jobframework-utils.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/utils.go#L260-L287
  - id: pkg-controller-jobframework-reconciler.go-syncwfpr
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L1746-L1783
  - id: pkg-controller-core-workload_controller.go-wfpr
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/core/workload_controller.go#L2208-L2226
  - id: pr-18931
    resource: https://github.com/kubernetes-sigs/kueue/pull/18931
  - id: pkg-util-limitrange-limitrange.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/limitrange/limitrange.go#L142-L158
  - id: issue-21431
    resource: https://github.com/kubernetes-sigs/kueue/issues/21431
  - id: pkg-workload-workload.go-setquota-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/workload.go#L1068-L1085
  - id: pkg-workload-workload.go-reclaimable-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/workload.go#L1343-L1349
  - id: pkg-workload-patching-patching.go-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/patching/patching.go#L106-L155
  - id: pkg-workload-evict.go-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/evict.go#L230-L250
  - id: pkg-webhooks-workload_webhook.go-update-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/webhooks/workload_webhook.go#L463-L584
  - id: pkg-webhooks-workload_webhook.go-podsets-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/webhooks/workload_webhook.go#L648-L665
  - id: pkg-workload-podsetscounts.go-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/podsetscounts.go#L107-L116
  - id: pkg-controller-jobframework-reconciler.go-reclaimable-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L754-L778
  - id: pkg-controller-jobframework-reconciler.go-priority-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L1803-L1876
  - id: pkg-controller-jobframework-workload_names.go-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/workload_names.go#L62-L123
  - id: pkg-controller-core-workload_controller.go-podsready-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/core/workload_controller.go#L1568-L1632
  - id: pkg-scheduler-scheduler.go-gated-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/scheduler/scheduler.go#L665-L684
  - id: pkg-scheduler-scheduler.go-reason-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/scheduler/scheduler.go#L1580-L1596
  - id: pkg-cache-queue-manager.go-7baa
    resource: https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/cache/queue/manager.go#L806-L817
  - id: pr-19938
    resource: https://github.com/kubernetes-sigs/kueue/pull/19938
  - id: pr-21176
    resource: https://github.com/kubernetes-sigs/kueue/pull/21176
  - id: pr-21587
    resource: https://github.com/kubernetes-sigs/kueue/pull/21587
  - id: pr-17665
    resource: https://github.com/kubernetes-sigs/kueue/pull/17665
  - id: pr-17685
    resource: https://github.com/kubernetes-sigs/kueue/pull/17685
  - id: pr-19692
    resource: https://github.com/kubernetes-sigs/kueue/pull/19692
  - id: pr-19749
    resource: https://github.com/kubernetes-sigs/kueue/pull/19749
  - id: pr-21458
    resource: https://github.com/kubernetes-sigs/kueue/pull/21458
  - id: pr-8472
    resource: https://github.com/kubernetes-sigs/kueue/pull/8472
  - id: apis-kueue-v1beta2-workload_types.go-shortname-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go#L1356
generated: { by: kueue-llm-wiki/claude, at: "2027-01-01T09:33:20Z" }
x-code-commit: "7baadf04d934f0f6dc6862cbd63ba953c5fb85da"
---

# Workload

## Shape

Key fields:

- `spec.queueName` — which [local-queue](local-queue.md) this Workload targets.
- `spec.priorityClassRef` (`group`/`kind`/`name`) / `spec.priority` — see [workload-priority](workload-priority.md). The ref's group/kind distinguishes a stock `scheduling.k8s.io/PriorityClass` from a `kueue.x-k8s.io/WorkloadPriorityClass` (v1beta1 used `priorityClassName`/`priorityClassSource`; [issue #7342](https://github.com/kubernetes-sigs/kueue/issues/7342)).
- `spec.podSets[]` — one entry per distinct Pod template the job needs, with `count` and `template`. A Workload has multiple PodSets when the job is multi-template (e.g. a JobSet, RayJob with head + workers, PyTorchJob with master + workers).
- `spec.active` — set it to `false` to deactivate the Workload. Kueue evicts a running Workload and does not admit it again until `spec.active` is `true`.
- `status.admissionChecks[].podSetUpdates[]` (`AdmissionCheckState.PodSetUpdates`) — mutations that [admission-check](admission-check.md)s applied (additional tolerations, node selectors, labels, annotations) before admission, so the integration can patch them into the job's Pod template when unsuspending. **Correction (2026-10-21)**: this page listed it as `spec.podSetUpdates`; there is no such spec field (apis/kueue/v1beta2/workload_types.go at kueue@8922c563e).
- `status.admission` — populated after QuotaReservation; records which CQ admitted the Workload and the flavor assignment per PodSet.
- `status.conditions[]` — `QuotaReserved`, `Admitted`, `Evicted`, `Requeued`, `Finished`, `PodsReady`. See [admission](admission.md) for the state machine.

## Field reference (v1beta2)

The Go type is `Workload` in `apis/kueue/v1beta2/workload_types.go`[^apis-kueue-v1beta2-workload_types.go]. The object is namespaced, has the short names `kwl`, `kueueworkload` and `kueueworkloads`, and has a `status` subresource. `kubectl get kwl` shows `Queue`, `Reserved in`, `Admitted`, `Finished` and `Age`.

The short name `wl` does not exist[^apis-kueue-v1beta2-workload_types.go-shortname-354e]. History: PR #8472 (milestone v0.16, fixes issue #8455) removed `wl` from the v1beta1 and v1beta2 types and from the `kueuectl` aliases. The reason was a possible conflict with the in-tree Kubernetes `Workload` object. The release note is ACTION REQUIRED: use `kwl`, `kueueworkload` or `workloads.kueue.x-k8s.io` in `kubectl` commands.[^pr-8472]

### Spec

| Field | Meaning |
| :--- | :--- |
| [`podSets`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L39) | 1 to 18 PodSets, keyed by `name` (default `main`). Each has `template`, `count` (default 1, can be 0), and optional `minCount`, `topologyRequest` and `partialPreemption`. |
| [`queueName`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L44) | The LocalQueue in the same namespace. |
| [`priorityClassRef`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L49) | `group`, `kind`, `name`. `scheduling.k8s.io` needs kind `PriorityClass`; `kueue.x-k8s.io` needs kind `WorkloadPriorityClass` (CEL). |
| [`priority`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L57) | The resolved priority. It must be set when `priorityClassRef` is set (CEL). |
| [`priorityBoost`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L66) | Alpha (gate `PriorityBoost`). Added to `priority` to get the effective priority. |
| [`active`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L77) | Default `true`. `false` deactivates the Workload. |
| [`maximumExecutionTimeSeconds`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L86) | At least 1. After this admitted time, Kueue deactivates the Workload. See [workload-max-execution-time](workload-max-execution-time.md). |
| [`preemptionGates`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L95) | At most 8 gates. A closed gate stops the Workload from causing preemption. The scheduler checks the gates only with `MultiKueueOrchestratedPreemption` (Beta, on since v0.20) or `ConcurrentAdmission` (Alpha).[^pkg-scheduler-scheduler.go-gated-7baa] |
| [`waitForPodsReady`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L103) | Alpha (gate `WorkloadLevelWaitForPodsReady`). `timeoutSeconds` and `recoveryTimeoutSeconds` for this Workload. See [wait-for-pods-ready](wait-for-pods-ready.md). |

PodSet fields ([`PodSet`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L631)):

- `minCount` enables partial admission for this PodSet. Only one PodSet can set it. Exception: an elastic Workload with the gate `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` (Alpha, v0.20) can set it on more PodSets ([`workload_webhook.go:137`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/workload_webhook.go#L137-L142)). The API comment calls it alpha, but the `PartialAdmission` gate is Beta and on since v0.5[^pkg-features-kube_features.go]. The Workload webhook removes `minCount` when no feature that uses it applies ([`workload_webhook.go:72`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/workload_webhook.go#L72)).
- `partialPreemption.minRetainedCount` is alpha (gate `PartialPreemption`, v0.21). It sets the smallest size to which partial preemption can shrink the PodSet.
- `topologyRequest` holds the TAS request (`required`, `preferred`, `unconstrained`, slice and group fields). See [topology-aware-scheduling](topology-aware-scheduling.md).

### Status

| Field | Meaning |
| :--- | :--- |
| [`conditions`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L734) | At most 16. See the list below. |
| [`admission`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L740) | `clusterQueue` and one `podSetAssignments` entry for each PodSet: `flavors`, `resourceUsage`, `count`, `topologyAssignment`, `delayedTopologyRequest`, `partialPreemption`. It can go back to null. The webhook refuses most changes to its fields, with two exceptions. With `TopologyAwareScheduling`, `topologyAssignment` and `delayedTopologyRequest` can change. With `PartialPreemption` (Alpha), Kueue can set and lower `partialPreemption.retainedCount`, and then lower `count` and `resourceUsage` in proportion. The API comment says that the fields cannot change.[^pkg-webhooks-workload_webhook.go-update-7baa] |
| [`requeueState`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L746) | `count` and `requeueAt` for the requeue backoff. |
| [`reclaimablePods`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L754) | For each PodSet, the Pods that no longer need quota. |
| [`admissionChecks`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L763) | At most 8 check states: `name`, `state`, `message`, `podSetUpdates`, `requeueAfterSeconds`, `retryCount`. |
| [`resourceRequests`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L774) | The requests that Kueue computed for a Workload without admission. Empty while `admission` is set. `SetQuotaReservation` clears it.[^pkg-workload-workload.go-setquota-7baa] History: before PR #21458 (milestone v0.22), only the SSA path cleared the field. With the `WorkloadRequestUseMergePatch` gate (Alpha since v0.14, off), the field stayed after quota reservation.[^issue-21431][^pr-21458] |
| [`accumulatedPastExecutionTimeSeconds`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L780) | The admitted time of earlier admit and evict cycles. |
| [`schedulingStats`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L785) | `evictions` counted by `reason` and `underlyingCause`. |
| [`nominatedClusterNames`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L796), [`clusterName`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L807) | MultiKueue placement. They are mutually exclusive, and `clusterName` cannot change once set (CEL). |
| [`unhealthyNodes`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L818) | TAS nodes that failed while they ran Pods of this Workload. |
| [`preemptionGates`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L826) | The state (`position`) of each preemption gate. |

Condition types ([`workload_types.go:1032`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1032)): `QuotaReserved`, `Admitted`, `Finished`, `PodsReady`, `PodsScheduled`, `Evicted`, `Preempted`, `Requeued`, `DeactivationTarget`, `WaitingForReplacementPods`, `BlockedOnPreemptionGates`, and the alpha `PartiallyPreempted`. See [admission](admission.md) for the order in which Kueue sets them.

### CEL rules on the object

The rules are on the `Workload` type ([`workload_types.go:1360`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go#L1360)):

- With `QuotaReserved=True` and `status.admission` set, `podSetAssignments` must have one entry for each PodSet.
- While quota is reserved, `priorityClassRef` cannot be added or removed, its `group` and `kind` cannot change, and the `name` of a `scheduling.k8s.io` PriorityClass cannot change.
- While quota is reserved, `queueName` cannot change.
- While the Workload is admitted, `maximumExecutionTimeSeconds` cannot change.

The webhook makes `podSets` immutable only while the Workload has a quota reservation (`ValidateWorkloadUpdate`, [`workload_webhook.go:463`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/webhooks/workload_webhook.go#L463)). Three exceptions apply[^pkg-webhooks-workload_webhook.go-podsets-7baa]:

- `count` can go down with the gate `ElasticJobsViaWorkloadSlices` (Beta, on since v0.18). The webhook does not check that the Workload is elastic.
- `minCount` can go down to the new `count` in the same scale-down. This applies only to an elastic Workload with the gate `ElasticJobsViaWorkloadSlicesWithPartialReplicaScaleUp` (Alpha). The Workload must be admitted or be a replacement slice[^pkg-workload-podsetscounts.go-7baa].
- A Pod template can add tolerations with the gate `AllowAddingPodTemplateTolerations` (Beta, on since v0.21).

Without a quota reservation, the webhook lets `podSets` change, although the API comment says that they cannot change.

## Who creates a Workload

Usually an integration controller. Each integration (see [integrations](integrations.md)) watches its job type. When it sees a job that Kueue manages, the shared job reconciler creates a Workload that the job owns. On job deletion the Workload is garbage-collected.

Other authors exist:

- A user can create a Workload first and point the job at it with the `kueue.x-k8s.io/prebuilt-workload-name` label or annotation[^pkg-controller-constants-constants.go]. The job reconciler then adopts that Workload instead of making a new one.
- The MultiKueue manager creates the Workloads on the worker clusters. These worker Workloads have no owner until the remote job exists (see the section on ownerless Workloads below).
- Elastic jobs get a new Workload for each scale-up ([elastic-jobs](elastic-jobs.md)), and Concurrent Admission makes Variant Workloads that the Parent Workload owns ([concurrent-admission](concurrent-admission.md)). So one job can have more than one Workload for a short time.

There was historical discussion about letting users supply a Workload directly via PodTemplate references ([issue #1004](https://github.com/kubernetes-sigs/kueue/issues/1004)), but it was closed as not-planned — integration controllers remain the canonical authors.

## PodSets and counts

Each PodSet has a `count` (replica count) and a `template` (full `PodTemplateSpec`). Kueue sizes quota requests per PodSet: if PodSet A needs 8 GPUs×4 replicas, that's 32 GPUs. Total Workload quota is the sum across PodSets.

The `PodSetAssignments` in `status.admission.podSetAssignments[]` mirrors the PodSet array and records the flavor chosen per PodSet ([issue #1163](https://github.com/kubernetes-sigs/kueue/issues/1163)). PodSetAssignments count must equal PodSet count.

**Maximum PodSets per Workload.** `spec.podSets` is length-validated; the cap was raised from **8 to 10** in [PR #11388](https://github.com/kubernetes-sigs/kueue/pull/11388) (fixes/relates to [issue #11379](https://github.com/kubernetes-sigs/kueue/issues/11379), which requested 16). The cap is deliberately conservative rather than unbounded because [topology-aware-scheduling](topology-aware-scheduling.md) flavor-assignment cost scales roughly as `flavors × PodSets`. The practical motivation is Ray: one PodSet is reserved for the Ray head group, so raising the cap to 10 lets a RayCluster/RayJob/RayService declare up to **9 worker groups** (was 7). Since v0.19.0 (#12819) the cap is **18** (`jobframework.MaxPodSets`), so Ray can declare up to **17 worker groups**. See [integration-rayjob](integration-rayjob.md).

For TAS-enabled flavors, each assignment also includes a `topologyAssignment` listing domain→count tuples — see [topology-aware-scheduling](topology-aware-scheduling.md).

**Request arithmetic is exact.** The scheduler's `workload.Info.TotalRequests` (per PodSet `Requests`, plus `PerPodRequests` for pending PodSets) are `resources.Amount` values since pr-16479 (v0.20.1/v0.19.8), so `count x per-pod` totals past `int64` are no longer saturated to `MaxInt64`. Partial admission rebuilds a reduced PodSet as `PerPodRequests x newCount` (`PodSetResources.ScaledTo`, pr-14520) instead of dividing the total. The API record is still a `Quantity`, which cannot hold a non-CPU total above `MaxInt64` (or a CPU total above `MaxInt64` cores). Before pr-17195 that total was written capped, the cache under-counted, and the webhook's "`resourceUsage` divisible by `count`" rule could reject the admission on every retry (issue-16486). Since v0.21.0, v0.20.4 and v0.19.11, such a Workload is not admitted: `QuotaReserved=False`, reason `UnrecordableResourceUsage`[^CHANGELOG-CHANGELOG-0.21.md][^pr-17665][^pr-17685]. With `UnadmittedWorkloadsObservability` off, the reason is `Pending`[^pkg-scheduler-scheduler.go-reason-7baa]. See [scheduler-internals: Quota arithmetic and integer-overflow safety](scheduler-internals.md#quota-arithmetic-and-integer-overflow-safety).

**DRA resolution failures emit an event (pr-16857, v0.21.0).** When a Workload's DRA resources cannot be resolved, there is a Warning event with reason `DRAResourcesUnresolved`, or `Inadmissible` with `UnadmittedWorkloadsObservability` off, and the error as message, next to the `QuotaReserved=False` / `Requeued=False` conditions ([unadmitted-workloads-observability](unadmitted-workloads-observability.md), [dra](dra.md)).

**PodSet counts are keyed by name.** `workload.PodSetsCounts` (`map[PodSetReference]int32`, `pkg/workload/podsetscounts.go`) holds one requested, granted or reclaimable count per PodSet. Keying by name lets callers combine lists that are in different orders, such as `spec.podSets` and `status.admission.podSetAssignments`. Since pr-17573 / pr-17727 / pr-17810 (refactors, release note NONE, part of #16265, backported to 0.20 and 0.19), `ReclaimableCounts`, `PodSetsCountsAfterReclaim` (unexported at that time; now exported, [`workload.go:785`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/workload/workload.go#L785)), the partial-admission reducer boundary into `AssignFlavors`, and `workloadslicing.PreviousAdmittedPodSetCounts` all use it. Edge cases pinned by tests: a PodSet missing from the map is left unscaled by the reducer, which is not the same as an explicit `0`. An admission assignment without `count` on a PodSet with reclaimable Pods falls back to the PodSet's spec count before reclaim[^pr-17573][^pr-17727][^pr-17810].

The "invalid PodSet info" error now reports the expected and actual PodSet counts in the right order (pr-13671).

## Priority

Kueue derives the priority of a Workload at creation, from either a stock PriorityClass or a WorkloadPriorityClass. It stores the value as an int32 in `spec.priority`. When the `kueue.x-k8s.io/priority-class` label of the job changes, the job reconciler resolves the class again and updates `priorityClassRef` and `priority`[^pkg-controller-jobframework-reconciler.go-priority-7baa]. A Workload that uses a Pod PriorityClass does not follow the label. History: the class name was immutable at first, but the integer was mutable ([issue #2593](https://github.com/kubernetes-sigs/kueue/issues/2593)). Later changes added the update of the class ([issue #5004](https://github.com/kubernetes-sigs/kueue/issues/5004), [issue #7138](https://github.com/kubernetes-sigs/kueue/issues/7138)). See [workload-priority](workload-priority.md).

## Eviction, requeueing, deactivation

When an admitted Workload is preempted, or when [gang-scheduling](gang-scheduling.md)'s WaitForPodsReady timeout fires, the Workload is evicted: `status.conditions.Evicted=True`, `status.admission` cleared, job re-suspended. After a preemption or a node-failure eviction, Kueue requeues the Workload immediately, without a backoff[^pkg-workload-evict.go-7baa]. Exception: with `SkipReassignmentForPodOwnedWorkloads` (Beta, on since v0.19), Kueue does not requeue the Workload of a single Pod that already runs ([`reconciler.go:987`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L976-L1003)). After a `PodsReadyTimeout` eviction, the Workload waits for the `requeuingStrategy` backoff. If the requeue count would exceed `backoffLimitCount`, Kueue deactivates the Workload instead[^pkg-controller-core-workload_controller.go-podsready-7baa] ([issue #2174](https://github.com/kubernetes-sigs/kueue/issues/2174)). Eviction detail: a preemption sets `Evicted` with reason `Preempted` plus a separate `Preempted` condition whose reason names the trigger (including the Alpha `ConfigurablePreemption`), and `status.schedulingStats.evictions[]` counts evictions per `reason` and `underlyingCause` (for configurable preemption the `PreemptionConfig` name; for `PodsReadyTimeout` the `WaitForStart`/`WaitForRecovery`/`WaitForScheduling` phase) ([configurable-preemptions](configurable-preemptions.md), [wait-for-pods-ready](wait-for-pods-ready.md)). If `spec.active` is false, the Workload stays dormant.

## `reclaimablePods` must not block eviction (pr-17147, fixes issue-14811)

The Workload webhook refuses to **lower** `status.reclaimablePods` while the Workload holds quota (both "cannot be removed" when an entry disappears and "cannot be less than N" when a count drops; the `scaledDownPodSets` exemption applies only to elastic slices). `JobReconciler.ReconcileGenericJob` updates reclaimable counts **before** it handles eviction. Before the fix, it returned on that rejected update, so eviction never released quota: the job was suspended and its Pods deleted, yet `status.admission` stayed populated with `Admitted`, `QuotaReserved` and `Evicted` all `True`, and the Workload was never requeued. The ClusterQueue kept charging the reservation indefinitely[^issue-14811].

Trigger seen in production: a JobSet with `failurePolicy.restartStrategy: Recreate` recreated child Jobs that had already succeeded (their reclaimable count went back down), then a `waitForPodsReady` recovery timeout (`underlyingCause: WaitForRecovery`) evicted the Workload. An elastic batch Job shrink with fixed completions hit the same path[^issue-14811].

Fix: the reconciler skips the reclaimable-pods update when the Workload is evicted **and** still holds a quota reservation (`evictedAndHoldingQuota`), so the eviction path runs, suspends the job, and clears `status.admission` once Pods are inactive[^pkg-controller-jobframework-reconciler.go-reclaimable-7baa][^pr-17147].

The quota release does not clear `status.reclaimablePods`. The admission patch does not include that field[^pkg-workload-patching-patching.go-7baa], and a different field manager owns it[^pkg-workload-workload.go-reclaimable-7baa]. The old counts stay until a later reconcile writes the current counts of the job. The webhook accepts lower counts then, because the Workload holds no quota[^pkg-webhooks-workload_webhook.go-update-7baa].

Release note: "JobSet: Fixed a bug where an evicted Workload could keep its quota reserved, and was not requeued, if a JobSet restart had recreated child Jobs that had already succeeded." Shipped in **v0.20.2 (#17215)** and **v0.19.9 (#17220)**. An envtest regression test with the real webhook followed (pr-17269, fixes issue-17221; backports pr-17426/0.20, pr-17425/0.19)[^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md][^pr-17269].

Invariant for job-framework code: any status write that the webhook can reject while quota is reserved must not run ahead of eviction handling, or eviction can deadlock on it.

## Unchanged legacy requests and limits pass on update (pr-15235, fixes issue-14373)

PR #12838 added the non-negative check for container limits, and made a `pods` key in limits or in pod-level resources invalid. A Workload that already stored such a value could not be updated after the upgrade. Thus eviction, deactivation and finalizer removal failed with, for example, `requests[example.com/gpu]: Invalid value: "-3": must be greater than or equal to 0`, and the Workload stayed in `Terminating`[^pr-15235].

Now `validateResourceList` skips each entry that the old object has with an equal quantity, also a reserved `pods` key. This applies to requests and limits of containers, init containers and pod-level resources. `containerByName` matches the old container by name, not by index: a reorder does not reject an unchanged entry, and a new container at the same index does not get the exemption. A new or changed invalid value is still rejected. The `pods` key check always runs; the negative check runs only with `WorkloadValidateResourcesAreNonNegative`[^pkg-webhooks-workload_webhook.go-legacy-a3b8]. Backports: PR #19687 (release-0.20) and PR #19689 (release-0.19)[^pr-19687][^pr-19689].

## Unchanged legacy PodSet template metadata passes on update (pr-20824)

`WorkloadValidationForPodSetMetadata` (Beta, on by default since 0.20) validates the labels and annotations of each PodSet template[^pkg-features-kube_features.go-podsetmeta-a3b8]. Before PR #20824, the update path validated them in full. A Workload that already stored invalid metadata could not be updated. Such a Workload exists when it was stored before the check, or while the gate was off. Thus, the Evicted condition, the deactivation and the finalizer removal failed, and a deleted Workload stayed in `Terminating`[^pr-20824].

Now `ValidateWorkload` finds the old PodSet by name (`podset.FindPodSetByName`) and gives it to `validatePodSet`. `validatePodSet` validates the labels map only when it is not equal to the old labels map (`maps.Equal`). It does the same for the annotations map[^pkg-webhooks-workload_webhook.go-podsetmeta-a3b8]. These are the rules:

- The comparison covers the full map, not each entry. If a legacy map changes at all, the full map must be valid. Thus, a new valid label next to an unchanged invalid label is rejected. The reason is that `ValidateAnnotations` also limits the total size of the map.
- A PodSet that an update adds or renames has no old PodSet, so Kueue validates it in full. A reorder of PodSets keeps the exemption, because the match is by name.
- On create there is no old object, so Kueue validates all metadata.
- The webhook also serves `workloads/status`, and a status update keeps the old spec. Thus, a pending legacy Workload can now get `QuotaReserved` and `Admitted`. Its invalid metadata can fail later, for example when MultiKueue creates the Workload on a worker cluster, because that create has no old object[^pr-20824].

This follows the same pattern as the legacy request check above (pr-15235). Backports: PR #21036 (release-0.21) and PR #21033 (release-0.20)[^pr-21036][^pr-21033].

## Negative Pod overhead is rejected (pr-17090, fixes issue-13991)

`spec.podSets[].template.spec.overhead` is added to the per-Pod requests charged against quota, but `WorkloadValidateResourcesAreNonNegative` (Beta, on; introduced in v0.20.0 and v0.19.1 per the changelogs) only checked container requests, so a negative overhead could offset them and admit a Workload with too little quota charged. The Workload webhook now runs `validatePodSetOverhead` under the same gate: on create, any negative overhead quantity is rejected; on update, only **new or changed** negative quantities are rejected, so an existing object can still be updated (for example to remove Kueue's finalizer). With the gate off, negative overhead is accepted as before. Release note: "Workload: Reject negative Pod overhead when WorkloadValidateResourcesAreNonNegative is enabled." Shipped in **v0.20.2 (#17201)** and **v0.19.9 (#17202)**[^pr-17090][^pkg-webhooks-workload_webhook.go][^CHANGELOG-CHANGELOG-0.20.md][^CHANGELOG-CHANGELOG-0.19.md].

## Annotations that change Workload behaviour (v0.20)

- `kueue.x-k8s.io/wait-for-pods-ready` (JSON `timeoutSeconds`/`recoveryTimeoutSeconds`) on the job sets the per-Workload timeouts under gate `WorkloadLevelWaitForPodsReady` (Alpha) ([wait-for-pods-ready](wait-for-pods-ready.md)). Kueue does not copy the annotation onto the Workload. It parses the annotation into `spec.waitForPodsReady`[^pkg-controller-jobframework-utils.go]. The job reconciler removes a legacy copy of the annotation from the Workload. Since PR #19938 (milestone v0.22), Kueue ignores an invalid annotation, for example `{}` or a timeout below 1. The reconciler then leaves the Workload unchanged and records an `InvalidWaitForPodsReady` Warning event on the job[^pr-19938]. For a Workload without `spec.waitForPodsReady`, the Workload controller still reads the legacy annotation[^pkg-controller-jobframework-reconciler.go-syncwfpr][^pkg-controller-core-workload_controller.go-wfpr].
- `kueue.x-k8s.io/workload-allowed-resource-flavors` marks a ConcurrentAdmission Variant's flavor ([concurrent-admission](concurrent-admission.md)).
- `status.conditions[QuotaReserved]` reasons are tiered when `UnadmittedWorkloadsObservability` is on ([unadmitted-workloads-observability](unadmitted-workloads-observability.md)); `PodsScheduled` exists with `WaitForPodsReadyUnscheduledTimeout`.
- The `Info` used by the scheduler carries an *effective* PodSpec view (LimitRange, RuntimeClass, pod-level requests) that is never written back to the object ([workload-resource-adjustment](workload-resource-adjustment.md)).
- The `Info` also carries in-memory `FlavorScanState` (tried flavors per PodSet/resource, CQ generation, scheduling cycle, equivalence hash) that lets the flavor search resume across cycles; with `FlavorFungibilityPreserveScanProgress` (Beta, on since v0.20), it is kept across Workload updates unless the scheduling shape changed[^pkg-cache-queue-manager.go-7baa] ([scheduler-internals: Flavor scan progress across cycles (`FlavorScanState`)](scheduler-internals.md#flavor-scan-progress-across-cycles-flavorscanstate)).
- A Workload whose preemption is blocked by a closed preemption gate carries `QuotaReserved=False` reason `PreemptionGated` plus `BlockedOnPreemptionGates=True` (pr-16627). With `UnadmittedWorkloadsObservability` off, the `QuotaReserved` reason is `Pending`[^pkg-scheduler-scheduler.go-reason-7baa].
- Kueue's internal labels (MultiKueue origin, ConcurrentAdmission parent, job UID) and internal annotations are never copied from the job onto the Workload, whatever `labelKeysToCopy` says; naming one there only logs a startup warning. See [job-framework-interface: Internal labels and annotations are never inherited](job-framework-interface.md#internal-labels-and-annotations-are-never-inherited)[^pr-16779][^pr-16881].

## Finalizer and GC

A Workload carries a finalizer so quota accounting stays consistent while the underlying job is being torn down. Cases where the finalizer wasn't removed (plain Pods, PodGroups) have historically blocked GC ([issue #6919](https://github.com/kubernetes-sigs/kueue/issues/6919)).

## `minCount` may be zero

`PodSet.minCount` accepts **0** since [PR #14720](https://github.com/kubernetes-sigs/kueue/pull/14720) (fixes [issue #14719](https://github.com/kubernetes-sigs/kueue/issues/14719)); the OpenAPI `Minimum` was previously 1 even though `count` already allowed 0, so `count=0, minCount=0` — the shape partial scale-up of elastic workload slices needs — was rejected. The CEL rule `minCount <= count` is unchanged and no scheduler behaviour changed. Applies to both `v1beta1` and `v1beta2`.

The maximum number of PodSets per Workload is **18** (#12819, v0.19.0).

## `priorityClassRef` is frozen once quota is reserved

The Workload CRD's CEL rules freeze `priorityClassRef` for a Workload that has reserved quota: it cannot be **added**, cannot be **removed**, its **group** and **kind** cannot change, and for a Pod `PriorityClass` neither can its **name**.

`classifyWorkloadsForPriorityUpdate` only skipped the *addition* case, so a reserved Workload whose owner dropped its `WorkloadPriorityClass` label was written with a ref the API server refuses; the reconcile failed and retried for as long as the reservation was held. In a batch this splits the set: unreserved components take the transition, reserved ones are refused forever. [PR #14565](https://github.com/kubernetes-sigs/kueue/pull/14565) (fixes [issue #14482](https://github.com/kubernetes-sigs/kueue/issues/14482)) adds `priorityRefTransitionAllowed` (now `hasSameOrEmptyPriorityClass`), consulted **in the write loop** next to the existing `priorityStateEqual` skip — it cannot live in the classifier, which only receives the class *name*; the target's group and kind do not exist until `ExtractPriority` has resolved the ref, which happens after classification. A Workload **without** a reservation is unconstrained and still follows its owner. See [workload-priority](workload-priority.md).

## Reactivation matches deactivation reasons by prefix

Deactivation reasons follow a `DeactivatedDueTo<Cause>` pattern (e.g. `DeactivatedDueToRequeuingLimitExceeded`). `WorkloadReconciler.Reconcile` matched only the exact base reason `WorkloadDeactivated` ("Deactivated"), so a Workload carrying a *derived* reason on its `WorkloadRequeued=False` condition never took the reactivation path: the stale requeue condition stayed and the Workload was never re-queued after `spec.active` was flipped back on.

[PR #14874](https://github.com/kubernetes-sigs/kueue/pull/14874) (fixes [issue #14870](https://github.com/kubernetes-sigs/kueue/issues/14870); cherry-picks [PR #14878](https://github.com/kubernetes-sigs/kueue/pull/14878), [PR #14879](https://github.com/kubernetes-sigs/kueue/pull/14879)) converts the expression `switch` on `cond.Reason` into a condition `switch` and matches with `strings.HasPrefix(cond.Reason, kueue.WorkloadDeactivated)`. The eviction-backoff cases (`WorkloadEvictedByPodsReadyTimeout`, `WorkloadEvictedByAdmissionCheck`) are unchanged. This is a follow-up to [PR #14309](https://github.com/kubernetes-sigs/kueue/pull/14309).

## Extended resources declared only in `limits` are indexed

The core Workload indexer only looked at container `requests` when indexing extended resources, so a Workload whose containers declare an extended resource **only** in `limits` (legal Kubernetes — `requests` defaults from `limits`) was missing from the index. [PR #14808](https://github.com/kubernetes-sigs/kueue/pull/14808) (fixes [issue #14801](https://github.com/kubernetes-sigs/kueue/issues/14801); cherry-picks [PR #14887](https://github.com/kubernetes-sigs/kueue/pull/14887), [PR #14888](https://github.com/kubernetes-sigs/kueue/pull/14888)) reads both.

## `Evict` skips a Workload that has no quota reservation on retry (pr-18338)

With `WorkloadRequestUseMergePatch` enabled, `Evict` decides whether to report the eviction from `hadAdmission`, read before the status patch. The scheduler evicts preemption targets, migration victims and Workloads that lost TAS nodes with retry-on-conflict; on a conflict the retry re-reads the Workload into `wl`, and if it released its quota meanwhile `wl.Status.Admission` is nil, so reading `Admission.ClusterQueue` panicked the scheduler. Now each retry checks the Workload it just read: with no quota reservation it skips the patch and reports nothing. `IssuePreemptions` treats such a target like an already-evicted one: it counts the preemption, releases the expectation and records no `Preempted` event. The default Server-Side Apply path does not retry and is not affected. The retry reads from the informer cache, so a stale copy of a just-admitted target can skip the preemption once; it is issued again in the next cycle[^pr-18338].

## Queue and priority are updated together (pr-18329)

When a job's queue-name and WorkloadPriorityClass labels change together, the job framework persists the new `spec.queueName` and resolved priority in a single Workload update, so the scheduler cannot observe the new priority in the old queue. Not applied to quota-reserved/admitted Workloads (queue is immutable then); evicted Workloads whose quota is released are eligible. See [job-framework-interface: Queue name and priority are written in one Workload update (pr-18329)](job-framework-interface.md#queue-name-and-priority-are-written-in-one-workload-update-pr-18329)[^pr-18329].

## Generated Workload names never end a prefix in a dot (pr-18803)

`GenerateWorkloadNameWithExtra` and `GetWorkloadNameForVariant` cut the owner-derived prefix and append `-<hash>`; the cut now drops a trailing `.` (previously `.-<hash>` failed with 422)[^pr-18803]. The hash has 5 characters. A name with an extra part, such as the Job generation of a workload slice, has a 10-character hash since PR #21176 (milestone v0.22)[^pkg-controller-jobframework-workload_names.go-7baa][^pr-21176]. History: PR #21587 removed the unused helper `GenerateWorkloadNamePrefix`[^pr-21587].

## LimitRange `type: Pod` max is checked against pod limits too (pr-18723)

`ValidatePodSpec` compared a Pod-type LimitRange `max` only with summed pod requests, so a Workload whose summed Pod limits exceeded `max` was admitted, took quota, and then every Pod creation was forbidden by LimitRanger. The check now uses the larger of pod requests and pod limits (limits from `resourcehelpers.PodLimits`, overhead excluded because LimitRanger does not add it to limits; sidecar init containers counted like LimitRanger). The Workload is marked inadmissible with the LimitRange message (`requests must not be above the limitRange max`, reused from the container branch) and reserves no quota. `maxLimitRequestRatio` was not checked by this change (see issue-18800)[^pr-18723][^issue-18722]. PR #18931 (v0.21.0; backports PR #19256 to 0.20 and PR #19257 to 0.19) added that check. Now a Pod-type LimitRange `maxLimitRequestRatio` that the Pod limits exceed also makes the Workload inadmissible[^pr-18931][^pkg-util-limitrange-limitrange.go].

## Evicted Workloads without an owner release their quota (pr-19661, part of #19072)

A Workload with **zero** `OwnerReferences` has no job reconciler to clear its reservation. The common case is a MultiKueue worker Workload before `Admitted=True`, since the manager creates the remote Job only after the remote Workload is admitted. If it held quota (`QuotaReserved=True`, `Admitted=False`) and was evicted (AdmissionCheck `Retry`, preemption), it stuck at `Evicted=True, QuotaReserved=True`: `WorkloadReconciler.reconcileBackoff` returns early while the Workload has a quota reservation, so backoff and retry never progressed, and MultiKueue ignores remote evictions while its own check is `Pending`. Now the Workload reconciler releases the reservation of an evicted, unadmitted, **ownerless** Workload for any eviction reason, and marks it `Requeued` only for preemption or node-failure evictions. Excluded: Workloads with any owner reference (PodGroups, StatefulSets, LeaderWorkerSets, Jobs, ConcurrentAdmission variants owned by their parent) and already-admitted ownerless Workloads, so external controllers can finish stopping them first[^pr-19661] (v0.21.0; backports in v0.20.8[^pr-19692] and v0.19.15[^pr-19749]).

## Related pages

- [admission](admission.md) — the Workload state machine.
- [integrations](integrations.md) — which controllers author Workloads.
- [workload-priority](workload-priority.md) — priority fields and immutability.
- [gang-scheduling](gang-scheduling.md) — PodsReady condition.
- [workload-garbage-collection](workload-garbage-collection.md) — **[Stable]** retention policies for finished/deactivated Workloads.
- [workload-max-execution-time](workload-max-execution-time.md) — **[Stable]** `spec.maximumExecutionTimeSeconds` enforcement.
- [concurrent-admission](concurrent-admission.md) — **[Alpha]** Parent/Variant Workload model for racing flavors.
- [workload-resource-adjustment](workload-resource-adjustment.md) — how the requests that count against quota are recomputed from LimitRange defaults, and the raw-vs-adjusted split in `workload.Info`.

[^pr-17573]: [PR #17573](https://github.com/kubernetes-sigs/kueue/pull/17573)
[^issue-21431]: [issue #21431](https://github.com/kubernetes-sigs/kueue/issues/21431)
[^pr-21458]: [PR #21458](https://github.com/kubernetes-sigs/kueue/pull/21458)
[^pr-8472]: [PR #8472](https://github.com/kubernetes-sigs/kueue/pull/8472)
[^apis-kueue-v1beta2-workload_types.go-shortname-354e]: [`apis/kueue/v1beta2/workload_types.go#L1356`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/apis/kueue/v1beta2/workload_types.go#L1356)
[^pkg-workload-workload.go-setquota-7baa]: [`SetQuotaReservation` in `pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/workload.go#L1068-L1085)
[^pkg-workload-workload.go-reclaimable-7baa]: [`UpdateReclaimablePods` in `pkg/workload/workload.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/workload.go#L1343-L1349)
[^pkg-workload-patching-patching.go-7baa]: [`admissionStatusPatch` in `pkg/workload/patching/patching.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/patching/patching.go#L106-L155)
[^pkg-workload-evict.go-7baa]: [`IsRequeuedOnEviction` and `ReleaseQuotaAfterEviction` in `pkg/workload/evict.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/evict.go#L230-L250)
[^pkg-webhooks-workload_webhook.go-update-7baa]: [`ValidateWorkloadUpdate` and `validateAdmissionUpdate` in `pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/webhooks/workload_webhook.go#L463-L584)
[^pkg-webhooks-workload_webhook.go-podsets-7baa]: [`validateImmutablePodSet` in `pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/webhooks/workload_webhook.go#L648-L665)
[^pkg-workload-podsetscounts.go-7baa]: [`CanReduceMinCountOnScaleDown` in `pkg/workload/podsetscounts.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/workload/podsetscounts.go#L107-L116)
[^pkg-controller-jobframework-reconciler.go-reclaimable-7baa]: [`reconcileReclaimablePods` in `pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L754-L778)
[^pkg-controller-jobframework-reconciler.go-priority-7baa]: [`UpdateWorkloadPriority` in `pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L1803-L1876)
[^pkg-controller-jobframework-workload_names.go-7baa]: [`pkg/controller/jobframework/workload_names.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/workload_names.go#L62-L123)
[^pkg-controller-core-workload_controller.go-podsready-7baa]: [`reconcileNotReadyTimeout` and `triggerDeactivation` in `pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/core/workload_controller.go#L1568-L1632)
[^pkg-scheduler-scheduler.go-gated-7baa]: [`blockPreempt` in `pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/scheduler/scheduler.go#L665-L684)
[^pkg-scheduler-scheduler.go-reason-7baa]: [`requeueAndUpdate` in `pkg/scheduler/scheduler.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/scheduler/scheduler.go#L1580-L1596)
[^pkg-cache-queue-manager.go-7baa]: [`pkg/cache/queue/manager.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/cache/queue/manager.go#L806-L817)
[^pr-19938]: [PR #19938](https://github.com/kubernetes-sigs/kueue/pull/19938)
[^pr-21176]: [PR #21176](https://github.com/kubernetes-sigs/kueue/pull/21176)
[^pr-21587]: [PR #21587](https://github.com/kubernetes-sigs/kueue/pull/21587)
[^pr-17665]: [PR #17665](https://github.com/kubernetes-sigs/kueue/pull/17665)
[^pr-17685]: [PR #17685](https://github.com/kubernetes-sigs/kueue/pull/17685)
[^pr-19692]: [PR #19692](https://github.com/kubernetes-sigs/kueue/pull/19692)
[^pr-19749]: [PR #19749](https://github.com/kubernetes-sigs/kueue/pull/19749)
[^pr-17727]: [PR #17727](https://github.com/kubernetes-sigs/kueue/pull/17727)
[^pr-17810]: [PR #17810](https://github.com/kubernetes-sigs/kueue/pull/17810)
[^issue-14811]: [issue #14811](https://github.com/kubernetes-sigs/kueue/issues/14811)
[^pr-17147]: [PR #17147](https://github.com/kubernetes-sigs/kueue/pull/17147)
[^CHANGELOG-CHANGELOG-0.20.md]: [`CHANGELOG/CHANGELOG-0.20.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.20.md)
[^CHANGELOG-CHANGELOG-0.19.md]: [`CHANGELOG/CHANGELOG-0.19.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/CHANGELOG/CHANGELOG-0.19.md)
[^pr-17269]: [PR #17269](https://github.com/kubernetes-sigs/kueue/pull/17269)
[^pr-17090]: [PR #17090](https://github.com/kubernetes-sigs/kueue/pull/17090)
[^pkg-webhooks-workload_webhook.go]: [`pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/webhooks/workload_webhook.go)
[^pr-16779]: [PR #16779](https://github.com/kubernetes-sigs/kueue/pull/16779)
[^pr-16881]: [PR #16881](https://github.com/kubernetes-sigs/kueue/pull/16881)
[^pr-18338]: [PR #18338](https://github.com/kubernetes-sigs/kueue/pull/18338)
[^pr-18329]: [PR #18329](https://github.com/kubernetes-sigs/kueue/pull/18329)
[^pr-18803]: [PR #18803](https://github.com/kubernetes-sigs/kueue/pull/18803)
[^pr-18723]: [PR #18723](https://github.com/kubernetes-sigs/kueue/pull/18723)
[^issue-18722]: [issue #18722](https://github.com/kubernetes-sigs/kueue/issues/18722)
[^pr-19661]: [PR #19661](https://github.com/kubernetes-sigs/kueue/pull/19661)
[^apis-kueue-v1beta2-workload_types.go]: [`apis/kueue/v1beta2/workload_types.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/apis/kueue/v1beta2/workload_types.go)
[^pkg-controller-constants-constants.go]: [`pkg/controller/constants/constants.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/constants/constants.go#L33)
[^pkg-features-kube_features.go]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/features/kube_features.go#L1192)
[^CHANGELOG-CHANGELOG-0.21.md]: [`CHANGELOG/CHANGELOG-0.21.md`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/CHANGELOG/CHANGELOG-0.21.md)
[^pr-15235]: [PR #15235](https://github.com/kubernetes-sigs/kueue/pull/15235)
[^pr-19687]: [PR #19687](https://github.com/kubernetes-sigs/kueue/pull/19687)
[^pr-19689]: [PR #19689](https://github.com/kubernetes-sigs/kueue/pull/19689)
[^pkg-webhooks-workload_webhook.go-legacy-a3b8]: [`pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/workload_webhook.go#L185-L289)
[^pr-20824]: [PR #20824](https://github.com/kubernetes-sigs/kueue/pull/20824)
[^pr-21036]: [PR #21036](https://github.com/kubernetes-sigs/kueue/pull/21036)
[^pr-21033]: [PR #21033](https://github.com/kubernetes-sigs/kueue/pull/21033)
[^pkg-features-kube_features.go-podsetmeta-a3b8]: [`pkg/features/kube_features.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/features/kube_features.go#L1544-L1546)
[^pkg-webhooks-workload_webhook.go-podsetmeta-a3b8]: [`pkg/webhooks/workload_webhook.go`](https://github.com/kubernetes-sigs/kueue/blob/a3b839e52762f045b814769e0ea8cf9434a12a34/pkg/webhooks/workload_webhook.go#L114-L179)
[^pkg-controller-jobframework-utils.go]: [`NewWorkload` in `pkg/controller/jobframework/utils.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/utils.go#L260-L287)
[^pkg-controller-jobframework-reconciler.go-syncwfpr]: [`SyncWaitForPodsReady` in `pkg/controller/jobframework/reconciler.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/jobframework/reconciler.go#L1746-L1783)
[^pkg-controller-core-workload_controller.go-wfpr]: [`parseWorkloadTimeouts` in `pkg/controller/core/workload_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/7baadf04d934f0f6dc6862cbd63ba953c5fb85da/pkg/controller/core/workload_controller.go#L2208-L2226)
[^pr-18931]: [PR #18931](https://github.com/kubernetes-sigs/kueue/pull/18931)
[^pkg-util-limitrange-limitrange.go]: [`ValidatePodSpec` in `pkg/util/limitrange/limitrange.go`](https://github.com/kubernetes-sigs/kueue/blob/0d9e89905562e440c7d9bd2e6c784a57ea82238d/pkg/util/limitrange/limitrange.go#L142-L158)
