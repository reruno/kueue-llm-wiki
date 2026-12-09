---
kind: issue
number: 4831
title: "Missing Topology rbac in helm chart"
url: "https://github.com/kubernetes-sigs/kueue/issues/4831"
state: closed
state_reason: completed
author: "hy00nc"
author_association: NONE
created: 2025-03-31T05:13:19Z
updated: 2025-04-04T06:44:38Z
closed: 2025-04-04T06:44:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["KPostOffice"]
participants: ["hy00nc", "KPostOffice", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4858]
reactions: 2
comments: 2
---

# Issue #4831: Missing Topology rbac in helm chart

## Description

**What would you like to be added**:

Add rbac for Topology resource in Kueue helm chart. It'd be also great to include it in batch_admin_role.yaml

**Why is this needed**:

I'm using SA which is using batch admin role and it'd be great to if Topology is also covered by this existing cluster role.

**Completion requirements**:

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-31T05:13:19Z · @hy00nc labels: added `kind/feature`

### 2025-03-31T08:07:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4831#issuecomment-2765446359)

If we are missing rbac permissions in helm then it sounds like a bug. I would assume the rbac for Topology should be configured the same as for ResourceFlavor.

- 2025-03-31T23:38:57Z · @hy00nc changed the title from "Add Topology-related permissions to helm chart"
- 2025-03-31T23:52:13Z · @hy00nc referenced in PR [#4849](https://github.com/kubernetes-sigs/kueue/pull/4849)
- 2025-04-01T21:40:53Z · @KPostOffice referenced in PR [#4858](https://github.com/kubernetes-sigs/kueue/pull/4858)

### 2025-04-01T21:41:08Z · @KPostOffice commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4831#issuecomment-2770749810)

/assign

- 2025-04-01T21:41:09Z · @k8s-ci-robot assigned @KPostOffice
- 2025-04-04T06:44:38Z · @k8s-ci-robot closed this (completed)
