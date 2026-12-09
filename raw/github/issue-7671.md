---
kind: issue
number: 7671
title: "Doc: Getting Started section for beginners"
url: "https://github.com/kubernetes-sigs/kueue/issues/7671"
state: closed
state_reason: completed
author: "kennygt51"
author_association: CONTRIBUTOR
created: 2025-11-14T16:01:59Z
updated: 2026-05-05T02:58:22Z
closed: 2026-05-05T02:58:22Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: []
participants: ["amy", "andrewseif", "kannon92", "kennygt51", "mimowo"]
mentioned: ["kannon92", "kennygt51", "mwysokin", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [10875]
reactions: 1
comments: 6
---

# Issue #7671: Doc: Getting Started section for beginners

## Description

**What would you like to be added**:

Add a Getting Started section for beginners

**Why is this needed**:

I would say, tutorial helps beginner learn more easily.
Currently, there isn’t a very simple tutorial.

ref: https://kueue.sigs.k8s.io/docs/

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-14T16:02:00Z · @kennygt51 labels: added `kind/feature`

### 2025-11-19T15:40:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7671#issuecomment-3553393242)

@kennygt51 overall I think this is a great idea. Do you have some idea where this should go and what would roughly be the content?

### 2025-11-19T15:40:25Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7671#issuecomment-3553395114)

cc @mwysokin @tenzen-y @kannon92

### 2025-11-19T19:12:22Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7671#issuecomment-3554242769)

Possibly related: https://github.com/kubernetes-sigs/kueue/issues/6932

### 2025-12-19T10:32:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7671#issuecomment-3674529375)

/priority important-longterm

- 2025-12-19T10:33:00Z · @k8s-ci-robot labels: added `priority/important-longterm`

### 2026-03-15T15:19:02Z · @andrewseif commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7671#issuecomment-4063210351)

Are we talking total beginners? like people who only know what a CRD is but not how to create one?

I took a look at #6932, and while that ticket target scheduling scenarios, there are a lot more that docs should do, one of which is not just targeting users but contributors to kueue aswell?

### 2026-05-04T18:18:25Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7671#issuecomment-4373393410)

https://github.com/kubernetes-sigs/kueue/pull/10875

Maybe this is sufficient?

- 2026-05-04T19:18:20Z · @gyliu513 referenced in PR [#10875](https://github.com/kubernetes-sigs/kueue/pull/10875)
- 2026-05-05T02:58:23Z · @k8s-ci-robot closed this (completed)
