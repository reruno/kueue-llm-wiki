---
kind: issue
number: 601
title: "New controller-runtime broke support for FieldOwner in status updates"
url: "https://github.com/kubernetes-sigs/kueue/issues/601"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-03-02T22:25:22Z
updated: 2023-03-03T16:46:59Z
closed: 2023-03-03T16:46:59Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor"]
mentioned: ["kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [602]
reactions: 0
comments: 1
---

# Issue #601: New controller-runtime broke support for FieldOwner in status updates

## Description

**What happened**:

https://github.com/kubernetes-sigs/controller-runtime/issues/2204

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

This is blocking #532, which moves the admission field to the status.
Maybe we need to revert #588, but that sounds big.
Maybe a patch to controller-runtime isn't that big.

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-03-02T22:25:22Z · @alculquicondor labels: added `kind/bug`

### 2023-03-02T22:26:09Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/601#issuecomment-1452641269)

cc @kerthcet

- 2023-03-03T16:35:06Z · @alculquicondor referenced in PR [#602](https://github.com/kubernetes-sigs/kueue/pull/602)
- 2023-03-03T16:47:00Z · @k8s-ci-robot closed this (completed)
