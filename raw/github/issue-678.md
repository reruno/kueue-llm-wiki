---
kind: issue
number: 678
title: "Flaky test:  Scheduler when Queueing with StrictFIFO Should schedule workloads by their priority strictly"
url: "https://github.com/kubernetes-sigs/kueue/issues/678"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-04-06T12:32:25Z
updated: 2023-04-06T19:37:37Z
closed: 2023-04-06T19:37:37Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "mcariatm", "tenzen-y"]
mentioned: ["mcariatm", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [681]
reactions: 0
comments: 10
---

# Issue #678: Flaky test:  Scheduler when Queueing with StrictFIFO Should schedule workloads by their priority strictly

## Description

**What happened**:

Flaky integration test: `Scheduler when Queueing with StrictFIFO Should schedule workloads by their priority strictly`

```
{Timed out after 30.000s.
Expected
    <int>: 2
to equal
    <int>: 1 failed [FAILED] Timed out after 30.000s.
Expected
    <int>: 2
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/scheduler/scheduler_test.go:894 @ 04/05/23 17:36:19.251
}
```

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/667/pull-kueue-test-integration-main/1643666314289483776

## Timeline

- 2023-04-06T12:32:25Z · @alculquicondor labels: added `kind/bug`
- 2023-04-06T12:32:47Z · @alculquicondor referenced in PR [#667](https://github.com/kubernetes-sigs/kueue/pull/667)

### 2023-04-06T12:45:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499010862)

/assign
/priority important-soon

- 2023-04-06T12:45:18Z · @k8s-ci-robot assigned @tenzen-y
- 2023-04-06T12:45:19Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2023-04-06T13:04:29Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499034413)

@tenzen-y can you pass it to me?

### 2023-04-06T13:05:31Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499035919)

/assign

- 2023-04-06T13:05:33Z · @k8s-ci-robot assigned @mcariatm

### 2023-04-06T13:13:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499046097)

I talked with @mcariatm. And I agreed @mcariatm will work on this issue.

/unassign

- 2023-04-06T13:13:40Z · @k8s-ci-robot unassigned @tenzen-y
- 2023-04-06T13:25:34Z · @mcariatm referenced in PR [#679](https://github.com/kubernetes-sigs/kueue/pull/679)

### 2023-04-06T15:30:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499255808)

Relevant log lines:

First admission:
```
  2023-04-05T17:35:45.991228857Z	LEVEL(-2)	scheduler	scheduler/scheduler.go:279	Workload assumed in the cache	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "clusterQueue": {"name":"strict-fifo-cq"}}
  2023-04-05T17:35:46.001364015Z	LEVEL(-2)	workload-reconciler	core/workload_controller.go:272	Workload update event	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "queue": "strict-fifo-q", "status": "admitted", "prevStatus": "pending", "clusterQueue": "strict-fifo-cq"}
  2023-04-05T17:35:46.000531317Z	LEVEL(-2)	scheduler	scheduler/scheduler.go:295	Workload successfully admitted and assigned flavors	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "clusterQueue": {"name":"strict-fifo-cq"}}
  2023-04-05T17:35:46.001364015Z	LEVEL(-2)	workload-reconciler	core/workload_controller.go:272	Workload update event	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "queue": "strict-fifo-q", "status": "admitted", "prevStatus": "pending", "clusterQueue": "strict-fifo-cq"}
```

Then random flipping back to pending:
```
  2023-04-05T17:35:46.0070339Z	LEVEL(-2)	workload-reconciler	core/workload_controller.go:272	Workload update event	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "queue": "strict-fifo-q", "status": "pending", "prevStatus": "admitted", "prevClusterQueue": "strict-fifo-cq"}
```

Then admitted again:
```
  2023-04-05T17:35:46.013543285Z	LEVEL(-2)	scheduler	scheduler/scheduler.go:279	Workload assumed in the cache	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "clusterQueue": {"name":"strict-fifo-cq"}}
  2023-04-05T17:35:46.023153745Z	LEVEL(-2)	scheduler	scheduler/scheduler.go:295	Workload successfully admitted and assigned flavors	{"workload": {"name":"wl1","namespace":"foo-9twnv"}, "clusterQueue": {"name":"strict-fifo-cq"}}
```

The question is why it went back to pending.

### 2023-04-06T17:27:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499395132)

I'm investigating.

### 2023-04-06T17:52:30Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499420997)

I have a theory:
It's a `WorkloadReconciler.Reconcile` routine that runs super slow and still has old information about the world (or maybe the API call takes too long to reach the apiserver). This call sets Admitted=false via SSA, possibly overriding the admission by scheduler in a different routine.

I think the fix is just to add the `resourceVersion` into the SSA patch when setting `Admitted=false`. Although this is almost the same as doing a regular Update. This should be fine as Workload reconciliation is best effort and doesn't need to be performant.

### 2023-04-06T18:08:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499437437)

/assign

- 2023-04-06T18:08:37Z · @k8s-ci-robot assigned @alculquicondor

### 2023-04-06T18:10:38Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499439412)

Umm. It's a distributed system :(
It sounds reasonable.

- 2023-04-06T18:12:57Z · @alculquicondor referenced in PR [#681](https://github.com/kubernetes-sigs/kueue/pull/681)

### 2023-04-06T18:47:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/678#issuecomment-1499478463)

/unassign @mcariatm

- 2023-04-06T18:47:59Z · @k8s-ci-robot unassigned @mcariatm
- 2023-04-06T19:37:37Z · @k8s-ci-robot closed this (completed)
