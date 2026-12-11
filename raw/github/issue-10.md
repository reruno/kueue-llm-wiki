---
kind: issue
number: 10
title: "Simple Framework to support different queuing policies"
url: "https://github.com/kubernetes-sigs/kueue/issues/10"
state: open
author: denkensk
author_association: MEMBER
created: 2022-02-18T03:31:44Z
updated: 2026-12-11T07:40:54Z
closed: null
labels: ["kind/feature", "priority/backlog", "lifecycle/frozen", "kind/grand-feature"]
milestone: null
assignees: ["denkensk"]
participants: ["ahg-g", "alculquicondor", "denkensk", "KunWuLuan", "lmilbaum", "mimowo", "talcoh2x"]
mentioned: ["ahg-g", "alculquicondor", "denkensk", "kerthcet", "kunwuluan", "lmilbaum", "mimowo", "talcoh2x", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 21
---

# Issue #10: Simple Framework to support different queuing policies

## Description

We need a simple framework to support different policies or algorithms for every phases in `Job scheduling`.

/kind feature
/cc @ahg-g @alculquicondor

## Timeline

- 2022-02-18T03:31:45Z · @k8s-ci-robot labels: added `kind/feature`

### 2022-02-18T03:32:02Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1043825003)

/assign @denkensk

- 2022-02-18T03:32:02Z · @k8s-ci-robot assigned @denkensk
- 2022-02-18T13:52:11Z · @ahg-g labels: added `priority/backlog`, `size/L`

### 2022-02-18T14:33:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1044618861)

Can you begin by enumerating the locations where there could be multiple policies in play?

A few I have identified:
- A policy for sorting items in a Queue. Currently it's FIFO on creationTimestamp.
- A policy for re-queuing and backoff.
- A policy for choosing flavors. Currently it goes for the first flavor, even if it borrows from other capacity. Some might prefer to first use flavors without borrowing and then try to borrow starting from the top of the list again.

The next question is how many of those policies require a framework (like kube-scheduler) as opposed to being simple fields in the APIs.

### 2022-02-18T14:55:44Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1044652756)

> A few I have identified:
> A policy for sorting items in a Queue. Currently it's FIFO on creationTimestamp.
> A policy for re-queuing and backoff.
> A policy for choosing flavors. Currently it goes for the first flavor, even if it borrows from other capacity. Some might prefer to first use flavors without borrowing and then try to borrow starting from the top of the list again.

In addition to the ones you mentioned above, I think there are a few other locations that need support for extension.
- A policy for sorting between different tenants.
- If we think of determining whether a workload has enough capacity to run as one of the filters, Users will have other strategies to expand as filter like cluster capacity?
- If we think of recycling the resource as `postfilter`， It will be much more policies to have in `which job will be recycled`

> The next question is how many of those policies require a framework (like kube-scheduler) as opposed to being simple fields in the APIs.

It will be sample if we use it as the fields in APIs. But this does not prevent us from providing an extensible framework.

### 2022-02-18T19:32:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1045066482)

I think it's too early to talk about a framework, but we can keep the discussion open for the future.

### 2022-02-18T22:34:21Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1045284336)

We can clean the important-soon firstly. But in any case, we need to be able to allow users to customize their own policies, right? This is really needed!

- 2022-03-10T16:22:40Z · @alculquicondor referenced in PR [#104](https://github.com/kubernetes-sigs/kueue/pull/104)
- 2022-04-13T13:51:23Z · @ahg-g labels: added `kind/grand-feature`
- 2022-04-13T13:53:28Z · @ahg-g labels: removed `size/L`
- 2022-04-15T14:41:57Z · @ahg-g referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)
- 2022-07-12T14:23:12Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1181824688)
- 2022-07-12T14:23:14Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-07-12T14:33:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1181837403)

/lifecycle frozen

