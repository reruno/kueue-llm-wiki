---
kind: issue
number: 1036
title: "Prevent ClusterQueue with pending workloads to block borrowing in other flavors in the cohort"
url: "https://github.com/kubernetes-sigs/kueue/issues/1036"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-02T19:02:23Z
updated: 2023-08-17T16:25:24Z
closed: 2023-08-17T16:25:24Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1039]
reactions: 0
comments: 1
---

# Issue #1036: Prevent ClusterQueue with pending workloads to block borrowing in other flavors in the cohort

## Description

**What would you like to be added**:

In #475 and #805, we guaranteed the following:
If a ClusterQueue has pending workloads that could fit in the nominalQuota if other workloads finish (regardless of whether preemption is enabled), we don't admit other workloads in the cohort that can fit by borrowing. This allows the pending workloads to be admitted as soon as the quota becomes available without needing to trigger extra preemptions (or waiting for more jobs to finish, if preemption is disabled).

However, the check is too coarse: if the borrowing is happening in a different flavor, we shouldn't block it.

A possible solution is to track not just which cohorts already had workloads admitted in a cycle, but also which combinations of (flavor, resource).

Current check per cohort:

https://github.com/kubernetes-sigs/kueue/blob/913d53674ec0f535b28e37a3e854b29575eecce0/pkg/scheduler/scheduler.go#L145-L160

**Why is this needed**:

As users start setting up complex ClusterQueues, with multiple flavors and multiple CQs per cohort, the current check doesn't match user expectations, specially if low priority pending workloads in a ClusterQueue could end up blocking other ClusterQueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-08-02T19:02:23Z · @alculquicondor labels: added `kind/feature`

### 2023-08-02T19:02:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1036#issuecomment-1662808570)

/assign @trasc

- 2023-08-02T19:02:31Z · @k8s-ci-robot assigned @trasc
- 2023-08-04T08:49:55Z · @trasc referenced in PR [#1039](https://github.com/kubernetes-sigs/kueue/pull/1039)
- 2023-08-04T18:29:35Z · @alculquicondor referenced in PR [#994](https://github.com/kubernetes-sigs/kueue/pull/994)
- 2023-08-17T16:25:24Z · @k8s-ci-robot closed this (completed)
