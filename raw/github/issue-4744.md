---
kind: issue
number: 4744
title: "Flaky Test: End To End Suite: LeaderWorkerSet created with WorkloadPriorityClass should allow to update the PodTemplate in LeaderWorkerSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/4744"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-03-21T13:39:20Z
updated: 2025-03-21T14:14:33Z
closed: 2025-03-21T14:14:33Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4746]
reactions: 0
comments: 2
---

# Issue #4744: Flaky Test: End To End Suite: LeaderWorkerSet created with WorkloadPriorityClass should allow to update the PodTemplate in LeaderWorkerSet

## Description

**What happened**:

End To End Suite: kindest/node:v1.29.14: [It] LeaderWorkerSet integration when LeaderWorkerSet created with WorkloadPriorityClass should allow to update the PodTemplate in LeaderWorkerSet

```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:763 with:
Expected
    <int32>: 1
to equal
    <int32>: 0 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:763 with:
Expected
    <int32>: 1
to equal
    <int32>: 0
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:776 @ 03/21/25 12:34:07.615
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4059/pull-kueue-test-e2e-main-1-29/1903059880458063872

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

- 2025-03-21T13:39:20Z · @mbobrovskyi labels: added `kind/bug`

### 2025-03-21T13:42:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4744#issuecomment-2743408034)

Let;s use LongTimeout here

### 2025-03-21T13:45:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4744#issuecomment-2743415291)

/assign

- 2025-03-21T13:45:59Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-21T13:47:17Z · @mbobrovskyi referenced in PR [#4745](https://github.com/kubernetes-sigs/kueue/pull/4745)
- 2025-03-21T13:49:45Z · @mbobrovskyi referenced in PR [#4746](https://github.com/kubernetes-sigs/kueue/pull/4746)
- 2025-03-21T14:14:34Z · @k8s-ci-robot closed this (completed)
