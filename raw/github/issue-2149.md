---
kind: issue
number: 2149
title: "Nil pointer dereference when handling the ProvisioningRequest's Accepted condition"
url: "https://github.com/kubernetes-sigs/kueue/issues/2149"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-05-07T10:34:50Z
updated: 2024-05-07T15:40:58Z
closed: 2024-05-07T15:40:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["pajakd"]
participants: ["pajakd", "PBundyra"]
mentioned: ["pajakd"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2151]
reactions: 0
comments: 2
---

# Issue #2149: Nil pointer dereference when handling the ProvisioningRequest's Accepted condition

## Description

**What happened**:
Kueue paniced because of nil pointer dereference. It tried to [dereference a nil pointer](https://github.com/kubernetes-sigs/kueue/blob/bd42edb21408a70d8e52c76ddc8713b78aedd966/pkg/controller/admissionchecks/provisioning/controller.go#L540), as the `autoscaling.Provisioned` condition was not present.

**What you expected to happen**:
Not panic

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

- 2024-05-07T10:34:50Z · @PBundyra labels: added `kind/bug`

### 2024-05-07T10:35:12Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2149#issuecomment-2098030315)

@pajakd  Could you take a look please?

- 2024-05-07T12:32:06Z · @pajakd referenced in PR [#2151](https://github.com/kubernetes-sigs/kueue/pull/2151)

### 2024-05-07T12:45:29Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2149#issuecomment-2098324250)

/assign

- 2024-05-07T12:45:31Z · @k8s-ci-robot assigned @pajakd
- 2024-05-07T15:40:58Z · @k8s-ci-robot closed this (completed)
