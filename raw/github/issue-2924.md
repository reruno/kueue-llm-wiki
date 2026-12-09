---
kind: issue
number: 2924
title: "Flaky: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2924"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-08-28T12:04:59Z
updated: 2024-08-28T12:08:05Z
closed: 2024-08-28T12:08:03Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2924: Flaky: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue

## Description

**What happened**:

Flaky test on `periodic-kueue-test-e2e-main-1-29`:
`Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue`

**What you expected to happen**:

To pass consistently

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-e2e-main-1-29/1828542136862117888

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

- 2024-08-28T12:04:59Z · @alculquicondor labels: added `kind/bug`

### 2024-08-28T12:07:01Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2924#issuecomment-2315145842)

Is it duplicate for https://github.com/kubernetes-sigs/kueue/issues/2920?

### 2024-08-28T12:08:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2924#issuecomment-2315147888)

Yes, thanks!

/close

- 2024-08-28T12:08:03Z · @k8s-ci-robot closed this (completed)
- 2024-08-28T12:08:04Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2924#issuecomment-2315148010)
