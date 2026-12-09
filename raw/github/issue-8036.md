---
kind: issue
number: 8036
title: "[TAS] Cleanup `findTopologyAssignment` and related functions"
url: "https://github.com/kubernetes-sigs/kueue/issues/8036"
state: open
author: "PBundyra"
author_association: MEMBER
created: 2025-12-02T11:01:30Z
updated: 2026-11-13T20:32:37Z
closed: null
labels: ["kind/cleanup", "priority/important-longterm", "lifecycle/rotten"]
milestone: null
assignees: ["ShaanveerS"]
participants: ["abdelrahmanmagdii", "kshalot", "mimowo", "PBundyra", "ShaanveerS", "tenzen-y"]
mentioned: ["shaanveers"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #8036: [TAS] Cleanup `findTopologyAssignment` and related functions

## Description

**What would you like to be cleaned**:
This list is not exhaustive, please see if you can see any room for cleanups yourself following best coding practices:

- Check if `fillInCountsHelper` needs to return 5 ints or maybe the code could rely on the `domain` argument: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L1397
- Add a new struct that would store the state of the algorithm so we can put all [this code](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L667-L734) to some kind of initialization function and avoid passing e.g. 9 parameters to `fillInCounts` func. Add helper function if needed.
- Group all functions that take `*kueue.PodSetTopologyRequest` as a parameter together so they're not scattered across the whole file
- See if we reduce the number of [parameters in the domain struct](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/cache/scheduler/tas_flavor_snapshot.go#L71-L84) so the functions are a bit cleaner

**Why is this needed**:

## Timeline

- 2025-12-02T11:01:31Z · @PBundyra labels: added `kind/cleanup`

### 2025-12-02T14:17:00Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-3602287101)

/assign

- 2025-12-02T14:17:03Z · @k8s-ci-robot assigned @kshalot

### 2025-12-19T09:42:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-3674318611)

/priority important-longterm

- 2025-12-19T09:42:15Z · @k8s-ci-robot labels: added `priority/important-longterm`
- 2026-01-07T12:47:41Z · @kshalot referenced in PR [#8448](https://github.com/kubernetes-sigs/kueue/pull/8448)
- 2026-01-09T12:36:11Z · @kshalot referenced in PR [#8491](https://github.com/kubernetes-sigs/kueue/pull/8491)

### 2026-01-12T13:58:09Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-3738688929)

Of the four things explicitly mentioned in the issue:
1. Addressed in #8491.
2. This change is possible and easy, but seemed low impact to me at this moment. Yes, it will reduce the amount of arguments to one function call, but won't help other functions in further phases in the algorithm (for example [this](https://github.com/kubernetes-sigs/kueue/blob/e83fce915d00d098c5b1280aa19e9bf03fafc131/pkg/cache/scheduler/tas_flavor_snapshot.go#L807)). It's a very simple change and can be readily done, but I think it would be better to come back to this in the context of a broader refactor. Wrapping the initialization in a separate function might be good for readability, OTOH the state is only used in this one function, so it naturally reads top to bottom when inlined. Potentially, creating a high level function that does `phase2(phase1(initialize(...)))` could be worthwhile, but might require more changes than just moving code around.
3. Addressed in #8448.
4. I took some time to understand how the algorithm works, but I was hesitant to introduce changes here as the `domain` struct fields are all used and in many many places in the code so a refactor is tricky, as it has to cover a lot cases.

So the low hanging fruit refactors are done (some smaller not listed refactors were also part of the PRs where applicable), but 2 & 4 (and possible other cleanups) are still possible, so I'd keep this issue open. At this point I feel they would take too much time off the higher priority issues I'm working on, so I'd park this here since there is no work lost (and I wouldn't classify the time it took to dive into the algorithm wasted effort) and pick it up/leave it to be picked up sometime later.

### 2026-01-12T13:58:16Z · @kshalot commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-3738689372)

/unassign

- 2026-01-12T13:58:18Z · @k8s-ci-robot unassigned @kshalot
- 2026-04-12T14:57:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-4231749330)
- 2026-04-12T14:57:50Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-04-16T05:19:55Z · @ShaanveerS referenced in PR [#10506](https://github.com/kubernetes-sigs/kueue/pull/10506)

### 2026-04-16T05:31:31Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-4257593740)

/remove-lifecycle stale

- 2026-04-16T05:31:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2026-04-16T05:31:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-4257594085)

/assign @ShaanveerS

- 2026-04-16T05:31:40Z · @k8s-ci-robot (bot): @tenzen-y: GitHub didn't allow me to assign the following users: ShaanveerS. Note that only [kubernetes-sigs members](https://github.com/orgs/kubernetes-sigs/people) with read permissions, repo collaborators and people who have commented o… · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-4257594237)

### 2026-04-16T05:35:46Z · @ShaanveerS commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-4257610254)

/assign

- 2026-04-16T05:35:49Z · @k8s-ci-robot assigned @ShaanveerS
- 2026-07-15T05:40:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-4977245714)
- 2026-07-15T05:40:44Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-10-17T18:25:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-6238519818)
- 2026-10-17T18:25:06Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-11-13T20:32:36Z · @abdelrahmanmagdii commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8036#issuecomment-6864176219)

happy to work on this if still relevant

- 2026-11-26T15:38:20Z · @abdelrahmanmagdii referenced in kubernetes/org issue [#6847](https://github.com/kubernetes/org/issues/6847)
