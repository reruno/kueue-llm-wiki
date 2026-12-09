---
kind: issue
number: 8523
title: "[Release-0.14 Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created with WorkloadPriorityClass should allow to update the workload priority in LeaderWorkerSet"
url: "https://github.com/kubernetes-sigs/kueue/issues/8523"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2026-01-10T15:41:06Z
updated: 2026-01-12T19:35:44Z
closed: 2026-01-12T19:35:43Z
labels: ["kind/bug", "kind/failing-test"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mbobrovskyi", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #8523: [Release-0.14 Flaky E2E] LeaderWorkerSet integration when LeaderWorkerSet created with WorkloadPriorityClass should allow to update the workload priority in LeaderWorkerSet

## Description

/kind flake

**What happened**:

End To End Suite: kindest/node:v1.35.0: [It] LeaderWorkerSet integration when LeaderWorkerSet created with WorkloadPriorityClass should allow to update the workload priority in LeaderWorkerSet

```
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:885 with:
Expected
    <string>: low-priority
to equal
    <string>: high-priority failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:885 with:
Expected
    <string>: low-priority
to equal
    <string>: high-priority
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/leaderworkerset_test.go:886 @ 01/10/26 07:13:02.779
}
```

**What you expected to happen**:
No issue.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/8520/pull-kueue-test-e2e-release-0-14-1-35/2009881132048322560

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

- 2026-01-10T15:41:07Z · @mbobrovskyi labels: added `kind/bug`
- 2026-01-10T15:41:08Z · @k8s-ci-robot labels: added `kind/flake`
- 2026-01-10T15:41:28Z · @mbobrovskyi referenced in PR [#8520](https://github.com/kubernetes-sigs/kueue/pull/8520)

### 2026-01-11T09:24:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8523#issuecomment-3734294237)

We are tracking and investigating the root casue in https://github.com/kubernetes-sigs/kueue/pull/8516

### 2026-01-11T09:24:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8523#issuecomment-3734294434)

/assign @sohankunkerkar

- 2026-01-11T09:24:20Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-01-12T08:46:37Z · @mimowo referenced in PR [#8531](https://github.com/kubernetes-sigs/kueue/pull/8531)

### 2026-01-12T12:45:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8523#issuecomment-3738384361)

/remove-kind flake
/kind failing-test
As it fails consistently

- 2026-01-12T12:45:37Z · @k8s-ci-robot labels: added `kind/failing-test`; removed `kind/flake`
- 2026-01-12T12:51:28Z · @mimowo referenced in PR [#8541](https://github.com/kubernetes-sigs/kueue/pull/8541)

### 2026-01-12T19:35:38Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8523#issuecomment-3740179987)

/close
as this is fixed in https://github.com/kubernetes-sigs/kueue/pull/8541

- 2026-01-12T19:35:43Z · @k8s-ci-robot closed this (completed)
- 2026-01-12T19:35:44Z · @k8s-ci-robot (bot): @sohankunkerkar: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8523#issuecomment-3740180271)
