---
kind: issue
number: 9030
title: "Error silencing in AdjustResources (pkg/workload/resources.go)"
url: "https://github.com/kubernetes-sigs/kueue/issues/9030"
state: open
author: "Singularity23x0"
author_association: MEMBER
created: 2026-02-06T13:48:29Z
updated: 2026-12-14T02:42:56Z
closed: null
labels: ["kind/bug", "lifecycle/rotten"]
milestone: null
assignees: ["Dasmat13"]
participants: ["Dasmat13", "mimowo", "Singularity23x0", "tenzen-y"]
mentioned: ["dasmat13"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #9030: Error silencing in AdjustResources (pkg/workload/resources.go)

## Description

**What happened**:
The `AdjustResources` function in `pkg/workload/resources.go` ignore any errors encountered when handling Overhead and Limits.
This means when Creating/Updating a workload, scheduling it or updating Limit Ranges or Runtime Classes any issue with performing the adjusting will be ignored.
As a consequence we may schedule a workload incorrectly due to an issue with Runtime Classes or Limit Ranges.

On top of that, we have no reliable way of performing a retry when an error occurs, as `AdjustResources` is performed in multiple places outside of the reconciler.

**What you expected to happen**:
* `AdjustResources` is used only in the WorkloadController -> Reconcile
* When a Runtime Class is missing for any PodSets of a workload, the workload should be marked as inadmissible.
* When any other error occurs upon Getting the RuntimeClass we should also retry the reconcile.
* Similarly we should retry the reconcile when we are unable to fetch the LimitRangeList.
* Workload should not be scheduled until `AdjustResources` is able to adjust it without error.

**How to reproduce it (as minimally and precisely as possible)**:
The case of a missing RuntimeClass is currently covered by the test: **_Workload controller with scheduler when the workload defines only resource limits and the LocalQueue is created late [It] The limits should be used as request values_** in `test/integration/singlecluster/scheduler/workload_controller_test.go` (we currently expect no Overhead to be adjusted in this case).

**Anything else we need to know?**:
The adjustment may be difficult to implement until we have a reliable plan for handling #5310 

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`):  `v0.16.0-devel-397-ga26d4942a-dirty`

## Timeline

- 2026-02-06T13:48:30Z · @Singularity23x0 labels: added `kind/bug`
- 2026-05-07T13:53:48Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-4397727043)
- 2026-05-07T13:53:50Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-06-06T14:47:45Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-4639279960)
- 2026-06-06T14:47:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-06-08T09:31:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-4647342615)

/remove-lifecycle rotten

- 2026-06-08T09:31:49Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-07-30T21:03:31Z · @Dasmat13 referenced in PR [#13681](https://github.com/kubernetes-sigs/kueue/pull/13681)
- 2026-08-12T07:12:06Z · @thc1006 referenced in issue [#14274](https://github.com/kubernetes-sigs/kueue/issues/14274)
- 2026-08-12T09:40:53Z · @thc1006 referenced in PR [#14289](https://github.com/kubernetes-sigs/kueue/pull/14289)

### 2026-08-15T12:26:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-5302214774)

/assign @Dasmat13

- 2026-08-15T12:26:30Z · @kubernetes-prow (bot): @tenzen-y: GitHub didn't allow me to assign the following users: Dasmat13. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented on… · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-5302214923)

### 2026-08-16T02:01:37Z · @Dasmat13 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-5305243992)

/assign

- 2026-08-16T02:01:39Z · @kubernetes-prow assigned @Dasmat13
- 2026-08-24T16:31:58Z · @thc1006 referenced in PR [#14770](https://github.com/kubernetes-sigs/kueue/pull/14770)
- 2026-09-17T02:13:46Z · @tomsen02 referenced in PR [#15284](https://github.com/kubernetes-sigs/kueue/pull/15284)
- 2026-09-17T08:45:52Z · @tomsen02 referenced in issue [#15702](https://github.com/kubernetes-sigs/kueue/issues/15702)
- 2026-09-18T18:39:38Z · @Dasmat13 referenced in PR [#15828](https://github.com/kubernetes-sigs/kueue/pull/15828)
- 2026-11-06T19:53:19Z · @Dasmat13 referenced in PR [#18458](https://github.com/kubernetes-sigs/kueue/pull/18458)
- 2026-11-14T02:39:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-6870354903)
- 2026-11-14T02:39:53Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-12-14T02:42:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/9030#issuecomment-7685815847)
- 2026-12-14T02:42:56Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
