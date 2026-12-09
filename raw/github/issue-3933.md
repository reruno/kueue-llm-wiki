---
kind: issue
number: 3933
title: "Docs and examples for hierarchical cohorts"
url: "https://github.com/kubernetes-sigs/kueue/issues/3933"
state: closed
state_reason: completed
author: avrittrohwer
author_association: NONE
created: 2025-01-06T18:54:49Z
updated: 2025-01-06T20:01:46Z
closed: 2025-01-06T20:01:07Z
labels: ["kind/documentation"]
milestone: null
assignees: []
participants: ["avrittrohwer", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #3933: Docs and examples for hierarchical cohorts

## Description

**What happened**:

There is no documentation on how to use hierarchical cohorts

**What you expected to happen**:

- Page in Concepts or Tasks > Manage Kueue docs https://kueue.sigs.k8s.io/docs/concepts/
- Some examples in https://github.com/kubernetes-sigs/kueue/tree/main/site/static/examples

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

- 2025-01-06T18:54:49Z · @avrittrohwer labels: added `kind/bug`

### 2025-01-06T20:01:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3933#issuecomment-2573822825)

This is already tacked by https://github.com/kubernetes-sigs/kueue/issues/3792.
/close

- 2025-01-06T20:01:07Z · @k8s-ci-robot closed this (completed)
- 2025-01-06T20:01:08Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3933#issuecomment-2573822940)

### 2025-01-06T20:01:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3933#issuecomment-2573824022)

/remove-kind bug
/kind documentation

- 2025-01-06T20:01:45Z · @k8s-ci-robot labels: added `kind/documentation`; removed `kind/bug`
