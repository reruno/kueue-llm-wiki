---
kind: issue
number: 4160
title: "[Flaky E2E] StatefulSet integration when StatefulSet created should allow to change queue name if ReadyReplicas=0"
url: "https://github.com/kubernetes-sigs/kueue/issues/4160"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-02-06T11:10:37Z
updated: 2025-02-10T13:39:59Z
closed: 2025-02-10T13:39:59Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4150]
reactions: 0
comments: 1
---

# Issue #4160: [Flaky E2E] StatefulSet integration when StatefulSet created should allow to change queue name if ReadyReplicas=0

## Description

/kind flake

**What happened**:

End To End Suite: kindest/node:v1.32.0: [It] StatefulSet integration when StatefulSet created should allow to change queue name if ReadyReplicas=0 

```
{Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:366 with:
Expected
    <int32>: 0
to equal
    <int32>: 3 failed [FAILED] Timed out after 45.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:366 with:
Expected
    <int32>: 0
to equal
    <int32>: 3
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:367 @ 02/06/25 10:58:59.115
}
```

**What you expected to happen**:
No failures

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4159/pull-kueue-test-e2e-main-1-32/1887452310766882816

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

- 2025-02-06T11:10:37Z · @mbobrovskyi labels: added `kind/bug`
- 2025-02-06T11:10:40Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-02-06T11:10:58Z · @mbobrovskyi referenced in PR [#4159](https://github.com/kubernetes-sigs/kueue/pull/4159)

### 2025-02-06T11:14:05Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4160#issuecomment-2639530416)

/assign

- 2025-02-06T11:14:07Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-02-06T11:14:22Z · @mbobrovskyi referenced in PR [#4150](https://github.com/kubernetes-sigs/kueue/pull/4150)
- 2025-02-10T13:39:59Z · @k8s-ci-robot closed this (completed)
