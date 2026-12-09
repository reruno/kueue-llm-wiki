---
kind: issue
number: 4545
title: "workload.Usage type safety"
url: "https://github.com/kubernetes-sigs/kueue/issues/4545"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-03-10T15:34:45Z
updated: 2026-07-30T14:13:51Z
closed: 2026-07-30T14:13:51Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["Vaishnav88sk", "iomarsayed"]
participants: ["gabesaba", "iomarsayed", "mimowo", "tenzen-y", "Vaishnav88sk"]
mentioned: ["gabesaba", "iomarsayed", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [13664]
reactions: 1
comments: 17
---

# Issue #4545: workload.Usage type safety

## Description

**What would you like to be cleaned**:
I would like to differentiate Usage before and after flavor assignment. Perhaps by defining a different type for the Usage that has empty flavor strings - or making this invalid. See this comment:

https://github.com/kubernetes-sigs/kueue/blob/ba7faec2950f8748c141a0ab2b866eed7a1b1b13/pkg/workload/workload.go#L251-L252

**Why is this needed**:
It is too easy to use this type incorrectly, as I found after spending 15 mins root causing a bug in my code to flavor being "".

## Timeline

- 2025-03-10T15:34:45Z · @gabesaba labels: added `kind/cleanup`

### 2025-03-10T16:03:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-2711091627)

Yeah, I agree, I also got into the time trap at some point working on TAS.

- 2025-03-13T09:45:04Z · @gabesaba referenced in PR [#4572](https://github.com/kubernetes-sigs/kueue/pull/4572)
- 2025-06-08T16:42:14Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-2954169336)
- 2025-06-08T16:42:16Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-09T06:56:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-2954858290)

/remove-lifecycle stale

- 2025-06-09T06:56:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-07T07:24:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3263555174)
- 2025-09-07T07:24:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-09-08T12:54:30Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3266177169)

/remove-lifecycle stale

- 2025-09-08T12:54:33Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2025-10-13T08:40:25Z · @iomarsayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3396441825)

/assign

- 2025-10-13T08:40:28Z · @k8s-ci-robot assigned @iomarsayed

### 2025-10-16T13:46:34Z · @iomarsayed commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3410972395)

@gabesaba @mimowo 

I have carefully reviewed the problem.

I can confirm that to invalidate/eliminate empty string flavor without model changes seems infeasible. Because empty string flavor accommodates for resources that are required by a workload but just not yet assigned to a flavor. Hence the solution is to change the model "resources.FlavorResourceQuantities" which is used to describe usage. But changing the model will impose many code changes as it is used widely.

I already have two possibilities for model changes to handle and provide different type for usage of yet-to-be-assigned flavors (empty string flavors), but want to make sure that amount of changes are acceptable.

### 2025-10-16T15:37:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3411495364)

Thank you @iomarsayed for the summary, could you provide some more details into the possible proposals.

I indeed expect the amount of changes is going to be large, but I think it is better now than never. Using the empty string is very confusing here for debugging.

### 2025-10-17T09:36:20Z · @iomarsayed commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3414657190)

@mimowo Okay great, so what I am proposing and actually do prefer having a structure like this:

```
type ResourceUsage struct {
	Assigned       map[FlavorResource]int64 // an entry example: "flavor: on-demand, resource: cpu" -> 4
	Unassigned   map[ResourceName]int64 // an entry example: "resource: cpu" -> 8
}
```

For the reference here is the old one:
```
type ResourceUsage struct {
	alltogether     map[FlavorResource]int64 // an entry example: "flavor: "", resource: cpu" -> 4
}
```

This will cause minimal disruptions to the code, but will separate between what is assigned, and what is yet to be assigned and eliminate empty flavor strings.

### 2025-10-17T09:48:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3414694939)

the proposal lgtm, would like to see it in practice

- 2026-01-15T10:22:46Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3754035455)
- 2026-01-15T10:22:48Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-01-15T10:28:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-3754059822)

/remove-lifecycle stale

- 2026-01-15T10:28:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-15T10:36:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-4251296174)
- 2026-04-15T10:36:52Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-04-15T10:42:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-4251328685)

/remove-lifecycle stale

- 2026-04-15T10:42:37Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-07-14T11:23:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-4968607447)
- 2026-07-14T11:23:42Z · @kubernetes-prow labels: added `lifecycle/stale`

### 2026-07-30T12:43:54Z · @Vaishnav88sk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-5130961691)

/assign

- 2026-07-30T12:43:57Z · @kubernetes-prow assigned @Vaishnav88sk

### 2026-07-30T12:51:51Z · @Vaishnav88sk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4545#issuecomment-5131046049)

/remove-lifecycle stale

- 2026-07-30T12:51:54Z · @kubernetes-prow labels: removed `lifecycle/stale`
- 2026-07-30T13:24:38Z · @Vaishnav88sk referenced in PR [#13664](https://github.com/kubernetes-sigs/kueue/pull/13664)
- 2026-07-30T14:13:51Z · @kubernetes-prow closed this (completed)
