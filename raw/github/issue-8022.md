---
kind: issue
number: 8022
title: "Make scheduling of the \"stuck\" pod termination reconciler more explicit"
url: "https://github.com/kubernetes-sigs/kueue/issues/8022"
state: closed
state_reason: completed
author: kshalot
author_association: MEMBER
created: 2025-12-01T14:55:19Z
updated: 2026-04-30T11:32:29Z
closed: 2026-04-30T11:32:29Z
labels: ["kind/cleanup", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["kshalot", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #8022: Make scheduling of the "stuck" pod termination reconciler more explicit

## Description

**What would you like to be cleaned**:
As of release v0.15, there is an edge case in the implementation of [TerminatingPodReconciler](https://github.com/kubernetes-sigs/kueue/blob/65a1a41810980a725aab465076de7b8150be908d/pkg/controller/failurerecovery/pod_termination_controller.go) - if the affected node becomes tainted with `node.kubernetes.io/unreachable` after [taint existence check](https://github.com/kubernetes-sigs/kueue/blob/65a1a41810980a725aab465076de7b8150be908d/pkg/controller/failurerecovery/pod_termination_controller.go#L154-L157), the controller relies on the pods running on that node [being marked as not ready](https://github.com/kubernetes/kubernetes/blob/9998041e0ffe0dd3f2abab3b9f95505c4402bf14/pkg/controller/nodelifecycle/node_lifecycle_controller.go#L759) to re-trigger the reconciliation. This behavior could be made more explicit by watching node events or re-queueing after `node-monitor-grace-period`. Alternatively, the code could be restructured/documented/instrumented to make this dependency clear.

**Note:** With the default settings, it's unlikely that this behavior would manifest in practice. This would mean that:
1. The pod's `deletionTimestamp` is set.
2. The pod's `deletionGracePeriodSeconds` (30 seconds) elapsed.
3. The `forcefulTerminationGracePeriod` (60 seconds) elapsed.
4. The node is not unreachable.

For all 4 things to happen at the same time, either:
1. The node became reachable again and the pod shouldn't be forcefully terminated. This might happen if the node is flapping.
2. With non default settings, if the `node_monitor_grace_period` is longer than `deletionGracePeriodSeconds + forcefulTerminationGracePeriod`. Then the total grace period will elapse before the node is marked as unreachable.
3. With default settings, there may be some very obscure case where this happens (if the process is not killed by SIGKILL for example, maybe the kubelet goes down at the exact right moment etc.), but it's harder to consider here. For example:
    1. `deletionTimestamp` is set.
    2. (after 30s) `deletionGracePeriodSeconds` elapses. `SIGKILL` is sent.
    3. (after 11s) The `kubelet` pings the control plane (heartbeat). It did not manage to send the update about the processes of the pod, so from the control plane's perspective they are still terminating. The `kubelet` goes down immediately after the heartbeat.
    4. (after 49s) The `forcefulTerminationGracePeriod` elapses, the reconciler is run and stops at the [taint check which is false](https://github.com/kubernetes-sigs/kueue/blob/65a1a41810980a725aab465076de7b8150be908d/pkg/controller/failurerecovery/pod_termination_controller.go#L154-L157).
    5. (after 1s) `node_monitor_grace_period` elapses, the node is not in a ready state and the `unreachable` taint is added.

**Why is this needed**:
To make the feature more maintainable and make debugging easier in case a user encounters some unexpected behavior.

## Timeline

- 2025-12-01T14:55:20Z · @kshalot labels: added `kind/cleanup`

### 2025-12-19T09:43:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8022#issuecomment-3674321795)

/priority important-longterm

- 2025-12-19T09:43:23Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-03-19T10:46:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8022#issuecomment-4089249868)
- 2026-03-19T10:46:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T10:48:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8022#issuecomment-4089263744)

/remove-lifecycle stale

- 2026-03-19T10:48:41Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-30T11:32:29Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8022#issuecomment-4352093778)

I think this is not relevant anymore, thanks to [#10463](https://github.com/kubernetes-sigs/kueue/pull/10463) which watches node events. So if the node taints are changing, we trigger reconciles for its pods.

- 2026-04-30T11:32:29Z · @kshalot closed this (completed)
