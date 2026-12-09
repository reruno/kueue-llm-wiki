---
kind: issue
number: 1282
title: "Policy to put Workloads in front of the queue after eviction"
url: "https://github.com/kubernetes-sigs/kueue/issues/1282"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-10-27T19:50:41Z
updated: 2024-02-14T14:05:47Z
closed: 2024-02-14T14:05:47Z
labels: ["kind/feature"]
milestone: null
assignees: ["nstogner", "tenzen-y"]
participants: ["alculquicondor", "nstogner", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1542, 1727]
reactions: 0
comments: 6
---

# Issue #1282: Policy to put Workloads in front of the queue after eviction

## Description

**What would you like to be added**:

A policy that allows to put evicted jobs in the front of the queue after eviction.

**Why is this needed**:

This is particularly important for WaitForPodsReady: if a job is stuck in a low availability flavor, after timeout, it should go to the front of the queue and immediately considered for admission in other flavors, which might have higher availability (like being backed by a reservation).

The case of preemption might be more tricky: we want the preempted jobs to be readmitted as soon as possible. But if a job is waiting for more than one job to be preempted and the queueing strategy is BestEffortFIFO, we don't want the preempted pods to take the head of the queue.
Maybe we need to hold them until the preemptor job is admitted, and then they should use the regular priority.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-27T19:50:41Z · @alculquicondor labels: added `kind/feature`
- 2023-10-27T20:20:16Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)

### 2023-10-27T20:40:48Z · @nstogner commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1282#issuecomment-1783488405)

/assign

- 2023-10-27T20:40:50Z · @k8s-ci-robot assigned @nstogner
- 2023-11-06T21:07:53Z · @nstogner referenced in PR [#1311](https://github.com/kubernetes-sigs/kueue/pull/1311)
- 2023-11-09T19:43:49Z · @nstogner referenced in PR [#1318](https://github.com/kubernetes-sigs/kueue/pull/1318)
- 2024-01-03T16:28:10Z · @nstogner referenced in PR [#1542](https://github.com/kubernetes-sigs/kueue/pull/1542)

### 2024-01-05T19:08:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1282#issuecomment-1879138976)

As we discussed in KEP (https://github.com/kubernetes-sigs/kueue/pull/1311#issuecomment-1870531528), we will introduce a backoff and a max number of retries mechanism to prevent infinity requeuing the job to the head.

So, I will update KEP 1282.
/assign

- 2024-01-05T19:08:16Z · @k8s-ci-robot assigned @tenzen-y
- 2024-01-18T13:40:38Z · @k8s-ci-robot closed this (completed)

### 2024-01-18T13:42:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1282#issuecomment-1898504218)

/reopen

- 2024-01-18T13:42:13Z · @k8s-ci-robot reopened this
- 2024-01-18T13:42:14Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1282#issuecomment-1898504347)
- 2024-01-18T18:39:04Z · @tenzen-y referenced in PR [#1608](https://github.com/kubernetes-sigs/kueue/pull/1608)
- 2024-02-07T17:18:17Z · @tenzen-y referenced in PR [#1701](https://github.com/kubernetes-sigs/kueue/pull/1701)
- 2024-02-11T22:12:28Z · @tenzen-y referenced in PR [#1709](https://github.com/kubernetes-sigs/kueue/pull/1709)

### 2024-02-12T21:01:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1282#issuecomment-1939569497)

@tenzen-y could you add a quick note in the documentation?

### 2024-02-12T21:02:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1282#issuecomment-1939571095)

> @tenzen-y could you add a quick note in the documentation?

Sure, I will extend documentation by stable v0.6 release.

- 2024-02-13T14:34:43Z · @tenzen-y referenced in PR [#1727](https://github.com/kubernetes-sigs/kueue/pull/1727)
- 2024-02-13T19:56:46Z · @tenzen-y referenced in PR [#1728](https://github.com/kubernetes-sigs/kueue/pull/1728)
- 2024-02-14T14:05:47Z · @k8s-ci-robot closed this (completed)
