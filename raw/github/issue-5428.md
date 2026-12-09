---
kind: issue
number: 5428
title: "Preempt Mode Assigned by FlavorAssigner when no preemption targets, BorrowWithinCohort=enabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/5428"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-05-30T15:58:20Z
updated: 2025-06-16T10:29:00Z
closed: 2025-06-16T10:29:00Z
labels: ["kind/bug"]
milestone: null
assignees: ["pajakd"]
participants: ["gabesaba", "pajakd"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5529]
reactions: 1
comments: 1
---

# Issue #5428: Preempt Mode Assigned by FlavorAssigner when no preemption targets, BorrowWithinCohort=enabled

## Description

**What happened**:
with `FlavorFungibility.WhenCanPreempt=Preempt`, and `preemption.borrowWithinCohort=LowerPriority`, a borrowing workload may decide to preempt within a flavor in which preemption is not actually possible, due to no candidates being valid (e.g. candidates all protected by nominal quota)

**What you expected to happen**:
We should try preempting in a flavor which preemptions may actually succeed

**How to reproduce it (as minimally and precisely as possible)**:
See integ test https://github.com/kubernetes-sigs/kueue/commit/5904ed2ef8a03523a59f2bddc833a2365eb1a049

After changing the preemption policy to remove borrowWithinCohort, the test passes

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

- 2025-05-30T15:58:22Z · @gabesaba labels: added `kind/bug`

### 2025-05-30T16:20:26Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5428#issuecomment-2922822940)

/assign

- 2025-05-30T16:20:28Z · @k8s-ci-robot assigned @pajakd
- 2025-06-06T07:00:07Z · @pajakd referenced in PR [#5529](https://github.com/kubernetes-sigs/kueue/pull/5529)
- 2025-06-11T12:06:31Z · @gabesaba referenced in issue [#4135](https://github.com/kubernetes-sigs/kueue/issues/4135)
- 2025-06-16T10:29:00Z · @k8s-ci-robot closed this (completed)
