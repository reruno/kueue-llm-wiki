---
kind: issue
number: 3762
title: "Serving-aware partial preemption of workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/3762"
state: closed
state_reason: not_planned
author: mimowo
author_association: MEMBER
created: 2024-12-06T16:26:30Z
updated: 2026-07-04T19:46:01Z
closed: 2026-07-04T19:46:00Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["jasonliu747", "kannon92", "mimowo", "mwysokin", "sohankunkerkar", "tenzen-y"]
mentioned: ["ichekrygin", "kannon92", "mimowo", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 30
---

# Issue #3762: Serving-aware partial preemption of workloads

## Description

**What would you like to be added**:

Serving workloads are different than training - they can be easily trimmed - a Deployment can run at 70% or 50% of Pods. This is different to most AI training workloads, where all Pods need to run. We want to leverage this fact and optimize preemptions.

In particular, when a new high priority workload comes in and we have multiple serving workloads, we want to distribute the preemptions across the serving workloads, rather than preempting one completely.

Note that this is also related to the partial preemption for batch workloads: https://github.com/kubernetes-sigs/kueue/issues/975. We may consider having a solution which solves both problems, but for now it seems reasonable to have this dedicated issue, emphasizing that serving workloads are special in this regard.

**Why is this needed**:

To improve experience of hosting mix of training and inference workloads. When the high-priority workload comes, we can make room for it by trimming multiple serving workloads, rather than preempting completely one.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-12-06T16:26:30Z · @mimowo labels: added `kind/feature`
- 2024-12-06T16:26:40Z · @mimowo changed the title from "Serving-aware preemption of workloads"

### 2024-12-06T16:26:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-2523678132)

cc @mwielgus @mwysokin @tenzen-y

- 2024-12-06T16:29:08Z · @mimowo referenced in issue [#975](https://github.com/kubernetes-sigs/kueue/issues/975)
- 2025-03-06T17:01:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-2704425520)
- 2025-03-06T17:01:59Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-06T23:41:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-2705181314)

/remove-lifecycle stale

- 2025-03-06T23:41:24Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-05T00:10:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-2942093713)
- 2025-06-05T00:10:06Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-05T00:47:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3037512426)
- 2025-07-05T00:47:43Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-08-04T00:54:34Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3148838400)
- 2025-08-04T00:54:38Z · @k8s-ci-robot closed this (not_planned)
- 2025-08-04T00:54:39Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3148838465)

### 2025-08-12T14:12:21Z · @jasonliu747 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3179526011)

/reopen

- 2025-08-12T14:12:25Z · @k8s-ci-robot (bot): @jasonliu747: You can't reopen an issue/PR unless you authored it or you are a collaborator. · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3179526379)

### 2025-08-25T19:14:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3221436527)

/reopen

- 2025-08-25T19:14:23Z · @k8s-ci-robot reopened this
- 2025-08-25T19:14:24Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3221436726)

### 2025-08-25T20:08:54Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3221588480)

Does anyone happen to know if the introduction of WorkloadSlices brings us closer to this feature? @kannon92 @mimowo @tenzen-y @ichekrygin

### 2025-08-26T09:48:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3223452711)

> Does anyone happen to know if the introduction of WorkloadSlices brings us closer to this feature? [@kannon92](https://github.com/kannon92) [@mimowo](https://github.com/mimowo) [@tenzen-y](https://github.com/tenzen-y) [@ichekrygin](https://github.com/ichekrygin)

@mwysokin I would like to establish the baseline in https://github.com/kubernetes-sigs/kueue/issues/975 based on ResizeRequest (https://github.com/kubernetes-sigs/kueue/issues/5897), then we can introduce a more serving workload-optimized strategy.

- 2025-09-25T10:15:52Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3333263538)
- 2025-09-25T10:15:58Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3333264264)
- 2025-09-25T10:15:58Z · @k8s-ci-robot closed this (not_planned)

### 2025-09-25T10:24:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3333294692)

/reopen

- 2025-09-25T10:24:29Z · @k8s-ci-robot reopened this
- 2025-09-25T10:24:30Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3333294987)

### 2025-09-25T10:24:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3333295273)

/remove-lifecycle rotten

- 2025-09-25T10:24:38Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-12-17T15:13:39Z · @kannon92 referenced in kubernetes/enhancements PR [#5711](https://github.com/kubernetes/enhancements/pull/5711)
- 2025-12-24T11:04:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3689488874)
- 2025-12-24T11:04:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-23T11:55:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3789906674)
- 2026-01-23T11:55:41Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-22T12:53:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3940890781)
- 2026-02-22T12:53:19Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-22T12:53:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3940890891)

### 2026-02-22T13:53:53Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3940992476)

/reopen

I've been asking around about this feature. At least for vllm based serving I hear there is work going on in upstream vllm to make it handle graceful shutdowns better.

Partial preemption could be interesting but it seems that the logic around scaling down prefill/decode workloads is subtle and not that clearly defined yet.

- 2026-02-22T13:53:58Z · @k8s-ci-robot (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-3940992585)
- 2026-02-22T13:53:58Z · @k8s-ci-robot reopened this
- 2026-03-24T13:55:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-4118513663)
- 2026-03-24T13:55:29Z · @k8s-ci-robot closed this (not_planned)
- 2026-03-24T13:55:30Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-4118514504)

### 2026-06-04T19:22:24Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-4625382968)

/reopen

- 2026-06-04T19:22:29Z · @k8s-ci-robot reopened this
- 2026-06-04T19:22:30Z · @k8s-ci-robot (bot): @sohankunkerkar: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-4625384022)
- 2026-06-04T19:29:26Z · @sohankunkerkar referenced in issue [#11952](https://github.com/kubernetes-sigs/kueue/issues/11952)
- 2026-07-04T19:45:55Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-4883604027)
- 2026-07-04T19:46:00Z · @kubernetes-prow closed this (not_planned)
- 2026-07-04T19:46:01Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3762#issuecomment-4883604260)
- 2026-09-25T21:05:35Z · @Pradeep39 referenced in issue [#16233](https://github.com/kubernetes-sigs/kueue/issues/16233)
