---
kind: issue
number: 929
title: "Workload yaml in documentation doesn't work"
url: "https://github.com/kubernetes-sigs/kueue/issues/929"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-29T14:42:14Z
updated: 2023-06-29T15:15:39Z
closed: 2023-06-29T15:15:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [930]
reactions: 0
comments: 1
---

# Issue #929: Workload yaml in documentation doesn't work

## Description

**What happened**:

https://kueue.sigs.k8s.io/docs/concepts/workload/

The `spec` field doesn't exist. It should be inside `template`

**What you expected to happen**:

Example to pass validation

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

Users are not expected to create Workload objects, but this could confuse anybody trying to integrate with kueue.

When updating this, make sure the yaml passes validation

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-06-29T14:42:14Z · @alculquicondor labels: added `kind/bug`

### 2023-06-29T14:47:55Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/929#issuecomment-1613316342)

/assign

- 2023-06-29T14:47:57Z · @k8s-ci-robot assigned @stuton
- 2023-06-29T15:11:31Z · @stuton referenced in PR [#930](https://github.com/kubernetes-sigs/kueue/pull/930)
- 2023-06-29T15:15:39Z · @k8s-ci-robot closed this (completed)
