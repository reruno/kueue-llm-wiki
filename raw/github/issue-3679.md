---
kind: issue
number: 3679
title: "Flaky scheduler integration test"
url: "https://github.com/kubernetes-sigs/kueue/issues/3679"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-11-28T14:18:18Z
updated: 2024-12-04T10:20:02Z
closed: 2024-12-04T10:20:00Z
labels: ["kind/bug"]
milestone: null
assignees: ["mszadkow"]
participants: ["gabesaba", "mszadkow", "PBundyra"]
mentioned: ["gabesaba"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #3679: Flaky scheduler integration test

## Description

**What happened**:
Scheduler integration test failed

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3677/pull-kueue-test-integration-main/1862134281669709824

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

- 2024-11-28T14:18:18Z · @PBundyra labels: added `kind/bug`

### 2024-11-28T14:18:38Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3679#issuecomment-2506231252)

/cc @gabesaba

### 2024-12-04T07:34:38Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3679#issuecomment-2516413001)

/assign

- 2024-12-04T07:34:40Z · @k8s-ci-robot assigned @mszadkow

### 2024-12-04T10:19:55Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3679#issuecomment-2516859830)

/close
duplicate of #3633

- 2024-12-04T10:20:01Z · @k8s-ci-robot (bot): @gabesaba: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3679#issuecomment-2516860318)
- 2024-12-04T10:20:01Z · @k8s-ci-robot closed this (completed)
