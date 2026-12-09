---
kind: issue
number: 2708
title: "Flaky Performance Test: checker_test"
url: "https://github.com/kubernetes-sigs/kueue/issues/2708"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2024-07-26T16:09:38Z
updated: 2024-11-05T07:05:08Z
closed: 2024-11-05T07:05:06Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["IrvingMg", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #2708: Flaky Performance Test: checker_test

## Description

**What happened**:
Flaky test for `test/performance/scheduler/checker TestScalability`.

```
=== Failed
=== FAIL: test/performance/scheduler/checker TestScalability/WorkloadClasses/large (0.00s)
    checker_test.go:117: Average wait for admission 11213ms is more then expected 11000ms
```

**What you expected to happen**:
Errors have never been seen.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2642/pull-kueue-test-scheduling-perf-main/1816858084459417600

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

- 2024-07-26T16:09:38Z · @IrvingMg labels: added `kind/bug`

### 2024-07-26T16:09:49Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2708#issuecomment-2253071646)

/kind flake

- 2024-07-26T16:09:51Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-07-26T16:10:45Z · @IrvingMg referenced in PR [#2642](https://github.com/kubernetes-sigs/kueue/pull/2642)

### 2024-07-29T12:28:01Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2708#issuecomment-2255799275)

/assign

- 2024-07-29T12:28:03Z · @k8s-ci-robot assigned @trasc
- 2024-07-30T11:15:28Z · @trasc referenced in issue [#2723](https://github.com/kubernetes-sigs/kueue/issues/2723)

### 2024-08-07T14:48:03Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2708#issuecomment-2273657676)

This looks to be caused just by a high load in the test infra.

We can keep it open for tracking purposes.

### 2024-11-05T07:05:01Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2708#issuecomment-2456392198)

I believe we can close it for now as:

1. the issue was no longer observed
2. we have the retry mechanism: https://github.com/kubernetes-sigs/kueue/pull/3020 , able to retry the test and ignore infra cased flakes (eg. https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-scheduling-perf-main/1852546889136738304)
3. the board is clean for 2 months: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-scheduling-perf-main

/close

- 2024-11-05T07:05:06Z · @k8s-ci-robot closed this (completed)
- 2024-11-05T07:05:07Z · @k8s-ci-robot (bot): @trasc: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2708#issuecomment-2456392306)
