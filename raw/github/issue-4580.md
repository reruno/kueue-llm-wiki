---
kind: issue
number: 4580
title: "How to avoid recoding kueue logic client side for prediction"
url: "https://github.com/kubernetes-sigs/kueue/issues/4580"
state: closed
state_reason: not_planned
author: mtparet
author_association: CONTRIBUTOR
created: 2025-03-12T18:23:02Z
updated: 2025-08-10T07:40:09Z
closed: 2025-08-10T07:40:08Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["kannon92", "mtparet", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #4580: How to avoid recoding kueue logic client side for prediction

## Description

**What would you like to be added**:

Before really launching a workload we need to predict if it will be queued or run immediately.

We don't have this prediction API within Kueue but it would solve this need.

**Why is this needed**:

Be able to predict workload status before running it.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-12T18:23:02Z · @mtparet labels: added `kind/feature`

### 2025-03-12T20:51:09Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-2719096441)

Would a CLI command like --dry-run work for your use case?

### 2025-03-12T21:36:39Z · @mtparet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-2719186654)

We trigger workload using another controller so in this case we will prefer being able to use a proper API/crd. But if that work in the cli I suppose we could reproduce it using the API/crd.

### 2025-03-12T22:45:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-2719288700)

You can check whether or not CQ is currently free via https://kueue.sigs.k8s.io/docs/tasks/manage/monitor_pending_workloads/pending_workloads_on_demand/

### 2025-03-13T05:24:24Z · @mtparet commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-2720022553)

We already use visibility API to monitor existing workloads but it will not predict future workload currently.
 One workaround we have though is to create an empty workload (ie: doing a echo 0) with the rights resources to be allocated (job parallelism and resources requests), observe if it was queued or directly run, delete it and report the result.

- 2025-06-11T06:04:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-2961362581)
- 2025-06-11T06:04:59Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-11T06:49:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-3060851573)
- 2025-07-11T06:49:49Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-08-10T07:40:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-3172441271)
- 2025-08-10T07:40:08Z · @k8s-ci-robot closed this (not_planned)
- 2025-08-10T07:40:09Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4580#issuecomment-3172441320)
