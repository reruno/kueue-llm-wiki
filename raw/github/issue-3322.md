---
kind: issue
number: 3322
title: "Workload is stuck after one of the AdmissionCheck is in `Retry` state"
url: "https://github.com/kubernetes-sigs/kueue/issues/3322"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-10-25T16:51:03Z
updated: 2024-10-28T14:32:56Z
closed: 2024-10-28T14:32:56Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3323]
reactions: 0
comments: 0
---

# Issue #3322: Workload is stuck after one of the AdmissionCheck is in `Retry` state

## Description

**What happened**:
After one of the AdmissionCheck was set to `Retry` state, Workload get evicted and never requeued again.

**What you expected to happen**:
Requeue immediately or after some backoff time - depending on the `.status.requeueState.requeuAt`.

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

- 2024-10-25T16:51:03Z · @PBundyra labels: added `kind/bug`
- 2024-10-25T16:51:23Z · @PBundyra referenced in PR [#3323](https://github.com/kubernetes-sigs/kueue/pull/3323)
- 2024-10-28T14:32:56Z · @k8s-ci-robot closed this (completed)
