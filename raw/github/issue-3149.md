---
kind: issue
number: 3149
title: "[Flaky integration test] SchedulerWithWaitForPodsReady Long PodsReady timeout Should block admission of one new workload if two are considered in the same scheduling cycle"
url: "https://github.com/kubernetes-sigs/kueue/issues/3149"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-09-27T07:42:17Z
updated: 2024-09-30T15:34:05Z
closed: 2024-09-30T15:34:05Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3166]
reactions: 0
comments: 3
---

# Issue #3149: [Flaky integration test] SchedulerWithWaitForPodsReady Long PodsReady timeout Should block admission of one new workload if two are considered in the same scheduling cycle

## Description

**What happened**:
Scheduler with WaitForPodsReady Suite: [It] SchedulerWithWaitForPodsReady Long PodsReady timeout Should block admission of one new workload if two are considered in the same scheduling cycle

```
{Timed out after 5.001s.
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2 failed [FAILED] Timed out after 5.001s.
Not enough workloads are pending
Expected
    <int>: 1
to equal
    <int>: 2
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/scheduler/podsready/scheduler_test.go:177 @ 09/26/24 16:12:49.608
}
```

**What you expected to happen**:
No random failure.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3148/pull-kueue-test-integration-main/1839333717571538944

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

- 2024-09-27T07:42:17Z · @mbobrovskyi labels: added `kind/bug`
- 2024-09-27T07:42:53Z · @mbobrovskyi referenced in PR [#3148](https://github.com/kubernetes-sigs/kueue/pull/3148)

### 2024-09-27T10:49:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3149#issuecomment-2378995235)

/kind flake

- 2024-09-27T10:49:08Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-09-27T17:23:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3149#issuecomment-2379741778)

/assign

- 2024-09-27T17:23:22Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-09-30T06:51:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3149#issuecomment-2382254221)

Looks like another occurrence: https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-integration-main/1840270117556981760

- 2024-09-30T07:13:04Z · @mbobrovskyi referenced in PR [#3145](https://github.com/kubernetes-sigs/kueue/pull/3145)
- 2024-09-30T09:53:47Z · @mimowo referenced in PR [#3163](https://github.com/kubernetes-sigs/kueue/pull/3163)
- 2024-09-30T14:15:23Z · @mbobrovskyi referenced in PR [#3166](https://github.com/kubernetes-sigs/kueue/pull/3166)
- 2024-09-30T15:34:05Z · @k8s-ci-robot closed this (completed)
