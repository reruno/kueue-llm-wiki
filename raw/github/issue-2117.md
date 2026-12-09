---
kind: issue
number: 2117
title: "It seems like the wrong function is being used when a multiKueueCluster is created"
url: "https://github.com/kubernetes-sigs/kueue/issues/2117"
state: closed
state_reason: completed
author: leprode
author_association: NONE
created: 2024-05-03T00:45:30Z
updated: 2024-05-08T18:48:55Z
closed: 2024-05-08T18:48:55Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["leprode", "trasc"]
mentioned: ["leprode"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2165]
reactions: 0
comments: 1
---

# Issue #2117: It seems like the wrong function is being used when a multiKueueCluster is created

## Description

**What happened**:
when a multiKueueCluster is created, the function named **queueReconcileForConfigUsers** is used directly in admissioncheck.go#L270

**What you expected to happen**:
the function named **queue**(admissioncheck.go#L313) should be used, then the function named **queueReconcileForConfigUsers** used in queue function.

**How to reproduce it (as minimally and precisely as possible)**:
when a multiKueueCluster is created

**Anything else we need to know?**:
https://github.com/kubernetes-sigs/kueue/blob/43e5eb8ee19fe69d3dd3f03c13f4ad46b77dd094/pkg/controller/admissionchecks/multikueue/admissioncheck.go#L264-L273

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-05-03T00:45:30Z · @leprode labels: added `kind/bug`

### 2024-05-08T16:40:26Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2117#issuecomment-2100978870)

Thanks @leprode 

/assign

- 2024-05-08T16:40:28Z · @k8s-ci-robot assigned @trasc
- 2024-05-08T17:02:43Z · @trasc referenced in PR [#2165](https://github.com/kubernetes-sigs/kueue/pull/2165)
- 2024-05-08T18:48:55Z · @k8s-ci-robot closed this (completed)
