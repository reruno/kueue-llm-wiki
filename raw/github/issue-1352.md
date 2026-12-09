---
kind: issue
number: 1352
title: "Removing the pod leads to stucking"
url: "https://github.com/kubernetes-sigs/kueue/issues/1352"
state: closed
state_reason: completed
author: stuton
author_association: CONTRIBUTOR
created: 2023-11-20T14:29:14Z
updated: 2023-11-20T14:52:26Z
closed: 2023-11-20T14:52:26Z
labels: ["kind/bug"]
milestone: null
assignees: ["stuton"]
participants: ["stuton"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #1352: Removing the pod leads to stucking

## Description

**What happened**:
For single pod support in v0.5, we create a Pod pointing to a queue that didn't exist. Pod status is in status SchedulingGated. When we remove the Pod, the finalizer is not cleared. In other words, it was stuck.

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
Install kueue-controller, set pod integration in configuration, create a pod with a queue that didn't exist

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

- 2023-11-20T14:29:14Z · @stuton labels: added `kind/bug`

### 2023-11-20T14:29:21Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1352#issuecomment-1819172129)

/assign

- 2023-11-20T14:29:23Z · @k8s-ci-robot assigned @stuton

### 2023-11-20T14:52:26Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1352#issuecomment-1819214708)

closed is duplicate #1339

- 2023-11-20T14:52:26Z · @stuton closed this (completed)
