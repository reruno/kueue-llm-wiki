---
kind: issue
number: 2208
title: "Deleted Pending Pods count as active in Pod Groups"
url: "https://github.com/kubernetes-sigs/kueue/issues/2208"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-15T20:29:24Z
updated: 2024-05-17T14:54:22Z
closed: 2024-05-17T14:54:22Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2212]
reactions: 0
comments: 1
---

# Issue #2208: Deleted Pending Pods count as active in Pod Groups

## Description

**What happened**:

A Pending Pod (a Pod that doesn't have a scheduling gate, but it never got scheduled) is still considered as an "active" pod that cannot yet be replaced.

https://github.com/kubernetes-sigs/kueue/blob/eaa43d3f81050913826fa341b976e00b92832337/pkg/controller/jobs/pod/pod_controller.go#L731

**What you expected to happen**:

A replacement Pod for a Pod that never got scheduled should be allowed to run

**How to reproduce it (as minimally and precisely as possible)**:

1. Create a Pod, part of a pod group, with an unsatisfiable node-selector
2. Wait for the group to be admitted.
3. Delete the Pod manually
4. Create a replacement Pod (this Pod should not be deleted)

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

- 2024-05-15T20:29:24Z · @alculquicondor labels: added `kind/bug`

### 2024-05-15T20:29:38Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2208#issuecomment-2113403050)

/assign @trasc

- 2024-05-15T20:29:39Z · @k8s-ci-robot assigned @trasc
- 2024-05-16T16:44:41Z · @trasc referenced in PR [#2212](https://github.com/kubernetes-sigs/kueue/pull/2212)
- 2024-05-17T14:54:23Z · @k8s-ci-robot closed this (completed)
