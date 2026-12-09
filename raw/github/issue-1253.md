---
kind: issue
number: 1253
title: "A cluster queue may be stuck in \"Terminating\" if it has Reserving workloads pending on an inactive check."
url: "https://github.com/kubernetes-sigs/kueue/issues/1253"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-10-25T06:04:17Z
updated: 2023-10-25T16:51:05Z
closed: 2023-10-25T16:51:05Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["tenzen-y", "trasc"]
mentioned: ["alculquicondor", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1254]
reactions: 0
comments: 4
---

# Issue #1253: A cluster queue may be stuck in "Terminating" if it has Reserving workloads pending on an inactive check.

## Description

**What happened**:
A cluster queue may be stuck in "Terminating" if it has Reserving workloads pending on an inactive check.

**What you expected to happen**:
A deleted cluster queue should eventually release its  finalizer and be fully deleted.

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

- 2023-10-25T06:04:17Z · @trasc labels: added `kind/bug`

### 2023-10-25T06:05:38Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1253#issuecomment-1778573608)

/assign
/cc @alculquicondor 
/cc @mwielgus

- 2023-10-25T06:05:39Z · @k8s-ci-robot assigned @trasc

### 2023-10-25T06:15:01Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1253#issuecomment-1778583133)

Does "inactive" mean that cluserqueue is inactive? or admissioncontroller is inactive?

### 2023-10-25T08:06:56Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1253#issuecomment-1778734323)

> Does "inactive" mean that cluserqueue is inactive? or admissioncontroller is inactive?

In this context, Admission Check, however , having an inactive Admission Check, makes the queue inactive as well.

### 2023-10-25T08:14:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1253#issuecomment-1778745448)

> > Does "inactive" mean that cluserqueue is inactive? or admissioncontroller is inactive?
> 
> In this context, Admission Check, however , having an inactive Admission Check, makes the queue inactive as well.

I see. Thanks. I think we should include this bug fixed in the next release. Can you open a PR?
The deadline for the next release will be coming up soon. Today or Tomorrow.

- 2023-10-25T10:04:14Z · @trasc referenced in PR [#1254](https://github.com/kubernetes-sigs/kueue/pull/1254)
- 2023-10-25T16:51:05Z · @k8s-ci-robot closed this (completed)
