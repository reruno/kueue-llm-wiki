---
kind: issue
number: 2454
title: "Flaky integration test: Should print cluster queues list with paging"
url: "https://github.com/kubernetes-sigs/kueue/issues/2454"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-06-20T05:20:19Z
updated: 2024-06-21T09:32:55Z
closed: 2024-06-21T09:32:55Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2455]
reactions: 0
comments: 1
---

# Issue #2454: Flaky integration test: Should print cluster queues list with paging

## Description

**What happened**:
Integration test failed: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2452/pull-kueue-test-integration-main/1803655079367020544.

**What you expected to happen**:
No flake

**How to reproduce it (as minimally and precisely as possible)**:
Repeat the build.

**Anything else we need to know?**:

```
{Expected
    <string>: "...AGE
    cluster..."
to equal               |
    <string>: "...AGE
    cq1    ..." failed [FAILED] Expected
    <string>: "...AGE
    cluster..."
to equal               |
    <string>: "...AGE
    cq1    ..."
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/list_test.go:178 @ 06/20/24 05:11:36.562
}
```

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-06-20T05:20:19Z · @mbobrovskyi labels: added `kind/bug`
- 2024-06-20T05:21:06Z · @mbobrovskyi referenced in PR [#2452](https://github.com/kubernetes-sigs/kueue/pull/2452)

### 2024-06-20T05:29:15Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2454#issuecomment-2179844559)

/assign

- 2024-06-20T05:29:17Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-06-20T05:59:39Z · @mbobrovskyi referenced in PR [#2455](https://github.com/kubernetes-sigs/kueue/pull/2455)
- 2024-06-21T09:32:55Z · @k8s-ci-robot closed this (completed)
