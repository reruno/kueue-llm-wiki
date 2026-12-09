---
kind: issue
number: 6227
title: "[Flaky] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/6227"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-07-29T06:48:41Z
updated: 2025-08-01T17:57:38Z
closed: 2025-08-01T17:57:38Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6304]
reactions: 0
comments: 7
---

# Issue #6227: [Flaky] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage

## Description

**What happened**:
Scheduler Fair Sharing Suite: [It] Scheduler when Using AdmissionFairSharing at Cohort level should preempt a workload from LQ with higher recent usage

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:431 with:
Not enough workloads are preempted
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:431 with:
Not enough workloads are preempted
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:508 @ 07/28/25 09:04:04.895
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5174/pull-kueue-test-integration-baseline-main/1949754497840451584

**Anything else we need to know?**:

/kind flake

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-07-29T06:48:42Z · @mbobrovskyi labels: added `kind/bug`
- 2025-07-29T06:48:43Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-07-29T06:48:57Z · @mbobrovskyi referenced in PR [#5174](https://github.com/kubernetes-sigs/kueue/pull/5174)

### 2025-07-29T06:59:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3130967140)

cc @PBundyra ptal

### 2025-07-30T14:24:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3136597015)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6283/pull-kueue-test-integration-baseline-main/1950559248463171584

- 2025-07-30T14:25:18Z · @mimowo referenced in PR [#6283](https://github.com/kubernetes-sigs/kueue/pull/6283)

### 2025-07-30T15:07:32Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3136765282)

/assign

- 2025-07-30T15:07:34Z · @k8s-ci-robot assigned @IrvingMg
- 2025-07-30T17:57:18Z · @IrvingMg referenced in PR [#6304](https://github.com/kubernetes-sigs/kueue/pull/6304)

### 2025-07-31T10:51:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3139455295)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6297/pull-kueue-test-integration-baseline-main/1950867693955452928

### 2025-07-31T11:50:56Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3139656298)

> https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6297/pull-kueue-test-integration-baseline-main/1950867693955452928

Actually, this is a different test. I've opened #6324.

### 2025-08-01T09:50:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3143945222)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1951171153938616320
happened on nightly

### 2025-08-01T11:53:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6227#issuecomment-3144315441)

One more https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6345/pull-kueue-test-integration-baseline-main/1951184148903235584

- 2025-08-01T11:54:16Z · @mbobrovskyi referenced in PR [#6345](https://github.com/kubernetes-sigs/kueue/pull/6345)
- 2025-08-01T17:57:39Z · @k8s-ci-robot closed this (completed)
