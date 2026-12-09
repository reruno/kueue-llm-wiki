---
kind: issue
number: 8016
title: "**[Enhancement] Enable elastic autoscaling for RayJob (similar to RayCluster/JobSet)**"
url: "https://github.com/kubernetes-sigs/kueue/issues/8016"
state: closed
state_reason: completed
author: jianzhihao
author_association: NONE
created: 2025-12-01T09:44:19Z
updated: 2026-01-21T10:08:32Z
closed: 2026-01-21T10:08:31Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["hiboyang", "jianzhihao", "mimowo"]
mentioned: ["hiboyang", "jianzhihao", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #8016: **[Enhancement] Enable elastic autoscaling for RayJob (similar to RayCluster/JobSet)**

## Description

Kueue already supports elastic autoscaling for RayCluster and JobSet via the `ElasticJobsViaWorkloadSlices` feature gate. RayJob, however, is still required to keep `enableInTreeAutoscaling: false`, which prevents the Ray autoscaler from dynamically adding/removing workers. As a result, users who want **queue-aware elastic scaling** must drop back to RayCluster and manage the cluster lifecycle manually.

## Timeline

- 2025-12-01T09:44:21Z · @jianzhihao labels: added `kind/feature`

### 2025-12-19T09:45:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8016#issuecomment-3674327199)

tentatively
/priority important-longterm
cc @yaroslava-serdiuk  @hiboyang

- 2025-12-19T09:45:14Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2025-12-19T19:13:03Z · @hiboyang commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8016#issuecomment-3676210978)

@jianzhihao RayJob works with `enableInTreeAutoscaling: true` now in latest releases ([v0.15.2](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.15.2), [v0.14.7](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.14.7)).

There is [long term work](https://github.com/kubernetes-sigs/kueue/issues/8201) to disable RayJob integration and make Kueue only handle RayCluster (same way as Kueue handling RayService).

### 2026-01-21T10:08:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8016#issuecomment-3777239627)

/close 
as this is done already in https://github.com/kubernetes-sigs/kueue/pull/8284

For the long term plan we will rather go with the Workload at the RayJob level, due to the MultiKueue support: https://github.com/kubernetes-sigs/kueue/issues/8712

- 2026-01-21T10:08:31Z · @k8s-ci-robot closed this (completed)
- 2026-01-21T10:08:32Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8016#issuecomment-3777240148)
