---
kind: issue
number: 1051
title: "Use k8s.io/utils/ptr package"
url: "https://github.com/kubernetes-sigs/kueue/issues/1051"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-08-09T13:34:30Z
updated: 2023-08-11T20:43:23Z
closed: 2023-08-11T20:43:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["kannon92"]
participants: ["alculquicondor", "kannon92", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1055]
reactions: 0
comments: 5
---

# Issue #1051: Use k8s.io/utils/ptr package

## Description

**What would you like to be cleaned**:

This package uses generics to wrap values into pointers.

**Why is this needed**:

Eliminates the need for our own pkg/utils/pointer package

## Timeline

- 2023-08-09T13:34:30Z · @alculquicondor labels: added `kind/cleanup`

### 2023-08-11T12:06:11Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1051#issuecomment-1674643007)

/assign

- 2023-08-11T12:06:13Z · @k8s-ci-robot assigned @kannon92

### 2023-08-11T12:09:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1051#issuecomment-1674648645)

So your package does utilize this and it is mostly defining aliases to K8s pointer package.

### 2023-08-11T12:14:51Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1051#issuecomment-1674659619)

We can remove `pkg/util/pointer`, then we use `ptr.To(resource.Quantity)` each location.

- 2023-08-11T13:02:37Z · @kannon92 referenced in PR [#1055](https://github.com/kubernetes-sigs/kueue/pull/1055)

### 2023-08-11T13:25:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1051#issuecomment-1674793153)

Yes, `ptr` is a new package, different from `pointer`

### 2023-08-11T14:08:12Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1051#issuecomment-1674855706)

TIL I learned that pointer is deprecated.  And there is `ptr`.  That will be a lot of work to change in k/k.

- 2023-08-11T18:59:34Z · @kannon92 referenced in kubernetes-sigs/jobset PR [#255](https://github.com/kubernetes-sigs/jobset/pull/255)
- 2023-08-11T20:43:23Z · @k8s-ci-robot closed this (completed)
