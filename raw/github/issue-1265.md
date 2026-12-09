---
kind: issue
number: 1265
title: "Flaky -  Job controller when the queue has admission checks [It] labels and annotations should be propagated from admission check to job"
url: "https://github.com/kubernetes-sigs/kueue/issues/1265"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-26T09:55:09Z
updated: 2023-10-26T13:09:14Z
closed: 2023-10-26T13:09:14Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1267]
reactions: 0
comments: 1
---

# Issue #1265: Flaky -  Job controller when the queue has admission checks [It] labels and annotations should be propagated from admission check to job

## Description

**What happened**:

[FAIL] Job controller when the queue has admission checks [It] labels and annotations should be propagated from admission check to job

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/directory/pull-kueue-test-integration-main/1717459094870167552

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

- 2023-10-26T09:55:09Z · @trasc labels: added `kind/bug`

### 2023-10-26T09:55:24Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1265#issuecomment-1780792120)

/assign

- 2023-10-26T09:55:25Z · @k8s-ci-robot assigned @trasc
- 2023-10-26T11:24:55Z · @trasc referenced in PR [#1267](https://github.com/kubernetes-sigs/kueue/pull/1267)
- 2023-10-26T13:09:15Z · @k8s-ci-robot closed this (completed)
