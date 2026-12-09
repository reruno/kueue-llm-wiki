---
kind: issue
number: 3044
title: "Flaky: Should allow fetching information about pending workloads in LocalQueue."
url: "https://github.com/kubernetes-sigs/kueue/issues/3044"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-09-13T17:14:11Z
updated: 2024-09-16T07:07:15Z
closed: 2024-09-16T07:07:15Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3047]
reactions: 1
comments: 1
---

# Issue #3044: Flaky: Should allow fetching information about pending workloads in LocalQueue.

## Description

**What happened**:
Flaky test on `pull-kueue-test-e2e-main-1-31`:

End To End Suite: kindest/node:v1.31.0: [It] Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in LocalQueue

Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in LocalQueue.

```
{Timed out after 5.000s.
Expected
    <int>: 1
to equal
    <int>: 0 failed [FAILED] Timed out after 5.000s.
Expected
    <int>: 1
to equal
    <int>: 0
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:307 @ 09/13/24 16:50:11.318
}
```

**What you expected to happen**:
Any errors have never been seen.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3043/pull-kueue-test-e2e-main-1-31/1834633751506718720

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

- 2024-09-13T17:14:11Z · @mbobrovskyi labels: added `kind/bug`
- 2024-09-13T17:14:34Z · @mbobrovskyi changed the title from "Flaky: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in LocalQueue."

### 2024-09-13T17:14:53Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3044#issuecomment-2349510743)

/kind flake

- 2024-09-13T17:14:56Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-09-13T18:26:08Z · @mbobrovskyi referenced in PR [#3047](https://github.com/kubernetes-sigs/kueue/pull/3047)
- 2024-09-16T07:07:15Z · @k8s-ci-robot closed this (completed)
