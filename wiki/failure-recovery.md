---
type: Feature
title: Failure Recovery
description: "Kueue's opt-in failure recovery mechanism detects and force-deletes zombie pods — pods stuck in `Terminating` after a node failure — so that job replacement pods can start and quota is not wasted."
tags: [operator-tooling]
sources:
  - id: keps-6757-failure-recovery-README.md
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6757-failure-recovery/README.md
  - id: keps-6757-failure-recovery-kep.yaml
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6757-failure-recovery/kep.yaml
  - id: pkg-controller-failurerecovery-failurerecovery.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/failurerecovery/failurerecovery.go
  - id: pkg-controller-failurerecovery-pod_termination_controller.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/failurerecovery/pod_termination_controller.go
  - id: pr-16033
    resource: https://github.com/kubernetes-sigs/kueue/pull/16033
  - id: pr-17087
    resource: https://github.com/kubernetes-sigs/kueue/pull/17087
  - id: pr-18032
    resource: https://github.com/kubernetes-sigs/kueue/pull/18032
  - id: issue-16497
    resource: https://github.com/kubernetes-sigs/kueue/issues/16497
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L212
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L212
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L136
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L136
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L119
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L119
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L221
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L221
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L270
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L270
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L50
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L50
  - id: cmd-kueue-app-server.go-L470
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L470
  - id: cmd-kueue-app-server.go-L432
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L432
  - id: test-integration-singlecluster-controller-failurerecovery-suite_test.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/test/integration/singlecluster/controller/failurerecovery/suite_test.go#L63
  - id: pr-10463
    resource: https://github.com/kubernetes-sigs/kueue/pull/10463
  - id: pr-7312
    resource: https://github.com/kubernetes-sigs/kueue/pull/7312
  - id: pr-9651
    resource: https://github.com/kubernetes-sigs/kueue/pull/9651
  - id: pr-9651-rename
    resource: https://github.com/kubernetes-sigs/kueue/pull/9651#issuecomment-3992747679
  - id: pr-9651-retry
    resource: https://github.com/kubernetes-sigs/kueue/pull/9651#discussion_r2878253139
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-354e
    resource: https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/failurerecovery/pod_termination_controller.go#L184-L219
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-L251
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/failurerecovery/pod_termination_controller.go#L251
  - id: pkg-controller-failurerecovery-pod_termination_controller.go-48a2
    resource: https://github.com/kubernetes-sigs/kueue/blob/48a2c7d3dca3f347268566c76608f712ebe41a7d/pkg/controller/failurerecovery/pod_termination_controller.go
  - id: pr-10853
    resource: https://github.com/kubernetes-sigs/kueue/pull/10853
  - id: pkg-controller-core-leader_aware_reconciler.go
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/core/leader_aware_reconciler.go#L45
  - id: pkg-controller-core-workload_controller.go-L2263
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/core/workload_controller.go#L2263
  - id: apis-config-v1beta2-configuration_types.go-L353
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/apis/config/v1beta2/configuration_types.go#L353
  - id: pkg-controller-jobframework-reconciler.go-L794
    resource: https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/reconciler.go#L794
generated: { by: kueue-llm-wiki/claude, at: "2027-01-02T09:39:21Z" }
x-code-commit: "6fb14d21a590e0f8c0c0eaa94795cedf06e2947d"
---

# Failure Recovery

> **Stage: Alpha** — Feature gate `FailureRecoveryPolicy`, disabled by default.[^keps-6757-failure-recovery-kep.yaml]

## The zombie pod problem

When a node loses its `kubelet` heartbeat:

1. After `node-monitor-grace-period` (~50 s), the node gets the `node.kubernetes.io/unreachable` taint.
2. Pods get an automatic 5-minute toleration for that taint.
3. After the toleration expires, the control plane sets `deletionTimestamp` on the pods.
4. After `deletionGracePeriodSeconds` (~30 s), the `kubelet` should send `SIGKILL` — but it can't because it's offline.
5. The pod is stuck in `Terminating` indefinitely.

[^keps-6757-failure-recovery-README.md]

