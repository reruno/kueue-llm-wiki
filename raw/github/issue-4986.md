---
kind: issue
number: 4986
title: "Flaky Test: Scheduler when Using cohorts for sharing unused resources Should start workloads that are under min quota before borrowing"
url: "https://github.com/kubernetes-sigs/kueue/issues/4986"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-04-15T14:36:17Z
updated: 2025-04-16T16:06:51Z
closed: 2025-04-16T16:06:49Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5005]
reactions: 0
comments: 5
---

# Issue #4986: Flaky Test: Scheduler when Using cohorts for sharing unused resources Should start workloads that are under min quota before borrowing

## Description

**What happened**:

Failed `Scheduler Suite: [It] Scheduler when Using cohorts for sharing unused resources Should start workloads that are under min quota before borrowing` on unrelated PR: https://github.com/kubernetes-sigs/kueue/pull/4985

```shell
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:333 with:
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:333 with:
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/scheduler_test.go:1256 @ 04/15/25 14:30:41.047
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4985/pull-kueue-test-integration-main/1912148687375568896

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

- 2025-04-15T14:36:17Z · @tenzen-y labels: added `kind/bug`

### 2025-04-15T14:36:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4986#issuecomment-2805523514)

/kind flake

- 2025-04-15T14:36:33Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-04-15T14:40:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4986#issuecomment-2805566989)

cc @mbobrovskyi @mszadkow ptal

### 2025-04-16T11:58:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4986#issuecomment-2809354450)

/assign

- 2025-04-16T11:58:25Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-04-16T16:06:18Z · @mbobrovskyi referenced in PR [#5005](https://github.com/kubernetes-sigs/kueue/pull/5005)

### 2025-04-16T16:06:45Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4986#issuecomment-2810053541)

/close 

Due to fixed by https://github.com/kubernetes-sigs/kueue/pull/5005.

- 2025-04-16T16:06:50Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4986#issuecomment-2810053761)
- 2025-04-16T16:06:50Z · @k8s-ci-robot closed this (completed)
