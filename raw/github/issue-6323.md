---
kind: issue
number: 6323
title: "[ProvReq] Kueue doesnt recreate a ProvReq after second failed attempt"
url: "https://github.com/kubernetes-sigs/kueue/issues/6323"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-07-31T11:22:59Z
updated: 2025-07-31T14:59:20Z
closed: 2025-07-31T14:59:20Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["PBundyra"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6322]
reactions: 0
comments: 0
---

# Issue #6323: [ProvReq] Kueue doesnt recreate a ProvReq after second failed attempt

## Description

**What happened**:
When a ProvisioningRequest fails for the second time, Kueue doesnt recreate the ProvisioningRequest even with a large BackoffLimit

**What you expected to happen**:
Kueue to create a ProvisioningRequest as many times as configured

**How to reproduce it (as minimally and precisely as possible)**:
Is it reproduced by an integration test in the PR #6322  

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

- 2025-07-31T11:23:00Z · @PBundyra labels: added `kind/bug`
- 2025-07-31T11:23:36Z · @PBundyra referenced in PR [#6322](https://github.com/kubernetes-sigs/kueue/pull/6322)
- 2025-07-31T11:26:18Z · @mimowo referenced in issue [#5129](https://github.com/kubernetes-sigs/kueue/issues/5129)
- 2025-07-31T14:59:20Z · @k8s-ci-robot closed this (completed)
