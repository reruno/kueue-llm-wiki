---
kind: issue
number: 18
title: "Preserve order of podsets in workload info"
url: "https://github.com/kubernetes-sigs/kueue/issues/18"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-18T13:32:20Z
updated: 2022-02-18T16:18:24Z
closed: 2022-02-18T16:18:24Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["ahg-g"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [22]
reactions: 0
comments: 0
---

# Issue #18: Preserve order of podsets in workload info

## Description

[TotalRequests](https://github.com/kubernetes-sigs/kueue/blob/b86eeb134e3721de9428eac99e286fe552ae72ee/pkg/workload/workload.go#L32) in workload.Info is currently a map, when iterating over it to assign resources, we will loose the original order of the podsets. 

When scheduling, a podset gets assigned flavors depending on the iteration order of this map, and so the assignment will not be deterministic. 

This actually caused a flake in the following test: https://github.com/kubernetes-sigs/kueue/blob/b86eeb134e3721de9428eac99e286fe552ae72ee/pkg/scheduler/scheduler_test.go#L406

/kind bug

## Timeline

- 2022-02-18T13:32:23Z · @k8s-ci-robot labels: added `kind/bug`
- 2022-02-18T14:43:35Z · @ahg-g referenced in PR [#22](https://github.com/kubernetes-sigs/kueue/pull/22)
- 2022-02-18T16:18:24Z · @k8s-ci-robot closed this (completed)
