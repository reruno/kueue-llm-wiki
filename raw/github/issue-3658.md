---
kind: issue
number: 3658
title: "TAS: respect node taints when the lowest hierarchy level is node"
url: "https://github.com/kubernetes-sigs/kueue/issues/3658"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-26T16:43:02Z
updated: 2024-11-28T15:43:23Z
closed: 2024-11-28T15:43:21Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["mimowo", "mwielgus", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #3658: TAS: respect node taints when the lowest hierarchy level is node

## Description

**What would you like to be added**:

Respect node taints when scheduling by TAS when the lowest hierarchy level is `kubernetes.io/hostname`.

**Why is this needed**:

Some users may want to taint a node and exclude it from TAS. However, we still should include the tainted notes for which the workload has tolerations.

## Timeline

- 2024-11-26T16:43:02Z · @mimowo labels: added `kind/feature`

### 2024-11-26T16:43:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3658#issuecomment-2501370786)

cc @PBundyra @tenzen-y 
/assign

- 2024-11-26T16:43:17Z · @k8s-ci-robot assigned @mimowo

### 2024-11-26T17:02:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3658#issuecomment-2501450749)

I discussed this with @mimowo offline.
Technically, we can check taints at all levels.
But, in that case, we need to traverse all hierarchical taints. 
So, we support only the lowest hierarchy-level taints.

- 2024-11-28T08:52:00Z · @mimowo referenced in PR [#3676](https://github.com/kubernetes-sigs/kueue/pull/3676)

### 2024-11-28T08:58:20Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3658#issuecomment-2505583333)

A relatively simple approach for supporting taints for any Topology levels,  I discussed with @PBundyra yesterday, is to introduce a "virtual" level for nodes, even if not specified directly by the user in the Topology object. Still, it adds a bit of complexity, so I want to deliver this in two parts:
1. respect taints if the lowest level is kubernetes.io/hostname
2. respect taints for any topology by introducing the "virtual" level corresponding to kubernetes.io/hostname

The priority of (2.) is lower, but it should be simple so I will try to fit both into 0.10

- 2024-11-28T09:11:06Z · @mimowo referenced in issue [#3599](https://github.com/kubernetes-sigs/kueue/issues/3599)
- 2024-11-28T10:45:12Z · @mimowo referenced in PR [#3678](https://github.com/kubernetes-sigs/kueue/pull/3678)

### 2024-11-28T14:48:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3658#issuecomment-2506292072)

After consulting this with @mwielgus we decided to defer this decision / support for later. I open KEP update to capture the need to handle topologies without hostname better: https://github.com/kubernetes-sigs/kueue/pull/3681

- 2024-11-28T14:48:57Z · @mimowo referenced in PR [#3681](https://github.com/kubernetes-sigs/kueue/pull/3681)

### 2024-11-28T15:43:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3658#issuecomment-2506395816)

/close
The main issue is addressed, we will re-consider the options when there is no kubernetes.io/hostname the last level post 0.10, proposed KEP update: https://github.com/kubernetes-sigs/kueue/pull/3681

- 2024-11-28T15:43:21Z · @k8s-ci-robot closed this (completed)
- 2024-11-28T15:43:22Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3658#issuecomment-2506395977)
