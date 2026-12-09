---
kind: issue
number: 6738
title: "Workload re-evaluation"
url: "https://github.com/kubernetes-sigs/kueue/issues/6738"
state: closed
state_reason: completed
author: ravisantoshgudimetla
author_association: MEMBER
created: 2025-09-07T03:38:06Z
updated: 2025-10-23T06:54:40Z
closed: 2025-10-23T06:54:40Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["ravisantoshgudimetla"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6732]
reactions: 1
comments: 0
---

# Issue #6738: Workload re-evaluation

## Description

**What happened**:
Existing workloads are not re-evaluated
when new clusters are added to MultiKueueConfig. 

**What you expected to happen**:
When new clusters are added, existing workloads should be evaluated.

**How to reproduce it (as minimally and precisely as possible)**:
https://github.com/kubernetes-sigs/kueue/pull/6732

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

- 2025-09-07T03:38:07Z · @ravisantoshgudimetla labels: added `kind/bug`
- 2025-09-07T03:38:46Z · @ravisantoshgudimetla referenced in PR [#6732](https://github.com/kubernetes-sigs/kueue/pull/6732)
- 2025-10-23T06:54:40Z · @k8s-ci-robot closed this (completed)
