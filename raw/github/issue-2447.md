---
kind: issue
number: 2447
title: "Flatten FlavorResourceQuantities"
url: "https://github.com/kubernetes-sigs/kueue/issues/2447"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-06-19T13:48:45Z
updated: 2024-07-30T10:46:54Z
closed: 2024-07-30T09:50:37Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["gabesaba"]
participants: ["gabesaba"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2721]
reactions: 0
comments: 0
---

# Issue #2447: Flatten FlavorResourceQuantities

## Description

**What would you like to be cleaned**:
`FlavorResourceQuantities`, a `map[string]map[string]int64`, is ubiquitous in the codebase. We have a lot of code that processes it in a nested loop, often allocating the inner map in the middle. It started getting in my way during the implementation of #79, and I started using a flat version of this map, resulting in significantly simpler code.

Unfortunately, this type is everywhere and the refactor is quite involved. I propose the following steps:

- [x] Move `FlavorResourceQuantities` to its own package
- [x] Define new types, a `FlavorResource` tuple, and `FlavorResourceQuantitiesFlat`
- [x] Update tests without changing functionality - we will define test data using the new type, but convert it back to the old type with a helper function
- [x] Update non-test source to use this new type
- [x] Cleanup; rename `FlavorResourceQuantitiesFlat` to `FlavorResourceQuantities`

The first three parts are safe. The 4th part has more risk, and can be done alongside the implementation of #79.

**Why is this needed**:
This old type is a mismatch for the problem, and is resulting in unnecessarily nested/complex code.

To help motivate this change, and see why I think the type is a better fit for the problem, consider the following refactors which were possible:

this was reduced to a single for-loop without branching
https://github.com/kubernetes-sigs/kueue/blob/53a03416bef223eeab9c52113d88bf46c85196cd/pkg/cache/clusterqueue.go#L520-L532

this was reduced to a single for-loop, with only 1 more level of branching (the if statements)
https://github.com/kubernetes-sigs/kueue/blob/53a03416bef223eeab9c52113d88bf46c85196cd/pkg/cache/clusterqueue.go#L534-L555

/assign

## Timeline

- 2024-06-19T13:48:45Z · @gabesaba labels: added `kind/cleanup`
- 2024-06-19T13:48:48Z · @k8s-ci-robot assigned @gabesaba
- 2024-06-19T13:53:46Z · @gabesaba referenced in PR [#2448](https://github.com/kubernetes-sigs/kueue/pull/2448)
- 2024-07-08T13:50:45Z · @gabesaba referenced in PR [#2550](https://github.com/kubernetes-sigs/kueue/pull/2550)
- 2024-07-08T15:01:50Z · @gabesaba referenced in PR [#2551](https://github.com/kubernetes-sigs/kueue/pull/2551)
- 2024-07-16T09:59:47Z · @gabesaba referenced in PR [#2622](https://github.com/kubernetes-sigs/kueue/pull/2622)
- 2024-07-18T09:20:39Z · @gabesaba referenced in PR [#2633](https://github.com/kubernetes-sigs/kueue/pull/2633)
- 2024-07-25T13:10:00Z · @gabesaba referenced in PR [#2696](https://github.com/kubernetes-sigs/kueue/pull/2696)
- 2024-07-30T09:23:37Z · @gabesaba referenced in PR [#2721](https://github.com/kubernetes-sigs/kueue/pull/2721)
- 2024-07-30T09:50:37Z · @k8s-ci-robot closed this (completed)
