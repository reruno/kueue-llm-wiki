---
kind: issue
number: 4151
title: "Replace pkg/util/maps and pkg/util/slices with standard maps and slices libs"
url: "https://github.com/kubernetes-sigs/kueue/issues/4151"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-02-05T13:04:43Z
updated: 2025-02-11T10:34:03Z
closed: 2025-02-11T10:34:03Z
labels: ["good first issue", "help wanted", "kind/cleanup"]
milestone: null
assignees: ["adarshagrawal38"]
participants: ["adarshagrawal38", "kannon92", "tenzen-y"]
mentioned: ["kannon92", "mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4170]
reactions: 2
comments: 5
---

# Issue #4151: Replace pkg/util/maps and pkg/util/slices with standard maps and slices libs

## Description

**What would you like to be cleaned**:
We would like to replace Kueue [`utilmaps`](https://github.com/kubernetes-sigs/kueue/tree/9faabed5096f8b754373971bfffa343e3ba14d9f/pkg/util/maps) and [`utilslices`](https://github.com/kubernetes-sigs/kueue/tree/9faabed5096f8b754373971bfffa343e3ba14d9f/pkg/util/slices) with Go standard maps and slices libraries as much as possible.

The biggest obstacle is the iterator. Some Go standard `maps` and `slices` libs depend on the `iter.Seq[E]` or `iter.Seq2[E]`.
So, when we introduce some standard libs, we need to adapt our related codes to Go Iterator.

**Why is this needed**:

Standard libraries allow us to reduce the maintenance costs.

## Timeline

- 2025-02-05T13:04:43Z · @tenzen-y labels: added `kind/cleanup`

### 2025-02-06T01:31:54Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4151#issuecomment-2638405868)

/help
/good-first-issue

- 2025-02-06T01:31:57Z · @k8s-ci-robot (bot): @kannon92: This request has been marked as suitable for new contributors. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/4151#issuecomment-2638406127)
- 2025-02-06T01:31:57Z · @k8s-ci-robot labels: added `good first issue`, `help wanted`

### 2025-02-06T07:03:00Z · @adarshagrawal38 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4151#issuecomment-2638996645)

/assign

- 2025-02-06T07:03:03Z · @k8s-ci-robot assigned @adarshagrawal38

### 2025-02-07T05:24:02Z · @adarshagrawal38 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4151#issuecomment-2641974750)

Hi @tenzen-y @kannon92 @mbobrovskyi 

Based on my understanding, I need to replace utilmaps.NewSyncMap() with a standard Go map, like:
map[string]*kueue.Workload{}

at this location: https://github.com/kubernetes-sigs/kueue/blob/9faabed5096f8b754373971bfffa343e3ba14d9f/pkg/controller/admissionchecks/multikueue/workload.go#L477

Am I heading in the right direction?

### 2025-02-07T11:32:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4151#issuecomment-2642675562)

> Hi [@tenzen-y](https://github.com/tenzen-y) [@kannon92](https://github.com/kannon92) [@mbobrovskyi](https://github.com/mbobrovskyi)
> 
> Based on my understanding, I need to replace utilmaps.NewSyncMap() with a standard Go map, like: map[string]*kueue.Workload{}
> 
> at this location:
> 
> [kueue/pkg/controller/admissionchecks/multikueue/workload.go](https://github.com/kubernetes-sigs/kueue/blob/9faabed5096f8b754373971bfffa343e3ba14d9f/pkg/controller/admissionchecks/multikueue/workload.go#L477)
> 
> Line 477 in [9faabed](/kubernetes-sigs/kueue/commit/9faabed5096f8b754373971bfffa343e3ba14d9f)
> 
>  deletedWlCache:    utilmaps.NewSyncMap[string, *kueue.Workload](0), 
> Am I heading in the right direction?

I meant that wondering if we can directly convert our function to standard lib.
For example, we have [`Keys`](https://github.com/kubernetes-sigs/kueue/blob/9faabed5096f8b754373971bfffa343e3ba14d9f/pkg/util/maps/maps.go#L73), but standard lib provides [`Keys`](https://pkg.go.dev/maps#Keys) as well.

So, I never want to mention replacing `utilmaps.NewSyncMap` with Go map.

- 2025-02-07T11:56:17Z · @adarshagrawal38 referenced in PR [#4170](https://github.com/kubernetes-sigs/kueue/pull/4170)
- 2025-02-11T10:34:03Z · @k8s-ci-robot closed this (completed)
