---
kind: issue
number: 6007
title: "Relax number of Resources per ResourceGroup and limit the maximal number of Resources in CQ rather"
url: "https://github.com/kubernetes-sigs/kueue/issues/6007"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-07-17T07:34:16Z
updated: 2025-10-14T11:03:14Z
closed: 2025-10-14T11:03:13Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["kannon92", "mimowo"]
mentioned: ["gbenhaim", "kannon92", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 4
---

# Issue #6007: Relax number of Resources per ResourceGroup and limit the maximal number of Resources in CQ rather

## Description

**What would you like to be added**:

Currently we limit the number of Resources per ResourceGroup to 16 (see [here](https://github.com/kubernetes-sigs/kueue/blob/03e2b04cdebe66fc58a38663e567254d748aa843/apis/kueue/v1beta1/clusterqueue_types.go#L184)).

This is too constraining for production use as discussed in the [thread](https://github.com/kubernetes-sigs/kueue/issues/5877#issuecomment-3080005818) and creates incentive to artificially split the Resources into Groups.

**Why is this needed**:

Instead of validating number of resources per group, we could assert the total number of resources. My proposal, under discussion:
- limit the total number of resources in all groups to 256 (current max as 16*16 is only allowed)
- relax the number of Resources per ResourceGroup to 64 or 128 (optional, but still might be useful to have some control)

## Timeline

- 2025-07-17T07:34:17Z · @mimowo labels: added `kind/feature`
- 2025-07-17T07:34:36Z · @mimowo referenced in issue [#5877](https://github.com/kubernetes-sigs/kueue/issues/5877)

### 2025-07-17T07:34:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6007#issuecomment-3082949205)

cc @gbenhaim @tenzen-y @kannon92

### 2025-07-17T11:36:19Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6007#issuecomment-3083721828)

+1 on this. I think if we want to multiple static mig with different configurations on a node this would be essential.

- 2025-09-17T14:41:06Z · @mimowo referenced in issue [#6891](https://github.com/kubernetes-sigs/kueue/issues/6891)
- 2025-09-18T09:15:15Z · @LarsSven referenced in PR [#6906](https://github.com/kubernetes-sigs/kueue/pull/6906)

### 2025-10-14T11:03:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6007#issuecomment-3401255867)

/close
This is addressed in https://github.com/kubernetes-sigs/kueue/pull/6906

- 2025-10-14T11:03:13Z · @k8s-ci-robot closed this (completed)
- 2025-10-14T11:03:14Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6007#issuecomment-3401256218)
