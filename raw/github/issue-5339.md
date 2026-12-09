---
kind: issue
number: 5339
title: "[AFS] Add entrance penalty for admitted Workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/5339"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-05-26T09:02:56Z
updated: 2025-07-25T15:04:30Z
closed: 2025-07-25T15:04:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "PBundyra"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5933]
reactions: 0
comments: 5
---

# Issue #5339: [AFS] Add entrance penalty for admitted Workloads

## Description

**What would you like to be added**:
When a Workload gets admitted, we should increase the resource usage in LQ's FairSharing status. The penalty should be equivalent to the period of one `.usageSamplingInterval`

**Why is this needed**:
In case there are 2 LQs with the same (without the loss of generality, let's say 0) resource usage in FairSharing status, Kueue admits all Workloads with the respect of the priorities/creation timestamp until the status is recomputed (the worst case scenario, after the `.usageSamplingInterval` time).

We'd like to provide better support for such a case, so the admission of a Workload increases its LQ's FairSharing resource usage right away, and it's more fair

**Completion requirements**:

This feature doesn't require any API changes. It requires code changes in the code of Kueue's scheduler. During admission cycle we should update the LQ's usage by the entrance penalty. At the beginning of each scheduling cycle we should recreate heap to make sure the entrance penalty from the previous cycle is respected

## Timeline

- 2025-05-26T09:02:58Z · @PBundyra labels: added `kind/feature`

### 2025-06-27T13:03:49Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5339#issuecomment-3013013110)

/cc @mbobrovskyi

### 2025-06-27T13:27:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5339#issuecomment-3013090990)

> This feature doesn't require any API changes.

Yes, but it changes the semantics of the mode, so @PBundyra I think we need to reflect this in the kEP first.

### 2025-06-27T13:32:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5339#issuecomment-3013107507)

IIUC the penalty should not be accounted on the restart of Kueue, right? So, maybe it is a good idea to account it during assumption into cache (which would happen on regular admission), but not on Kueue restart, IIRC.

### 2025-06-27T15:06:41Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5339#issuecomment-3013398032)

Related PR that populates snapshot with `AdmissionScope` field 
https://github.com/kubernetes-sigs/kueue/pull/5632

- 2025-06-30T13:37:48Z · @PBundyra referenced in PR [#5816](https://github.com/kubernetes-sigs/kueue/pull/5816)

### 2025-07-04T09:39:01Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5339#issuecomment-3035220896)

/assign

- 2025-07-04T09:39:03Z · @k8s-ci-robot assigned @IrvingMg
- 2025-07-10T13:51:08Z · @IrvingMg referenced in PR [#5933](https://github.com/kubernetes-sigs/kueue/pull/5933)
- 2025-07-25T15:04:30Z · @k8s-ci-robot closed this (completed)
