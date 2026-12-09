---
kind: issue
number: 2801
title: "Make kueue statically linked"
url: "https://github.com/kubernetes-sigs/kueue/issues/2801"
state: closed
state_reason: completed
author: pspurlock
author_association: NONE
created: 2024-08-08T16:02:54Z
updated: 2024-08-09T20:41:23Z
closed: 2024-08-09T20:41:23Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "pspurlock"]
mentioned: ["ktarplee"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2804]
reactions: 0
comments: 2
---

# Issue #2801: Make kueue statically linked

## Description

**What would you like to be added**:

Make kueue binary statically linked

**Why is this needed**:

This ensures that no other dependencies would be needed when using on different OS like RHEL.

**Completion requirements**:

Currently this can be done building from source with `CGO_ENABLED=0 make kueuectl`

## Timeline

- 2024-08-08T16:02:55Z · @pspurlock labels: added `kind/feature`

### 2024-08-08T16:03:50Z · @pspurlock commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2801#issuecomment-2276178847)

@ktarplee

### 2024-08-08T20:34:49Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2801#issuecomment-2276608567)

Are you asking that just kueuectl be made static?

- 2024-08-09T05:54:29Z · @mbobrovskyi referenced in PR [#2804](https://github.com/kubernetes-sigs/kueue/pull/2804)
- 2024-08-09T20:02:47Z · @mbobrovskyi referenced in PR [#2812](https://github.com/kubernetes-sigs/kueue/pull/2812)
- 2024-08-09T20:41:23Z · @k8s-ci-robot closed this (completed)
