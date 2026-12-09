---
kind: issue
number: 3212
title: "Flaky test: Scheduler with WaitForPodsReady Suite"
url: "https://github.com/kubernetes-sigs/kueue/issues/3212"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-10-10T07:45:33Z
updated: 2024-10-17T06:37:04Z
closed: 2024-10-17T06:37:04Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["irvingmg", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3248]
reactions: 0
comments: 5
---

# Issue #3212: Flaky test: Scheduler with WaitForPodsReady Suite

## Description

**What happened**:

Flaky testing on "Scheduler with WaitForPodsReady Suite: [It] SchedulerWithWaitForPodsReadyNonblockingMode Long PodsReady timeout Should not block admission of one new workload if two are considered in the same scheduling cycle".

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
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/scheduler/podsready/scheduler_test.go:635 @ 10/10/24 06:15:45.64
}
```

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-integration-main/1844256892138819584

**What you expected to happen**:
No errors happened

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-integration-main/1844256892138819584

<img width="1196" alt="Screenshot 2024-10-10 at 16 44 47" src="https://github.com/user-attachments/assets/c2fcdb02-30ec-45c7-b733-c1c15e1ae370">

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

- 2024-10-10T07:45:33Z · @tenzen-y labels: added `kind/bug`

### 2024-10-10T07:45:41Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3212#issuecomment-2404329033)

/kind flake

- 2024-10-10T07:45:43Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-10-11T11:21:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3212#issuecomment-2407202562)

/cc @IrvingMg @mbobrovskyi

### 2024-10-11T11:33:56Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3212#issuecomment-2407222125)

/assign

- 2024-10-11T11:33:57Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-10-11T15:48:05Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3212#issuecomment-2407686049)

/assign

- 2024-10-11T15:48:07Z · @k8s-ci-robot assigned @IrvingMg

### 2024-10-11T15:48:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3212#issuecomment-2407686535)

/unassign

- 2024-10-11T15:48:27Z · @k8s-ci-robot unassigned @mbobrovskyi
- 2024-10-15T06:57:31Z · @mimowo referenced in issue [#3233](https://github.com/kubernetes-sigs/kueue/issues/3233)
- 2024-10-16T23:48:07Z · @IrvingMg referenced in PR [#3248](https://github.com/kubernetes-sigs/kueue/pull/3248)
- 2024-10-17T06:37:04Z · @k8s-ci-robot closed this (completed)
