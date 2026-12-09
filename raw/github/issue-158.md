---
kind: issue
number: 158
title: "Flaky integration test for the scheduler?"
url: "https://github.com/kubernetes-sigs/kueue/issues/158"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-28T20:32:57Z
updated: 2022-03-30T16:54:26Z
closed: 2022-03-30T16:54:26Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [159, 163]
reactions: 0
comments: 3
---

# Issue #158: Flaky integration test for the scheduler?

## Description

**What happened**:

The integration tests failed with a extraneous message in the logs:

```
ERROR	scheduler	Updating QueuedWorkload status	{"error": "resource name may not be empty"}
    sigs.k8s.io/kueue/pkg/scheduler.(*Scheduler).schedule
    	/home/prow/go/src/sigs.k8s.io/kueue/pkg/scheduler/scheduler.go:128
    k8s.io/apimachinery/pkg/util/wait.JitterUntilWithContext.func1
    	/home/prow/go/pkg/mod/k8s.io/apimachinery@v0.23.4/pkg/util/wait/wait.go:188
    k8s.io/apimachinery/pkg/util/wait.BackoffUntil.func1
    	/home/prow/go/pkg/mod/k8s.io/apimachinery@v0.23.4/pkg/util/wait/wait.go:155
    k8s.io/apimachinery/pkg/util/wait.BackoffUntil
    	/home/prow/go/pkg/mod/k8s.io/apimachinery@v0.23.4/pkg/util/wait/wait.go:156
    k8s.io/apimachinery/pkg/util/wait.JitterUntil
    	/home/prow/go/pkg/mod/k8s.io/apimachinery@v0.23.4/pkg/util/wait/wait.go:133
    k8s.io/apimachinery/pkg/util/wait.JitterUntilWithContext
    	/home/prow/go/pkg/mod/k8s.io/apimachinery@v0.23.4/pkg/util/wait/wait.go:188
    k8s.io/apimachinery/pkg/util/wait.UntilWithContext
    	/home/prow/go/pkg/mod/k8s.io/apimachinery@v0.23.4/pkg/util/wait/wait.go:99
    sigs.k8s.io/kueue/pkg/scheduler.(*Scheduler).Start
    	/home/prow/go/src/sigs.k8s.io/kueue/pkg/scheduler/scheduler.go:66
    sigs.k8s.io/kueue/test/integration/scheduler.managerAndSchedulerSetup.func1
    	/home/prow/go/src/sigs.k8s.io/kueue/test/integration/scheduler/suite_test.go:87
```

Full error log: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/157/pull-kueue-test-integration-main/1508537482113716224

So somehow we got a QW without a name? The only way I could see this possibly happen is that we used a QW object without cloning it from the informer cache.

**What you expected to happen**:

No error

**How to reproduce it (as minimally and precisely as possible)**:

No idea. I will try to run the test multiple times.

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): main
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2022-03-28T20:32:57Z · @alculquicondor labels: added `kind/bug`
- 2022-03-28T20:33:22Z · @alculquicondor changed the title from "Flaky integration test?"
- 2022-03-28T20:33:45Z · @alculquicondor referenced in PR [#157](https://github.com/kubernetes-sigs/kueue/pull/157)
- 2022-03-28T21:26:52Z · @alculquicondor referenced in PR [#159](https://github.com/kubernetes-sigs/kueue/pull/159)
- 2022-03-28T21:29:42Z · @k8s-ci-robot closed this (completed)

### 2022-03-29T13:51:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/158#issuecomment-1081899027)

/reopen

It looks like there is still another bug https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/157/pull-kueue-test-integration-main/1508802194659348480

There is only one error in the log:

```
ERROR	scheduler	Admitting workload and assigning flavors	{"queuedWorkload": {"name":"job","namespace":"core-qsjsr"}, "clusterQueue": {"name":"cluster-queue-with-selector"}, "error": "Operation cannot be fulfilled on queuedworkloads.kueue.x-k8s.io \"job\": the object has been modified; please apply your changes to the latest version and try again"}
```

which is somewhat expected (there was probably a status update in-between). However, we should have retried, and I see no indication that it happened. So maybe there is a bug when re-queueing.

- 2022-03-29T13:51:24Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/158#issuecomment-1081899253)
- 2022-03-29T13:51:24Z · @k8s-ci-robot reopened this
- 2022-03-29T15:29:19Z · @alculquicondor referenced in PR [#160](https://github.com/kubernetes-sigs/kueue/pull/160)
- 2022-03-29T17:53:08Z · @alculquicondor referenced in PR [#161](https://github.com/kubernetes-sigs/kueue/pull/161)
- 2022-03-29T18:45:59Z · @alculquicondor referenced in PR [#163](https://github.com/kubernetes-sigs/kueue/pull/163)

### 2022-03-29T21:05:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/158#issuecomment-1082372730)

This last failure has more informative logs

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/163/pull-kueue-test-integration-main/1508910799555399680

There is QW update event after the workload is assumed. The scheduler never retries.

- 2022-03-30T16:54:26Z · @k8s-ci-robot closed this (completed)
