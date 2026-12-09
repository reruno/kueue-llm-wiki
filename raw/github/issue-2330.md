---
kind: issue
number: 2330
title: "Unknown fields in the Configuration API are silently ignored"
url: "https://github.com/kubernetes-sigs/kueue/issues/2330"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-05-30T14:28:53Z
updated: 2024-06-06T18:46:22Z
closed: 2024-06-06T18:46:22Z
labels: ["kind/bug"]
milestone: null
assignees: ["IrvingMg"]
participants: ["alculquicondor", "IrvingMg"]
mentioned: ["irvingmg"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2372]
reactions: 0
comments: 1
---

# Issue #2330: Unknown fields in the Configuration API are silently ignored

## Description

**What happened**:

If you start Kueue with a Configuration containing fields that don't exist, Kueue starts normally.

**What you expected to happen**:

Kueue startup to fail, guarding users from typos.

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

- 2024-05-30T14:28:53Z · @alculquicondor labels: added `kind/bug`

### 2024-05-30T14:29:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2330#issuecomment-2139700191)

/assign @IrvingMg

- 2024-05-30T14:29:05Z · @k8s-ci-robot assigned @IrvingMg
- 2024-06-06T13:12:18Z · @IrvingMg referenced in PR [#2372](https://github.com/kubernetes-sigs/kueue/pull/2372)
- 2024-06-06T18:46:22Z · @k8s-ci-robot closed this (completed)
