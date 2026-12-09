---
kind: issue
number: 804
title: "Concurrent preemption within cohort can lead to over-admission."
url: "https://github.com/kubernetes-sigs/kueue/issues/804"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-05-24T09:42:02Z
updated: 2023-05-30T19:05:49Z
closed: 2023-05-30T19:05:49Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [805]
reactions: 0
comments: 2
---

# Issue #804: Concurrent preemption within cohort can lead to over-admission.

## Description

**What happened**:
In a scenario in which we have three cluster  queues `cqA`, `cqB` and `cqC` with the same quotas, within the same cohort, and having two workloads admitted in `cqA`  which evenly us the entire cohort resources.

Creating two workloads in `cqB` and `cqC` using the full nominal quotas, will only preempt one workload in `cqA` and admit both.
 
**What you expected to happen**:

Both workload in `cqA` should be preempted.

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

**Environment**:
- Kueue version (use `git describe --tags --dirty --always`): v0.4.0-devel-130-g9d3ecbc

## Timeline

- 2023-05-24T09:42:02Z · @trasc labels: added `kind/bug`

### 2023-05-24T09:42:23Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/804#issuecomment-1560792052)

/assign

- 2023-05-24T09:42:25Z · @k8s-ci-robot assigned @trasc
- 2023-05-24T12:39:49Z · @trasc referenced in PR [#805](https://github.com/kubernetes-sigs/kueue/pull/805)

### 2023-05-24T18:11:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/804#issuecomment-1561721246)

Can you summarize what were the steps that lead to the over-admission?

- 2023-05-30T19:05:49Z · @k8s-ci-robot closed this (completed)
- 2023-05-31T06:16:19Z · @trasc referenced in PR [#822](https://github.com/kubernetes-sigs/kueue/pull/822)
