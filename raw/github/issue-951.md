---
kind: issue
number: 951
title: "Flaky test: Reclaimed resources are not accounted during admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/951"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-07-05T21:12:21Z
updated: 2023-07-06T11:59:05Z
closed: 2023-07-06T11:59:05Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [952]
reactions: 0
comments: 1
---

# Issue #951: Flaky test: Reclaimed resources are not accounted during admission

## Description

**What happened**:

The test `Scheduler when Scheduling workloads on clusterQueues Reclaimed resources are not accounted during admission ` is flaky

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/949/pull-kueue-test-integration-main/1676696996531933184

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

- 2023-07-05T21:12:21Z · @alculquicondor labels: added `kind/bug`

### 2023-07-05T21:12:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/951#issuecomment-1622518445)

/assign @trasc

- 2023-07-05T21:12:30Z · @k8s-ci-robot assigned @trasc
- 2023-07-05T21:12:44Z · @alculquicondor referenced in PR [#949](https://github.com/kubernetes-sigs/kueue/pull/949)
- 2023-07-06T10:33:06Z · @trasc referenced in PR [#952](https://github.com/kubernetes-sigs/kueue/pull/952)
- 2023-07-06T11:59:05Z · @k8s-ci-robot closed this (completed)
