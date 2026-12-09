---
kind: issue
number: 8081
title: "Investigation: check scheduler performance when there are many workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/8081"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-04T16:56:39Z
updated: 2025-12-05T14:05:59Z
closed: 2025-12-05T14:05:58Z
labels: []
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwielgus", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #8081: Investigation: check scheduler performance when there are many workloads

## Description

I'm not sure if we have an issue or not, but I would like to verify if scheduler would send multiple Workload update requests or not in case the cluster is busy. Consider the scenario;

1. the cluster has 100 gpu, all are busy
2. we consider workload-X but it is inadmissible, so we put it into inadmissibleWorklaods (we update the workload with the reason [here](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L798-L807)
3. some workload ends, so we requeue all workloads 
4. the workload-X is reconsidered, but still cannot fit
Question: do we send another request to update the Workload-X, or we just skip the update? IIUC the code even if we skip then we still send the [event](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L808)

The ask comes to better understand if we could improve performance on large scale deployments where we have 10k workloads, and constant inflow of new workloads, so "requeue" is called almost all the time, and workloads are constantly re-evaluated.

## Timeline

### 2025-12-04T16:56:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8081#issuecomment-3613236931)

cc @mbobrovskyi @PBundyra @mwielgus

### 2025-12-05T11:20:41Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8081#issuecomment-3616462406)

/assign

- 2025-12-05T11:20:43Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-12-05T13:49:25Z · @mimowo referenced in issue [#8095](https://github.com/kubernetes-sigs/kueue/issues/8095)

### 2025-12-05T14:05:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8081#issuecomment-3617064259)

/close 
as we have more generic https://github.com/kubernetes-sigs/kueue/issues/8095

- 2025-12-05T14:05:58Z · @k8s-ci-robot closed this (completed)
- 2025-12-05T14:05:59Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8081#issuecomment-3617064584)
