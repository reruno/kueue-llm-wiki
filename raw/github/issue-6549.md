---
kind: issue
number: 6549
title: "Move \"cache\" and \"queues\" packages to make them self-explanatory"
url: "https://github.com/kubernetes-sigs/kueue/issues/6549"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-11T17:34:38Z
updated: 2025-08-28T07:15:12Z
closed: 2025-08-28T07:15:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Horiodino"]
participants: ["gabesaba", "Horiodino", "mimowo", "tenzen-y"]
mentioned: ["gabesaba", "pbundyra", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6612]
reactions: 0
comments: 5
---

# Issue #6549: Move "cache" and "queues" packages to make them self-explanatory

## Description

**What would you like to be cleaned**:

Move / rename the "cache" and "queues" packages as follows:
- `pkg/cache` -> `pkg/cache/reserving`
- `pkg/queues` -> `pkg/cache/pending`
- `pkg/hierarchy` -> `pkg/cache/hierarchy`

**Why is this needed**:

- The names for the packages are confusing, because "queues" is also a cache, but just for pending workloads.
Whereas "cache" is used for reserving workloads.  I would like to better reflect this in naming, making it self-explanatory.
- In the future we would have a natural place to put common part of the caches, like `pkg/cache/shared`, or the `pkg/cache/hierarchy` which is only shared between the two, so it belongs conceptually as "cache".

## Timeline

- 2025-08-11T17:34:39Z · @mimowo labels: added `kind/cleanup`

### 2025-08-11T17:34:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6549#issuecomment-3176042487)

cc @tenzen-y @gabesaba @PBundyra wdyt?

- 2025-08-11T17:54:49Z · @mimowo referenced in PR [#5873](https://github.com/kubernetes-sigs/kueue/pull/5873)

### 2025-08-12T08:49:15Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6549#issuecomment-3178356931)

I support the rename, but i'm not sure about self-explanatory-ness of reserving/pending. How about the following?

`pkg/cache` -> `pkg/cache/scheduling` - since it is the main representation used during scheduling cycle
`pkg/queues` -> `pkg/cache/queueing` - since it manages queueing/ordering/backoff of workloads within CQs/LQs 
`pkg/hierarchy` -> `pkg/cache/shared/hierarchy`

### 2025-08-12T10:56:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6549#issuecomment-3178824252)

sgtm

### 2025-08-12T12:20:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6549#issuecomment-3179092744)

> I support the rename, but i'm not sure about self-explanatory-ness of reserving/pending. How about the following?
> 
> `pkg/cache` -> `pkg/cache/scheduling` - since it is the main representation used during scheduling cycle
> `pkg/queues` -> `pkg/cache/queueing` - since it manages queueing/ordering/backoff of workloads within CQs/LQs
> `pkg/hierarchy` -> `pkg/cache/shared/hierarchy`

I would like to select `pkg/cache/scheduler`, `pkg/cache/queue`, and `pkg/cache/hierarchy` since I think that Go prefers the simple noun over verbs. Indeed, "scheduling" and "queueing" could be nouns, but they behave as verbs as well.

xref: https://go.dev/blog/package-names

### 2025-08-17T16:38:28Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6549#issuecomment-3194496539)

/assign

- 2025-08-17T16:38:30Z · @k8s-ci-robot assigned @Horiodino
- 2025-08-18T15:55:23Z · @Horiodino referenced in PR [#6612](https://github.com/kubernetes-sigs/kueue/pull/6612)
- 2025-08-28T07:15:12Z · @k8s-ci-robot closed this (completed)
