---
kind: issue
number: 2278
title: "Provisioning Admission Check doesn't consider limits"
url: "https://github.com/kubernetes-sigs/kueue/issues/2278"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-24T19:42:37Z
updated: 2024-05-28T15:16:44Z
closed: 2024-05-28T15:16:44Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2286]
reactions: 0
comments: 1
---

# Issue #2278: Provisioning Admission Check doesn't consider limits

## Description

**What happened**:

In k8s, requests is equal to limits when unset.

However, this check only considers the requests:

https://github.com/kubernetes-sigs/kueue/blob/fab6cfe507a3c91659d93355383f1c98fc7a7635/pkg/controller/admissionchecks/provisioning/controller.go#L419

**What you expected to happen**:

To consider the limits.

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

- 2024-05-24T19:42:37Z · @alculquicondor labels: added `kind/bug`

### 2024-05-24T19:42:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2278#issuecomment-2130249610)

/assign @trasc

- 2024-05-24T19:42:45Z · @k8s-ci-robot assigned @trasc
- 2024-05-27T10:47:32Z · @trasc referenced in PR [#2286](https://github.com/kubernetes-sigs/kueue/pull/2286)
- 2024-05-27T10:50:58Z · @tenzen-y referenced in issue [#2231](https://github.com/kubernetes-sigs/kueue/issues/2231)
- 2024-05-28T15:16:45Z · @k8s-ci-robot closed this (completed)
