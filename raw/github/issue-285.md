---
kind: issue
number: 285
title: "Add the finalizer via webhook when creating clusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/285"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-06-21T10:26:45Z
updated: 2022-07-19T17:58:07Z
closed: 2022-07-19T17:58:07Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["ahg-g", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [302]
reactions: 0
comments: 2
---

# Issue #285: Add the finalizer via webhook when creating clusterQueue

## Description

**What would you like to be added**:

**Why is this needed**:
Same to https://github.com/kubernetes-sigs/kueue/issues/283, In https://github.com/kubernetes-sigs/kueue/pull/284, we add the finalizer in Reconcile, there's still a time clusterQueue doesn't have the finalizer, we'd like to avoid this by webhook mutation.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-06-21T10:26:45Z · @kerthcet labels: added `kind/feature`
- 2022-06-29T07:36:57Z · @kerthcet referenced in PR [#284](https://github.com/kubernetes-sigs/kueue/pull/284)

### 2022-07-13T19:25:59Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/285#issuecomment-1183594325)

this also needed now

### 2022-07-15T10:10:08Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/285#issuecomment-1185393566)

/assign

- 2022-07-15T10:10:09Z · @k8s-ci-robot assigned @kerthcet
- 2022-07-19T06:06:25Z · @kerthcet referenced in PR [#302](https://github.com/kubernetes-sigs/kueue/pull/302)
- 2022-07-19T17:58:07Z · @k8s-ci-robot closed this (completed)
