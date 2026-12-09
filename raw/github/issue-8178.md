---
kind: issue
number: 8178
title: "[TAS] Investigate LeastFreeCapacity algorithm for TAS podset groups"
url: "https://github.com/kubernetes-sigs/kueue/issues/8178"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-12-11T09:36:34Z
updated: 2026-01-14T09:09:36Z
closed: 2026-01-14T09:09:36Z
labels: ["kind/bug", "priority/important-soon"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "PBundyra"]
mentioned: ["irvingmg", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8207]
reactions: 0
comments: 4
---

# Issue #8178: [TAS] Investigate LeastFreeCapacity algorithm for TAS podset groups

## Description

**What happened**:
During static analysis, I've encountered piece of code that I think may lead to undesired behavior of LeastFreeCapacity algorithm when using podset groups. When using LeastFreeCapacity In `sortedDomainsWithLeader` function we don't sort ascending by the `stateWithLeader` field which I believe we should:

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L1308-L1319

This need confirmation and then unit tests to ensure it wai.  

**What you expected to happen**:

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

- 2025-12-11T09:36:35Z · @PBundyra labels: added `kind/bug`

### 2025-12-11T09:39:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8178#issuecomment-3641080760)

+1, the context from me is that we suppose the "unconstrained" mode does not work well for LWS as this code https://github.com/kubernetes-sigs/kueue/blob/c5063426e936c2f53a1c398344d49e804c01938a/pkg/cache/scheduler/tas_flavor_snapshot.go#L1317-L1319 lacks the check for "LeastFreeCapacity" (used by "unconstrained") as done above: 
https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L1309-L1313

So likely when using LWS with "unconstrained" the domains are selected from those which can accomodate most workers, while correctly we should start from domains which can accomodate least workers.

### 2025-12-11T09:40:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8178#issuecomment-3641083236)

cc @mszadkow @IrvingMg

### 2025-12-12T08:53:34Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8178#issuecomment-3645541203)

/assign

- 2025-12-12T08:53:36Z · @k8s-ci-robot assigned @IrvingMg
- 2025-12-12T11:13:39Z · @IrvingMg referenced in PR [#8207](https://github.com/kubernetes-sigs/kueue/pull/8207)

### 2025-12-19T09:37:03Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8178#issuecomment-3674302143)

/priority important-soon

- 2025-12-19T09:37:06Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2026-01-14T09:09:36Z · @k8s-ci-robot closed this (completed)
