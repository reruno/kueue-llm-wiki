---
kind: issue
number: 9793
title: "Commonize gauge metric reporting to use cache as single data source"
url: "https://github.com/kubernetes-sigs/kueue/issues/9793"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2026-03-10T18:16:05Z
updated: 2026-05-05T13:42:24Z
closed: 2026-05-05T13:42:24Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["reruno"]
participants: ["IrvingMg", "mimowo", "reruno"]
mentioned: ["kshalot"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9985]
reactions: 1
comments: 3
---

# Issue #9793: Commonize gauge metric reporting to use cache as single data source

## Description

**What would you like to be cleaned**:

Commonize gauge metric reporting so that the cache becomes the single source of truth. In #9487, gauge metrics are currently reported from two different places using different data sources.

1. One path is the cache resync (`ResyncGaugeMetrics()` in `pkg/cache/scheduler/cache.go` and `pkg/cache/queue/manager.go`), which reports metrics by iterating over the cache state. These two methods follow the same pattern and are always called together. 
2. The other path is the controller reconcilers (`pkg/controller/core/clusterqueue_controller.go` and `pkg/controller/core/localqueue_controller.go`), which report metrics based on status updates during reconciliation.

**Why is this needed**:
As discussed in https://github.com/kubernetes-sigs/kueue/pull/9487#discussion_r2904826910, the intended direction is for both status updates and metrics to rely on the cache as the data source, instead of building metrics from controller statuses. 

Moving metric reporting fully to the cache would remove the duplication between cache resync and controller reconcilers and reduce the risk of inconsistencies when new metrics are introduced.

## Timeline

- 2026-03-10T18:16:07Z · @IrvingMg labels: added `kind/cleanup`
- 2026-03-10T18:17:27Z · @IrvingMg referenced in PR [#9487](https://github.com/kubernetes-sigs/kueue/pull/9487)

### 2026-03-10T18:28:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9793#issuecomment-4033552282)

cc @kshalot

### 2026-03-13T11:54:13Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9793#issuecomment-4054566323)

/assing

### 2026-03-13T11:54:36Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9793#issuecomment-4054568702)

/assign

- 2026-03-13T11:54:39Z · @k8s-ci-robot assigned @reruno
- 2026-03-18T16:09:56Z · @reruno referenced in PR [#9985](https://github.com/kubernetes-sigs/kueue/pull/9985)
- 2026-04-17T10:37:20Z · @reruno referenced in kubernetes/org issue [#6300](https://github.com/kubernetes/org/issues/6300)
- 2026-05-05T13:42:24Z · @k8s-ci-robot closed this (completed)
