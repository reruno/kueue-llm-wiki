---
kind: issue
number: 3957
title: "ProvisioningRequest is created before its PodTemplates, what may cause Cluster Autoscaler to mark it as failed"
url: "https://github.com/kubernetes-sigs/kueue/issues/3957"
state: closed
state_reason: completed
author: macsko
author_association: MEMBER
created: 2025-01-10T14:47:58Z
updated: 2025-02-03T16:16:58Z
closed: 2025-02-03T16:16:58Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["macsko", "mbobrovskyi", "PBundyra"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4086]
reactions: 1
comments: 2
---

# Issue #3957: ProvisioningRequest is created before its PodTemplates, what may cause Cluster Autoscaler to mark it as failed

## Description

**What happened**:

When creating a ProvisioningRequest for workloads, Kueue creates the corresponding PodTemplates **after** provreq. Meanwhile, Cluster Autoscaler may try to process the ProvisioningRequest, but due to the lack of PodTemplates in the cluster, it marks the provreq as failed.

**What you expected to happen**:

Create PodTemplates first. Its ownerReference could be updated after creating a ProvisioningRequest.

**How to reproduce it (as minimally and precisely as possible)**:

Have OSS Cluster Autoscaler enabled in the cluster and create many provreq workloads using Kueue. Some of them could potentially be marked as failed.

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

- 2025-01-10T14:47:58Z · @macsko labels: added `kind/bug`

### 2025-01-10T14:48:06Z · @macsko commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3957#issuecomment-2582879274)

cc @PBundyra

### 2025-01-13T09:41:19Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3957#issuecomment-2586622413)

/assign @mbobrovskyi

- 2025-01-13T09:41:22Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-01-29T11:34:14Z · @mbobrovskyi referenced in PR [#4086](https://github.com/kubernetes-sigs/kueue/pull/4086)
- 2025-02-03T16:16:58Z · @k8s-ci-robot closed this (completed)
