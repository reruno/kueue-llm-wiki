---
kind: issue
number: 5291
title: "Scheduling Cycle not Filtering Workloads with nil-CQ"
url: "https://github.com/kubernetes-sigs/kueue/issues/5291"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-05-20T10:31:37Z
updated: 2025-05-20T12:37:17Z
closed: 2025-05-20T12:37:17Z
labels: ["kind/bug"]
milestone: null
assignees: ["gabesaba", "PBundyra"]
participants: ["gabesaba", "mimowo", "PBundyra"]
mentioned: ["gabesaba", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5292]
reactions: 0
comments: 4
---

# Issue #5291: Scheduling Cycle not Filtering Workloads with nil-CQ

## Description

**What happened**:
Unit and integration tests pass, even when following lines are deleted: https://github.com/kubernetes-sigs/kueue/blob/7da8e0a2ea64c026ed3daf28aec63d711c1d1f72/pkg/scheduler/scheduler.go#L361-L362

A bug noted in https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2831045590 was fixed by #5138, but this does not seem to cover all the cases (FairSharing=true). Additionally, there is some undefined behavior, as we are running normal scheduling logic with CQ=nil

**What you expected to happen**:
The line which checks for nil-cq should prevent that workload from hitting the normal scheduling path. Additionally, other workloads with an inadmissibleMsg should not be considered for scheduling (only requeued)

Once we get entries (step 3), we split that list into "validEntries" and "invalidEntries". We only pass validEntries to the iterator, while requeueing invalidEntries

https://github.com/kubernetes-sigs/kueue/blob/7da8e0a2ea64c026ed3daf28aec63d711c1d1f72/pkg/scheduler/scheduler.go#L198-L202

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

- 2025-05-20T10:31:38Z · @gabesaba labels: added `kind/bug`
- 2025-05-20T10:31:52Z · @gabesaba referenced in issue [#4959](https://github.com/kubernetes-sigs/kueue/issues/4959)

### 2025-05-20T10:32:18Z · @gabesaba commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5291#issuecomment-2893847184)

Also see https://github.com/kubernetes-sigs/kueue/pull/5287#issuecomment-2893436998

### 2025-05-20T10:32:39Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5291#issuecomment-2893848062)

/assign @PBundyra

- 2025-05-20T10:32:41Z · @k8s-ci-robot assigned @PBundyra

### 2025-05-20T10:38:08Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5291#issuecomment-2893862353)

@gabesaba can you please untangle the issue. I have a feeling it mixes a nil-pointer exception bug in case of fair sharing (needs minimal fix + test and cherry-picking) with the readability cleanups (can be ambitious, but no cherry-picks). My view on this:

> Unit and integration tests pass, even when following lines are deleted:

This is not a bug, it is a missing gap in testing (cleanup).

> A bug noted in https://github.com/kubernetes-sigs/kueue/issues/4959#issuecomment-2831045590 was fixed by https://github.com/kubernetes-sigs/kueue/pull/5138, but this does not seem to cover all the cases (FairSharing=true). Additionally, there is some undefined behavior, as we are running normal scheduling logic with CQ=nil

This is a bug which should be fixed with minimal diff and cherry-picked.

> Once we get entries (step 3), we split that list into "validEntries" and "invalidEntries". We only pass validEntries to the iterator, while requeueing invalidEntries

This seems like a cleanup. I would prefer not to need to cherry-pick this.

- 2025-05-20T11:58:31Z · @gabesaba referenced in PR [#5292](https://github.com/kubernetes-sigs/kueue/pull/5292)

### 2025-05-20T12:03:49Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5291#issuecomment-2894155769)

/assign

- 2025-05-20T12:03:52Z · @k8s-ci-robot assigned @gabesaba
- 2025-05-20T12:37:17Z · @k8s-ci-robot closed this (completed)
- 2025-05-20T12:49:34Z · @gabesaba referenced in PR [#5295](https://github.com/kubernetes-sigs/kueue/pull/5295)
- 2025-05-20T12:49:36Z · @gabesaba referenced in PR [#5296](https://github.com/kubernetes-sigs/kueue/pull/5296)
