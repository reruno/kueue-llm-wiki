---
kind: issue
number: 809
title: "support match expressions in resource flavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/809"
state: closed
state_reason: not_planned
author: "KunWuLuan"
author_association: MEMBER
created: 2023-05-25T04:08:33Z
updated: 2024-03-21T07:11:33Z
closed: 2024-03-21T07:11:31Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: ["KunWuLuan"]
participants: ["alculquicondor", "kerthcet", "KunWuLuan", "tenzen-y"]
mentioned: ["kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #809: support match expressions in resource flavor

## Description

**What would you like to be added**:
support match expressions in resource flavor

**Why is this needed**:
maybe some high priority job don't want to run on spot nodes, now we have to add all 
nodes except for spot nodes to the one or multiple resource flavors, which is difficult 
if we have a large cluster

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-05-25T04:08:33Z · @KunWuLuan labels: added `kind/feature`

### 2023-05-25T04:10:00Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562234004)

/assign 
This will involve API changes, scheduling logic changes, and test case changes. If necessary, I will submit a KEP for discussion.

- 2023-05-25T04:10:01Z · @k8s-ci-robot assigned @KunWuLuan

### 2023-05-25T04:22:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562243599)

> support match expressions in resource flavor

Do you assume to add a new member to the following?

https://github.com/kubernetes-sigs/kueue/blob/64434d0ca4c9ecca24494e779d4dc63523ff1496/apis/kueue/v1beta1/resourceflavor_types.go#L36C40-L37

### 2023-05-25T06:05:05Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562325558)

@tenzen-y yes, we can either add a property of v1.matchexpression type in ResourceFlavorSpec or change map[string]string to v1.labelSelector type

### 2023-05-25T06:35:26Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562356805)

> change map[string]string to v1.labelSelector type

I think we can not add changes without backward compatibility to API since our API version is beta.

So, as you say, I think we can `add a property of v1.matchexpression type in ResourceFlavorSpec` .

However, I'm not sure the reason why we should support v1.matchExpressions in resourceFlavor since I think we should add Toleration to Node and create resourceFlavor with Taints in your case.

### 2023-05-25T06:40:45Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562361723)

Also, users can directly add nodeAffinity to batch/job and other integrated framework jobs. So the workload will be scheduled to Node matched both nodeSelector injected by kueue and nodeAffinity specified by users.

### 2023-05-25T06:42:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562363261)

cc: @kerthcet

### 2023-05-25T11:28:01Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1562739383)

I think `MatchExpressions` is more descriptive than `MatchLabels`, so it seems like an enhancement not a necessary one. Do we have so many resource flavors?

### 2023-05-25T15:05:56Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1563072070)

Are `nodeTaints` in the ResourceFlavor not enough to express this semantics?

- 2024-01-21T06:22:00Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1902528603)
- 2024-01-21T06:22:02Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-02-20T06:22:15Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-1953558466)
- 2024-02-20T06:22:16Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-03-21T07:11:27Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-2011353428)
- 2024-03-21T07:11:31Z · @k8s-ci-robot closed this (not_planned)
- 2024-03-21T07:11:32Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/809#issuecomment-2011353531)
- 2026-04-23T09:19:47Z · @tenzen-y referenced in issue [#10726](https://github.com/kubernetes-sigs/kueue/issues/10726)
- 2026-05-16T10:43:54Z · @tenzen-y referenced in issue [#11209](https://github.com/kubernetes-sigs/kueue/issues/11209)
