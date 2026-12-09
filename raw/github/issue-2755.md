---
kind: issue
number: 2755
title: "Flaky Test: TestScalability/CommandStats"
url: "https://github.com/kubernetes-sigs/kueue/issues/2755"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-08-02T06:22:05Z
updated: 2024-08-02T07:28:51Z
closed: 2024-08-02T07:28:51Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["tenzen-y"]
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2758]
reactions: 0
comments: 2
---

# Issue #2755: Flaky Test: TestScalability/CommandStats

## Description

**What happened**:

Flaky test for `TestScalability/CommandStats`.

```shell
{Failed  === RUN   TestScalability/CommandStats
    checker_test.go:87: Average CPU usage 516mCpu is greater than maximum expected 515mCPU
--- FAIL: TestScalability/CommandStats (0.00s)
}
```

**What you expected to happen**:

It never happened. 

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-scheduling-perf-main/1819194281240301568

<img width="1052" alt="Screenshot 2024-08-02 at 15 21 12" src="https://github.com/user-attachments/assets/d0a3f99d-d4c8-48bd-accb-7ff7370bf722">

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

- 2024-08-02T06:22:05Z · @tenzen-y labels: added `kind/bug`

### 2024-08-02T06:22:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2755#issuecomment-2264648670)

/assign
/kinf flake

- 2024-08-02T06:22:19Z · @k8s-ci-robot assigned @tenzen-y

### 2024-08-02T06:22:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2755#issuecomment-2264648763)

/kind flake

- 2024-08-02T06:22:25Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-08-02T06:26:05Z · @tenzen-y referenced in PR [#2758](https://github.com/kubernetes-sigs/kueue/pull/2758)
- 2024-08-02T07:28:51Z · @k8s-ci-robot closed this (completed)