For `batch/v1` Jobs with `podReplacementPolicy: Failed`, Kubernetes will not start a replacement pod until the stuck pod is actually gone. The job — and its Kueue quota reservation — are blocked.[^keps-6757-failure-recovery-README.md]

## Solution: force-delete after a grace period

The failure recovery controller (`TerminatingPodReconciler`) force-deletes a Pod when all of these are true[^pkg-controller-failurerecovery-pod_termination_controller.go-L212][^pkg-controller-failurerecovery-pod_termination_controller.go-L136]:

- The Pod has the annotation `kueue.x-k8s.io/safe-to-forcefully-delete: "true"`.
- The Pod has a `deletionTimestamp`, and that time is more than 1 minute in the past.
- The node of the Pod (`spec.nodeName`) has the `node.kubernetes.io/unreachable` taint.

**Correction (2026-12-09)**: this page previously said that the controller watches only Pods of Kueue-managed Workloads. The code checks only the annotation and the `deletionTimestamp` (`podEligibleForTermination`). It does not check a queue name or a Workload. Any annotated Pod in the cluster qualifies[^pkg-controller-failurerecovery-pod_termination_controller.go-L212].

### Reconcile flow

```mermaid
flowchart TD
    P["Pod event: Pod becomes eligible"] --> R
    N["Node event: unreachable taint added"] -->|"mapNodeToPods (index spec.nodeName)"| R
    R["Reconcile"] --> E{"eligible?"}
    E -->|no| X["stop"]
    E -->|yes| T{"deletionTimestamp + 1 min passed?"}
    T -->|no| Q["RequeueAfter remaining time"]
    T -->|yes| U{"node has unreachable taint?"}
    U -->|no| X
    U -->|yes| S["PatchStatus: phase Failed if not terminated,<br/>condition KueueFailureRecovery"]
    S --> D["Delete with GracePeriodSeconds 0"]
```

1. The Pod watch enqueues a Pod on create, or on an update that makes the Pod eligible. The Node watch enqueues the eligible Pods of a node when the node gets the `unreachable` taint. It also does this on a create event for a node that already has the taint, for example when Kueue starts[^pkg-controller-failurerecovery-pod_termination_controller.go-L119][^pkg-controller-failurerecovery-pod_termination_controller.go-L221][^pkg-controller-failurerecovery-pod_termination_controller.go-L251].
2. `Reconcile` reads the Pod again and checks that it is still eligible.
3. If the threshold (`deletionTimestamp` + `forcefulTerminationGracePeriod`) is in the future, it requeues the Pod for the remaining time.
4. It reads the node. If the node is not found, or has no `unreachable` taint, it stops.
5. It patches the Pod status. It sets the phase to `Failed` if the Pod is not in a terminal phase. It sets the Pod condition `KueueFailureRecovery` with reason `KueueForcefullyDeleted`.
6. It sends a Warning event only if the condition changed (pr-16033).
7. It deletes the Pod with `GracePeriodSeconds: 0`. This removes the Pod from etcd[^pkg-controller-failurerecovery-pod_termination_controller.go-L136].

This unblocks the Job controller, which then starts replacement pods.[^keps-6757-failure-recovery-README.md]

History: PR #10463 (milestone v0.18) added the Node watch. Before it, the controller reconciled a Pod only from Pod events. A node can get the `unreachable` taint after the threshold passes. Then step 4 stopped, nothing queued the Pod again, and the Pod stayed `Terminating`[^pr-10463].

### Wiring and RBAC

- `cmd/kueue/app/server.go` calls `failurerecovery.SetupControllers` only when the `FailureRecoveryPolicy` gate is on[^cmd-kueue-app-server.go-L470][^pkg-controller-failurerecovery-failurerecovery.go].
- The controller has `NeedLeaderElection: false`, and `core.WithLeadingManager` wraps it. Thus, when leader election is on, only the leader acts. The other replicas requeue the request after the lease duration. When leader election is off, `core.WithLeadingManager` does not wrap the controller[^pkg-controller-core-leader_aware_reconciler.go]. `MaxConcurrentReconciles` comes from the Pod entry of `GroupKindConcurrency`[^pkg-controller-failurerecovery-pod_termination_controller.go-L270].
- The RBAC markers give `get`, `list`, `watch` and `delete` on Pods, `get` and `patch` on `pods/status`, and `get`, `list` and `watch` on Nodes[^pkg-controller-failurerecovery-pod_termination_controller.go-L50].

