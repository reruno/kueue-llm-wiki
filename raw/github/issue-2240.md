---
kind: issue
number: 2240
title: "scalability: \"Average CPU usage\" flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/2240"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-20T18:10:19Z
updated: 2024-05-21T10:26:45Z
closed: 2024-05-21T10:26:45Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["tenzen-y", "trasc"]
mentioned: ["mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2248]
reactions: 1
comments: 2
---

# Issue #2240: scalability: "Average CPU usage" flakes

## Description

/kind flake
**What happened**:
The scalability test failed on the "Average CPU usage 504mCpu is greater than maximum expected 500mCPU".

```shell
{Failed  === RUN   TestScalability/CommandStats
    checker_test.go:87: Average CPU usage 504mCpu is greater than maximum expected 500mCPU
--- FAIL: TestScalability/CommandStats (0.00s)
}
```

**What you expected to happen**:
No error happened.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2235/pull-kueue-test-scheduling-perf-main/1792493875051368448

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

- 2024-05-20T18:10:19Z · @tenzen-y labels: added `kind/bug`
- 2024-05-20T18:10:21Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-20T18:10:31Z · @tenzen-y referenced in PR [#2235](https://github.com/kubernetes-sigs/kueue/pull/2235)

### 2024-05-20T18:10:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2240#issuecomment-2120952936)

cc: @trasc @mimowo

### 2024-05-21T07:24:17Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2240#issuecomment-2121934705)

/assign

- 2024-05-21T07:24:19Z · @k8s-ci-robot assigned @trasc
- 2024-05-21T09:13:59Z · @trasc referenced in PR [#2248](https://github.com/kubernetes-sigs/kueue/pull/2248)
- 2024-05-21T10:26:45Z · @k8s-ci-robot closed this (completed)
