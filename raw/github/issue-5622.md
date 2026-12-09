---
kind: issue
number: 5622
title: "Provide a way to display the pending workloads in grafana"
url: "https://github.com/kubernetes-sigs/kueue/issues/5622"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-06-11T11:31:04Z
updated: 2025-06-16T23:10:59Z
closed: 2025-06-16T23:10:59Z
labels: ["kind/feature"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mwielgus", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5633]
reactions: 1
comments: 5
---

# Issue #5622: Provide a way to display the pending workloads in grafana

## Description

**What would you like to be added**:

Currently, we can get the list of Pending workloads via visibility API, but there is no easy way to display that list in grafana.

**Why is this needed**:

Some admins expect to have centralized observability of the Kueue system in one place, that is grafana. Seeing the list of pending workloads is important aspect of observing the state of the Kueue system. So, some users/admins would like to display it in grafana.

**Completion requirements**:

This task might involve developing some extra proxy as an experimental subproject, or just documenting in the "tasks" page how to do it.

## Timeline

- 2025-06-11T11:31:04Z · @mimowo labels: added `kind/feature`

### 2025-06-11T11:31:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5622#issuecomment-2962329805)

cc @mwielgus @mwysokin @tenzen-y
/assign @mbobrovskyi 
who is already investigating how to display the pending workloads in grafana

- 2025-06-11T11:31:39Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-06-11T12:03:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5622#issuecomment-2962414915)

> This task might involve developing some extra proxy as an experimental subproject, or just documenting in the "tasks" page how to do it.

I guess that the Blackbox exporter could resolve this requirement: https://github.com/prometheus/blackbox_exporter
The Blackbox exporter allows admins to deliver arbitrary HTTP responses to Prometheus.

### 2025-06-11T12:06:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5622#issuecomment-2962430352)

@mbobrovskyi ptal

### 2025-06-11T13:01:19Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5622#issuecomment-2962613917)

Do we have a kueue community granfana dashboard?

### 2025-06-12T13:01:22Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5622#issuecomment-2966624468)

> Do we have a kueue community granfana dashboard?

We do not have any Grafana dashboards.

- 2025-06-12T15:29:10Z · @mbobrovskyi referenced in PR [#5633](https://github.com/kubernetes-sigs/kueue/pull/5633)
- 2025-06-16T23:10:59Z · @k8s-ci-robot closed this (completed)
