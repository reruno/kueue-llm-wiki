---
kind: issue
number: 1047
title: "Revisit `pkg/util/maps` and `pkg/util/slices` after switching to go 1.21"
url: "https://github.com/kubernetes-sigs/kueue/issues/1047"
state: closed
state_reason: completed
author: trasc
author_association: MEMBER
created: 2023-08-09T06:20:33Z
updated: 2023-09-27T12:22:24Z
closed: 2023-09-27T12:22:24Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["PBundyra"]
participants: ["alculquicondor", "PBundyra", "tenzen-y", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1166]
reactions: 0
comments: 8
---

# Issue #1047: Revisit `pkg/util/maps` and `pkg/util/slices` after switching to go 1.21

## Description

**What would you like to be cleaned**:
[Go 1.21](https://tip.golang.org/doc/go1.21) some cages that could simplify our `slices` and `maps` like:
  
New slices package
The new [slices](https://tip.golang.org/pkg/slices) package provides many common operations on slices, using generic functions that work with slices of any element type.

New maps package
The new [maps](https://tip.golang.org/pkg/maps/) package provides several common operations on maps, using generic functions that work with maps of any key or element type.

[min and max](https://tip.golang.org/ref/spec#Min_and_max)

**Why is this needed**:

## Timeline

- 2023-08-09T06:20:33Z · @trasc labels: added `kind/cleanup`
- 2023-08-09T06:42:33Z · @trasc referenced in PR [#1039](https://github.com/kubernetes-sigs/kueue/pull/1039)

### 2023-08-09T13:32:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1671335761)

Sounds exciting!

Although I would prefer to wait for 1.21.1 to be released before we upgrade. Ideally k/k also moves.

### 2023-09-18T13:56:34Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1723476823)

/assign

- 2023-09-18T13:56:35Z · @k8s-ci-robot assigned @PBundyra

### 2023-09-18T18:18:01Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1724140069)

I asked some sig-architecture folks, and there doesn't seem to be a date for upgrading k/k to golang 1.21

Since 1.21.1 was already released, I'm ok upgrading kueue now.

- 2023-09-20T09:56:28Z · @PBundyra referenced in PR [#1141](https://github.com/kubernetes-sigs/kueue/pull/1141)
- 2023-09-26T16:12:28Z · @PBundyra referenced in PR [#1166](https://github.com/kubernetes-sigs/kueue/pull/1166)
- 2023-09-27T07:45:31Z · @k8s-ci-robot closed this (completed)

### 2023-09-27T07:47:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1736878672)

/reopen

I think `slices` still remain.

- 2023-09-27T07:47:04Z · @k8s-ci-robot reopened this
- 2023-09-27T07:47:05Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1736878759)

### 2023-09-27T08:55:57Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1736987909)

> /reopen
> 
> I think `slices` still remain.

I've gone through ```slices``` and didn't find anything that can be useful for our current use cases

### 2023-09-27T12:22:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1737284877)

> > /reopen
> > I think `slices` still remain.
> 
> I've gone through `slices` and didn't find anything that can be useful for our current use cases

I see. Thank you!
/close

- 2023-09-27T12:22:24Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1047#issuecomment-1737284967)
- 2023-09-27T12:22:24Z · @k8s-ci-robot closed this (completed)
