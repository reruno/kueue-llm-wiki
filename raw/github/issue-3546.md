---
kind: issue
number: 3546
title: "[Flaky e2e] StatefulSet integration when StatefulSet created should allow to scale up after scale down to zero."
url: "https://github.com/kubernetes-sigs/kueue/issues/3546"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-11-15T13:12:22Z
updated: 2024-11-15T17:38:53Z
closed: 2024-11-15T17:38:53Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3548]
reactions: 1
comments: 0
---

# Issue #3546: [Flaky e2e] StatefulSet integration when StatefulSet created should allow to scale up after scale down to zero.

## Description

/kind flake

**What happened**:
End To End Suite: kindest/node:v1.30.0: [It] StatefulSet integration when StatefulSet created should allow to scale up after scale down to zero

**What you expected to happen**:
No random failures

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3539/pull-kueue-test-e2e-main-1-30/1857384106699001856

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

- 2024-11-15T13:12:22Z · @mbobrovskyi labels: added `kind/bug`
- 2024-11-15T13:12:25Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-11-15T14:33:18Z · @mbobrovskyi referenced in PR [#3548](https://github.com/kubernetes-sigs/kueue/pull/3548)
- 2024-11-15T17:38:53Z · @k8s-ci-robot closed this (completed)
