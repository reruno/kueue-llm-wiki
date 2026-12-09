---
kind: issue
number: 998
title: "Hierarchical Quota"
url: "https://github.com/kubernetes-sigs/kueue/issues/998"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2023-07-18T16:30:59Z
updated: 2023-07-18T16:49:39Z
closed: 2023-07-18T16:49:38Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #998: Hierarchical Quota

## Description

**What would you like to be added**:

Support for hierarchical quota.

**Why is this needed**:

Currently Kueue supports two levels of quota management which is sufficient for many users. However, some users have deeper organizations and require hierarchical quota.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-18T16:30:59Z · @ahg-g labels: added `kind/feature`

### 2023-07-18T16:34:18Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/998#issuecomment-1640560599)

Is this the same as #79?

### 2023-07-18T16:49:35Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/998#issuecomment-1640580870)

/close

- 2023-07-18T16:49:39Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/998#issuecomment-1640581017)
- 2023-07-18T16:49:39Z · @k8s-ci-robot closed this (completed)
- 2024-01-31T17:48:21Z · @alculquicondor referenced in issue [#1677](https://github.com/kubernetes-sigs/kueue/issues/1677)
