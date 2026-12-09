---
kind: issue
number: 6913
title: "[TAS] Unhealthy node replacement with TAS podset slice can lead to empty replacement topology assignment"
url: "https://github.com/kubernetes-sigs/kueue/issues/6913"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-09-18T13:34:55Z
updated: 2025-09-22T14:46:06Z
closed: 2025-09-22T14:46:06Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["mimowo", "PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6914]
reactions: 0
comments: 4
---

# Issue #6913: [TAS] Unhealthy node replacement with TAS podset slice can lead to empty replacement topology assignment

## Description

**What happened**:
Using TAS PodSet slice and deleting an assigned Node led to empty replacement topology assignment which was invalid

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

- 2025-09-18T13:34:56Z · @PBundyra labels: added `kind/bug`
- 2025-09-18T13:35:10Z · @PBundyra referenced in PR [#6914](https://github.com/kubernetes-sigs/kueue/pull/6914)
- 2025-09-19T14:02:17Z · @k8s-ci-robot closed this (completed)

### 2025-09-19T14:31:43Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6913#issuecomment-3312443362)

/reopen
TO make sure the cherrypick of https://github.com/kubernetes-sigs/kueue/pull/6914 is done

- 2025-09-19T14:31:48Z · @k8s-ci-robot reopened this
- 2025-09-19T14:31:49Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6913#issuecomment-3312443714)

### 2025-09-22T14:46:00Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6913#issuecomment-3319506601)

The cherrypick is done: https://github.com/kubernetes-sigs/kueue/pull/6927
/close

- 2025-09-22T14:46:06Z · @k8s-ci-robot (bot): @PBundyra: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6913#issuecomment-3319507140)
- 2025-09-22T14:46:06Z · @k8s-ci-robot closed this (completed)
