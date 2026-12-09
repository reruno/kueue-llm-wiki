---
kind: issue
number: 9314
title: "Scheduler logs wrong replica-role after failover"
url: "https://github.com/kubernetes-sigs/kueue/issues/9314"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2026-02-17T10:42:20Z
updated: 2026-02-23T17:31:39Z
closed: 2026-02-23T17:31:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["gabesaba", "IrvingMg", "mimowo"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9429]
reactions: 1
comments: 4
---

# Issue #9314: Scheduler logs wrong replica-role after failover

## Description

**What you expected to happen**:
This value is only set once, upon Start:
https://github.com/kubernetes-sigs/kueue/blob/3b299a308129f840bd01f53f3a038015fbc801fc/pkg/scheduler/scheduler.go#L165-L171

If the leader fails, and a follower becomes new leader, it has the wrong log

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

- 2026-02-17T10:42:22Z · @gabesaba labels: added `kind/bug`
- 2026-02-17T10:44:23Z · @gabesaba changed the title from "Scheduler logs wrong replica-role after leader election"

### 2026-02-17T10:49:40Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9314#issuecomment-3913897467)

This `Start` method should only be called once the replica is the leader. However, I was observing logs where replica-role=follower for scheduler.

### 2026-02-17T10:53:25Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9314#issuecomment-3913920797)

Perhaps a race, where failover happens, but the role tracker doesn't reflect the new value until after the `Start` method is called

### 2026-02-17T10:56:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9314#issuecomment-3913944724)

Good point, it might be related to other issues we've seen: https://github.com/kubernetes-sigs/kueue/issues/9287 and https://github.com/kubernetes-sigs/kueue/issues/9288

cc @IrvingMg

### 2026-02-23T08:41:28Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9314#issuecomment-3943385101)

/assign

- 2026-02-23T08:41:31Z · @k8s-ci-robot assigned @IrvingMg
- 2026-02-23T17:01:31Z · @IrvingMg referenced in PR [#9429](https://github.com/kubernetes-sigs/kueue/pull/9429)
- 2026-02-23T17:31:39Z · @k8s-ci-robot closed this (completed)
