---
kind: issue
number: 7446
title: "Inconsistency in finding place for leader in PodSetGrouping"
url: "https://github.com/kubernetes-sigs/kueue/issues/7446"
state: closed
state_reason: completed
author: lchrzaszcz
author_association: MEMBER
created: 2025-10-30T12:00:03Z
updated: 2026-08-03T21:17:28Z
closed: 2026-08-03T21:17:28Z
labels: ["kind/bug", "priority/important-soon", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["lchrzaszcz", "mimowo", "tenzen-y", "YQ-Wang"]
mentioned: ["mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13383]
reactions: 0
comments: 8
---

# Issue #7446: Inconsistency in finding place for leader in PodSetGrouping

## Description

**What happened**:
Kueue might fail to assign topology for a PodSet when using PodSetGrouping and there are two domains that can fit leader and:
- one has bigger worker capacity than the other
- one has smaller worker capacity than the other but is "more efficient" meaning it can fit leader with smaller decrease in worker capacity.

As a first step in TAS algorithm the infrastructure tree is traversed and capacities are collected and summarizer in higher-order domains. That means the algorithm calculates the worker capacity for each host then it summarizes the capacity of all children hosts and sets a worker capacity of a rack (and then moves on to summarizing blocks, and so on).

Leader and worker might have different resource requirements, which means assigning a leader in a particular domain might result in decrease in workers capacity within that domain. To calculate that and find a place for a leader in PodSetGrouping a new metadata `stateWithLeader` and `sliceStateWithLeader` has been introduced ([PR](https://github.com/kubernetes-sigs/kueue/pull/5845)). Those fields describe how many worker pods or worker slices can fit in a domain if a leader would be assigned there.

When algorithm is traversing infrastructure tree it has to summarize `stateWithLeader` and `sliceStateWithLeader` as well in a higher-level domain. However, it is not just a sum of `stateWithLeader` and `sliceStateWithLeader` from all its children as leader will be assigned to only one of the children. Thus, algorithm has to sum `state` and `sliceState` from all children apart from a single child that is most optimal to be assigned a leader and add `stateWithLeader` and `sliceStatewithLeader` from that child to the summary.

The most optimal child to assign a leader is a child that has the lowest "penalty" of hosting a leader which means it has the lowest `state - stateWithLeader` or `sliceState - sliceStateWithLeader`. This logic has been implemented [here](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L1377-L1382).

At the end of the TAS algorithm, after finding domains that can fit a workload, the code traverses the infrastructure tree downwards and assigning pods to lower-level domains to eventually find assignment at leaves (hosts). In doing so it sorts children domains by the capacity and greedily assigns pods starting from the "most-free" ones ([code](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L1125-L1139)).

This logic does not take into account the leader-optimization step from the beginning of the algorithm and might result in leader being assigned to not-the-most-optimal child domain, and in certain circumstances resulting in invalid state of the algorithm, as the algorithm at this stage assumes that there is enough space in this domain to assign a workload.

**An example**
Let's consider a single rack with 3 hosts:
- `h1` - 2 CPUs
- `h2` - 4 CPUs
- `h3` - 3 CPUs

Worker requirement is 2 CPUs per pod. 
Leader requirement is 1 CPU per pod.
Workload contains 1 leader and 4 workers.
Required topology is a rack

The 1st stage of the algorithm will assume the leader should be assigned to `h3` as it will 1 CPU and the number of workers will still be 1 in spite of leader being there. At the same time assigning leader to `h1` or `h2` would result in one less worker fitting there.

In the last stage of the algorithm `h1`, `h2` and `h3` would be sorted by capacity, so `h2` would be the first to greedily assign pods to. It would result in assigning the leader there (taking 1 CPU), assigning 1 worker there and leaving 1 CPU unused. Later on one worker pod would be assigned to `h3` and one to `h1`. In the end 1 last worker would be left unassigned, because there would be no space left in any of the hosts, thus resulting in invalid state of the algorithm.

**What you expected to happen**:
Algorithm should not end up in invalid state and properly assign leader and workers to the infrastructure since there's a space needed for that workload.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-10-30T12:00:04Z · @lchrzaszcz labels: added `kind/bug`

### 2025-10-30T12:06:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-3467678240)

cc @mwysokin to consider staffing, I think it would be nice to make the logic of 2-level scheduling sound

### 2025-12-19T10:39:19Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-3674551429)

/priority important-longterm

- 2025-12-19T10:39:21Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2025-12-19T10:40:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-3674553556)

/priority important-soon
/remove-priority important-longterm
Let me actually use soon since this is a TAS-related bug

- 2025-12-19T10:40:03Z · @k8s-ci-robot labels: added `priority/important-soon`; removed `priority/important-longterm`
- 2026-03-19T11:47:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-4089571269)
- 2026-03-19T11:47:24Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-18T12:16:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-4273622115)
- 2026-04-18T12:16:58Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-04-20T05:46:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-4278168450)

/remove-lifecycle rotten

- 2026-04-20T05:46:29Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-04-24T21:55:03Z · @phoenix1712 referenced in issue [#10778](https://github.com/kubernetes-sigs/kueue/issues/10778)
- 2026-07-19T06:15:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-5014672077)
- 2026-07-19T06:15:50Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-07-23T04:43:41Z · @YQ-Wang referenced in PR [#13383](https://github.com/kubernetes-sigs/kueue/pull/13383)

### 2026-07-23T05:09:58Z · @YQ-Wang commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7446#issuecomment-5054705555)

I opened #13383 with a proposed fix. It includes regression and bounded exhaustive tests, plus local kind A/B validation reproducing the original failure and confirming the corrected placement.

- 2026-08-03T21:17:28Z · @kubernetes-prow closed this (completed)
