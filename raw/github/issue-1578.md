---
kind: issue
number: 1578
title: "Flaky UT: preemption_while_borrowing,_workload_waiting_for_preemption_should_not_block_a_borrowing_workload_in_another_CQ"
url: "https://github.com/kubernetes-sigs/kueue/issues/1578"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-01-13T16:16:13Z
updated: 2024-01-15T16:01:26Z
closed: 2024-01-15T16:01:26Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mimowo"]
participants: ["alculquicondor", "mimowo"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1581]
reactions: 0
comments: 1
---

# Issue #1578: Flaky UT: preemption_while_borrowing,_workload_waiting_for_preemption_should_not_block_a_borrowing_workload_in_another_CQ

## Description

**What happened**:

/kind flake

```
    scheduler_test.go:1343: Unexpected elements left in the queue (-want,+got):
          map[string][]string(
        - 	nil,
        + 	{"cq_a": {"eng-alpha/a"}},
          )
    scheduler_test.go:1347: Unexpected elements left in inadmissible workloads (-want,+got):
          map[string][]string(
        - 	{"cq_a": {"eng-alpha/a"}},
        + 	nil,
          )
```

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1577/pull-kueue-test-unit-main/1746201565619818496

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

- 2024-01-13T16:16:13Z · @alculquicondor labels: added `kind/bug`
- 2024-01-13T16:16:16Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-01-13T16:16:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1578#issuecomment-1890564463)

/assign @mimowo

- 2024-01-13T16:16:23Z · @k8s-ci-robot assigned @mimowo
- 2024-01-15T09:20:29Z · @mimowo referenced in PR [#1581](https://github.com/kubernetes-sigs/kueue/pull/1581)
- 2024-01-15T16:01:26Z · @k8s-ci-robot closed this (completed)
