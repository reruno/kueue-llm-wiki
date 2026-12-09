---
kind: issue
number: 3706
title: "TAS: Kueue crashes on admittision when kubernetes.io/hostname is in the lowest level"
url: "https://github.com/kubernetes-sigs/kueue/issues/3706"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-02T15:37:38Z
updated: 2024-12-03T13:25:02Z
closed: 2024-12-03T13:25:02Z
labels: ["kind/bug"]
milestone: null
assignees: ["PBundyra"]
participants: ["mimowo", "PBundyra"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3708]
reactions: 0
comments: 1
---

# Issue #3706: TAS: Kueue crashes on admittision when kubernetes.io/hostname is in the lowest level

## Description

**What happened**:

Kueue crashes with panic when admitting workload, when kuberntes.io/hostname is in the lowest level.

**What you expected to happen**:

No crash.

**How to reproduce it (as minimally and precisely as possible)**:

This commits reproduces the issue: https://github.com/kubernetes-sigs/kueue/commit/5587f0671b6719e4e015450dc8bd8daa7f3aa892

**Anything else we need to know?**:

This is because the usage copies here is based on only the last value (node name).

## Timeline

- 2024-12-02T15:37:38Z · @mimowo labels: added `kind/bug`

### 2024-12-02T15:37:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3706#issuecomment-2511873524)

/assign @PBundyra

- 2024-12-02T15:37:50Z · @k8s-ci-robot assigned @PBundyra
- 2024-12-02T16:06:38Z · @PBundyra referenced in PR [#3708](https://github.com/kubernetes-sigs/kueue/pull/3708)
- 2024-12-03T13:25:02Z · @k8s-ci-robot closed this (completed)
