---
kind: issue
number: 975
title: "☂️ Partial preemption of workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/975"
state: open
author: "ahg-g"
author_association: MEMBER
created: 2023-07-11T17:25:03Z
updated: 2026-12-24T10:41:39Z
closed: null
labels: ["kind/feature"]
milestone: null
assignees: ["zhengchenyu"]
participants: ["ahg-g", "gu-san", "kerthcet", "marina-gonzalez-alvarez", "mimowo", "mukund-wayve", "reruno", "sohankunkerkar", "tenzen-y", "yaroslava-serdiuk", "zhengchenyu"]
mentioned: ["ahg-g", "amy", "dkaluza", "mimowo", "mukund-wayve", "nilsachy", "pradeep39", "reruno", "sohankunkerkar", "sweinberg-netflix", "tenzen-y", "zhengchenyu"]
issue_type: null
parent: null
sub_issues: []
closed_by: [14589, 14590, 18851, 19426, 19519]
reactions: 14
comments: 43
---

# Issue #975: ☂️ Partial preemption of workloads

## Description

**What would you like to be added**:
Partial preemption of workloads. Currently preemption is performed for the whole workload, for example when giving back borrowed capacity. This is too aggressive for workloads that tolerate downscaling (e.g., a Ray cluster).

We can come up with a heuristic to select which podset to downscale, could be as simple as going by their order in addition to having a flag indicating which ones can downscale and which can't (and so at the extreme just preempt the whole workload).

**Why is this needed**:
To limit disruptions caused by preemption.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc: https://github.com/kubernetes-sigs/kueue/pull/14589
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-07-11T17:25:03Z · @ahg-g labels: added `kind/feature`
- 2023-07-11T17:36:19Z · @ahg-g referenced in issue [#974](https://github.com/kubernetes-sigs/kueue/issues/974)

### 2023-07-19T02:54:50Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-1641307930)

/cc

- 2024-01-24T20:07:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-1908835855)
- 2024-01-24T20:07:05Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-25T16:57:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-1910612805)

/remove-lifecycle stale

- 2024-01-25T16:57:11Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-02-21T23:26:19Z · @gu-san commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-1958319673)

Thanks for the great project.  We have a very similar requirement to what @ahg-g outlines.
We are keen to learn if there have been any design discussions on this topic, and if we could help contribute to the implementation/discussion?

### 2024-02-22T02:57:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-1958568502)

> Thanks for the great project. We have a very similar requirement to what @ahg-g outlines. We are keen to learn if there have been any design discussions on this topic, and if we could help contribute to the implementation/discussion?

We have yet to discuss this feature, but we're open to discussion.

- 2024-05-22T03:38:24Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2123807640)
- 2024-05-22T03:38:26Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-22T03:43:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2123810908)

/remove-lifecycle stale

- 2024-05-22T03:43:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-08-20T04:29:21Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2297942400)
- 2024-08-20T04:29:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-08-20T15:33:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2299150656)

/remove-lifecycle stale

- 2024-08-20T15:33:35Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-11-18T16:31:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2483540109)
- 2024-11-18T16:31:57Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-11-27T13:16:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2503855354)

/remove-lifecycle stale

- 2024-11-27T13:16:39Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-12-06T16:28:47Z · @mimowo referenced in issue [#3762](https://github.com/kubernetes-sigs/kueue/issues/3762)

### 2024-12-06T16:29:08Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2523682232)

A related, but more specialized issue: https://github.com/kubernetes-sigs/kueue/issues/3762

- 2025-03-06T17:01:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2704425494)
- 2025-03-06T17:01:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-03-06T23:40:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2705180831)

/remove-lifecycle stale

- 2025-03-06T23:40:59Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-06-05T00:10:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2942093694)
- 2025-06-05T00:10:06Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-06-05T11:07:21Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-2943752107)

/remove-lifecycle stale

