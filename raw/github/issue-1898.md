---
kind: issue
number: 1898
title: "Flaky E2E test for pod groups"
url: "https://github.com/kubernetes-sigs/kueue/issues/1898"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-03-25T17:40:51Z
updated: 2024-03-25T22:23:55Z
closed: 2024-03-25T22:23:55Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1905]
reactions: 0
comments: 0
---

# Issue #1898: Flaky E2E test for pod groups

## Description

**What happened**:

/kind flake

It seems that sometimes there is a lingering Pod with a finalizer.

```
Pod groups when Single CQ should allow to schedule a group of diverse pods

{Timed out after 30.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:300 with:
Expected
    <nil>: nil
to be a NotFound error failed [FAILED] Timed out after 30.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:300 with:
Expected
    <nil>: nil
to be a NotFound error
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:304 @ 03/25/24 17:25:47.542
}
```

**What you expected to happen**:

No flakiness

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1888/pull-kueue-test-e2e-main-1-29/1772312509823324160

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

- 2024-03-25T17:40:51Z · @alculquicondor labels: added `kind/bug`
- 2024-03-25T17:40:53Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-03-25T17:41:41Z · @alculquicondor referenced in PR [#1888](https://github.com/kubernetes-sigs/kueue/pull/1888)
- 2024-03-25T19:35:06Z · @alculquicondor referenced in PR [#1905](https://github.com/kubernetes-sigs/kueue/pull/1905)
- 2024-03-25T22:23:56Z · @k8s-ci-robot closed this (completed)
- 2025-03-05T13:54:04Z · @nasedil referenced in issue [#4505](https://github.com/kubernetes-sigs/kueue/issues/4505)
