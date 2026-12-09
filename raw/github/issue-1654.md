---
kind: issue
number: 1654
title: "Restarting controller manager admits all workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/1654"
state: closed
state_reason: completed
author: "kchopra456"
author_association: NONE
created: 2024-01-26T14:12:17Z
updated: 2024-02-07T16:09:32Z
closed: 2024-02-07T16:09:32Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "kchopra456", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1689]
reactions: 0
comments: 2
---

# Issue #1654: Restarting controller manager admits all workloads

## Description

**What happened**:
- Restarting Kueue controller (_common occurence when leader election fails_), admits all previously **finished workloads**.

**What you expected to happen**:
- `Finished workloads`, must not be queued and admitted to Q and CQ.

**How to reproduce it (as minimally and precisely as possible)**:
1. Submit 2 jobs, with `sleep 5; exit 0` and `sleep 5; exit 1`, one job suceeds and other fails.
2. Both the workloads are marked as `Finished`.
3. Rollout restart to the Kueue controller, and both the workloads will be re-admitted, though the workloads are marked `Finished`.
4. Q resources are never released, until the workloads are deleted.

**Anything else we need to know?**:
Log attached.
[manager-001.log](https://github.com/kubernetes-sigs/kueue/files/14065802/manager-001.log)

**Environment**:
- Kubernetes version (use `kubectl version`): 1.27.0
- Kueue version (use `git describe --tags --dirty --always`): v0.5.0, v0.5.1, v0.5.2, v0.6.0-rc.1
- Cloud provider or hardware configuration: minikube
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-01-26T14:12:17Z · @kchopra456 labels: added `kind/bug`

### 2024-01-26T14:17:00Z · @kchopra456 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1654#issuecomment-1912138929)

Related comment - https://github.com/kubernetes-sigs/kueue/issues/1450#issuecomment-1887308576
Helped but does not solve the issue - https://github.com/kubernetes-sigs/kueue/pull/1572

### 2024-02-05T14:48:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1654#issuecomment-1927171659)

/assign @trasc

- 2024-02-05T14:48:51Z · @k8s-ci-robot assigned @trasc
- 2024-02-06T12:03:36Z · @trasc referenced in PR [#1689](https://github.com/kubernetes-sigs/kueue/pull/1689)
- 2024-02-07T16:09:32Z · @k8s-ci-robot closed this (completed)
- 2024-02-07T16:45:03Z · @woehrl01 referenced in issue [#1618](https://github.com/kubernetes-sigs/kueue/issues/1618)
