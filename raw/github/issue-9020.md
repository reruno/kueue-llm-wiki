---
kind: issue
number: 9020
title: "New  pull-kueue-test-tas-scheduling-perf-release-0-15 is failing"
url: "https://github.com/kubernetes-sigs/kueue/issues/9020"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-06T08:05:53Z
updated: 2026-02-09T11:07:33Z
closed: 2026-02-09T11:07:32Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["ASverdlov", "mimowo"]
mentioned: ["asverdlov", "ikchifo", "mbobrovskyi", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #9020: New  pull-kueue-test-tas-scheduling-perf-release-0-15 is failing

## Description

**Which test is flaking?**:

pull-kueue-test-tas-scheduling-perf-release-0-15

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/9014/pull-kueue-test-tas-scheduling-perf-release-0-15/2019497720158359552

**Failure message or logs**:
```
2026-02-05T20:08:40.630594077Z	ERROR	controller/controller.go:474	Reconciler error	{"controller": "workload", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "Workload", "Workload": {"name":"medium-balanced-rack-5-5-0","namespace":"cq-0-1-cohort-1"}, "namespace": "cq-0-1-cohort-1", "name": "medium-balanced-rack-5-5-0", "reconcileID": "99630867-2cdf-47ef-8e9a-2abf02567266", "error": "Workload.kueue.x-k8s.io \"medium-balanced-rack-5-5-0\" is invalid: status.admission.podSetAssignments[0].topologyAssignment: Invalid value: \"object\": no such key: slices evaluating rule: valuesPerLevel must have the same length as the number of levels in this TopologyAssignment"}
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296
2026-02-05T20:08:40.730825024Z	ERROR	controller/controller.go:474	Reconciler error	{"controller": "workload", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "Workload", "Workload": {"name":"medium-balanced-rack-5-5-0","namespace":"cq-0-2-cohort-0"}, "namespace": "cq-0-2-cohort-0", "name": "medium-balanced-rack-5-5-0", "reconcileID": "b4f88f95-18fb-4958-8ec9-a1ab75b72a5e", "error": "Workload.kueue.x-k8s.io \"medium-balanced-rack-5-5-0\" is invalid: status.admission.podSetAssignments[0].topologyAssignment: Invalid value: \"object\": no such key: slices evaluating rule: valuesPerLevel must have the same length as the number of levels in this TopologyAssignment"}
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296
2026-02-05T20:08:40.830090332Z	ERROR	controller/controller.go:474	Reconciler error	{"controller": "workload", "controllerGroup": "kueue.x-k8s.io", "controllerKind": "Workload", "Workload": {"name":"small-required-rack-0-12-0","namespace":"cq-0-0-cohort-0"}, "namespace": "cq-0-0-cohort-0", "name": "small-required-rack-0-12-0", "reconcileID": "c6e93abe-a2c7-4696-9cec-06a6263bffb3", "error": "Workload.kueue.x-k8s.io \"small-required-rack-0-12-0\" is invalid: status.admission.podSetAssignments[0].topologyAssignment: Invalid value: \"object\": no such key: slices evaluating rule: valuesPerLevel must have the same length as the number of levels in this TopologyAssignment"}
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).reconcileHandler
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:474
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).processNextWorkItem
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:421
sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller[...]).Start.func1.1
	/home/prow/go/src/sigs.k8s.io/kueue/vendor/sigs.k8s.io/controller-runtime/pkg/internal/controller/controller.go:296
2026-02-05T20:08:40.833138092Z	ERROR	Start recorder	runner/main.go:392	Recorder run	{"error": "context deadline exceeded"}
main.startRecorder.func1
	/home/prow/go/src/sigs.k8s.io/kueue/test/performance/scheduler/runner/main.go:392
sync.(*WaitGroup).Go.func1
	/usr/local/go/src/sync/waitgroup.go:239
2026-02-05T20:08:40.833213283Z	ERROR	runner/main.go:228	Error	{"error": "context deadline exceeded"}
main.main
	/home/prow/go/src/sigs.k8s.io/kueue/test/performance/scheduler/runner/main.go:228
runtime.main
	/usr/local/go/src/runtime/proc.go:285
2026-02-05T20:08:40.833327374Z	INFO	Run command	runner/main.go:270	Stop the command
```

**Anything else we need to know?**:

Follow up to https://github.com/kubernetes-sigs/kueue/issues/9007

## Timeline

- 2026-02-06T08:05:55Z · @mimowo labels: added `kind/bug`, `kind/flake`

### 2026-02-06T08:11:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3858711636)

cc @ikchifo @ASverdlov @mbobrovskyi @sohankunkerkar 

Look at that `"namespace": "cq-0-0-cohort-0", "name": "small-required-rack-0-12-0", "reconcileID": "c6e93abe-a2c7-4696-9cec-06a6263bffb3", "error": "Workload.kueue.x-k8s.io \"small-required-rack-0-12-0\" is invalid: status.admission.podSetAssignments[0].topologyAssignment: Invalid value: \"object\": no such key: slices evaluating rule: valuesPerLevel must have the same length as the number of levels in this TopologyAssignment"}`

Aha! I think this is because there is no `valuesPerLevel` in v1beta1, and from 0.16 we introduced a different structure for TopologyAssignment.

So I think we need to disable the perf tests on 0.15 or send a PR to adjust the testing to use v1beta1 structures. I think it is ok to just disable the tests in `test-infra` unless someone is willing to take the work.

Btw: `2026-02-05T20:08:40.833138092Z	ERROR	Start recorder	runner/main.go:392	Recorder run	{"error": "context deadline exceeded"} main.startRecorder.func1` could probably be silenced as we did in the scraper.

- 2026-02-06T09:08:27Z · @mimowo referenced in PR [#9014](https://github.com/kubernetes-sigs/kueue/pull/9014)

### 2026-02-06T09:13:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3858975022)

Yeah, I think the cherrypicked test code assumes Workload v1beta2 is available, but the performance runner does not install conversion webhooks. So, the server Workload is in v1beta1. 

It is not a regression. Let me open a PR to disable the testing for 0.15.

- 2026-02-06T09:17:30Z · @mimowo referenced in kubernetes/test-infra PR [#36394](https://github.com/kubernetes/test-infra/pull/36394)

### 2026-02-06T09:17:41Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3858992407)

Opened: https://github.com/kubernetes/test-infra/pull/36394

### 2026-02-06T12:22:26Z · @ASverdlov commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3860132028)

Shoot, sorry, let me fix that!

/assign

- 2026-02-06T12:22:28Z · @k8s-ci-robot assigned @ASverdlov

### 2026-02-06T12:52:07Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3860283607)

FYI: if you want then sure, but from my perspective fixing 0.15 wrt to the test is just nice to have. This is a historical branch which will go out of support in 2 months. However if this is useful for you, then feel free

### 2026-02-06T13:04:39Z · @ASverdlov commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3860340088)

Yeah, I checked it briefly, and it looks like it's a lot of work for something that won't be supported in 2 months anymore. I will focus on something more productive.

/unassign

- 2026-02-06T13:04:41Z · @k8s-ci-robot unassigned @ASverdlov

### 2026-02-09T11:07:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3871068315)

/close
Thank you 👍

- 2026-02-09T11:07:32Z · @k8s-ci-robot closed this (completed)
- 2026-02-09T11:07:33Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9020#issuecomment-3871068887)
