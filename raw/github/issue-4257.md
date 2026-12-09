---
kind: issue
number: 4257
title: "Support [ResourceFlavor|TAS Node] Taints with effect=PreferNoSchedule"
url: "https://github.com/kubernetes-sigs/kueue/issues/4257"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-14T13:15:25Z
updated: 2026-11-16T16:22:04Z
closed: 2026-11-16T16:22:02Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 16
---

# Issue #4257: Support [ResourceFlavor|TAS Node] Taints with effect=PreferNoSchedule

## Description

**What would you like to be added**:
It would be great to consider supporting Taints and Tolerations with [`effect: PreferNoSchedule`](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/#concepts) when flavor assigner and TAS assigns flavor to workloads.

**Why is this needed**:
Currently, we respect the Node Taints on [ResourceFlavor Taints](https://kueue.sigs.k8s.io/docs/concepts/resource_flavor/#resourceflavor-taints), and Node Taints on TopologyAwareScheduling as well.

But, we respect only `NoSchedule` and `NoExecute` effects and do not evaluate `PreferNoSchedule` in the following:

Basic FlavorAssigning: https://github.com/kubernetes-sigs/kueue/blob/c623953d87e76110929779e64eaa4aad03445f56/pkg/scheduler/flavorassigner/flavorassigner.go#L492-L494
TAS: https://github.com/kubernetes-sigs/kueue/blob/c623953d87e76110929779e64eaa4aad03445f56/pkg/cache/tas_flavor_snapshot.go#L499-L501

**Completion requirements**:
I guess that we can look at what kube-scheduler do for `effect:PreferNoSchedule`, and then introduce the similar mechanism to Kueue as commonize solution across Flavor (ResourceFlavor Taints) and TAS Node selection.

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-14T13:15:25Z · @tenzen-y labels: added `kind/feature`
- 2025-02-14T13:19:43Z · @tenzen-y referenced in PR [#4258](https://github.com/kubernetes-sigs/kueue/pull/4258)
- 2025-02-14T14:13:24Z · @tenzen-y referenced in PR [#4259](https://github.com/kubernetes-sigs/kueue/pull/4259)
- 2025-05-15T13:34:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-2883841366)
- 2025-05-15T13:34:39Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-05-15T13:39:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-2883857053)

/remove-lifecycle stale

- 2025-05-15T13:39:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-08-13T14:24:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3184152831)
- 2025-08-13T14:24:53Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-13T14:32:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3184185505)

/remove-lifecycle stale

- 2025-08-13T14:32:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-11-11T14:39:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3517227460)
- 2025-11-11T14:39:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-12-11T15:34:36Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3642494632)
- 2025-12-11T15:34:39Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-01-10T16:05:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3733101207)
- 2026-01-10T16:05:10Z · @k8s-ci-robot closed this (not_planned)
- 2026-01-10T16:05:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3733101829)

### 2026-01-11T06:25:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3734084382)

/reopen
/remove-lifecycle rotten

- 2026-01-11T06:25:44Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-3734084424)
- 2026-01-11T06:25:44Z · @k8s-ci-robot reopened this
- 2026-01-11T06:25:45Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-11T06:42:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-4228363430)
- 2026-04-11T06:42:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-13T05:28:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-4234053884)

/remove-lifecycle stale

- 2026-04-13T05:28:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-12T05:35:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-4950105193)
- 2026-07-12T05:35:34Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-13T03:58:11Z · @Narwhal-fish referenced in PR [#17108](https://github.com/kubernetes-sigs/kueue/pull/17108)
- 2026-10-17T15:22:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-6235670469)
- 2026-10-17T15:22:02Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-11-16T16:21:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-6922173176)
- 2026-11-16T16:22:02Z · @kubernetes-prow closed this (not_planned)
- 2026-11-16T16:22:03Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4257#issuecomment-6922176996)
