---
kind: issue
number: 3718
title: "Flaky e2e MultiKueue test"
url: "https://github.com/kubernetes-sigs/kueue/issues/3718"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-12-03T10:40:47Z
updated: 2024-12-03T10:58:31Z
closed: 2024-12-03T10:58:30Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "PBundyra"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #3718: Flaky e2e MultiKueue test

## Description

**What happened**:
E2e MultiKueue test failed

**What you expected to happen**:
No failure

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3708/pull-kueue-test-multikueue-e2e-main/1863892287004610560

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

- 2024-12-03T10:40:47Z · @PBundyra labels: added `kind/bug`

### 2024-12-03T10:40:58Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3718#issuecomment-2514180920)

cc @mbobrovskyi

### 2024-12-03T10:58:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3718#issuecomment-2514220046)

/close

Duplicate of https://github.com/kubernetes-sigs/kueue/issues/3581.

- 2024-12-03T10:58:30Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3718#issuecomment-2514220242)
- 2024-12-03T10:58:30Z · @k8s-ci-robot closed this (completed)
