---
kind: issue
number: 1392
title: "Admitted event reported when only quota is reserved"
url: "https://github.com/kubernetes-sigs/kueue/issues/1392"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-12-01T21:26:57Z
updated: 2023-12-14T19:55:23Z
closed: 2023-12-14T19:55:21Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["achernevskii", "alculquicondor", "stuton", "trasc"]
mentioned: ["achernevskii", "stuton", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1436]
reactions: 0
comments: 8
---

# Issue #1392: Admitted event reported when only quota is reserved

## Description

**What happened**:

When using admission checks, and the Workload gets the QuotaReserved, we get an event:

```
Normal  Admitted  5m57s  kueue-admission  Admitted by ClusterQueue dws-cluster-queue, wait time was 0s
```

This is not accurate, as at this point the workload is not admitted.

https://github.com/kubernetes-sigs/kueue/blob/0385c104ce0dc98011a4bbd28836a9fdb466a173/pkg/scheduler/scheduler.go#L454

**What you expected to happen**:

Two events, one for when the workload gets the quota reservation and one when it gets admitted.
If admission checks are not configured (or in other words, admission happens instantly, prefer to have just one event for Admitted)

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

- 2023-12-01T21:26:57Z · @alculquicondor labels: added `kind/bug`

### 2023-12-01T21:27:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1836800242)

/assign @stuton

- 2023-12-01T21:27:07Z · @k8s-ci-robot assigned @stuton

### 2023-12-04T15:01:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1838830353)

/assign @achernevskii

- 2023-12-04T15:01:39Z · @k8s-ci-robot assigned @achernevskii

### 2023-12-11T09:18:02Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1849626327)

/assign

- 2023-12-11T09:18:05Z · @k8s-ci-robot assigned @trasc

### 2023-12-11T09:19:05Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1849628583)

/unassign @achernevskii
/unassign @stuton

- 2023-12-11T09:19:07Z · @k8s-ci-robot unassigned @stuton
- 2023-12-11T09:19:07Z · @k8s-ci-robot unassigned @achernevskii
- 2023-12-11T16:11:18Z · @trasc referenced in PR [#1436](https://github.com/kubernetes-sigs/kueue/pull/1436)
- 2023-12-14T16:46:48Z · @k8s-ci-robot closed this (completed)

### 2023-12-14T16:58:22Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1856209861)

/reopen
@trasc please prepare a cherry-pick for release-0.5

- 2023-12-14T16:58:26Z · @k8s-ci-robot reopened this
- 2023-12-14T16:58:27Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1856209974)
- 2023-12-14T19:28:14Z · @trasc referenced in PR [#1458](https://github.com/kubernetes-sigs/kueue/pull/1458)

### 2023-12-14T19:55:16Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1856492057)

/close

- 2023-12-14T19:55:21Z · @k8s-ci-robot closed this (completed)
- 2023-12-14T19:55:22Z · @k8s-ci-robot (bot): @trasc: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1392#issuecomment-1856492172)
