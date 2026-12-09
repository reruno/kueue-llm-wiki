---
kind: issue
number: 6763
title: "[FairSharing] Preemption algorithm is non-deterministic leading to excessive preemption"
url: "https://github.com/kubernetes-sigs/kueue/issues/6763"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-09-09T07:45:56Z
updated: 2025-09-09T11:57:30Z
closed: 2025-09-09T11:57:30Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6764]
reactions: 0
comments: 0
---

# Issue #6763: [FairSharing] Preemption algorithm is non-deterministic leading to excessive preemption

## Description

**What happened**:
When there are two CQ that have equal DRS, FairSharing preemption algorithm picks one randomly ([based on the hash function in a set](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/hierarchy/cohort.go#L45)). Since the algorithm is run over and over for the same preemptor until preemption actually executes this leads to excessive preemption, where a preemptor Workload preempts more Workloads than needed if they come from drawing ClusterQueues

**What you expected to happen**:
Make the preemption algorithm deterministic, ideally Workloads should be ordered by the same less function as across the codebase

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

- 2025-09-09T07:45:58Z · @PBundyra labels: added `kind/bug`
- 2025-09-09T07:49:09Z · @PBundyra referenced in PR [#6764](https://github.com/kubernetes-sigs/kueue/pull/6764)
- 2025-09-09T11:57:30Z · @k8s-ci-robot closed this (completed)
