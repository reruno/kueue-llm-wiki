---
kind: issue
number: 7291
title: "Add priority_class_source label to Kueue metrics"
url: "https://github.com/kubernetes-sigs/kueue/issues/7291"
state: closed
state_reason: not_planned
author: mbobrovskyi
author_association: MEMBER
created: 2025-10-16T09:55:40Z
updated: 2026-06-13T12:20:24Z
closed: 2026-06-13T12:20:24Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["irvingmg", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #7291: Add priority_class_source label to Kueue metrics

## Description

**What would you like to be added**:

As we discussed [here](https://github.com/kubernetes-sigs/kueue/issues/5989#issuecomment-3323638229) we should add priority_class_source label to workload-related metrics in Kueue.

**Why is this needed**:

To distinguish between WorkloadPriorityClass and Pod PriorityClass.

**Completion requirements**:

The following existing metrics should be enhanced with the priority_class_source label:

ClusterQueue Status Metrics:

- [ ] kueue_admitted_workloads_total (Counter)
- [ ] kueue_evicted_workloads_total (Counter)
- [ ] kueue_evicted_workloads_once_total (Counter)
- [ ] kueue_quota_reserved_workloads_total (Counter)
- [ ] kueue_admission_wait_time_seconds (Histogram)
- [ ] kueue_quota_reserved_wait_time_seconds (Histogram)
- [ ] kueue_admission_checks_wait_time_seconds (Histogram)

LocalQueue Status Metrics (alpha):

- [ ] kueue_local_queue_admitted_workloads_total (Counter)
- [ ] kueue_local_queue_evicted_workloads_total (Counter)
- [ ] kueue_local_queue_quota_reserved_workloads_total (Counter)
- [ ] kueue_local_queue_admission_wait_time_seconds (Histogram)
- [ ] kueue_local_queue_quota_reserved_wait_time_seconds (Histogram)
- [ ] kueue_local_queue_admission_checks_wait_time_seconds (Histogram)

Optional Metrics (if waitForPodsReady is enabled):

- [ ] kueue_ready_wait_time_seconds (Histogram)
- [ ] kueue_admitted_until_ready_wait_time_seconds (Histogram)
- [ ] kueue_local_queue_ready_wait_time_seconds (Histogram)
- [ ] kueue_local_queue_admitted_until_ready_wait_time_seconds (Histogram)

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-10-16T09:55:41Z · @mbobrovskyi labels: added `kind/feature`

### 2025-10-16T09:56:08Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-3410098196)

cc: @vladikkuzn @IrvingMg

### 2025-10-16T10:05:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-3410133014)

Before doing I would like to hear from the community if we have use cases for that. It seems like the right think to do, but adding a new label may require extra aggregation for users, so let's see if we have valid use cases.

- 2026-01-14T10:09:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-3748775897)
- 2026-01-14T10:09:47Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-14T10:30:04Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-3748858907)

/remove-lifecycle stale

- 2026-01-14T10:30:07Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-14T11:21:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-4243476163)
- 2026-04-14T11:21:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-14T11:28:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-4450255639)
- 2026-05-14T11:28:18Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-06-13T12:20:18Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-4698501566)
- 2026-06-13T12:20:24Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/7291#issuecomment-4698501794)
- 2026-06-13T12:20:24Z · @k8s-ci-robot closed this (not_planned)
