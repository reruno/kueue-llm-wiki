---
kind: issue
number: 9139
title: "Ensure the `lessFunc(a,a)=false` for all workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/9139"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2026-02-12T06:19:42Z
updated: 2026-02-12T17:08:03Z
closed: 2026-02-12T17:08:03Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mimowo", "sohankunkerkar"]
mentioned: ["gabesaba", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9172]
reactions: 1
comments: 2
---

# Issue #9139: Ensure the `lessFunc(a,a)=false` for all workloads

## Description

**What would you like to be cleaned**:

I think this is a bug, because for sticky workloads we can get `lessFunc(a,a)=true`, if a is a "sticky workload".

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/queue/cluster_queue.go#L609-L614

I'm categorizing as a cleanup, because I'm not sure the sorter would ever invoke `lessFunc` with the same argument.

**Why is this needed**:

To make sure the implementation of `lessFunc(a,a)` returns false. Otherwise it may be source of subtle bugs, depending on the sorter implementation.

Realized when reviewing https://github.com/kubernetes-sigs/kueue/pull/9101/changes#r2796953037

## Timeline

- 2026-02-12T06:19:43Z · @mimowo labels: added `kind/cleanup`

### 2026-02-12T06:19:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9139#issuecomment-3888901826)

cc @sohankunkerkar @gabesaba

- 2026-02-12T06:20:23Z · @mimowo referenced in PR [#9101](https://github.com/kubernetes-sigs/kueue/pull/9101)

### 2026-02-12T12:28:54Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9139#issuecomment-3890672382)

/assign

- 2026-02-12T12:28:57Z · @k8s-ci-robot assigned @sohankunkerkar
- 2026-02-12T14:52:25Z · @sohankunkerkar referenced in PR [#9172](https://github.com/kubernetes-sigs/kueue/pull/9172)
- 2026-02-12T17:08:03Z · @k8s-ci-robot closed this (completed)
- 2026-10-06T08:22:17Z · @mimowo referenced in PR [#16759](https://github.com/kubernetes-sigs/kueue/pull/16759)
