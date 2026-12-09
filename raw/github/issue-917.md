---
kind: issue
number: 917
title: "The job controller can potentially set `minCount` when  `features.PartialAdmission` is disabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/917"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-06-29T05:21:00Z
updated: 2023-06-30T13:38:44Z
closed: 2023-06-30T13:38:44Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [918]
reactions: 0
comments: 1
---

# Issue #917: The job controller can potentially set `minCount` when  `features.PartialAdmission` is disabled

## Description

**What happened**:

If the job controller creates a workload specifying `minCont` for its podSet and `features.PartialAdmission` is not enabled, 
the mutation workload webhook will reset the `minCount` and make the workload `!equivalent` to the job.

**What you expected to happen**:

The job controller should not set the minCount if the featuregate is not enabled.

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

- 2023-06-29T05:21:00Z · @trasc labels: added `kind/bug`

### 2023-06-29T05:21:09Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/917#issuecomment-1612445606)

/assign

- 2023-06-29T05:21:11Z · @k8s-ci-robot assigned @trasc
- 2023-06-29T05:55:45Z · @trasc referenced in PR [#846](https://github.com/kubernetes-sigs/kueue/pull/846)
- 2023-06-29T06:42:19Z · @trasc referenced in PR [#918](https://github.com/kubernetes-sigs/kueue/pull/918)
- 2023-06-30T13:38:44Z · @k8s-ci-robot closed this (completed)
