---
kind: issue
number: 9288
title: "There is no data for the kueue_cluster_queue_nominal_quota with replica_role=leader"
url: "https://github.com/kubernetes-sigs/kueue/issues/9288"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-16T13:35:52Z
updated: 2026-03-10T18:59:12Z
closed: 2026-03-10T18:59:12Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["gabesaba", "IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9487]
reactions: 1
comments: 3
---

# Issue #9288: There is no data for the kueue_cluster_queue_nominal_quota with replica_role=leader

## Description

**What happened**:

A user reports there is no data reported for the `kueue_cluster_queue_nominal_quota` metric when `replica_role=leader` filter is present. There is data returned for `replica_role=follower` filter.

**What you expected to happen**:

The `kueue_cluster_queue_nominal_quota` metric should also be returned for leader replica.

**How to reproduce it (as minimally and precisely as possible)**:

Forwarding issue reported by a user, but it should be just to create a deployment with two replicas, and check the metric for CQs. If this does not repro the issue we may investigate more. This issue was reported on 0.16.1.

## Timeline

- 2026-02-16T13:35:53Z · @mimowo labels: added `kind/bug`

### 2026-02-16T13:36:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9288#issuecomment-3908540706)

cc @IrvingMg

### 2026-02-16T15:10:45Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9288#issuecomment-3908998990)

/assign

- 2026-02-16T15:10:47Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-17T10:56:42Z · @mimowo referenced in issue [#9314](https://github.com/kubernetes-sigs/kueue/issues/9314)

### 2026-02-17T11:06:59Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9288#issuecomment-3914015644)

I suspect that the issue is, after failover, there is nothing that triggers the metrics to be reported again, so we report the old metrics, with the stale role

- 2026-02-25T18:02:47Z · @IrvingMg referenced in PR [#9487](https://github.com/kubernetes-sigs/kueue/pull/9487)
- 2026-03-10T18:59:12Z · @k8s-ci-robot closed this (completed)
