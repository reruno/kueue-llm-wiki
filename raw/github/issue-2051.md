---
kind: issue
number: 2051
title: "Add the ProvisioningRequest's classname annotation to pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/2051"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2024-04-24T09:54:42Z
updated: 2024-04-25T15:54:37Z
closed: 2024-04-25T15:54:37Z
labels: ["kind/feature"]
milestone: null
assignees: ["PBundyra"]
participants: ["alculquicondor", "PBundyra"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2052]
reactions: 0
comments: 4
---

# Issue #2051: Add the ProvisioningRequest's classname annotation to pods

## Description

**What happened**:
Pods created by Kueue that use ProvisioningRequest lack the `cluster-autoscaler.kubernetes.io/provisioning-class-name` annotation

**What you expected to happen**:
Pods created by Kueue that use ProvisioningRequest to have the `cluster-autoscaler.kubernetes.io/provisioning-class-name` annotation

**How to reproduce it (as minimally and precisely as possible)**:
Create a Job that uses a ProvisioningRequest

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

- 2024-04-24T09:54:42Z · @PBundyra labels: added `kind/bug`

### 2024-04-24T10:05:13Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2051#issuecomment-2074584871)

/assign @PBundyra

- 2024-04-24T10:05:15Z · @k8s-ci-robot assigned @PBundyra
- 2024-04-24T10:10:18Z · @PBundyra referenced in PR [#2052](https://github.com/kubernetes-sigs/kueue/pull/2052)

### 2024-04-24T16:35:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2051#issuecomment-2075384325)

Why is this necessary? Or is it just for information completeness?

### 2024-04-25T12:24:24Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2051#issuecomment-2077058923)

It' ll be necessary to distinguish different ProvReq classes

### 2024-04-25T15:16:52Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2051#issuecomment-2077547693)

From offline discussion, this is something that will be necessary as cluster-autoscaler is adding more engines

/remove-kind bug
/kind feature

- 2024-04-25T15:16:54Z · @k8s-ci-robot labels: added `kind/feature`; removed `kind/bug`
- 2024-04-25T15:54:38Z · @k8s-ci-robot closed this (completed)