- 2022-07-12T14:33:25Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/stale`
- 2023-01-10T18:19:51Z · @alculquicondor referenced in issue [#499](https://github.com/kubernetes-sigs/kueue/issues/499)

### 2023-01-11T07:35:26Z · @talcoh2x commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1378343872)

Hi, I think adding such option to change or control on queue order is very important. we do a lot of thing on scheduler side since we have the option to extend it - queueSort, preFilter, filter, and more .. 
from my perspective kueue "hold" me the quota request and give me the option organize it before execution ( before we send the scheduler)  once i have it i can organize and send the request according to - 

-  "priority", "labels", PodGroup size ...
-  i can create "label  queue " e.g: label_queue: low label_queue: high  so for the same priority i can decide who will start first.

we cant do that today because we have resources quota kueue is the solution :)

also i don't think re-queuing and backoff so important we have the scheduler for that. just postFilter for start i believe will be good it will be user problem to take in care situation like
- quota size and more ...

### 2023-01-11T13:30:10Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1378755488)

I wonder if the requirements you have can be general enough that they could make part of kueue, although at first glance they look very custom.

It might be useful to you to think about how you would configure these sorting criteria. If you are open to share, we can provide feedback and if enough contributors find it useful we can just add it to kueue.

Otherwise, you can start a design that abstracts the different places where you could inject your own logic. I don't think the current contributors have bandwidth to work on this, but you are certainly welcome to do so. I know @denkensk and @kerthcet have been thinking along these lines.

### 2023-05-31T19:43:50Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1570836736)

@KunWuLuan @trasc maybe we should revisit this in the context of adding more queuing policies

### 2023-06-01T08:29:35Z · @talcoh2x commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1571595684)

@alculquicondor  hi, just want to say we already implement new CRD that do the Queue as we need and support kubeflow and Kubevirt operators.
it done in a way that good for us as this solution is internal. it can be nice to share the requirements so we will be able to work with kueue also at the end

### 2023-06-01T12:20:34Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1571954070)

> @KunWuLuan @trasc maybe we should revisit this in the context of adding more queuing policies

I think a framework is good for future work on queuing policies.

### 2023-06-01T12:24:26Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1571958940)

@talcoh2x would you be willing to present in a WG Batch meeting?

### 2023-06-01T12:26:31Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1571961605)

If we decide to add a framework, maybe we can start with designing some extension points. 
i have summarized a chart about the current Kueue's flowchart which may help, as the following:
![image](https://github.com/kubernetes-sigs/kueue/assets/30817980/f2402396-7ff7-4f6c-82c5-81f18f224f9f)

### 2023-06-01T20:12:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1572711338)

The biggest recent change is that preemption calculation moved to flavorAssigment. This opens more possibilities for policies.

Perhaps something we can do is make FlavorAssigment an interface where each implementation is a policy. Then we strip down some of the existing code into library functions for building policies.

I don't currently see the possibility for a phased approach like in kube-scheduler Filters. But any ideas like this?

### 2023-06-02T03:49:30Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1573104061)

> I don't currently see the possibility for a phased approach like in kube-scheduler Filters. But any ideas like this?

@alculquicondor Maybe we can make queueSort policy as an interface? this can contain multi cluster queue sort and multi local queue sort for a single cluster queue.

### 2023-06-02T12:01:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-1573624403)

Right, I would see that as a separate extension point. I agree that it could be useful.

- 2023-07-10T04:10:08Z · @KunWuLuan referenced in PR [#963](https://github.com/kubernetes-sigs/kueue/pull/963)
- 2023-10-06T18:07:20Z · @tenzen-y referenced in PR [#1178](https://github.com/kubernetes-sigs/kueue/pull/1178)
- 2023-12-12T15:24:17Z · @alculquicondor referenced in PR [#1380](https://github.com/kubernetes-sigs/kueue/pull/1380)
- 2026-11-18T13:51:23Z · @mimowo referenced in PR [#19058](https://github.com/kubernetes-sigs/kueue/pull/19058)

### 2026-12-08T15:05:44Z · @lmilbaum commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-7521145282)

Would maintainers be open to a KEP for a first extension point, such as pluggable queue sorting or flavor assignment as suggested above? I'd be happy to draft it.

🤖 Claude Code Opus 5.5 responding on behalf of @lmilbaum

### 2026-12-08T15:14:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-7521390313)

@mimowo to pull relevant owners.

### 2026-12-08T15:24:39Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-7521688149)

> Would maintainers be open to a KEP for a first extension point, such as pluggable queue sorting or flavor assignment as suggested above? I'd be happy to draft it.

Certainly with the increase of AI we observe the need for more injection points where users can easily write their own controller to customize the logic, or to make the algorithm highly configurable.

This is the direction we take with "ConfiugrablePreemptions", "PriorityBoost"  or "DynamicQuotaOrchestration", and I know people already write their controllers to customize the logic.

However, to make the review manageable I think each area  / capability should be considered one-by-one rather than one global configuration set.

I'm wondering what are the most pressing needs for configurability or extension points from the community perspective. It would be great that the owner here presents some ideas on the wg-batch meeting.

- 2026-12-11T06:57:52Z · @lmilbaum referenced in PR [#20966](https://github.com/kubernetes-sigs/kueue/pull/20966)

### 2026-12-11T07:40:54Z · @lmilbaum commented · [link](https://github.com/kubernetes-sigs/kueue/issues/10#issuecomment-7613638496)

I took the liberty of choosing which extension point to start with: **QueueSort**. Here is the KEP for review: #20966

In short:
- It defines a framework shape that later extension points can reuse (registration in the Kueue Configuration, per-ClusterQueue selection, fallback and observability), but Alpha ships only QueueSort, one capability at a time as suggested above.
- QueueSort runs as an out-of-process gRPC policy plugin (a sidecar over a Unix socket). Kueue asks it for a sort key once per pending Workload, caches the key and sorts in memory.
- It covers what PriorityBoost cannot: ordering by several keys, ordering from data outside the cluster, and reordering one ClusterQueue without raising priority in the cohort or in preemption.
- FlavorAssign, PreemptionSelect and Requeue are left for later KEPs. Points on the admission and preemption hot path may need an in-process form on the scheduler library.

Feedback is very welcome.

🤖 Claude Code Opus 5.5 responding on behalf of @lmilbaum
