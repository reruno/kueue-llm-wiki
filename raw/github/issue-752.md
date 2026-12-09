---
kind: issue
number: 752
title: "Support Weight in localQueue for better resource partitioning"
url: "https://github.com/kubernetes-sigs/kueue/issues/752"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-05-09T02:41:44Z
updated: 2024-02-09T18:15:34Z
closed: 2024-02-09T18:15:32Z
labels: ["kind/feature"]
milestone: null
assignees: ["KunWuLuan"]
participants: ["alculquicondor", "kerthcet", "KunWuLuan"]
mentioned: ["alculquicondor", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 2
comments: 12
---

# Issue #752: Support Weight in localQueue for better resource partitioning

## Description

**What would you like to be added**:

Currently, for queues inside one CQ, we can submit queues as much as we want until the bottleneck of CQ, and one queue can occupy the whole resources with higher priorities, considering localQueue represents the tenant, this is not reasonable. We should have hard restrictions on how much resources each tenant can have. Instead of defining the resources requests inconveniently, we can have a weight field.

One think for better resource utilization consideration is when resources are sufficient, how to breakthrough the hard restriction of weight and also preemption when resources are not enough.

**Why is this needed**:

Multi-tenant requirement and better resource utilization.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-05-09T02:41:44Z · @kerthcet labels: added `kind/feature`

### 2023-06-13T10:17:37Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1588997580)

If no one working on this, I will try to create a kep to track this issue and work on this
/assign

- 2023-06-13T10:17:39Z · @k8s-ci-robot assigned @KunWuLuan

### 2023-06-13T11:19:33Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1589097791)

Due to the fact that each cluster queue can borrow resources from other cluster queues, the total amount of resources for each queue is uncertain. So it is not easy to design with weight.

I think we can use 'max and min' or 'nominal and borrowingLimit' to define the limit for local queue.

### 2023-06-13T13:31:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1589325045)

Ideally we should be using just weight so that new LocalQueues can be easily added without changing the configuration for other queues.

In system that use weights, the calculations of fair sharing are always dynamic and depend on how many queues have running or pending jobs and the total resources from the parent queue. 
https://hadoop.apache.org/docs/stable/hadoop-yarn/hadoop-yarn-site/FairScheduler.html
https://karthiksharma1227.medium.com/deep-dive-into-yarn-scheduler-options-cf3f29e1d20d

### 2023-06-13T16:04:03Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1589607566)

The weight is a relative value, unlike max or min, it's an absolute value. So as Aldo shares, fair sharing is dynamic. Like queueA's weight is a, queueB's weight is b, then queueA can get a/(a+b) of the resources. One concern is if a queue get the resources, then another queue joined with a hight weight, then will the original queue be preempted?

### 2023-06-14T02:36:30Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1590354687)

If we just use weight, how this weight work with borrow? Should we use `nominal+borrowing limit` as total resources?  Or we can just calculate the proportion of each queue's admitted workloads and only pop workloads from those queues whose proportion is under theirs weights. 
If this is not enough, we can add min and max to guarantee min resources for each queue, this can be another question.

We can achieve the goals by two steps.
In first step, we add an interface in kueue scheduler to determine whether a queue has used too much resources and reject the next workload if yes. In this way we can make each queue get their desired resources when queues don't change.
In second step, we add a controller in kueue to preempt workload if a queue used too much resources. In this way we can make each queue get their desired resources when queues change.

### 2023-06-14T18:33:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1591790049)

> Or we can just calculate the proportion of each queue's admitted workloads and only pop workloads from those queues whose proportion is under theirs weights.

This sounds like a better idea, and closer to what I've seen other systems do. Another thing to consider is that if a queue is 100% empty and has no running workloads, there is no need to consider it in the calculations.

> One concern is if a queue get the resources, then another queue joined with a high weight, then will the original queue be preempted?

That is a very important question. Maybe it should be configurable whether or not to preempt.

I think the best step at this point is to do a review of existing systems. Then we can start collaborating in a google doc or KEP PR.

### 2023-06-15T14:50:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1593218787)

cc @mwielgus

- 2023-07-10T04:10:08Z · @KunWuLuan referenced in PR [#963](https://github.com/kubernetes-sigs/kueue/pull/963)

### 2023-07-10T04:11:05Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1628108337)

@alculquicondor Hi, I have submit a new kep for this, we can discuss details there.

- 2023-12-15T10:21:45Z · @kerthcet referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)
- 2024-01-24T02:57:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1907267180)
- 2024-01-24T02:57:08Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-24T02:58:55Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1907268553)

/remove-lifecycle stale

- 2024-01-24T02:58:57Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-02-09T18:15:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1936395019)

/close
in favor of https://github.com/kubernetes-sigs/kueue/issues/1714

- 2024-02-09T18:15:32Z · @k8s-ci-robot closed this (completed)
- 2024-02-09T18:15:33Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/752#issuecomment-1936395122)
- 2024-05-01T11:26:40Z · @tenzen-y referenced in issue [#2101](https://github.com/kubernetes-sigs/kueue/issues/2101)
