---
kind: issue
number: 8748
title: "TAS: re-creating topology instance leads to cache corruption"
url: "https://github.com/kubernetes-sigs/kueue/issues/8748"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-01-22T14:36:51Z
updated: 2026-01-23T13:27:33Z
closed: 2026-01-23T13:27:33Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [8755]
reactions: 0
comments: 2
---

# Issue #8748: TAS: re-creating topology instance leads to cache corruption

## Description

**What happened**:

When an instance of a topology is deleted and re-created it leads to cache corruption, and in consequence incorrect admissions:
1. it can lead to unexpected placement on two Pods on the same node which does not have enough capacity
2. it can lead to scheduling another workload on an occupied node

**What you expected to happen**:

Kueue should gracefully handle re-creating of Topology. The usage coming from pre-existing workloads should be correctly taken into account.

**How to reproduce it (as minimally and precisely as possible)**:

1. Create a workload binding a specific node with 1GPU, the workload using 1GPU
2. Re-create the topology
3. Delete the workload
4. Create a new workload 2x size (2 pods with 1 GPU each). 
5. 
Issue: both pods will be placed on the same node by Kueue.

**Anything else we need to know?**:

It is really hard to update a Topology currently, as Topology is immutable. Also, RF using Topology is immutable. 

The only workaround we found for the issue:
1. put all CQs on hold, setting spec.stopPolicy=HOLD
2. update the Topology by re-creating
3. restart Kueue <- essential step to rebuild the cache
4. resume all CQs, by setting spec.stopPolicy=NONE

This works fine, but this is not documented, and tricky to follow.

## Timeline

- 2026-01-22T14:36:57Z · @mimowo labels: added `kind/bug`

### 2026-01-22T14:37:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8748#issuecomment-3784721793)

/assign 
Let me try to fix

- 2026-01-22T14:37:16Z · @k8s-ci-robot assigned @mimowo

### 2026-01-22T14:37:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8748#issuecomment-3784722504)

/priority important-soon

- 2026-01-22T14:37:24Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-01-23T08:07:22Z · @mimowo referenced in PR [#8755](https://github.com/kubernetes-sigs/kueue/pull/8755)
- 2026-01-23T13:27:33Z · @k8s-ci-robot closed this (completed)
- 2026-08-05T22:29:20Z · @luccabb referenced in issue [#13878](https://github.com/kubernetes-sigs/kueue/issues/13878)
