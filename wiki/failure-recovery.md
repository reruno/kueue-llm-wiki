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
generated: { by: kueue-llm-wiki/agent, at: "2026-11-24T00:00:00Z" }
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

Kueue's failure recovery controller watches pods belonging to Kueue-managed workloads. When a pod's `deletionTimestamp` passed more than a fixed 1-minute threshold ago, the pod is on a node with the `node.kubernetes.io/unreachable` taint, **and** the pod has the opt-in annotation, Kueue:

1. Moves the pod to the `Failed` phase (writes status update).
2. Force-deletes the pod (removes it from etcd).

This unblocks the Job controller, which then starts replacement pods.[^keps-6757-failure-recovery-README.md][^pkg-controller-failurerecovery-pod_termination_controller.go]

### Pods already in a terminal phase

The original implementation only handled pods still in `Running` (or `Pending`) when the node went unreachable. In production, kubelet can sometimes transition a pod to `Failed` (or `Succeeded`) just before losing its connection — the pod ends up in a terminal phase but with the kubelet unavailable to issue the final force-delete. JobSet's foreground cascade deletion of the parent Job then blocks on that ghost pod indefinitely.

[PR #10853](https://github.com/kubernetes-sigs/kueue/pull/10853) (cherry-picked to release-0.16, release-0.17 in v0.16.7 / v0.17.2; KEP-6757 follow-up [PR #10854](https://github.com/kubernetes-sigs/kueue/pull/10854)) extends the controller so a pod that is **already in `Failed` or `Succeeded` phase**, scheduled on an unreachable node, with the `safe-to-forcefully-delete` annotation, is also force-deleted. The same opt-in/feature-gate gating applies. Tracked in [issue #10847](https://github.com/kubernetes-sigs/kueue/issues/10847).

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

The controller force-deletes a pod 1 minute after its `deletionTimestamp` (the end of `deletionGracePeriodSeconds`). The threshold is hard-coded (`forcefulTerminationGracePeriod`); making it configurable is planned for Beta.[^keps-6757-failure-recovery-README.md][^pkg-controller-failurerecovery-pod_termination_controller.go]

## Interaction with gang scheduling

For gang-scheduled workloads (e.g. JobSet with `WaitForPodsReady`), a single zombie pod can block the entire job from completing. Force-deleting it unblocks the replacement, but the job may still need to re-queue depending on the restart policy. The re-queue is handled by [gang-scheduling](gang-scheduling.md) and [admission](admission.md) logic: if the workload's `PodsReady` condition times out, the workload is evicted and goes back to the pending queue.[^keps-6757-failure-recovery-README.md]

## Risk: premature replacement

Force-deleting a pod does not guarantee the original pod actually stopped. On a network-partitioned node (not a crashed node), the pod may still be running and writing to shared storage. The annotation is the user's declaration that this race condition is acceptable for their workload.[^keps-6757-failure-recovery-README.md]

## Duplicate condition and event on retried force-deletes (pr-16033)

With `FailureRecoveryPolicy` enabled, every reconcile of a Pod still stuck in termination re-ran the forceful delete and added another `KueueFailureRecovery` Pod condition plus another `KueueForcefullyDeleted` warning event. Pod deletion is still retried normally, but the condition is now set **once** and the event is emitted only when the condition actually changes[^pr-16033]. Expect one condition and one event per zombie Pod, not a growing list. See also [wait-for-pods-ready](wait-for-pods-ready.md) for the `WaitForRecovery` timer that runs alongside.

## Related: quota held by stuck-terminating pod-group Pods

Separately from forced deletion, the Pod integration stops counting a Running but terminating Pod as *active* for quota once its `deletionTimestamp` (already the end of the grace period) has passed. Since #16076, the grace period is no longer added a second time. A pod group stuck on a lost node therefore releases its quota at the next reconcile after the deadline. See [integration-plain-pod: PodGroup activity at the Pod deletion deadline](integration-plain-pod.md#podgroup-activity-at-the-pod-deletion-deadline)[^pr-17087].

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
[^keps-6757-failure-recovery-README.md]: [`keps/6757-failure-recovery/README.md`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/keps/6757-failure-recovery/README.md)
[^pkg-controller-failurerecovery-pod_termination_controller.go]: [`pkg/controller/failurerecovery/pod_termination_controller.go`](https://github.com/kubernetes-sigs/kueue/blob/aa00a0998da23adec342d11458b302b8c270c213/pkg/controller/failurerecovery/pod_termination_controller.go)
[^pr-16033]: [PR #16033](https://github.com/kubernetes-sigs/kueue/pull/16033)
[^pr-17087]: [PR #17087](https://github.com/kubernetes-sigs/kueue/pull/17087)
[^pr-18032]: [PR #18032](https://github.com/kubernetes-sigs/kueue/pull/18032)
[^issue-16497]: [issue #16497](https://github.com/kubernetes-sigs/kueue/issues/16497)
