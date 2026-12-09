---
kind: issue
number: 3798
title: "Upgrade to react 19 by dependabot broke kueue-viz frontend"
url: "https://github.com/kubernetes-sigs/kueue/issues/3798"
state: closed
state_reason: completed
author: akram
author_association: MEMBER
created: 2024-12-10T16:07:45Z
updated: 2024-12-10T17:54:04Z
closed: 2024-12-10T17:54:04Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["akram"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3799]
reactions: 0
comments: 0
---

# Issue #3798: Upgrade to react 19 by dependabot broke kueue-viz frontend

## Description

**What happened**:
Upgrade to react 19 by dependabot broke kueue-viz frontend
**What you expected to happen**:
that it still works
**How to reproduce it (as minimally and precisely as possible)**:
Build the app, a blank screen only will show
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

- 2024-12-10T16:07:45Z · @akram labels: added `kind/bug`
- 2024-12-10T16:08:46Z · @akram referenced in PR [#3799](https://github.com/kubernetes-sigs/kueue/pull/3799)
- 2024-12-10T17:54:04Z · @k8s-ci-robot closed this (completed)
