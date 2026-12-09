---
kind: issue
number: 3486
title: "Installing 0.9.0 has some warnings around multikueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3486"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2024-11-07T16:40:15Z
updated: 2024-11-07T16:44:28Z
closed: 2024-11-07T16:44:28Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 1
---

# Issue #3486: Installing 0.9.0 has some warnings around multikueue

## Description

**What happened**:
I ran `kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.9.0/manifests.yaml` and I see the following warnings:

```
Error from server (Invalid): CustomResourceDefinition.apiextensions.k8s.io "multikueueclusters.kueue.x-k8s.io" is invalid: status.storedVersions[0]: Invalid value: "v1alpha1": must appear in spec.versions
Error from server (Invalid): CustomResourceDefinition.apiextensions.k8s.io "multikueueconfigs.kueue.x-k8s.io" is invalid: status.storedVersions[0]: Invalid value: "v1alpha1": must appear in spec.versions
```
**What you expected to happen**:

I don't expect to see this warnings.

**How to reproduce it (as minimally and precisely as possible)**:
Install Kueue 0.9.0 (ie kubectl apply --server-side -f https://github.com/kubernetes-sigs/kueue/releases/download/v0.9.0/manifests.yaml)
**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`): 1.31
- Kueue version (use `git describe --tags --dirty --always`): 0.9.0
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-11-07T16:40:15Z · @kannon92 labels: added `kind/bug`

### 2024-11-07T16:44:28Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3486#issuecomment-2462726343)

/close

This may have been a user error.

- 2024-11-07T16:44:28Z · @kannon92 closed this (completed)
- 2024-11-09T13:48:06Z · @kannon92 referenced in issue [#3497](https://github.com/kubernetes-sigs/kueue/issues/3497)
