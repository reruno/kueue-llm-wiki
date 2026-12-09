---
kind: issue
number: 283
title: "Add the finalizer via webhook when creating resourceFlavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/283"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-06-21T02:25:01Z
updated: 2022-07-19T15:04:07Z
closed: 2022-07-19T15:04:07Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["ahg-g", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [299]
reactions: 0
comments: 3
---

# Issue #283: Add the finalizer via webhook when creating resourceFlavor

## Description

**What would you like to be added**:
In https://github.com/kubernetes-sigs/kueue/pull/263, we add the finalizer in `Reconcile`, there's still a time resourceFlavor doesn't have the finalizer, we'd like to avoid this by webhook mutation.

**Why is this needed**:

**Completion requirements**:
It's a follow up after https://github.com/kubernetes-sigs/kueue/pull/263

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-06-21T02:25:01Z · @kerthcet labels: added `kind/feature`

### 2022-06-21T02:25:14Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/283#issuecomment-1161124219)

/assign

- 2022-06-21T02:25:15Z · @k8s-ci-robot assigned @kerthcet
- 2022-06-21T10:26:45Z · @kerthcet referenced in issue [#285](https://github.com/kubernetes-sigs/kueue/issues/285)

### 2022-07-13T19:25:43Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/283#issuecomment-1183594101)

I guess this is due now

### 2022-07-15T03:48:24Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/283#issuecomment-1185145054)

I'll follow this ASAP.

- 2022-07-15T10:04:46Z · @kerthcet referenced in PR [#299](https://github.com/kubernetes-sigs/kueue/pull/299)
- 2022-07-19T15:04:07Z · @k8s-ci-robot closed this (completed)
