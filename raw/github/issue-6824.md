---
kind: issue
number: 6824
title: "Flaky Integration Test: Scheduler when Preemption is enabled in fairsharing and there are large values of quota and weights Queue can reclaim its nominal quota"
url: "https://github.com/kubernetes-sigs/kueue/issues/6824"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-09-15T05:49:12Z
updated: 2025-10-03T13:01:07Z
closed: 2025-10-03T13:01:07Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["pajakd"]
participants: ["mbobrovskyi", "mimowo", "pajakd", "tenzen-y"]
mentioned: ["pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7155]
reactions: 0
comments: 7
---

# Issue #6824: Flaky Integration Test: Scheduler when Preemption is enabled in fairsharing and there are large values of quota and weights Queue can reclaim its nominal quota

## Description

**What happened**:

`Scheduler Fair Sharing Suite: [It] Scheduler when Preemption is enabled in fairsharing and there are large values of quota and weights Queue can reclaim its nominal quota [slow]` failed in release-0.12 periodic Job.

```shell
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util_scheduling.go:67 with:
Not enough workloads evicted
Expected
    <int>: 0
to equal
    <int>: 3 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util_scheduling.go:67 with:
Not enough workloads evicted
Expected
    <int>: 0
to equal
    <int>: 3
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:499 @ 09/13/25 07:51:18.383
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

<img width="3168" height="482" alt="Image" src="https://github.com/user-attachments/assets/7259e200-1e88-4336-b761-da6a3d415555" />

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-12/1966767439517585408

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-09-15T05:49:13Z · @tenzen-y labels: added `kind/bug`

### 2025-09-15T05:49:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3290583088)

/kind flake

IIUC, we added this case in https://github.com/kubernetes-sigs/kueue/pull/6617

cc @pajakd @PBundyra

- 2025-09-15T05:49:45Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-22T07:52:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3317419619)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-12/1969848044652335104

### 2025-09-22T07:54:30Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3317426548)

/assign

- 2025-09-22T07:54:32Z · @k8s-ci-robot assigned @pajakd
- 2025-09-23T09:22:35Z · @pajakd referenced in PR [#6953](https://github.com/kubernetes-sigs/kueue/pull/6953)
- 2025-10-01T16:08:53Z · @mbobrovskyi referenced in PR [#7122](https://github.com/kubernetes-sigs/kueue/pull/7122)

### 2025-10-01T16:09:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3357121942)

It also happens in main: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7122/pull-kueue-test-integration-extended-main/1973390165825032192.

### 2025-10-01T16:13:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3357134440)

/retitle Flaky Integration Test: Scheduler when Preemption is enabled in fairsharing and there are large values of quota and weights Queue can reclaim its nominal quota

- 2025-10-01T16:13:21Z · @k8s-ci-robot changed the title from "release-0.12: Flaky Integration Test: Scheduler when Preemption is enabled in fairsharing and there are large values of quota and weights Queue can reclaim its nominal quota"

### 2025-10-03T11:20:55Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3365317484)

I looked at the logs and I think there is the following race condition:
https://github.com/kubernetes-sigs/kueue/blob/0d6a4aee95cb221f172cb82b88d6ebb68f1c57e0/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go#L837-L846

- The last of the 10 workloads in queue "a" is created and reserves the quota.
- Before it gets admitted, the workload in queue "b" gets created. 
- I can see in the logs that the workload in "b" evicts 2 workloads (for some reason the error in the test failure says 0 evictions).

IMO to deflake the test we should wait for the actual admission of the 10 workloads.

### 2025-10-03T11:41:10Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6824#issuecomment-3365371873)

Is it becuase the metric `ReservingActiveWorkloadsMetric` is bumped before the workloads are actually reserving the quota? 

If this is the case, then it looks like an issue on its own, as we try to bump metrics only once the transition happens. 

Still, the metrics fix may not be trivial and the issue is likely low priority. Finally, testing the metric is not the intention of the test.

So, +1 on the pragmatic flakiness fix.

- 2025-10-03T12:01:44Z · @pajakd referenced in PR [#7155](https://github.com/kubernetes-sigs/kueue/pull/7155)
- 2025-10-03T13:01:07Z · @k8s-ci-robot closed this (completed)
