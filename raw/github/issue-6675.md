---
kind: issue
number: 6675
title: "Replace sort.Slice() with slices.Sort()"
url: "https://github.com/kubernetes-sigs/kueue/issues/6675"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-26T18:52:31Z
updated: 2025-09-12T04:52:08Z
closed: 2025-09-12T04:52:08Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["wzshiming"]
participants: ["tenzen-y", "wzshiming"]
mentioned: ["wzshiming"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6676]
reactions: 0
comments: 1
---

# Issue #6675: Replace sort.Slice() with slices.Sort()

## Description

**What would you like to be cleaned**:

I would propose to replace `sort.Slice()` with `slices.Sort()` everywhere.

**Why is this needed**:

Both are implemented with the QuickSort base algorithm. But the new `slices.Sort()` function is faster than `sort.Slice()` in many situations as described in Go doc:

> Note: in many situations, the newer [slices.IsSortedFunc](https://pkg.go.dev/slices#IsSortedFunc) function is more ergonomic and runs faster.

https://pkg.go.dev/sort#Slice

## Timeline

- 2025-08-26T18:52:32Z · @tenzen-y labels: added `kind/cleanup`
- 2025-08-27T06:49:43Z · @wzshiming referenced in PR [#6676](https://github.com/kubernetes-sigs/kueue/pull/6676)

### 2025-08-27T09:36:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6675#issuecomment-3227489222)

/assign @wzshiming

- 2025-08-27T09:36:23Z · @k8s-ci-robot assigned @wzshiming
- 2025-09-12T04:52:09Z · @k8s-ci-robot closed this (completed)
- 2026-03-10T11:31:00Z · @alexandear referenced in PR [#9781](https://github.com/kubernetes-sigs/kueue/pull/9781)
