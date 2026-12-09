---
kind: issue
number: 886
title: "Flaky test TestWaitForPodsReadyCancelled"
url: "https://github.com/kubernetes-sigs/kueue/issues/886"
state: closed
state_reason: completed
author: "bh-tt"
author_association: CONTRIBUTOR
created: 2023-06-22T07:52:51Z
updated: 2023-07-06T16:23:06Z
closed: 2023-07-06T16:23:06Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["stuton"]
participants: ["alculquicondor", "bh-tt", "stuton", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [915]
reactions: 0
comments: 3
---

# Issue #886: Flaky test TestWaitForPodsReadyCancelled

## Description

**What happened**:
Test failed during PR #878, retry worked.
**What you expected to happen**:
The test to succeed.
**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/878/pull-kueue-test-unit-main/1671583007175086080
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

- 2023-06-22T07:52:51Z · @bh-tt labels: added `kind/bug`
- 2023-06-22T12:34:27Z · @alculquicondor referenced in issue [#888](https://github.com/kubernetes-sigs/kueue/issues/888)

### 2023-06-22T12:34:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/886#issuecomment-1602559542)

/assign @trasc

- 2023-06-22T12:34:37Z · @k8s-ci-robot assigned @trasc

### 2023-06-22T12:35:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/886#issuecomment-1602560064)

/priority important-soon

- 2023-06-22T12:35:01Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2023-06-23T13:49:08Z · @stuton commented · [link](https://github.com/kubernetes-sigs/kueue/issues/886#issuecomment-1604313022)

/assign

- 2023-06-23T13:49:10Z · @k8s-ci-robot assigned @stuton
- 2023-06-26T12:24:09Z · @trasc unassigned @trasc
- 2023-06-28T15:15:44Z · @stuton referenced in PR [#915](https://github.com/kubernetes-sigs/kueue/pull/915)
- 2023-07-06T16:23:06Z · @k8s-ci-robot closed this (completed)
