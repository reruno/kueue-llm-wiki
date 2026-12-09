---
kind: issue
number: 1490
title: "Flaky multikueue test"
url: "https://github.com/kubernetes-sigs/kueue/issues/1490"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-18T19:32:55Z
updated: 2023-12-19T08:55:55Z
closed: 2023-12-19T08:55:55Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1494]
reactions: 0
comments: 2
---

# Issue #1490: Flaky multikueue test

## Description

**What happened**:

```
End To End MultiKueue Suite: kindest/node:v1.27.3: [It] MultiKueue when Using multiple clusters Cluster kubeconfig propagation worker1
```

It looks like the workload gets a Admitted=false condition before being checked for equivalency.

**What you expected to happen**:

Probably should skip status field updates altogether?

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1489/pull-kueue-test-e2e-main-1-27/1736828929580208128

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

- 2023-12-18T19:32:55Z · @alculquicondor labels: added `kind/bug`

### 2023-12-18T19:33:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1490#issuecomment-1861423709)

/assign @trasc

- 2023-12-18T19:33:04Z · @k8s-ci-robot assigned @trasc
- 2023-12-18T19:33:33Z · @alculquicondor referenced in PR [#1489](https://github.com/kubernetes-sigs/kueue/pull/1489)
- 2023-12-18T20:49:42Z · @alculquicondor referenced in PR [#1491](https://github.com/kubernetes-sigs/kueue/pull/1491)

### 2023-12-18T21:13:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1490#issuecomment-1861663709)

/kind flake

- 2023-12-18T21:13:27Z · @k8s-ci-robot labels: added `kind/flake`
- 2023-12-19T06:58:52Z · @trasc referenced in PR [#1494](https://github.com/kubernetes-sigs/kueue/pull/1494)
- 2023-12-19T08:55:56Z · @k8s-ci-robot closed this (completed)
- 2024-01-05T04:16:14Z · @tenzen-y referenced in issue [#1540](https://github.com/kubernetes-sigs/kueue/issues/1540)
