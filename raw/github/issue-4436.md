---
kind: issue
number: 4436
title: "TAS with Preemption: Unexpected Pods count requests in findTopologyAssignment()"
url: "https://github.com/kubernetes-sigs/kueue/issues/4436"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-28T09:35:02Z
updated: 2025-02-28T15:34:57Z
closed: 2025-02-28T15:34:57Z
labels: ["kind/bug"]
milestone: null
assignees: ["tenzen-y"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4441]
reactions: 0
comments: 8
---

# Issue #4436: TAS with Preemption: Unexpected Pods count requests in findTopologyAssignment()

## Description

**What happened**:
In the `findTopologyAssignment()`, `requests` should have `{"pods": 1}` since requests is referenced to [`SinglePodRequests`](https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/cache/tas_flavor_snapshot.go#L322).

https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/cache/tas_flavor_snapshot.go#L317-L320

However, as I described in https://github.com/kubernetes-sigs/kueue/pull/4355#issuecomment-2685761682, when TAS with preemption, `SinglePodRequests` has `{"pods": 2}` in the following UT cases

- https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/scheduler/scheduler_test.go#L5187
- https://github.com/kubernetes-sigs/kueue/blob/cfed6f3fd7f0fa7394b5f3be79af8a8138a54650/pkg/scheduler/scheduler_test.go#L5248
- https://github.com/kubernetes-sigs/kueue/blob/cfed6f3fd7f0fa7394b5f3be79af8a8138a54650/pkg/scheduler/scheduler_test.go#L5334

**What you expected to happen**:
The `SinglePodRequests` has `{"pods": 1}` every time.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4355/pull-kueue-test-unit-main/1894775753115963392

**Anything else we need to know?**:
The root cause is the unintended reuse of `tasPodSetRequests.SinglePodRequests` within a single schedulingCycle. We should use it as read-only objects. The reason why this happens only in the case of preemption is that `FindTopologyAssignmentsForWorkload()` is called twice only for the TAS with Preemption in the following:

- https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/scheduler/flavorassigner/flavorassigner.go#L407
- https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/scheduler/preemption/preemption.go#L586

Otherwise, `FindTopologyAssignmentsForWorkload()` is called only once within a single scheduling cycle.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-02-28T09:35:02Z · @tenzen-y labels: added `kind/bug`

### 2025-02-28T09:36:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690175190)

/assign @tenzen-y 
cc: @mimowo

- 2025-02-28T09:36:22Z · @k8s-ci-robot assigned @tenzen-y

### 2025-02-28T10:12:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690255371)

Right, I think the bug is user-facing on the current main. Ideally, along with the fix we would add a unit test in `TestScheduleForTASPreemption` which reproduces that scenario.

### 2025-02-28T10:15:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690260780)

> Right, I think the bug is user-facing on the current main. Ideally, along with the fix we would add a unit test in `TestScheduleForTASPreemption` which reproduces that scenario.

I think so too. Non-existence test case brought this missed edge case.

### 2025-02-28T12:35:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690538418)

Blocked by #4439

### 2025-02-28T12:40:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690549361)

Why blocked? Isn't it enough to Clone the SinglePodRequests here: https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/cache/tas_flavor_snapshot.go#L322?

### 2025-02-28T12:43:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690553591)

> Why blocked? Isn't it enough to Clone the SinglePodRequests here:
> 
> [kueue/pkg/cache/tas_flavor_snapshot.go](https://github.com/kubernetes-sigs/kueue/blob/690e9762b796d28b057e31ec8298b09f9ede0e0d/pkg/cache/tas_flavor_snapshot.go#L322)
> 
> Line 322 in [690e976](/kubernetes-sigs/kueue/commit/690e9762b796d28b057e31ec8298b09f9ede0e0d)
> 
>  requests := tasPodSetRequests.SinglePodRequests 
> ?

If we do not fix #4439 first, we can not implement tests for this bug fix since #4439 blocks all preemption UT impls for Pods count.

### 2025-02-28T12:44:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690556077)

If you are ok, I will submit this bug fix PR without tests.

### 2025-02-28T12:51:02Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4436#issuecomment-2690573610)

I prefer with a test, but I'm not sure I understand the other issue, left a comment there.

- 2025-02-28T14:09:02Z · @tenzen-y referenced in PR [#4441](https://github.com/kubernetes-sigs/kueue/pull/4441)
- 2025-02-28T15:34:58Z · @k8s-ci-robot closed this (completed)
- 2025-03-14T13:04:53Z · @tenzen-y referenced in PR [#4616](https://github.com/kubernetes-sigs/kueue/pull/4616)
- 2025-03-21T11:05:45Z · @tenzen-y referenced in PR [#4355](https://github.com/kubernetes-sigs/kueue/pull/4355)