- 2025-06-05T11:07:23Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2025-09-03T11:54:35Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-3248934414)
- 2025-09-03T11:54:38Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-10-03T12:29:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-3365500209)
- 2025-10-03T12:29:22Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2025-10-03T14:13:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-3365849821)

/remove-lifecycle rotten

- 2025-10-03T14:13:55Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2025-12-17T13:20:45Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-3665332492)

/cc

- 2025-12-17T15:13:39Z · @kannon92 referenced in kubernetes/enhancements PR [#5711](https://github.com/kubernetes/enhancements/pull/5711)

### 2026-02-05T22:11:28Z · @mukund-wayve commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-3856568565)

We've been running Kueue in production. It's been working pretty well and are now enabling it for our RayJobs. Our main concern is that preemption today is all-or-nothing -- when reclaiming borrowed capacity, a running RayJob gets fully preempted even if only a fraction of its resources need to be freed. We plan to run several RayJobs concurrently on shared clusters, and downscaling a running job would be far less disruptive than killing it entirely.

There's related discussion on the WorkloadResize approach (#5897) and the ElasticJobsViaWorkloadSlices beta path (#8651). I'm new to the Kueue contributor community but happy to help with testing, prototyping, or whatever else would be useful to move this forward.

- 2026-04-08T14:17:26Z · @yaroslava-serdiuk referenced in issue [#7569](https://github.com/kubernetes-sigs/kueue/issues/7569)
- 2026-05-06T22:40:43Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-4392718845)
- 2026-05-06T22:40:45Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2026-06-04T22:44:43Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-4626645969)

/remove-lifecycle stale

