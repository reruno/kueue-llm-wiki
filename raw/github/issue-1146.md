---
kind: issue
number: 1146
title: "Preempted RayJob will not resume when resource reclaimed"
url: "https://github.com/kubernetes-sigs/kueue/issues/1146"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-09-21T17:01:26Z
updated: 2023-10-09T10:27:57Z
closed: 2023-10-09T10:27:57Z
labels: ["kind/bug"]
milestone: null
assignees: ["kerthcet"]
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1156]
reactions: 0
comments: 3
---

# Issue #1146: Preempted RayJob will not resume when resource reclaimed

## Description

**What happened**:

I tried with rayJob, but I guess this applies to other jobs as well. Correct me if not.
So when a lower priority rayJob preempted by a higher one and the higher rayJob completed, the lower priority rayjob will not resume.

**What you expected to happen**:

Resume when resource is sufficient.

**How to reproduce it (as minimally and precisely as possible)**:

1. Inside a clusterQueue, configured with `preemption.withinClusterQueue=LowerPriority`
2. submit a low priority rayjob
3. submit a high priority rayjob, since resource is insufficient, the high priority rayjob will preempted the lower one.
4. when the high priority rayjob completed, the lower one will not resume.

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

- 2023-09-21T17:01:26Z · @kerthcet labels: added `kind/bug`

### 2023-09-21T17:09:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1146#issuecomment-1729980256)

We saw this exact problem in Jobset, but it turned out that Jobset didn't have permission to update/patch jobs.
Maybe there's a problem in the rayjob implementation of suspend?

### 2023-09-21T17:28:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1146#issuecomment-1730010057)

Or maybe it's a problem in the integration controller, but I don't think this problem is generalized for all jobs

- 2023-09-22T09:03:39Z · @kerthcet referenced in issue [#1150](https://github.com/kubernetes-sigs/kueue/issues/1150)

### 2023-09-22T09:05:47Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1146#issuecomment-1731075731)

It's a bug of rayjob controller, also maybe related to the upstream ray, but let me focus on kueue at first.
/assign

- 2023-09-22T09:05:48Z · @k8s-ci-robot assigned @kerthcet
- 2023-09-23T02:00:58Z · @kerthcet referenced in PR [#1156](https://github.com/kubernetes-sigs/kueue/pull/1156)
- 2023-10-09T10:27:57Z · @k8s-ci-robot closed this (completed)
