---
kind: issue
number: 2638
title: "Flaky Performance Test: Usage 55.19% is less then expected 56.00%"
url: "https://github.com/kubernetes-sigs/kueue/issues/2638"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-07-18T12:52:52Z
updated: 2024-07-18T14:58:10Z
closed: 2024-07-18T14:58:10Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2639]
reactions: 0
comments: 1
---

# Issue #2638: Flaky Performance Test: Usage 55.19% is less then expected 56.00%

## Description

**What happened**:
```
{Failed  === RUN   TestScalability/ClusterQueueClasses/cq
    checker_test.go:103: Usage 55.19% is less then expected 56.00%
--- FAIL: TestScalability/ClusterQueueClasses/cq (0.00s)
}
```

**What you expected to happen**:
Errors never has been seen.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2636/pull-kueue-test-scheduling-perf-main/1813914677910966272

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

- 2024-07-18T12:52:52Z · @mbobrovskyi labels: added `kind/bug`
- 2024-07-18T13:03:59Z · @mbobrovskyi changed the title from "Flaky Scheduling Test: Usage 55.19% is less then expected 56.00%"
- 2024-07-18T13:49:59Z · @mbobrovskyi referenced in PR [#2639](https://github.com/kubernetes-sigs/kueue/pull/2639)

### 2024-07-18T13:57:44Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2638#issuecomment-2236600227)

/assign

- 2024-07-18T13:57:46Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-18T14:58:10Z · @k8s-ci-robot closed this (completed)