- 2026-06-04T22:44:45Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2026-08-18T13:28:57Z · @zhengchenyu referenced in PR [#14589](https://github.com/kubernetes-sigs/kueue/pull/14589)
- 2026-08-18T13:31:04Z · @zhengchenyu referenced in PR [#14590](https://github.com/kubernetes-sigs/kueue/pull/14590)

### 2026-08-18T13:34:58Z · @zhengchenyu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-5328936120)

@ahg-g @mimowo @amy @tenzen-y @sohankunkerkar   I have implemented partial preemption for our Spark-on-Kubernetes use case. And I submit a POC PR https://github.com/kubernetes-sigs/kueue/pull/14590 and a KEP PR https://github.com/kubernetes-sigs/kueue/pull/14589. Can you please review this proposal?

- 2026-09-25T21:05:35Z · @Pradeep39 referenced in issue [#16233](https://github.com/kubernetes-sigs/kueue/issues/16233)

### 2026-09-29T07:57:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-5886088532)

/retitle ☂️ Partial preemption of workloads

This is now umbrella issue for (x-referencing) :
- https://github.com/kubernetes-sigs/kueue/issues/12146
- https://github.com/kubernetes-sigs/kueue/issues/16233

- 2026-09-29T07:57:04Z · @kubernetes-prow changed the title from "Partial preemption of workloads"
- 2026-09-29T07:57:42Z · @mimowo referenced in issue [#12146](https://github.com/kubernetes-sigs/kueue/issues/12146)
- 2026-10-19T17:24:29Z · @sweinberg-netflix referenced in issue [#17430](https://github.com/kubernetes-sigs/kueue/issues/17430)
- 2026-10-20T15:02:57Z · @vladikkuzn referenced in PR [#17497](https://github.com/kubernetes-sigs/kueue/pull/17497)
- 2026-11-13T19:07:10Z · @sweinberg-netflix referenced in zhengchenyu/kueue PR [#4](https://github.com/zhengchenyu/kueue/pull/4)
- 2026-11-15T17:21:58Z · @kubernetes-prow closed this (completed)

### 2026-11-15T18:26:02Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-6899156185)

/reopen

- 2026-11-15T18:26:08Z · @kubernetes-prow (bot): @sohankunkerkar: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-6899157466)
- 2026-11-15T18:26:08Z · @kubernetes-prow reopened this
- 2026-11-15T18:26:31Z · @sohankunkerkar assigned @zhengchenyu
- 2026-11-16T10:38:04Z · @zhengchenyu referenced in PR [#18851](https://github.com/kubernetes-sigs/kueue/pull/18851)
- 2026-11-18T16:03:57Z · @reruno referenced in PR [#19078](https://github.com/kubernetes-sigs/kueue/pull/19078)
- 2026-11-19T12:18:16Z · @kubernetes-prow closed this (completed)

### 2026-11-20T13:12:12Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7040409182)

/reopen
We still need to do some follow ups as mentioned in https://github.com/kubernetes-sigs/kueue/pull/14590#pullrequestreview-5993198325. They are not blocking for Alpha1, but really nice to have them:
- [ ] Algorithm fixes for Fair Sharing  (@mimowo)
- [ ] Algorithm for Classical Preemption should do bucketing per priority, cc @zhengchenyu 
- [x] Spark integration, cc @reruno 
- [x] KubeRay integration, cc @sweinberg-netflix

- 2026-11-20T13:12:17Z · @kubernetes-prow reopened this
- 2026-11-20T13:12:18Z · @kubernetes-prow (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7040411520)
- 2026-11-20T13:24:17Z · @kubernetes-prow closed this (completed)
- 2026-11-20T13:28:03Z · @mimowo reopened this
- 2026-11-20T20:19:21Z · @sweinberg-netflix referenced in PR [#19254](https://github.com/kubernetes-sigs/kueue/pull/19254)
- 2026-11-20T23:37:21Z · @sweinberg-netflix referenced in PR [#19259](https://github.com/kubernetes-sigs/kueue/pull/19259)
- 2026-11-23T07:42:09Z · @mimowo referenced in PR [#19323](https://github.com/kubernetes-sigs/kueue/pull/19323)
- 2026-11-23T12:28:58Z · @mimowo referenced in PR [#19349](https://github.com/kubernetes-sigs/kueue/pull/19349)
- 2026-11-23T12:32:00Z · @mimowo referenced in PR [#19350](https://github.com/kubernetes-sigs/kueue/pull/19350)
- 2026-11-23T12:37:27Z · @mimowo referenced in PR [#19352](https://github.com/kubernetes-sigs/kueue/pull/19352)
- 2026-11-23T15:05:45Z · @mimowo referenced in PR [#19370](https://github.com/kubernetes-sigs/kueue/pull/19370)
- 2026-11-23T19:56:58Z · @mimowo referenced in PR [#19394](https://github.com/kubernetes-sigs/kueue/pull/19394)
- 2026-11-24T03:22:37Z · @zhengchenyu referenced in PR [#19426](https://github.com/kubernetes-sigs/kueue/pull/19426)
- 2026-11-24T05:26:25Z · @apullo777 referenced in issue [#19440](https://github.com/kubernetes-sigs/kueue/issues/19440)
- 2026-11-24T08:17:15Z · @mimowo referenced in PR [#19491](https://github.com/kubernetes-sigs/kueue/pull/19491)
- 2026-11-24T11:38:59Z · @zhengchenyu referenced in PR [#19519](https://github.com/kubernetes-sigs/kueue/pull/19519)
- 2026-11-24T13:08:13Z · @mimowo referenced in PR [#19526](https://github.com/kubernetes-sigs/kueue/pull/19526)

### 2026-11-25T15:25:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7166821063)

Inspired by previous discussions and the WIP PR: https://github.com/kubernetes-sigs/kueue/pull/19519 I started to expore approaches.

I arrived with something like this: https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2

It looks reasonable, but I'm still reviewing gain / effort and risk, because this is a lot of new code, and we haven't collected prod based feedback about the current algorithm yet.

So, I'm thinking one release with plain (shrinkPass -> evictionPass) might be healthy to collect feedback and assess real importance of the bucketing / cost model. I'm open to improvements, and I can fully understand why other cost models might be better, at the same time, I think it is healthy to start simple and keep improving.

let me know your opinion folks, cc @zhengchenyu @sweinberg-netflix @sohankunkerkar @tenzen-y @reruno

### 2026-11-27T01:49:54Z · @zhengchenyu commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7207611637)

@mimowo This is a great abstraction — it allows a single codebase to implement both bucket partial preemption and ordinary partial preemption.

I have issue: we do all this abstraction to be compatible with fair preemption. But I feel that perhaps iterBands doesn't quite fit fair preemption. I think for fair preemption, the bands should be divided based on priorities within the ClusterQueue, and the next candidate should be selected from the ClusterQueue with the lowest DRS. Therefore, the candidate ordering for fair preemption is not sorted by band.

Another issue: when we iterate through the candidates, we assume that a candidate has been completely removed in order to determine whether to select it as a victim. Should we consider selecting a candidate based on a snapshot state in which only partial of the candidate has been removed?

### 2026-11-27T08:15:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7213332674)

Yes, I intentionally simplified the FairSharing (single band) just to minimize the diff. I think it can be easily extended to cover the model your describe.

### 2026-11-27T12:52:19Z · @zhengchenyu commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7218775642)

> Yes, I intentionally simplified the FairSharing (single band) just to minimize the diff. I think it can be easily extended to cover the model your describe.

I'm afraid fair preemption cannot work with a single band. If within a single queue we still want to first shrink+evict lower-priority jobs before shrinking+evicting higher-priority jobs, it seems that bands are still needed within each queue.

- 2026-11-27T13:14:38Z · @pandacooming referenced in PR [#19864](https://github.com/kubernetes-sigs/kueue/pull/19864)

### 2026-11-27T13:17:45Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7219299635)

Yes, I know, that was just a simplifying assumption for the prototype.

- 2026-11-29T05:48:15Z · @iluv7 referenced in issue [#19953](https://github.com/kubernetes-sigs/kueue/issues/19953)
- 2026-11-30T14:24:32Z · @sweinberg-netflix referenced in issue [#20004](https://github.com/kubernetes-sigs/kueue/issues/20004)
- 2026-11-30T14:39:43Z · @sweinberg-netflix referenced in PR [#20006](https://github.com/kubernetes-sigs/kueue/pull/20006)

### 2026-12-01T11:25:25Z · @zhengchenyu commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7309621085)

> Yes, I know, that was just a simplifying assumption for the prototype.

@mimowo Got it, that makes sense for FairSharing with a single band: each ClusterQueue iterates its own priority levels internally, so from the outside `iterBands` sees only one band.

About https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2: I understand that much of the new code exists to keep the same order as full eviction. Could we simplify it by iterating `strategy.candidates` directly? I think this also preserves the original order. The only difference is that partial victims come first, which is the expected behavior. It would make the code simpler.

- 2026-12-01T16:01:52Z · @MichalZylinski referenced in issue [#20158](https://github.com/kubernetes-sigs/kueue/issues/20158)

### 2026-12-02T14:06:17Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7347994691)

Hi @zhengchenyu, are you actively working on the priority bucketing for partial preemption (the classical preemption item in the list above)? If not, I can take it. If you are, I am happy to help with reviews or a part of the work.

cc @mimowo

### 2026-12-02T14:13:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7348180517)

Folks, I think the prototype from me was just a quick feasibility check for the approach. 

I think the next step is a KEP update to propose the new algorithm, and refined prototype.

### 2026-12-03T00:41:34Z · @zhengchenyu commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7363479665)

@reruno I submitted https://github.com/kubernetes-sigs/kueue/pull/19426, using two independent way. @mimowo made a suggestion to unify the code with iterBands in https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2. What is your suggestion?

I like iterBands, cycling through shrink->eviction within each band — it makes the code look quite elegant. However, should we consider simplifying it slightly?

### 2026-12-03T02:39:28Z · @zhengchenyu commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7365713902)

@mimowo 

I think this approach solves two problems in  https://github.com/kubernetes-sigs/kueue/compare/main...mimowo:kueue:partial-preemption-bucketing2:

* (1) It introduces the `iterBands` abstraction.
* (2) It fixes over-preemption caused by selecting too many victims. Example (queue X has nominal quota 10; a has 6 with floor 3; b has 8 with floor 4): the shrink pass shrinks a (6→3) and b (8→4), and the eviction pass then evicts a (6→0). The final plan evicts a and also shrinks b, so X's usage drops to 4, far below its nominal quota of 10. That is more preemption than needed.

I agree with (1), but (2) adds a lot of complexity. I would suggest solving it differently:

- (a) Walk the candidates as full eviction does. This never over-selects victims, but it may miss cases where partial preemption alone would be enough.
- (b) Do not revert the snapshot after the shrink pass, and walk the eviction candidates on the shrunk snapshot. We already prefer shrinking to evicting, so there is no need to keep the eviction order the same as before.

I prefer (b). What do you think?
> Note:  here is a simplified example: https://github.com/zhengchenyu/kueue/commit/11e7cfd736cdb2c7e3aa36bd7a7d9e0f15b5b7ca for (b)

Also, I understood you were working on the priority bucketing. Could I simplify on this where possible? Or we ignore (2) and first focus on the iterBands abstraction to solve the priority issue.

### 2026-12-04T17:19:20Z · @reruno commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7418767969)

I made my own prototype to understand the problem better.

The main addition is the `bandPass` function, which is called in `searchTargets`. This new functionality is behind a new feature gate.

In classical mode, a band is a combination of `segment` + `priority`. In fair sharing, a band is a combination of `clusterQueue` + `priority`.

`bandPass` works like this:

1. A high-priority workload comes.
2. Go through each candidate in the default order (the first candidates are the first for preemption).
3. Shrink every candidate until the next candidate has a different band. If the high-priority workload still doesn't fit after each candidate is shrunk, start evicting whole candidates.
4. Repeat the Shrink -> Evict step (3) until there is free space for the high-priority workload.

The usual preemption path is not touched in my prototype.

I am still wondering if we could fuse `bandPass` and the usual preemption code into one unified code path for usual preemption and partial preemption with priority bands. I will think about it.

diff: https://github.com/kubernetes-sigs/kueue/compare/main...reruno:kueue:issue-975-partial-preemption-single-walk

I think my prototype roughly matches (a) approach that @zhengchenyu proposed here https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7365713902

cc @mimowo @zhengchenyu @sweinberg-netflix

### 2026-12-16T18:49:56Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7781974523)

Folks, the more I think about the "buckets / bands" idea for partial preemption the more I like to use the new ConfigurablePreemptions idea of `passess` rather than hard-coding the behavior. I think it could be really powerful; see https://github.com/kubernetes-sigs/kueue/pull/20701.

I suppose it will not cover all cases day one, but I think we could define rules corresponding to buckets, and then just define passes within the buckets. Here, the passes have one of the options:
- `ShrinkOnly` - shrink only - needed for the next phases of the Deployment requirements: https://github.com/kubernetes-sigs/kueue/pull/20211#issuecomment-7782031215
- `ShrinkThenEvict` - shrink then evict - current default when "partial preemption" is enabled -  and the main building block
- `EvictOnly` - only whole evict - current default when "partial preemption" is disabled

Initial idea:

```yaml
spec:
  rules:
    - name: local
      role: Standard
      candidateSelectors:
        - scope: WithinClusterQueue
          priority:
            mode: Boosted
            comparison: LessThan

    - name: reclaim
      role: Standard
      candidateSelectors:
        - scope: WithinCohortTree
          excludeScope: WithinClusterQueue
      whileBorrowing:
        priority:
          mode: Boosted
          comparison: LessThan
          maxValue: 300

  passes:
    - name: borrowing
      ruleNames: [local, reclaim]
      preemptorBorrowing: Allowed
      disruptionPolicy: ShrinkThenEvict

    - name: non-borrowing
      ruleNames: [local, reclaim]
      preemptorBorrowing: Forbidden
      disruptionPolicy: ShrinkThenEvict
```
Now use case "prefer shrinking before full eviction" gets simple:

```yaml
passes:
  - name: shrink-borrowing
    ruleNames: [local, reclaim]
    preemptorBorrowing: Allowed
    disruptionPolicy: ShrinkOnly

  - name: shrink-reclaim
    ruleNames: [local, reclaim]
    preemptorBorrowing: Forbidden
    disruptionPolicy: ShrinkOnly

  - name: borrowing
    ruleNames: [local, reclaim]
    preemptorBorrowing: Allowed
    disruptionPolicy: ShrinkThenEvict

  - name: non-borrowing
    ruleNames: [local, reclaim]
    preemptorBorrowing: Forbidden
    disruptionPolicy: ShrinkThenEvict
```
Another use case: shrink equal priority peers, evict lower priority:

```yaml
spec:
  rules:
    - name: local
      role: Standard
      candidateSelectors:
        - scope: WithinClusterQueue
          priority:
            mode: Boosted
            comparison: LessThan

    - name: peers
      role: Additional
      activationPolicy:
        trigger: InsufficientQuota
      candidateSelectors:
        - scope: WithinClusterQueue
          priority:
            mode: Boosted
            comparison: LessThanOrEqual

  passes:
    - name: share-capacity
      ruleNames: [local, peers]
      disruptionPolicy: ShrinkOnly

    - name: lower-priority-fallback
      ruleNames: [local]
      disruptionPolicy: ShrinkThenEvict
```
Or FairSharing with protection from whole evictions:

```yaml
spec:
  rules:
    - name: local
      role: Standard
      candidateSelectors:
        - scope: WithinClusterQueue
          priority:
            mode: Boosted
            comparison: LessThan

    - name: reclaim
      role: Standard
      candidateSelectors:
        - scope: WithinCohortTree
          excludeScope: WithinClusterQueue

  passes:
    - name: fair-shrink
      ruleNames: [local, reclaim]
      disruptionPolicy: ShrinkOnly
```

cc @zhengchenyu @sweinberg-netflix @Pradeep39 @dkaluza @reruno @Nilsachy 

So, if this is not top priority, I would suggest to let @dkaluza and @Nilsachy finalize the "passes" idea in 0.22, then "partial preemption" could extend it for 0.23, wdyt? 

We could already start working in parallel, but for now the foundations are my focus. I think if we do the foundations right it will be easy to reuse here - in the mvp only `disruptionPolicy` is the new extension needed here. Please flag use cases which cannot be covered by the "passes" idea, at least in the naked form.

### 2026-12-16T18:50:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-7781981158)

cc @sohankunkerkar

- 2026-12-16T18:57:13Z · @mimowo referenced in PR [#20701](https://github.com/kubernetes-sigs/kueue/pull/20701)

### 2026-12-24T10:41:12Z · @marina-gonzalez-alvarez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/975#issuecomment-8030090934)

Following up on @mukund-wayve's comment above, and on the request to flag use cases: we run elastic RayJobs (Spark later) through a MultiKueue manager that dispatches to several worker clusters. Workloads dispatched through MultiKueue are always evicted whole, so partial preemption doesn't help any of our jobs yet, whatever passes are configured.

Where does MultiKueue support (a Beta criterion in the KEP) fit relative to the 0.22/0.23 plan? Is anyone looking at it? We'd be happy to help / test it on our multi-cluster setup. cc: @mimowo , @sohankunkerkar

- 2026-12-24T11:25:40Z · @zhengchenyu referenced in issue [#21494](https://github.com/kubernetes-sigs/kueue/issues/21494)
