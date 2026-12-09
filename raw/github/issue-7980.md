---
kind: issue
number: 7980
title: "release-0.14: Flaky Integration Test: JobSet controller with TopologyAwareScheduling should admit workload which fits in a required topology domain"
url: "https://github.com/kubernetes-sigs/kueue/issues/7980"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-11-28T02:29:21Z
updated: 2025-11-28T08:02:23Z
closed: 2025-11-28T08:02:23Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7983]
reactions: 0
comments: 2
---

# Issue #7980: release-0.14: Flaky Integration Test: JobSet controller with TopologyAwareScheduling should admit workload which fits in a required topology domain

## Description

**What happened**:

- `JobSet Controller Suite: [It] JobSet controller with TopologyAwareScheduling should admit workload which fits in a required topology domain`

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:376 with:
Not enough workloads are admitted
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:376 with:
Not enough workloads are admitted
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/controller/jobs/jobset/jobset_controller_test.go:1276 @ 11/27/25 16:05:24.335
}
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-14/1994072299472424960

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

- 2025-11-28T02:29:22Z · @tenzen-y labels: added `kind/bug`

### 2025-11-28T02:29:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7980#issuecomment-3587724161)

/kind flake

- 2025-11-28T02:29:32Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-11-28T07:31:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7980#issuecomment-3588230262)

/assign

- 2025-11-28T07:31:05Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-28T07:37:34Z · @mbobrovskyi referenced in PR [#7983](https://github.com/kubernetes-sigs/kueue/pull/7983)
- 2025-11-28T08:02:23Z · @k8s-ci-robot closed this (completed)
