---
kind: issue
number: 5314
title: "Typo in the new API field WorkloadSchedulingStatsEvicition"
url: "https://github.com/kubernetes-sigs/kueue/issues/5314"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-23T08:00:42Z
updated: 2025-05-23T09:46:36Z
closed: 2025-05-23T09:46:36Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo"]
mentioned: ["mszadkow", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5316]
reactions: 0
comments: 2
---

# Issue #5314: Typo in the new API field WorkloadSchedulingStatsEvicition

## Description

**What happened**:

It has a typo https://github.com/kubernetes-sigs/kueue/blob/4bfc9a0ec7d6d32b8b29eeba9baf7b42cfdf3508/apis/kueue/v1beta1/workload_types.go#L410

**What you expected to happen**:

no typo. Let's fix before release

## Timeline

- 2025-05-23T08:00:43Z · @mimowo labels: added `kind/bug`

### 2025-05-23T08:01:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5314#issuecomment-2903612635)

cc @mszadkow @mykysha

### 2025-05-23T08:21:38Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5314#issuecomment-2903669078)

/assign

- 2025-05-23T08:21:40Z · @k8s-ci-robot assigned @IrvingMg
- 2025-05-23T09:05:40Z · @IrvingMg referenced in PR [#5316](https://github.com/kubernetes-sigs/kueue/pull/5316)
- 2025-05-23T09:46:36Z · @k8s-ci-robot closed this (completed)
