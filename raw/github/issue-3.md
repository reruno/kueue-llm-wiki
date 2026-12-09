---
kind: issue
number: 3
title: "Match workload affinity with capacity labels"
url: "https://github.com/kubernetes-sigs/kueue/issues/3"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-17T22:04:38Z
updated: 2022-03-01T14:21:48Z
closed: 2022-03-01T14:21:48Z
labels: ["kind/feature", "size/L", "priority/important-longterm"]
milestone: null
assignees: ["ahg-g"]
participants: ["ahg-g"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [73]
reactions: 0
comments: 1
---

# Issue #3: Match workload affinity with capacity labels

## Description

During workload scheduling, a workload's node affinities and selectors should be matched against the labels of the resource flavors. This allows a workload to specify which exact flavors to use, or even force a different evaluation order of the flavors than that defined by the capacity.

/kind feature

## Timeline

- 2022-02-17T22:04:41Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-02-18T13:47:49Z · @ahg-g labels: added `priority/important-longterm`, `size/L`
- 2022-02-21T02:11:04Z · @ahg-g changed the title from "Match workload affinity/tolerations with capacity labels/taints"
- 2022-02-24T16:38:51Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-02-25T17:03:54Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3#issuecomment-1051030146)

/assign

- 2022-02-25T17:03:55Z · @k8s-ci-robot assigned @ahg-g
- 2022-02-25T20:29:49Z · @ahg-g referenced in PR [#73](https://github.com/kubernetes-sigs/kueue/pull/73)
- 2022-03-01T14:21:48Z · @k8s-ci-robot closed this (completed)
- 2025-07-15T16:46:09Z · @amy referenced in issue [#5937](https://github.com/kubernetes-sigs/kueue/issues/5937)
- 2026-03-26T06:40:26Z · @rduser referenced in issue [#10116](https://github.com/kubernetes-sigs/kueue/issues/10116)
