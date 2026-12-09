---
kind: issue
number: 5152
title: "Specify the platform for Ray/Raymini images using env. variable"
url: "https://github.com/kubernetes-sigs/kueue/issues/5152"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-05T08:31:47Z
updated: 2025-05-07T06:59:18Z
closed: 2025-05-07T06:59:18Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5170]
reactions: 0
comments: 6
---

# Issue #5152: Specify the platform for Ray/Raymini images using env. variable

## Description

**What would you like to be cleaned**:

Specify the images for Ray/Raymini images using the env. variable. We probably could introduce RAY_PLATFORMS or RAY_PLATFORM variable.

**Why is this needed**:

To avoid reading the architecture from the os, and allow choosing different architectures. This was discussed in https://github.com/kubernetes-sigs/kueue/pull/4917#discussion_r2060768176

## Timeline

- 2025-05-05T08:31:47Z · @mimowo labels: added `kind/cleanup`
- 2025-05-05T08:32:33Z · @mimowo referenced in PR [#4917](https://github.com/kubernetes-sigs/kueue/pull/4917)

### 2025-05-05T08:33:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5152#issuecomment-2850279221)

cc @tenzen-y @mszadkow

### 2025-05-06T06:01:36Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5152#issuecomment-2853368862)

We are using the `PLATFORMS` env vars for image buiding during E2E testings:

https://github.com/kubernetes-sigs/kueue/blob/3d4725b8553082570b86ad7b81120570c26ea5fa/Makefile#L242-L244

Do we want to introduce a separate env var? @mszadkow Do you have any concerns about reusing the `PLATFORMS`?

### 2025-05-06T06:16:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5152#issuecomment-2853393226)

If reusing works, I'm ok with that, even better

### 2025-05-06T06:55:32Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5152#issuecomment-2853467451)

I will definitively check possibility to reuse this.

### 2025-05-06T06:58:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5152#issuecomment-2853472631)

> I will definitively check possibility to reuse this.

thank you!

- 2025-05-06T11:52:01Z · @mszadkow referenced in PR [#5170](https://github.com/kubernetes-sigs/kueue/pull/5170)

### 2025-05-06T13:38:57Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5152#issuecomment-2854620615)

/assign

- 2025-05-06T13:38:59Z · @k8s-ci-robot assigned @mszadkow
- 2025-05-07T06:59:18Z · @k8s-ci-robot closed this (completed)
