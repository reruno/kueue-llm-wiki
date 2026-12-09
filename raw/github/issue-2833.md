---
kind: issue
number: 2833
title: "Easy way to figure out other workloads that are pending / admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/2833"
state: closed
state_reason: completed
author: "samos123"
author_association: MEMBER
created: 2024-08-13T16:37:54Z
updated: 2024-11-12T08:53:29Z
closed: 2024-11-12T08:53:13Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["mimowo", "samos123", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #2833: Easy way to figure out other workloads that are pending / admitted

## Description

**What would you like to be added**: Easy way to figure out other workloads that are pending / admitted

**Why is this needed**: As a workload owner my job went into pending state because there are other workloads admitted and in pending state. I want to know the following things:
* what are the names of the other workloads in pending and admitted state
* who submitted the workload
* how much resources are taken by each of the workloads

The reason is that I want to get an understanding of when my job may run and notify the other workload owners if needed.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-08-13T16:37:54Z · @samos123 labels: added `kind/feature`

### 2024-08-14T06:13:41Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2833#issuecomment-2287936324)

The easiest way to get a workload's position in the queue is to use [kueuectl list workload](https://kueue.sigs.k8s.io/docs/reference/kubectl-kueue/commands/kueuectl_list/kueuectl_list_workload/) which hase a `POSITION IN QUEUE` column.

For more details you can also check [Monitor pending Workloads](https://kueue.sigs.k8s.io/docs/tasks/manage/monitor_pending_workloads/) section.

- 2024-11-12T06:45:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2833#issuecomment-2469727125)
- 2024-11-12T06:45:03Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-12T08:53:08Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2833#issuecomment-2469937544)

/close
Closing since the main use-case of:

> The reason is that I want to get an understanding of when my job may run

Is already addressed as explained in https://github.com/kubernetes-sigs/kueue/issues/2833#issuecomment-2287936324. 

> and notify the other workload owners if needed.

This part isn't done yet, but its importance isn't that clear yet. 

Also, it isn't clear what the other owners should do with that knowledge - if they run lower priority Jobs which should be stopped, then the right mechanism to do it is to use [workload priorities](https://kueue.sigs.k8s.io/docs/concepts/workload_priority_class/). Then, Kueue will automatically preempt the lower priority workloads.

We can still open a dedicated issue or re-open this if this remains needed for some.

- 2024-11-12T08:53:13Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2833#issuecomment-2469937710)
- 2024-11-12T08:53:13Z · @k8s-ci-robot closed this (completed)
