---
kind: issue
number: 5275
title: "Kueue should provide RBAC permissions for cohorts OOTB"
url: "https://github.com/kubernetes-sigs/kueue/issues/5275"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-19T06:50:05Z
updated: 2025-06-02T12:37:07Z
closed: 2025-06-02T12:37:06Z
labels: ["kind/bug"]
milestone: null
assignees: ["vladikkuzn"]
participants: ["mbobrovskyi", "mimowo", "vladikkuzn"]
mentioned: ["gabesaba", "tenzen-y", "vladikkuzn"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 5
---

# Issue #5275: Kueue should provide RBAC permissions for cohorts OOTB

## Description

**What happened**:

I noticed that Kueue does not provide RBAC permissions for Cohort API to update & read by admis.

**What you expected to happen**:

Kueue provides the RBAC natively as for other cluster-scoped resources (ClusterQueue, ResourceFlavor, Topology).

**How to reproduce it (as minimally and precisely as possible)**:

Execute a request authenticated as a Kueue batch admin.

**Anything else we need to know?**:

It is not a critical bugs - administrators can easily provide the necessary RBAC, but I think we should strive for consistency, following the principle of least surprise.

See for comparison RBAC for ResourceFlavor: 

https://github.com/kubernetes-sigs/kueue/blob/main/config/components/rbac/resourceflavor_editor_role.yaml

https://github.com/kubernetes-sigs/kueue/blob/main/config/components/rbac/resourceflavor_viewer_role.yaml

## Timeline

- 2025-05-19T06:50:06Z · @mimowo labels: added `kind/bug`

### 2025-05-19T06:50:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5275#issuecomment-2889819608)

cc @gabesaba @vladikkuzn

### 2025-05-19T06:50:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5275#issuecomment-2889819961)

cc @tenzen-y

### 2025-05-27T14:17:49Z · @vladikkuzn commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5275#issuecomment-2912693479)

/assign

- 2025-05-27T14:17:52Z · @k8s-ci-robot assigned @vladikkuzn
- 2025-05-31T22:36:17Z · @vladikkuzn referenced in PR [#5431](https://github.com/kubernetes-sigs/kueue/pull/5431)

### 2025-06-02T12:37:02Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5275#issuecomment-2930479544)

/close

Due to fixed on https://github.com/kubernetes-sigs/kueue/pull/5431.

- 2025-06-02T12:37:06Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5275#issuecomment-2930479883)
- 2025-06-02T12:37:06Z · @k8s-ci-robot closed this (completed)
