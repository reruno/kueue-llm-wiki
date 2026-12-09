---
kind: issue
number: 4394
title: "Allow to specify image version for kueue-viz in helm charts"
url: "https://github.com/kubernetes-sigs/kueue/issues/4394"
state: closed
state_reason: completed
author: akram
author_association: MEMBER
created: 2025-02-25T14:28:17Z
updated: 2025-02-26T10:06:39Z
closed: 2025-02-26T10:06:39Z
labels: ["kind/feature", "area/dashboard"]
milestone: null
assignees: []
participants: ["akram", "kannon92"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4410]
reactions: 1
comments: 2
---

# Issue #4394: Allow to specify image version for kueue-viz in helm charts

## Description

**What would you like to be added**:
Allow to specify image version for kueue-viz in helm charts
**Why is this needed**:
Right now images are hardcoded. To allow users to install any version, that could be good to allow at least setting the version or the full image url.
**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

/kind dashboard

## Timeline

- 2025-02-25T14:28:17Z · @akram labels: added `kind/feature`

### 2025-02-25T14:29:30Z · @akram commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4394#issuecomment-2682178057)

/kind dashboard

- 2025-02-25T14:29:34Z · @k8s-ci-robot labels: added `area/dashboard`

### 2025-02-25T15:51:27Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4394#issuecomment-2682465622)

Yea this is important! The staging repos we link in the charts are not persistent I believe.

- 2025-02-26T07:02:34Z · @akram referenced in PR [#4410](https://github.com/kubernetes-sigs/kueue/pull/4410)
- 2025-02-26T10:06:39Z · @k8s-ci-robot closed this (completed)
