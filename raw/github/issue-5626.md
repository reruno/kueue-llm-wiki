---
kind: issue
number: 5626
title: "TAS: add docs page \"Setup Topology Aware Scheduling\" with hands on experience"
url: "https://github.com/kubernetes-sigs/kueue/issues/5626"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-11T14:04:42Z
updated: 2026-07-23T12:57:51Z
closed: 2026-07-23T12:57:51Z
labels: ["lifecycle/stale", "kind/documentation"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "PBundyra", "sohankunkerkar", "tenzen-y"]
mentioned: ["gabesaba", "mimowo", "mwysokin", "pajakd", "pbundyra", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13079]
reactions: 0
comments: 11
---

# Issue #5626: TAS: add docs page "Setup Topology Aware Scheduling" with hands on experience

## Description

/kind documentation

I would like to add some "hands on" page for TAS. The feature is quite complex, especially with the Provisioning and Hot Swap features added. I imagine this could be subpage to [Manage Kueue](https://kueue.sigs.k8s.io/docs/tasks/manage/), like "Setup Topology Aware Scheduling". 

As a starter it could be just basic TAS, and in follow ups we could show some kubectl commands and how they translate into behavior of the cluster and the workloads.

## Timeline

- 2025-06-11T14:04:44Z · @k8s-ci-robot labels: added `kind/documentation`

### 2025-06-11T14:06:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-2962978145)

cc @pajakd @gabesaba @PBundyra @mwysokin  @tenzen-y 

I think it is out of scope for https://github.com/kubernetes-sigs/kueue/pull/5621, but I think such a page will be useful for users for learning, as TAS itself, and the features on top have nuances which are tricky to capture in a single paragraph.

- 2025-06-11T14:07:33Z · @mimowo referenced in PR [#5621](https://github.com/kubernetes-sigs/kueue/pull/5621)

### 2025-06-11T18:46:26Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-2963830034)

@mimowo I can help with this one if possible.

### 2025-06-12T07:09:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-2965390027)

This is great @sohankunkerkar 👍 Please don't hesitate to report any bugs you encounter, or consult about the shape of the doc.

/assign @sohankunkerkar

- 2025-06-12T07:09:22Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-09-10T07:44:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-3273736980)
- 2025-09-10T07:44:49Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-10T08:08:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-3273815741)

/remove-lifecycle stale

- 2025-09-10T08:08:40Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-12-09T09:06:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-3631129719)
- 2025-12-09T09:06:34Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-08T09:57:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-3723098306)
- 2026-01-08T09:57:07Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-08T10:00:46Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-3723112654)

/remove-lifecycle rotten

- 2026-01-08T10:00:49Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-08T10:04:22Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-4205446853)
- 2026-04-08T10:04:25Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-09T05:30:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-4211658770)

/remove-lifecycle stale

- 2026-04-09T05:30:32Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-08T06:04:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5626#issuecomment-4911849391)
- 2026-07-08T06:04:58Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-07-15T14:51:30Z · @MichalZylinski referenced in PR [#13079](https://github.com/kubernetes-sigs/kueue/pull/13079)
- 2026-07-23T12:57:52Z · @kubernetes-prow closed this (completed)
