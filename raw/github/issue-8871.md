---
kind: issue
number: 8871
title: "☂️ Integration with WAS in kube-scheduler"
url: "https://github.com/kubernetes-sigs/kueue/issues/8871"
state: open
author: mimowo
author_association: MEMBER
created: 2026-01-29T13:42:58Z
updated: 2026-12-24T15:27:16Z
closed: null
labels: ["kind/feature", "lifecycle/rotten", "wg/workload-aware-scheduling", "area/was"]
milestone: null
assignees: ["kshalot"]
participants: ["44past4", "helayoty", "kannon92", "kshalot", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["44past4", "gabesaba", "kannon92", "kshalot", "sohankunkerkar", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 4
comments: 28
---

# Issue #8871: ☂️ Integration with WAS in kube-scheduler

## Description

**What would you like to be added**:

Make sure Kueue is compatible with WAS, and can delegate node-level scheduling to kube-scheduler.

This is an umbrella issue with a lot of work we need to identify as WAS is graduating.

Some of the related items:
- https://github.com/kubernetes-sigs/kueue/issues/13541
- https://github.com/kubernetes-sigs/kueue/issues/3755
- https://github.com/kubernetes-sigs/kueue/issues/13149
- https://github.com/kubernetes-sigs/kueue/issues/13151
- https://github.com/kubernetes-sigs/kueue/issues/13150
- https://github.com/kubernetes-sigs/kueue/issues/10548

Done:
- https://github.com/kubernetes-sigs/kueue/issues/8858

**Why is this needed**:

To leverage kube-scheduler primitives for:
- Gang Scheduling
- Dynamic Resource Allocation
- Topology-Aware Scheduling

## Timeline

- 2026-01-29T13:42:59Z · @mimowo labels: added `kind/feature`

### 2026-01-29T13:43:18Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-3817774682)

cc @tenzen-y @gabesaba @sohankunkerkar @kannon92

### 2026-01-29T13:55:59Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-3817850829)

For those that are interested, there is a weekly call on Mondays at 1 pm EST to sync on WAS.

Right now my hope is to get workload controller support for gangs but there is a lot of changes for WAS.

### 2026-02-11T21:57:05Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-3887440318)

One area we may want to explore is using WAS to enforce gang scheduling for bare pods integration (https://kueue.sigs.k8s.io/docs/tasks/run/plain_pods/#running-a-group-of-pods-to-be-admitted-together).

I think most controllers should handle gang scheduling in their own way but this is the one integration that kueue may need to create its own PodGroups/Workloads so that the grouping of pods can be gang scheduled together.

### 2026-02-12T12:55:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-3890803905)

> One area we may want to explore is using WAS to enforce gang scheduling for bare pods integration (https://kueue.sigs.k8s.io/docs/tasks/run/plain_pods/#running-a-group-of-pods-to-be-admitted-together).
> 
> I think most controllers should handle gang scheduling in their own way but this is the one integration that kueue may need to create its own PodGroups/Workloads so that the grouping of pods can be gang scheduled together.

Yes, exactly. But the discussion point is how to handle if controllers create PodGroups / Workloads.
We might be able to just skip handling such a group of Pods if we are not missing any stuff.

### 2026-02-24T07:38:46Z · @44past4 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-3949803721)

I've drafted a proposal outlining the next steps for the WAS and Kueue integration: https://docs.google.com/document/d/13I3bMY-abBtsWmDhCl4RdDHKchHeB3G8zMSTpplmxHA/edit?usp=sharing

Please take a look and leave your feedback directly in the document.

### 2026-02-24T07:40:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-3949809538)

cc @tenzen-y @gabesaba @kannon92 @sohankunkerkar ptal

### 2026-04-14T09:17:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4242735567)

Here is the discussion doc, including the integration with Kueue: https://docs.google.com/document/d/1MASczp_dvKXjrbhExePxMZfasZN8ukaHopP7y_bNom4

And we already have the scheduler-library: https://github.com/kubernetes-sigs/scheduler-library

- 2026-04-14T09:21:00Z · @mimowo referenced in issue [#3755](https://github.com/kubernetes-sigs/kueue/issues/3755)

### 2026-05-15T16:34:30Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4461534266)

/assign @kshalot 
who is already working on the integration

- 2026-05-15T16:34:32Z · @k8s-ci-robot assigned @kshalot
- 2026-05-15T16:38:18Z · @mimowo referenced in issue [#11248](https://github.com/kubernetes-sigs/kueue/issues/11248)
- 2026-05-17T17:01:09Z · @sohankunkerkar referenced in PR [#11255](https://github.com/kubernetes-sigs/kueue/pull/11255)
- 2026-05-29T16:06:11Z · @mimowo referenced in issue [#11833](https://github.com/kubernetes-sigs/kueue/issues/11833)
- 2026-06-01T14:27:24Z · @k8s-ci-robot (bot): @helayoty: The label(s) `wg/workload-aware-scheduling` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4593522918)

### 2026-06-02T16:32:41Z · @helayoty commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4604527218)

/wg workload-aware-scheduling

- 2026-06-02T16:32:44Z · @k8s-ci-robot labels: added `wg/workload-aware-scheduling`
- 2026-06-08T09:58:15Z · @mimowo changed the title from "☂️ Integration with WAS in kube-scheduler"

### 2026-06-10T15:50:17Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4671958341)

@kshalot, could you provide some updates on where we are with the scheduler library effort? I haven't seen any activity in the codebase for the last two months.

- 2026-06-15T13:02:18Z · @kshalot referenced in PR [#12256](https://github.com/kubernetes-sigs/kueue/pull/12256)

### 2026-06-15T13:47:38Z · @kshalot commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4708584825)

@sohankunkerkar I wrote a proof-of-concept minimal integration back in May before I had to temporarily drop this in favor of bigger priorities.

Today I got back to this and I opened https://github.com/kubernetes-sigs/kueue/pull/12256 where the plan is to get a foot in the door with the `scheduler-library` package and do some naive state tracking to have a baseline performance reading that we can iterate on (nodes only with pods tracking and a full fit check coming next).

Meanwhile, we also have to wait for https://github.com/kubernetes-sigs/scheduler-library/pull/2 to be merged so we don't merge code which relies on a fork.

- 2026-06-22T21:32:01Z · @sohankunkerkar referenced in issue [#12422](https://github.com/kubernetes-sigs/kueue/issues/12422)

### 2026-07-01T14:03:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4855907785)

/area was

- 2026-07-01T14:03:45Z · @kubernetes-prow (bot): @mimowo: The label(s) `area/was` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4855909024)
- 2026-07-10T17:06:48Z · @mimowo referenced in issue [#12978](https://github.com/kubernetes-sigs/kueue/issues/12978)
- 2026-07-14T19:03:27Z · @kshalot referenced in PR [#13045](https://github.com/kubernetes-sigs/kueue/pull/13045)

### 2026-07-15T07:06:06Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4977824777)

We are going to include the first set of integration PRs in 0.19, behind an Alpha feature gate, and with very limited scope. As summarized in https://github.com/kubernetes-sigs/kueue/pull/13045#issuecomment-4973037163, in 3 steps:
1. scheduler-library depenency
2. refactor of our scheduling code to use SchedulerSimulation interface (ortoghonal to 1, could be merged independently). The objective is to have all the integration code as the interface impl, scoped to one package. This way if we need to bailout we will be able to eaily delete the package or comment the code out.
3. small use of the SchdulerSimulation library just to check feasibility of nodes in TAS (behind a Alpha feature gate)

### 2026-07-15T12:13:54Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4980437821)

Thanks for driving this forward! I think this integration would eventually benefit from a KEP, as it opens the door to a number of additional integration use cases for Kueue, such as https://github.com/kubernetes-sigs/kueue/issues/12422.

### 2026-07-15T12:55:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4980801775)

Sure, I want to have a KEP too, @kshalot has it in tasks. However the initial phase for 0.19 is  very minimal (dep, interface and feasibility check)- as posted in the comment.  So I think in this case we can add the KEP post 0.19

### 2026-07-15T13:37:31Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4981206450)

I've been thinking of drafting something for Kueue for WAS also.

I was going to focus on controller integrations with WAS (Job, JobSet, Kueue's PodGroups) and maybe sketch a path forward for 1.37.

The other areas that are relevant for WAS are Workload aware preemption and Workload Priority Class (Kueue). Should I consider dedicated KEPs for each of these?

### 2026-07-15T15:23:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-4982289889)

Maybe we can dicuss that in wg-batch how to devide the work into smaller KEP pieces

- 2026-07-19T17:34:56Z · @kshalot referenced in PR [#13192](https://github.com/kubernetes-sigs/kueue/pull/13192)
- 2026-07-20T07:04:44Z · @44past4 referenced in issue [#13149](https://github.com/kubernetes-sigs/kueue/issues/13149)

### 2026-07-20T07:05:23Z · @44past4 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-5019623241)

/area was

- 2026-07-20T07:05:26Z · @kubernetes-prow labels: added `area/was`

### 2026-07-20T07:17:10Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-5019712008)

Updated the list of issues with the newly created work streams by @44past4

- 2026-07-20T07:17:26Z · @mimowo changed the title from "☂️ Integration with WAS in kube-scheduler via scheduler-library"
- 2026-07-20T08:55:10Z · @mimowo referenced in issue [#13209](https://github.com/kubernetes-sigs/kueue/issues/13209)
- 2026-07-20T17:00:26Z · @mimowo referenced in PR [#12983](https://github.com/kubernetes-sigs/kueue/pull/12983)
- 2026-07-21T20:38:46Z · @kshalot referenced in issue [#13306](https://github.com/kubernetes-sigs/kueue/issues/13306)

### 2026-07-21T20:41:26Z · @kshalot commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-5038839863)

Now that https://github.com/kubernetes-sigs/kueue/pull/13261 is merged I think we should focus on streamlining the work around WAS in Kueue. I created https://github.com/kubernetes-sigs/kueue/pull/13261 to start by creating a KEP/KEPs for the ongoing work/north-star.

> Maybe we can dicuss that in wg-batch how to devide the work into smaller KEP pieces

Agreed.

- 2026-07-22T08:14:25Z · @Vaishnav88sk referenced in issue [#10574](https://github.com/kubernetes-sigs/kueue/issues/10574)
- 2026-07-27T12:38:15Z · @mimowo referenced in issue [#10548](https://github.com/kubernetes-sigs/kueue/issues/10548)
- 2026-07-27T13:44:25Z · @mimowo referenced in issue [#13541](https://github.com/kubernetes-sigs/kueue/issues/13541)
- 2026-10-25T13:44:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-6398410176)
- 2026-10-25T13:44:47Z · @kubernetes-prow labels: added `lifecycle/stale`
- 2026-11-24T14:25:02Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-7134338937)
- 2026-11-24T14:25:06Z · @kubernetes-prow labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2026-12-24T15:16:49Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-8037564621)
- 2026-12-24T15:16:55Z · @kubernetes-prow closed this (not_planned)
- 2026-12-24T15:16:56Z · @kubernetes-prow (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-8037567688)

### 2026-12-24T15:27:10Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-8037844162)

/reopen

- 2026-12-24T15:27:15Z · @kubernetes-prow reopened this
- 2026-12-24T15:27:16Z · @kubernetes-prow (bot): @kannon92: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8871#issuecomment-8037846966)
