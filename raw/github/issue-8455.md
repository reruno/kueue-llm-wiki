---
kind: issue
number: 8455
title: "Deprecate use of wl as short name for Kueue Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/8455"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2026-01-07T16:22:33Z
updated: 2026-01-08T17:07:41Z
closed: 2026-01-08T17:07:41Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo", "tenzen-y"]
mentioned: ["kannon92", "mimowo", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [8472]
reactions: 0
comments: 7
---

# Issue #8455: Deprecate use of wl as short name for Kueue Workload

## Description

ref: https://github.com/kubernetes-sigs/kueue/issues/8113

We will need to deprecate use of "wl" as shortName for 0.16.

Another item we should take is to use stable short names (kubectl get kueueworkload) instead of kueue get workload.

With pending inclusion of workload object in tree we will hit issues in our documentation once Kueue workload is enabled.

## Timeline

### 2026-01-07T16:23:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3719671212)

@mimowo @tenzen-y 

For "deprecation" do we remove this in 0.16? Or just add a release note?

I don't really know how to deprecate a shortname honestly.

### 2026-01-07T16:26:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3719685092)

TBH, I think that we can remove "wl" altogether.
But, let me know if @mimowo and @kannon92 want to keep "wl" during a few Kueue minor releases.

### 2026-01-08T03:54:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3721768775)

/kind feature

- 2026-01-08T03:54:23Z · @k8s-ci-robot labels: added `kind/feature`

### 2026-01-08T07:30:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3722481445)

/priority important-soon

- 2026-01-08T07:30:36Z · @k8s-ci-robot labels: added `priority/important-soon`

### 2026-01-08T07:32:32Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3722487999)

> TBH, I think that we can remove "wl" altogether.
> But, let me know if @mimowo and @kannon92 want to keep "wl" during a few Kueue minor releases.

WDYT about cherrypicking the new short names, but drop the "wl" in 0.16+. So 0.14.x and 0.15.x will continue to support "wl".

### 2026-01-08T14:02:23Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3724018045)

> > TBH, I think that we can remove "wl" altogether.
> > But, let me know if [@mimowo](https://github.com/mimowo) and [@kannon92](https://github.com/kannon92) want to keep "wl" during a few Kueue minor releases.
> 
> WDYT about cherrypicking the new short names, but drop the "wl" in 0.16+. So 0.14.x and 0.15.x will continue to support "wl".

That sounds good to me.

### 2026-01-08T14:20:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8455#issuecomment-3724097582)

@kannon92 could you prepare the PR to drop "wl" for 0.16+?

- 2026-01-08T15:45:17Z · @kannon92 referenced in PR [#8472](https://github.com/kubernetes-sigs/kueue/pull/8472)
- 2026-01-08T17:07:41Z · @k8s-ci-robot closed this (completed)
