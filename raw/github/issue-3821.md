---
kind: issue
number: 3821
title: "Use kueue.x-k8s.io/resource-in-use finalizer for Topology"
url: "https://github.com/kubernetes-sigs/kueue/issues/3821"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-12T08:55:47Z
updated: 2024-12-13T17:30:28Z
closed: 2024-12-13T17:30:28Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "mwysokin", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3824]
reactions: 0
comments: 3
---

# Issue #3821: Use kueue.x-k8s.io/resource-in-use finalizer for Topology

## Description

**What happened**:

Topology can be deleted easily at any time, even when in use.

**What you expected to happen**:

There should be some guard before accidental deletion, such as we have for ResourceFlavor - the kueue.x-k8s.io/resource-in-use finalizer. The Topology can be still deleted by admins, just requires either first deleting the ResourceFlavor, or deleting the finalizer.

**How to reproduce it (as minimally and precisely as possible)**:

Create the structure: LQ, CQ, RF, Topology. 

Now, the Topology can be deleted.

**Anything else we need to know?**:

Here is the analogous code handing the finalizer for ResourceFlavors: https://github.com/kubernetes-sigs/kueue/blob/e544dc8a447abfafb471886f9390af0a303b24d5/pkg/controller/core/resourceflavor_controller.go#L83-L108

## Timeline

- 2024-12-12T08:55:47Z · @mimowo labels: added `kind/bug`

### 2024-12-12T08:55:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3821#issuecomment-2538250129)

cc @PBundyra @mbobrovskyi @tenzen-y

### 2024-12-12T08:56:31Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3821#issuecomment-2538251301)

cc @mwysokin

### 2024-12-12T09:00:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3821#issuecomment-2538261035)

/assign

- 2024-12-12T09:00:34Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-12T15:47:39Z · @mbobrovskyi referenced in PR [#3824](https://github.com/kubernetes-sigs/kueue/pull/3824)
- 2024-12-13T17:30:28Z · @k8s-ci-robot closed this (completed)
