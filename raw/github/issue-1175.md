---
kind: issue
number: 1175
title: "Use apivalidation.ValidateImmutableField instead of field.Forbidden"
url: "https://github.com/kubernetes-sigs/kueue/issues/1175"
state: closed
state_reason: completed
author: "Gekko0114"
author_association: MEMBER
created: 2023-10-03T08:01:07Z
updated: 2023-10-04T14:45:40Z
closed: 2023-10-04T14:45:40Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Gekko0114"]
participants: ["Gekko0114"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1179]
reactions: 0
comments: 1
---

# Issue #1175: Use apivalidation.ValidateImmutableField instead of field.Forbidden

## Description

**What would you like to be cleaned**:
When validating CRDs, we should use apivalidation.ValidateImmutableField instead of field.Forbidden for simplicity.
Also discussed here https://github.com/kubernetes-sigs/kueue/pull/1081

## Timeline

- 2023-10-03T08:01:07Z · @Gekko0114 labels: added `kind/cleanup`

### 2023-10-03T08:01:17Z · @Gekko0114 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1175#issuecomment-1744413564)

/assign

- 2023-10-03T08:01:19Z · @k8s-ci-robot assigned @Gekko0114
- 2023-10-04T13:49:52Z · @Gekko0114 referenced in PR [#1179](https://github.com/kubernetes-sigs/kueue/pull/1179)
- 2023-10-04T14:45:40Z · @k8s-ci-robot closed this (completed)
