---
kind: issue
number: 9281
title: "kubectl always lists an empty cohort for `v1beta2.ClusterQueue`"
url: "https://github.com/kubernetes-sigs/kueue/issues/9281"
state: closed
state_reason: completed
author: kshalot
author_association: MEMBER
created: 2026-02-16T10:51:55Z
updated: 2026-02-23T13:09:36Z
closed: 2026-02-23T13:09:36Z
labels: ["kind/bug"]
milestone: null
assignees: ["kshalot", "polinasand"]
participants: ["kshalot", "polinasand"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [9394]
reactions: 0
comments: 2
---

# Issue #9281: kubectl always lists an empty cohort for `v1beta2.ClusterQueue`

## Description

**What happened**:
When you create a `ClusterQueue` belonging to a `Cohort`, the cohort's name is not displayed when running `kubectl get cq`.

**What you expected to happen**:
I'd expect the cohort's name to be displayed.

**How to reproduce it (as minimally and precisely as possible)**:
1. Create a `ClusterQueue` with `.spec.cohortName`.
2. Run `kubectl get cq`.

**Anything else we need to know?**:
The name of `.spec.cohort` was changed to `.spec.cohortName` in `v1beta2`, but `.spec.cohort` is still referenced in `genclient`:
https://github.com/kubernetes-sigs/kueue/blob/a4692d942d656caee4bce019abc563da76ab3bb4/apis/kueue/v1beta2/clusterqueue_types.go#L540

Since `v1beta2` started being used for storage in [`v0.16.0`](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.16.0), it's likely not an issue in versions `<0.16.0`.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`): v0.16.0
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2026-02-16T10:51:56Z · @kshalot labels: added `kind/bug`

### 2026-02-16T10:52:55Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9281#issuecomment-3907781631)

/assign

^ I'll assign to myself so nobody picks it up, but this is being worked on by Polina, the new member of the MultiKueue team.

- 2026-02-16T10:52:57Z · @k8s-ci-robot assigned @kshalot

### 2026-02-17T15:30:23Z · @polinasand commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9281#issuecomment-3915392307)

/assign

- 2026-02-17T15:30:26Z · @k8s-ci-robot assigned @polinasand
- 2026-02-20T13:16:32Z · @polinasand referenced in PR [#9394](https://github.com/kubernetes-sigs/kueue/pull/9394)
- 2026-02-23T13:09:37Z · @k8s-ci-robot closed this (completed)