### Dependency on the TAS index (latent)

`mapNodeToPods` lists Pods with the field index `spec.nodeName` (`indexer.PodNodeNameKey`). Only `tasindexer.SetupIndexes` registers this index, and the manager calls it only when the `TopologyAwareScheduling` gate is on[^pkg-controller-failurerecovery-pod_termination_controller.go-L221][^cmd-kueue-app-server.go-L432]. TAS is Beta and on by default, so a default install works.

If an admin turns TAS off, the List in `mapNodeToPods` fails, and the Node trigger does nothing. Then a Pod whose threshold passed before the taint came is not reconciled again. The integration suite registers the TAS indexes directly, so the tests do not show this dependency[^test-integration-singlecluster-controller-failurerecovery-suite_test.go]. This is an inference from the code. No issue reports it.

### Pods already in a terminal phase

The original implementation only handled pods still in `Running` (or `Pending`) when the node went unreachable. In production, kubelet can sometimes transition a pod to `Failed` (or `Succeeded`) just before losing its connection — the pod ends up in a terminal phase but with the kubelet unavailable to issue the final force-delete. JobSet's foreground cascade deletion of the parent Job then blocks on that ghost pod indefinitely.

[PR #10853](https://github.com/kubernetes-sigs/kueue/pull/10853) (cherry-picked to release-0.16, release-0.17 in v0.16.7 / v0.17.2; KEP-6757 follow-up [PR #10854](https://github.com/kubernetes-sigs/kueue/pull/10854)) extends the controller so a pod that is **already in `Failed` or `Succeeded` phase**, scheduled on an unreachable node, with the `safe-to-forcefully-delete` annotation, is also force-deleted. The same opt-in/feature-gate gating applies. Tracked in [issue #10847](https://github.com/kubernetes-sigs/kueue/issues/10847).

### History: from phase change to forced delete (PR #7312, PR #9651)

- PR #7312 (milestone v0.15, fixes issue #6757) added the controller behind the Alpha `FailureRecoveryPolicy` gate. That version only moved a stuck Pod to the `Failed` phase. Its annotation was `kueue.x-k8s.io/safe-to-forcefully-terminate`, which PR #9651 renamed[^pr-7312].
- PR #9651 (milestone v0.17, fixes issue #9649) added the `Delete` call with `GracePeriodSeconds: 0` and the `delete` verb in the RBAC markers. Without it, a stuck Pod in `Failed` phase still blocked a foreground (propagating) deletion of its owner[^pr-9651].
- The same PR renamed the annotation to `kueue.x-k8s.io/safe-to-forcefully-delete`, because the controller now deletes the Pod from etcd. The reviewers accepted the rename because the gate is Alpha[^pr-9651-rename]. A Pod with only the old annotation is not eligible on main: `podEligibleForTermination` reads only `SafeToForcefullyDeleteAnnotationKey`[^pkg-controller-failurerecovery-pod_termination_controller.go-354e].
- The same PR also let some terminated Pods reach the reconcile again, so that a failed `Delete` call is retried. The merged code accepted a terminated Pod only if it already had the `KueueFailureRecovery` condition[^pkg-controller-failurerecovery-pod_termination_controller.go-48a2]. A review comment describes a wider change, for all `Failed` Pods[^pr-9651-retry]. PR #10853 removed the phase check[^pr-10853]. On main, `podEligibleForTermination` checks only the annotation and the `deletionTimestamp`, not the phase. The status patch sets `Failed` only if the Pod is not terminated, and `Delete` ignores `NotFound`[^pkg-controller-failurerecovery-pod_termination_controller.go-354e].

## Opt-in: the safe-to-forcefully-delete annotation

**Both** the cluster admin (feature gate) and the user (pod annotation) must opt in:

```yaml
apiVersion: batch/v1
kind: Job
spec:
  template:
    metadata:
      annotations:
        kueue.x-k8s.io/safe-to-forcefully-delete: "true"
```

Only pods carrying this annotation are affected. Without it, Kueue leaves the pod alone even when the feature gate is enabled.[^keps-6757-failure-recovery-README.md]

## Grace period

The controller force-deletes a pod 1 minute after its `deletionTimestamp` (the end of `deletionGracePeriodSeconds`). The default of `forcefulTerminationGracePeriod` is `time.Minute`. `WithForcefulTerminationGracePeriod` can change it, but only tests use that option: `SetupControllers` does not pass it, and the Configuration API has no field for it. KEP-6757 does not promise a configurable value for Beta. It only says that Beta will "re-evaluate the introduction of the `FailureRecoveryPolicy` API". This is a KEP plan, not implemented.[^keps-6757-failure-recovery-README.md][^pkg-controller-failurerecovery-pod_termination_controller.go]

## Interaction with gang scheduling

For gang-scheduled workloads (e.g. JobSet with `WaitForPodsReady`), a single zombie pod can block the entire job from completing. Force-deleting it unblocks the replacement, but Kueue can still evict the Workload. When a running Workload loses a ready Pod, `PodsReady` changes to `False` with reason `WaitForRecovery`. If the Pods are not ready again within `recoveryTimeout`, Kueue evicts and requeues the Workload[^pkg-controller-core-workload_controller.go-L2263]. The default of `recoveryTimeout` is the value of `timeout`, and `0s` turns the check off[^apis-config-v1beta2-configuration_types.go-L353]. The failure recovery controller does not read or change these timers. See [gang-scheduling](gang-scheduling.md) and [admission](admission.md).

## Risk: premature replacement

Force-deleting a pod does not guarantee the original pod actually stopped. On a network-partitioned node (not a crashed node), the pod may still be running and writing to shared storage. The annotation is the user's declaration that this race condition is acceptable for their workload.[^keps-6757-failure-recovery-README.md]

## Duplicate condition and event on retried force-deletes (pr-16033)

With `FailureRecoveryPolicy` enabled, every reconcile of a Pod still stuck in termination re-ran the forceful delete and added another `KueueFailureRecovery` Pod condition plus another `KueueForcefullyDeleted` warning event. Pod deletion is still retried normally, but the condition is now set **once** and the event is emitted only when the condition actually changes[^pr-16033]. Expect one condition and one event per zombie Pod, not a growing list. See also [wait-for-pods-ready](wait-for-pods-ready.md) for the `WaitForRecovery` timer that runs alongside.

## Related: quota held by stuck-terminating pod-group Pods

Separately from forced deletion, the Pod integration stops counting a Running but terminating Pod as *active* for quota once its `deletionTimestamp` (already the end of the grace period) has passed. Since #16076, the grace period is no longer added a second time. If the Workload of a pod group is evicted and the last active Pods are stuck on a lost node, the group releases its quota at the next reconcile after the deadline. Without an eviction, the deadline alone does not release the quota: `reconcileEvicted` clears the admission only for a Workload with the `Evicted` condition[^pkg-controller-jobframework-reconciler.go-L794]. See [pod-group: PodGroup activity at the Pod deletion deadline](pod-group.md#podgroup-activity-at-the-pod-deletion-deadline)[^pr-17087].

## Reported grace period is correct (pr-18032)

The `KueueFailureRecovery` condition and the Warning event reported the wrong grace period for Pods with non-zero `deletionGracePeriodSeconds`: the value is in seconds but was formatted as a `time.Duration`. It is converted to a duration and the message now reports the correct combined grace period (pod's `deletionGracePeriodSeconds` plus the 1 minute forceful-termination threshold). The termination logic itself was unaffected[^pr-18032][^issue-16497].

## Related pages

- [workload](workload.md)
- [gang-scheduling](gang-scheduling.md)
- [admission](admission.md)
- [integration-plain-pod](integration-plain-pod.md)
- [feature-gates](feature-gates.md)
- [testing](testing.md)

[^keps-6757-failure-recovery-kep.yaml]: [`keps/6757-failure-recovery/kep.yaml`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6757-failure-recovery/kep.yaml)
[^pr-10463]: [PR #10463](https://github.com/kubernetes-sigs/kueue/pull/10463)
[^pr-7312]: [PR #7312](https://github.com/kubernetes-sigs/kueue/pull/7312)
[^pr-9651]: [PR #9651](https://github.com/kubernetes-sigs/kueue/pull/9651)
[^pr-9651-rename]: [PR #9651 comment by mimowo](https://github.com/kubernetes-sigs/kueue/pull/9651#issuecomment-3992747679)
[^pr-9651-retry]: [PR #9651 review thread](https://github.com/kubernetes-sigs/kueue/pull/9651#discussion_r2878253139)
[^pkg-controller-failurerecovery-pod_termination_controller.go-354e]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L184-L219`](https://github.com/kubernetes-sigs/kueue/blob/354e0027ed279b81d332a8688f1045f579cae25e/pkg/controller/failurerecovery/pod_termination_controller.go#L184-L219)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L251]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L251`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/failurerecovery/pod_termination_controller.go#L251)
[^pkg-controller-failurerecovery-pod_termination_controller.go-48a2]: [`pkg/controller/failurerecovery/pod_termination_controller.go` at the merge of PR #9651](https://github.com/kubernetes-sigs/kueue/blob/48a2c7d3dca3f347268566c76608f712ebe41a7d/pkg/controller/failurerecovery/pod_termination_controller.go)
[^pr-10853]: [PR #10853](https://github.com/kubernetes-sigs/kueue/pull/10853)
[^pkg-controller-core-leader_aware_reconciler.go]: [`pkg/controller/core/leader_aware_reconciler.go#L45`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/core/leader_aware_reconciler.go#L45)
[^pkg-controller-core-workload_controller.go-L2263]: [`pkg/controller/core/workload_controller.go#L2263`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/core/workload_controller.go#L2263)
[^apis-config-v1beta2-configuration_types.go-L353]: [`apis/config/v1beta2/configuration_types.go#L353`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/apis/config/v1beta2/configuration_types.go#L353)
[^pkg-controller-jobframework-reconciler.go-L794]: [`pkg/controller/jobframework/reconciler.go#L794`](https://github.com/kubernetes-sigs/kueue/blob/6fb14d21a590e0f8c0c0eaa94795cedf06e2947d/pkg/controller/jobframework/reconciler.go#L794)
[^keps-6757-failure-recovery-README.md]: [`keps/6757-failure-recovery/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6757-failure-recovery/README.md)
[^pkg-controller-failurerecovery-pod_termination_controller.go]: [`pkg/controller/failurerecovery/pod_termination_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/failurerecovery/pod_termination_controller.go)
[^pr-16033]: [PR #16033](https://github.com/kubernetes-sigs/kueue/pull/16033)
[^pr-17087]: [PR #17087](https://github.com/kubernetes-sigs/kueue/pull/17087)
[^pr-18032]: [PR #18032](https://github.com/kubernetes-sigs/kueue/pull/18032)
[^issue-16497]: [issue #16497](https://github.com/kubernetes-sigs/kueue/issues/16497)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L212]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L212`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L212)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L136]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L136`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L136)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L119]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L119`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L119)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L221]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L221`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L221)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L270]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L270`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L270)
[^pkg-controller-failurerecovery-pod_termination_controller.go-L50]: [`pkg/controller/failurerecovery/pod_termination_controller.go#L50`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/pod_termination_controller.go#L50)
[^cmd-kueue-app-server.go-L470]: [`cmd/kueue/app/server.go#L470`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L470)
[^cmd-kueue-app-server.go-L432]: [`cmd/kueue/app/server.go#L432`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/cmd/kueue/app/server.go#L432)
[^test-integration-singlecluster-controller-failurerecovery-suite_test.go]: [`test/integration/singlecluster/controller/failurerecovery/suite_test.go#L63`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/test/integration/singlecluster/controller/failurerecovery/suite_test.go#L63)
[^pkg-controller-failurerecovery-failurerecovery.go]: [`pkg/controller/failurerecovery/failurerecovery.go`](https://github.com/kubernetes-sigs/kueue/blob/272f3f31d96bb09592f285fb2b36d5b6f29e3fb5/pkg/controller/failurerecovery/failurerecovery.go#L27)
