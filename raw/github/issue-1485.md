---
kind: issue
number: 1485
title: "Missing RBAC on finalizers sub-resources when OwnerReferencesPermissionEnforcement admission is enabled"
url: "https://github.com/kubernetes-sigs/kueue/issues/1485"
state: closed
state_reason: completed
author: astefanutti
author_association: MEMBER
created: 2023-12-18T17:00:07Z
updated: 2023-12-18T18:28:36Z
closed: 2023-12-18T18:28:35Z
labels: ["kind/bug"]
milestone: null
assignees: ["astefanutti"]
participants: ["astefanutti"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1486]
reactions: 0
comments: 1
---

# Issue #1485: Missing RBAC on finalizers sub-resources when OwnerReferencesPermissionEnforcement admission is enabled

## Description

**What happened**:

On clusters, like OpenShift, where the [OwnerReferencesPermissionEnforcement](https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/#ownerreferencespermissionenforcement) admission controller is enabled, reconciliation of workloads failed with the following error message:

```
"error":"workloads.kueue.x-k8s.io \"pytorchjob-pytorch-simple-7a162\" is forbidden: cannot set blockOwnerDeletion if an ownerReference refers to a resource you can't set finalizers on: , <nil>"
```

**What you expected to happen**:

The Kueue service account should have the required permissions to update the finalizers.

**How to reproduce it (as minimally and precisely as possible)**:

Create a workload on a cluster that has the OwnerReferencesPermissionEnforcement admission controller enabled.

## Timeline

- 2023-12-18T17:00:07Z · @astefanutti labels: added `kind/bug`

### 2023-12-18T17:01:08Z · @astefanutti commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1485#issuecomment-1861064395)

/assign

- 2023-12-18T17:01:11Z · @k8s-ci-robot assigned @astefanutti
- 2023-12-18T17:14:56Z · @astefanutti referenced in PR [#1486](https://github.com/kubernetes-sigs/kueue/pull/1486)
- 2023-12-18T17:16:03Z · @astefanutti changed the title from "Missing RBAC on finalizers sub-resources when the OwnerReferencesPermissionEnforcement admission is enabled"
- 2023-12-18T18:28:36Z · @k8s-ci-robot closed this (completed)
- 2023-12-22T08:17:27Z · @astefanutti referenced in PR [#1508](https://github.com/kubernetes-sigs/kueue/pull/1508)
- 2024-01-05T10:50:18Z · @astefanutti referenced in PR [#1520](https://github.com/kubernetes-sigs/kueue/pull/1520)
- 2026-11-24T17:29:43Z · @Vedant-Deshpande referenced in issue [#19549](https://github.com/kubernetes-sigs/kueue/issues/19549)
