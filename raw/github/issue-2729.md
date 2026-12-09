---
kind: issue
number: 2729
title: "Flaky Test: Pod groups when Single CQ Failed Pod can be replaced in group"
url: "https://github.com/kubernetes-sigs/kueue/issues/2729"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-07-31T05:24:07Z
updated: 2024-07-31T15:35:44Z
closed: 2024-07-31T15:35:44Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2733]
reactions: 0
comments: 2
---

# Issue #2729: Flaky Test: Pod groups when Single CQ Failed Pod can be replaced in group

## Description

**What happened**:

Flaky Test for  `End To End Suite: kindest/node:v1.27.13: [It] Pod groups when Single CQ Failed Pod can be replaced in group`.

```shell
{Timed out after 5.001s.
Expected
    <v1.PodPhase>: Pending
to equal
    <v1.PodPhase>: Failed failed [FAILED] Timed out after 5.001s.
Expected
    <v1.PodPhase>: Pending
to equal
    <v1.PodPhase>: Failed
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:220 @ 07/29/24 04:13:50.231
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

- 2024-07-31T05:24:07Z · @tenzen-y labels: added `kind/bug`

### 2024-07-31T05:24:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2729#issuecomment-2259696040)

/kind flake

- 2024-07-31T05:24:34Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-07-31T06:24:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2729#issuecomment-2259763392)

/assign

- 2024-07-31T06:24:55Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-31T10:54:16Z · @mbobrovskyi referenced in PR [#2733](https://github.com/kubernetes-sigs/kueue/pull/2733)
- 2024-07-31T15:35:44Z · @k8s-ci-robot closed this (completed)
- 2026-03-09T06:15:31Z · @sohankunkerkar referenced in issue [#9713](https://github.com/kubernetes-sigs/kueue/issues/9713)
