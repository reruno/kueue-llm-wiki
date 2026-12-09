---
kind: issue
number: 2730
title: "Flaky Test: Pod groups when Single CQ should allow to preempt the lower priority group"
url: "https://github.com/kubernetes-sigs/kueue/issues/2730"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-07-31T05:26:00Z
updated: 2024-08-01T09:26:30Z
closed: 2024-08-01T09:26:30Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2731]
reactions: 0
comments: 2
---

# Issue #2730: Flaky Test: Pod groups when Single CQ should allow to preempt the lower priority group

## Description

**What happened**:

Flaky Test for `End To End Suite: kindest/node:v1.27.13: [It] Pod groups when Single CQ should allow to preempt the lower priority group`.

```shell
{Timed out after 5.001s.
Expected
    <int>: 0
to equal
    <int>: 2 failed [FAILED] Timed out after 5.001s.
Expected
    <int>: 0
to equal
    <int>: 2
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:502 @ 07/29/24 04:14:14.925
}
```

**What you expected to happen**:
It never happened any errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-e2e-main-1-27/1817773432788488192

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

- 2024-07-31T05:26:00Z · @tenzen-y labels: added `kind/bug`

### 2024-07-31T05:26:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2730#issuecomment-2259697689)

/kind flake

- 2024-07-31T05:26:09Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-07-31T07:09:58Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2730#issuecomment-2259827894)

/assign

- 2024-07-31T07:10:00Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-31T08:42:54Z · @mbobrovskyi referenced in PR [#2731](https://github.com/kubernetes-sigs/kueue/pull/2731)
- 2024-08-01T09:26:30Z · @k8s-ci-robot closed this (completed)
