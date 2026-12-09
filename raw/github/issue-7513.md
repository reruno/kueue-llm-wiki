---
kind: issue
number: 7513
title: "Provide a way to specify in the configuration what resources kueue will manage"
url: "https://github.com/kubernetes-sigs/kueue/issues/7513"
state: closed
state_reason: completed
author: "kannon92"
author_association: MEMBER
created: 2025-11-04T03:32:41Z
updated: 2026-05-06T08:24:25Z
closed: 2026-05-06T08:24:25Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["MaysaMacedo"]
participants: ["amy", "kannon92", "MaysaMacedo", "mimowo"]
mentioned: ["amy", "kannon92"]
issue_type: null
parent: null
sub_issues: []
closed_by: [9808]
reactions: 4
comments: 5
---

# Issue #7513: Provide a way to specify in the configuration what resources kueue will manage

## Description

**What would you like to be added**:

Add a configuration field that will be an allow list of resources that kueue can manage.

This is similar to excludeResourcePrefixes but we want something like includeResourcePrefixes.

This can be a list of allowed resources that Kueue can manage and anything else would not be counted in admission of the workload (everything else is excluded from quota counts).

**Why is this needed**:

I was discussing #5800 with @amy  and she mentioned a separate problem with the excludeResourcePrefixes.

It seems that most people are really using Kueue to manage a resources like cpu, memory and GPUs while any field that gets added to the pod spec has to keep being added to this excludeResourcePrefixes.

If someone adopts a new webhook or a controller adds a new resource to requests/limits then kueue will not allow anything to be scheduled.

So what happens is that admins keep adding fields to this list to prevent workloads from being scheduled.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-04T03:32:42Z · @kannon92 labels: added `kind/feature`

### 2025-11-04T15:56:07Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7513#issuecomment-3486730885)

@kannon92 Already covered it. But in more detail... 

an example issue is:
- we get provided a k8s cluster + control plane
- the cluster operator then installs mutating webhooks to adjust pod request/limit resources across the fleet
- separately, the training platform operator then realizes every new workload submission is schedulegated bc there's a new unrecognized resource added. When the reality is, we just care about managing the quota for an explicit subset of resources

- 2025-12-05T00:40:55Z · @kannon92 referenced in issue [#8079](https://github.com/kubernetes-sigs/kueue/issues/8079)

### 2025-12-11T15:00:54Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7513#issuecomment-3642341866)

/assign

- 2025-12-11T15:00:57Z · @k8s-ci-robot assigned @MaysaMacedo

### 2025-12-19T10:38:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7513#issuecomment-3674549515)

/priority important-longterm

- 2025-12-19T10:38:42Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2025-12-19T12:28:23Z · @IrvingMg referenced in PR [#8241](https://github.com/kubernetes-sigs/kueue/pull/8241)
- 2025-12-23T13:34:05Z · @MaysaMacedo referenced in PR [#8396](https://github.com/kubernetes-sigs/kueue/pull/8396)
- 2026-01-27T16:14:09Z · @mimowo referenced in issue [#8829](https://github.com/kubernetes-sigs/kueue/issues/8829)
- 2026-03-18T23:54:17Z · @MaysaMacedo referenced in PR [#9808](https://github.com/kubernetes-sigs/kueue/pull/9808)
- 2026-03-19T11:47:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/7513#issuecomment-4089571187)
- 2026-03-19T11:47:23Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-03-19T14:39:50Z · @MaysaMacedo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7513#issuecomment-4090618140)

/remove-lifecycle stale

- 2026-03-19T14:39:53Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-04-01T17:33:04Z · @mimowo referenced in issue [#10261](https://github.com/kubernetes-sigs/kueue/issues/10261)
- 2026-05-06T08:24:26Z · @k8s-ci-robot closed this (completed)
- 2026-06-18T17:43:57Z · @MaysaMacedo referenced in issue [#12337](https://github.com/kubernetes-sigs/kueue/issues/12337)
