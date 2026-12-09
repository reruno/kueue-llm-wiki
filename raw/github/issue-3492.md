---
kind: issue
number: 3492
title: "TAS: introduce TopologyReference by analogy to ResourceFlavorReference"
url: "https://github.com/kubernetes-sigs/kueue/issues/3492"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-08T12:09:18Z
updated: 2024-11-12T08:08:50Z
closed: 2024-11-12T08:08:49Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3509]
reactions: 0
comments: 1
---

# Issue #3492: TAS: introduce TopologyReference by analogy to ResourceFlavorReference

## Description

**What would you like to be cleaned**:

Introduce and use consistently in code TopologyReference, analogous to ResourceFlavorReference defined [here](https://github.com/kubernetes-sigs/kueue/blob/0f54466b991a7d198eeca306dc75f2aee518c482/apis/kueue/v1beta1/clusterqueue_types.go#L259-L262).

**Why is this needed**:

To make it strongly typed instead of string.

## Timeline

- 2024-11-08T12:09:18Z · @mimowo labels: added `kind/cleanup`

### 2024-11-11T14:06:17Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3492#issuecomment-2468262108)

/assign

- 2024-11-11T14:06:19Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-11-11T14:31:25Z · @mbobrovskyi referenced in PR [#3509](https://github.com/kubernetes-sigs/kueue/pull/3509)
- 2024-11-12T08:08:50Z · @k8s-ci-robot closed this (completed)
