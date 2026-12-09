---
kind: issue
number: 8160
title: "TAS: support for ElasticWorkloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/8160"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-10T10:02:01Z
updated: 2026-02-17T09:27:05Z
closed: 2026-02-17T09:27:05Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["hiboyang", "ichekrygin", "mwysokin", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8580]
reactions: 0
comments: 3
---

# Issue #8160: TAS: support for ElasticWorkloads

## Description

**What would you like to be added**:

Currently we support [TAS](https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/) and support [ElasticWorkloads](https://kueue.sigs.k8s.io/docs/concepts/elastic_workload/), but not combined: 

This is not supported for two reasons:
1. the workload annotation will get outdated: https://github.com/kubernetes-sigs/kueue/issues/6480
2. the TopologyAssignment is not copied and adjusted between Workload Slices

An alternative approach which eliminates the need for (1.) is WorkloadResize, but this is also involving: https://github.com/kubernetes-sigs/kueue/issues/5897

**Why is this needed**:

We have users of TAS, and have users for ElasticJobs, unfortunately they cannot yet benefit from both features at the same time.

## Timeline

- 2025-12-10T10:02:02Z · @mimowo labels: added `kind/feature`

### 2025-12-10T10:02:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8160#issuecomment-3636289964)

cc @mwysokin @ichekrygin @hiboyang

### 2025-12-15T17:12:42Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8160#issuecomment-3656748424)

/assign @sohankunkerkar

- 2025-12-15T17:12:45Z · @k8s-ci-robot assigned @sohankunkerkar

### 2025-12-19T09:38:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8160#issuecomment-3674307533)

/priority important-soon

- 2025-12-19T09:38:36Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-01-14T06:11:54Z · @sohankunkerkar referenced in PR [#8580](https://github.com/kubernetes-sigs/kueue/pull/8580)
- 2026-01-16T20:21:31Z · @sohankunkerkar referenced in PR [#8642](https://github.com/kubernetes-sigs/kueue/pull/8642)
- 2026-01-27T15:56:48Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-02-17T09:27:05Z · @k8s-ci-robot closed this (completed)
