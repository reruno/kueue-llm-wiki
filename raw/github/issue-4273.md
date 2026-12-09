---
kind: issue
number: 4273
title: "[Flaky test] Scheduler when Scheduling workloads on clusterQueues when Hold LocalQueue at startup Should admit workloads according to their priorities"
url: "https://github.com/kubernetes-sigs/kueue/issues/4273"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-17T07:04:42Z
updated: 2026-01-19T07:37:06Z
closed: 2026-01-19T07:37:05Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["KPostOffice", "mimowo", "nasedil", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 13
---

# Issue #4273: [Flaky test] Scheduler when Scheduling workloads on clusterQueues when Hold LocalQueue at startup Should admit workloads according to their priorities

## Description

/kind flake
**What happened**:

Failed test: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1891370482536550400

**What you expected to happen**:

no failures

**How to reproduce it (as minimally and precisely as possible)**:

Run CI 

**Anything else we need to know?**:

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:324 with:
Not enough workloads are pending
Expected
    <int>: 2
to equal
    <int>: 3 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:324 with:
Not enough workloads are pending
Expected
    <int>: 2
to equal
    <int>: 3
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/scheduler_test.go:565 @ 02/17/25 06:28:13.731
}
```
**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-02-17T07:04:42Z · @mimowo labels: added `kind/bug`

### 2025-02-17T07:04:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2662228964)

/kind flake

- 2025-02-17T07:04:57Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-02-17T22:57:13Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2664195531)

```bash
export GINKGO_ARGS='--focus "Scheduler when Scheduling workloads on clusterQueues when Hold LocalQueue at startup Should admit workloads according to their priorities"'
export INTEGRATION_TARGET='test/integration/singlecluster/scheduler'
count=0

while make test-integration ;
do
  count=$[$count + 1]
  echo $count
done
```

ran this trying to reproduce flake ~100 times and have not been able to  reproduce locally

### 2025-02-18T07:31:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2664820597)

> ran this trying to reproduce flake ~100 times and have not been able to reproduce locally

Thanks for looking at the issue. The other tactics I use for reproducing the issues locally:
- add some stress (./bin/stress --cpu=N)
- add `--race` to `GINKGO_ARGS`
- recompile with instrumentation, here are the steps for k8s tests, but it should be possible to adapt for Kueue:

```sh
# install stress command
go install golang.org/x/tools/cmd/stress@latest

# recompile with race instrumentation
go test ./pkg/controller/job -race -c

# run (it loops and reports failures)
stress ./job.test -test.run TestJobApiBackoffReset
```

### 2025-03-10T00:29:31Z · @nasedil commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2709166326)

There is an error in logs just before the start of the 10s timeout:
```
  2025-02-17T06:28:03.756560364Z	ERROR	scheduler	scheduler/scheduler.go:594	Could not update Workload status	{"schedulingCycle": 43, "error": "Operation cannot be fulfilled on workloads.kueue.x-k8s.io \"wl-mid-priority-1\": the object has been modified; please apply your changes to the latest version and try again"}
  sigs.k8s.io/kueue/pkg/scheduler.(*Scheduler).requeueAndUpdate
  	/home/prow/go/src/kubernetes-sigs/kueue/pkg/scheduler/scheduler.go:594
  sigs.k8s.io/kueue/pkg/scheduler.(*Scheduler).schedule
  	/home/prow/go/src/kubernetes-sigs/kueue/pkg/scheduler/scheduler.go:292
  sigs.k8s.io/kueue/pkg/util/wait.untilWithBackoff.func1
  	/home/prow/go/src/kubernetes-sigs/kueue/pkg/util/wait/backoff.go:43
  k8s.io/apimachinery/pkg/util/wait.BackoffUntil.func1
  	/home/prow/go/src/kubernetes-sigs/kueue/vendor/k8s.io/apimachinery/pkg/util/wait/backoff.go:226
  k8s.io/apimachinery/pkg/util/wait.BackoffUntil
  	/home/prow/go/src/kubernetes-sigs/kueue/vendor/k8s.io/apimachinery/pkg/util/wait/backoff.go:227
  sigs.k8s.io/kueue/pkg/util/wait.untilWithBackoff
  	/home/prow/go/src/kubernetes-sigs/kueue/pkg/util/wait/backoff.go:42
  sigs.k8s.io/kueue/pkg/util/wait.UntilWithBackoff
  	/home/prow/go/src/kubernetes-sigs/kueue/pkg/util/wait/backoff.go:34
```

- 2025-03-10T07:19:49Z · @mimowo referenced in issue [#4432](https://github.com/kubernetes-sigs/kueue/issues/4432)

### 2025-03-11T10:44:50Z · @nasedil commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2713638003)

I've tried to reproduce locally with --race arg for Ginkgo and also running `/usr/bin/stress --cpu 90`, no failed tests after 100 attempts

- 2025-05-26T14:26:45Z · @tenzen-y referenced in PR [#5345](https://github.com/kubernetes-sigs/kueue/pull/5345)
- 2025-06-09T10:50:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-2955431340)
- 2025-06-09T10:50:17Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-09T11:31:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3052290957)
- 2025-07-09T11:31:48Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-07-09T11:56:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3052369160)

/remove-lifecycle rotten

- 2025-07-09T11:56:04Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2025-10-07T12:49:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3376748587)
- 2025-10-07T12:49:27Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-10-07T13:03:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3376803320)

/remove-lifecycle stale

- 2025-10-07T13:03:42Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-01-05T13:24:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3710414623)
- 2026-01-05T13:24:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-19T07:37:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3766888991)

/close
1. we no longer have logs to investigate
2. it has not repeated itself for long
3. it is likely fixed by https://github.com/kubernetes-sigs/kueue/pull/7281

- 2026-01-19T07:37:05Z · @k8s-ci-robot closed this (completed)
- 2026-01-19T07:37:06Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4273#issuecomment-3766889550)
