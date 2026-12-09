---
kind: issue
number: 3197
title: "Release-0.8: Fix PartialAdmission bugs"
url: "https://github.com/kubernetes-sigs/kueue/issues/3197"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-10-08T16:22:51Z
updated: 2024-10-09T17:41:36Z
closed: 2024-10-09T17:41:34Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #3197: Release-0.8: Fix PartialAdmission bugs

## Description

**What happened**:
Recently, we have fixed some PartialAdmission bugs, but those PRs were not cherry picked to release-0.8.
So, after summarizing all PartialAdmission bugs here, we will cherry-pick those to release-0.8 branch.

candidates:
- [x] https://github.com/kubernetes-sigs/kueue/pull/3152
- [x] https://github.com/kubernetes-sigs/kueue/pull/2826
- [x] https://github.com/kubernetes-sigs/kueue/pull/3118
- [x] https://github.com/kubernetes-sigs/kueue/pull/3153

**What you expected to happen**:
Fixed PartialAdmission bugs in the release-0.8 branch as well.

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

- 2024-10-08T16:22:51Z · @tenzen-y labels: added `kind/bug`
- 2024-10-08T16:23:30Z · @tenzen-y referenced in PR [#3152](https://github.com/kubernetes-sigs/kueue/pull/3152)

### 2024-10-09T07:23:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3197#issuecomment-2401537236)

I think we also need:
- https://github.com/kubernetes-sigs/kueue/pull/3118
- https://github.com/kubernetes-sigs/kueue/pull/3153

cc @trasc would you like to prepare the cherry-picks?

### 2024-10-09T11:28:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3197#issuecomment-2402057252)

> I think we also need:
> 
> * [[workload]Fix resource consumption computation for partially admitted workloads #3118](https://github.com/kubernetes-sigs/kueue/pull/3118)
> * [[batch/job] Fix parallelism restoration after partial admission. #3153](https://github.com/kubernetes-sigs/kueue/pull/3153)
> 
> cc @trasc would you like to prepare the cherry-picks?

Thank you for pointing those out. I updated the description.

### 2024-10-09T12:23:49Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3197#issuecomment-2402172961)

> cc @trasc would you like to prepare the cherry-picks?

Sure
/assign

- 2024-10-09T12:23:51Z · @k8s-ci-robot assigned @trasc

### 2024-10-09T14:25:57Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3197#issuecomment-2402500455)

- #3205
- #3206
- #3207
- #3208

### 2024-10-09T17:41:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3197#issuecomment-2402920920)

@trasc Thanks!
/close

- 2024-10-09T17:41:34Z · @k8s-ci-robot closed this (completed)
- 2024-10-09T17:41:35Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3197#issuecomment-2402921051)
