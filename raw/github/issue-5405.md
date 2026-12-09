---
kind: issue
number: 5405
title: "Doc: Add APF installing recommendations for enabling Visibility OnDemand"
url: "https://github.com/kubernetes-sigs/kueue/issues/5405"
state: closed
state_reason: not_planned
author: "tenzen-y"
author_association: MEMBER
created: 2025-05-28T14:05:37Z
updated: 2026-02-22T16:57:20Z
closed: 2026-02-22T16:57:19Z
labels: ["lifecycle/rotten", "kind/documentation"]
milestone: null
assignees: []
participants: ["MaysaMacedo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 9
---

# Issue #5405: Doc: Add APF installing recommendations for enabling Visibility OnDemand

## Description

**What would you like to be added**:
We want to add recommendations for installing opt-in APF manifests to https://kueue.sigs.k8s.io/docs/tasks/manage/monitor_pending_workloads/pending_workloads_on_demand/ when they enable the VisibilityOnDemand.

An opt-in APF manifest: https://github.com/kubernetes-sigs/kueue/tree/0ef196b0f3ec9ddb76a34e18f151b2459fd79160/config/components/visibility-apf 

**Why is this needed**:
As we discussed in the issue below, we make APF manifests opt-in ones to avoid installation errors for GKE users.

https://github.com/kubernetes-sigs/kueue/issues/5374#issuecomment-2913002759

However, in the production environment, the Kueue visibility server uses a dedicated APF seat to avoid occupying the global seat. Otherwise, the visibility check request might cause operational disruption.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-28T14:05:48Z · @tenzen-y labels: added `kind/feature`

### 2025-05-28T14:06:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-2916491981)

cc @mimowo @mbobrovskyi

### 2025-05-28T14:06:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-2916492780)

/remove-kind feature
/kind documentation

- 2025-05-28T14:07:00Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/feature`
- 2025-08-26T14:42:28Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3224468495)
- 2025-08-26T14:42:31Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-08-26T15:31:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3224680440)

/remove-lifecycle stale

- 2025-08-26T15:31:04Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-09-25T14:22:51Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3334426731)

@tenzen-y @mimowo Hello, I just came across this issue and I wonder what is missing in the current docs:
https://kueue.sigs.k8s.io/docs/tasks/manage/monitor_pending_workloads/pending_workloads_on_demand/#configure-api-priority-and-fairness

Is it about actually recommending and not just mentioning how to do it?

I can work on this issue, once I have more details.

- 2025-12-24T15:08:09Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3690052110)
- 2025-12-24T15:08:11Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-23T15:56:38Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3790936231)
- 2026-01-23T15:56:42Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-02-22T16:57:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3941364211)
- 2026-02-22T16:57:19Z · @k8s-ci-robot closed this (not_planned)
- 2026-02-22T16:57:20Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/5405#issuecomment-3941364329)
