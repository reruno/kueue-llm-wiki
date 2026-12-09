---
kind: issue
number: 2876
title: "[Flaky test] Unit test for pkg/scheduler/preemption fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/2876"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-08-22T08:47:37Z
updated: 2024-08-26T15:23:54Z
closed: 2024-08-26T15:23:54Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2888]
reactions: 0
comments: 1
---

# Issue #2876: [Flaky test] Unit test for pkg/scheduler/preemption fails

## Description

/kind flake

**What happened**:
Flaky unit test for `pkg/scheduler/preemption` `TestPreemption/preempt_newer_workloads_with_the_same_priority`.

```
=== Failed
=== FAIL: pkg/scheduler/preemption TestPreemption/preempt_newer_workloads_with_the_same_priority (0.10s)
    preemption_test.go:1467: Issued preemptions (-want,+got):
          sets.Set[string](
        - 	{"/wl2:InClusterQueue": {}},
        + 	{"/wl3:InClusterQueue": {}},
          )
=== FAIL: pkg/scheduler/preemption TestPreemption (3.38s)
```

**What you expected to happen**:
It never happened.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2875/pull-kueue-test-unit-main/1826529623073099776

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

- 2024-08-22T08:47:37Z · @mbobrovskyi labels: added `kind/bug`
- 2024-08-22T08:47:41Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-24T00:33:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2876#issuecomment-2307956981)

/assign

- 2024-08-24T00:33:38Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-24T00:51:05Z · @mbobrovskyi referenced in PR [#2888](https://github.com/kubernetes-sigs/kueue/pull/2888)
- 2024-08-26T15:23:55Z · @k8s-ci-robot closed this (completed)
