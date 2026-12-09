---
kind: issue
number: 8506
title: "LWS RBACs are missing"
url: "https://github.com/kubernetes-sigs/kueue/issues/8506"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-01-09T17:17:03Z
updated: 2026-01-10T03:49:39Z
closed: 2026-01-10T03:49:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["kannon92"]
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["huang-wei"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8513]
reactions: 1
comments: 3
---

# Issue #8506: LWS RBACs are missing

## Description

**What happened**:

The released artifacts do not have RBACs for LWS:

- https://github.com/kubernetes-sigs/kueue/tree/main/config/components/rbac
- https://github.com/kubernetes-sigs/kueue/tree/main/charts/kueue/templates/rbac

**What you expected to happen**:

The same as other integrations, LWS RBAC manifests are published.

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2026-01-09T17:17:05Z · @tenzen-y labels: added `kind/bug`

### 2026-01-09T17:17:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8506#issuecomment-3729865031)

Thank you for reporting this problem @Huang-Wei 👍

### 2026-01-09T17:39:37Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8506#issuecomment-3729933253)

Thank you for reporting! It would be great to fix for the next patch releases

- 2026-01-09T20:52:28Z · @kannon92 referenced in PR [#8513](https://github.com/kubernetes-sigs/kueue/pull/8513)

### 2026-01-09T20:52:45Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8506#issuecomment-3730534083)

/assign

Opened up #8513

- 2026-01-09T20:52:48Z · @k8s-ci-robot assigned @kannon92
- 2026-01-10T03:49:40Z · @k8s-ci-robot closed this (completed)
