---
kind: issue
number: 2491
title: "Add a metric that tracks the number of preemptions issued by a ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2491"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-06-27T14:31:31Z
updated: 2024-07-18T14:16:55Z
closed: 2024-07-18T14:16:55Z
labels: ["kind/feature"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["alculquicondor", "trasc", "vladikkuzn"]
mentioned: ["vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2538]
reactions: 0
comments: 6
---

# Issue #2491: Add a metric that tracks the number of preemptions issued by a ClusterQueue

## Description

**What would you like to be added**:

A metric that counts how many preemptions a ClusterQueue has issued, broken down by whether it was internal to the ClusterQueue, it was a reclamation, fair sharing or priority threshold.

This is somewhat the opposite direction of `evicted_workloads_total`, but focused on Preemption.

**Why is this needed**:

Improve observability.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-06-27T14:31:32Z · @alculquicondor labels: added `kind/feature`

### 2024-06-27T14:31:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2491#issuecomment-2194891993)

/assign @vladikkuzn

- 2024-06-27T14:31:40Z · @k8s-ci-robot assigned @vladikkuzn

### 2024-07-02T15:19:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2491#issuecomment-2203506943)

To clarify, this counter should increment for every workload that is preempted.

### 2024-07-03T05:59:33Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2491#issuecomment-2205158203)

In this case we can just extend 

https://github.com/kubernetes-sigs/kueue/blob/1d849aa016c8d3672adb3afcddedc23527f00429/pkg/metrics/metrics.go#L137-L149

and add an additional label for the preemption scope.

### 2024-07-03T11:50:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2491#issuecomment-2205893364)

Yes, indeed, that would be useful.

But this counter is from the point-of-view of the preemptee CQ.

The request is from the point-of-view of the preemptor CQ.

### 2024-07-03T12:29:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2491#issuecomment-2205963662)

...  that is a bit different , so count the preemptees but group but group by the preemptor's CQ name. We could ad yet another metric label "preemptor_cluster_queue" but we can end up creating too many metric data-points.

### 2024-07-03T14:17:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2491#issuecomment-2206248413)

Preemption is one of the few actions that involves two entities.
We could also have one metric that has both clusterqueues as labels, but that could cause explosion of cardinality.
Having one for each side sounds like a reasonable compromise.

- 2024-07-05T09:07:55Z · @vladikkuzn referenced in PR [#2538](https://github.com/kubernetes-sigs/kueue/pull/2538)
- 2024-07-18T14:16:55Z · @k8s-ci-robot closed this (completed)
