---
kind: issue
number: 7639
title: "Add validation tests for v1beta2 TopologyAssignment"
url: "https://github.com/kubernetes-sigs/kueue/issues/7639"
state: closed
state_reason: completed
author: olekzabl
author_association: MEMBER
created: 2025-11-13T12:35:49Z
updated: 2025-11-24T10:42:46Z
closed: 2025-11-24T10:42:46Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["olekzabl"]
participants: ["olekzabl"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7794]
reactions: 0
comments: 1
---

# Issue #7639: Add validation tests for v1beta2 TopologyAssignment

## Description

**What would you like to be cleaned**:

I'd like to have an integration test for the validation rules in the v1beta2 TopologyAssignment (introduced in #7544).

**Why is this needed**:

The validation rules are specified via Kubebuilder annotations. While the existing automation does some checking of those, I'm not 100% certain if they behave as intended. It'd be nice to have tests for this.

## Timeline

- 2025-11-13T12:35:50Z · @olekzabl labels: added `kind/cleanup`
- 2025-11-13T12:36:18Z · @olekzabl referenced in PR [#7544](https://github.com/kubernetes-sigs/kueue/pull/7544)
- 2025-11-20T22:20:59Z · @olekzabl referenced in PR [#7794](https://github.com/kubernetes-sigs/kueue/pull/7794)

### 2025-11-20T22:21:49Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7639#issuecomment-3560350582)

/assign

- 2025-11-20T22:21:50Z · @k8s-ci-robot assigned @olekzabl
- 2025-11-24T10:42:46Z · @k8s-ci-robot closed this (completed)
