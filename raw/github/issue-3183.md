---
kind: issue
number: 3183
title: "Support automatic quota detection in ClusterQueue based on available nodes"
url: "https://github.com/kubernetes-sigs/kueue/issues/3183"
state: closed
state_reason: not_planned
author: andrewsykim
author_association: MEMBER
created: 2024-10-02T20:19:21Z
updated: 2025-06-06T19:05:13Z
closed: 2025-06-06T19:05:11Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["andrewsykim", "CecileRobertMichon", "mimowo", "tenzen-y"]
mentioned: ["mimowo", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 12
---

# Issue #3183: Support automatic quota detection in ClusterQueue based on available nodes

## Description

**What would you like to be added**:

I would like to create a ClusterQueue resource that automatically contains quotas based on available node capacity in my Kubernetes cluster. I have configured my Kubernetes cluster with autoscaling and specify max nodes. 

**Why is this needed**:

Caculating and adjusting quotas manually for ClusterQueue is toilsome. Often the total quota of a cluster is managed in the form of max nodes in a node pool. It would be great if the quota for a ClusterQueue can automatically detect total available capacity and dynamically set quotas for resources. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-02T20:19:21Z · @andrewsykim labels: added `kind/feature`

### 2024-10-02T20:19:56Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2389623164)

This would only work for clusters wtih a single ClusterQueue, but I think it would still be useful. 

An alternative approach is allowing quotas to specify percentages instead of strict resource quantites

### 2024-10-03T06:52:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2390655250)

Thank you for opening the discussion; this is definitely on our radar.

For autoscaled environments, Kueue would need to learn about the max-nodes configuration and understand the node resources to automatically adjust ClusterQueue quotas. I'm not sure we have a readily available API (like CA CRDs) to read this information from so it may require preparatory work in CA. It requires some exploration. 

For non-autoscaling environments, we're working on [Topology-Aware Scheduling](https://github.com/kubernetes-sigs/kueue/issues/2724). Part of this feature involves scraping node capacities, effectively limiting the quota based on the currently available nodes. We are not planning to support CA in the first iteration of TAS, but may revisit in the future iterations.

Expressing quotas as percentages within a cohort sounds useful to reduce the manual toil, and could be done as an independent feature. This concept is similar to the P&F (Priority and Fairness) configuration, with parameters like [lendablePercent and borrowingLimitPercent](https://github.com/kubernetes/api/blob/5c8e0b9613978ddec6e4ddbe732bd2f13ec70f82/flowcontrol/v1beta1/types.go#L488-L515). 

/cc @mwielgus

### 2024-10-03T15:10:44Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2391674303)

Thanks for the reply!

> Kueue would need to learn about the max-nodes configuration and understand the node resources to automatically adjust ClusterQueue quotas.

Do we need to the max-nodes configuration from CA? Could we instead just watch for new nodes and dynamically adjust the quotas? I guess the challenge with either approach is there will be Pods on every ndoe (DaemonSets), that won't necessarily consume quotas from ClusterQueue, we would need user input to know how much resources from each node can be allocated to the quota. This would be not that different from supporting quotas as percentages

### 2024-10-03T15:35:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2391731119)

> Could we instead just watch for new nodes and dynamically adjust the quotas?

This is pretty much the approach we take in Topology Aware Scheduling (TAS), but in autoscaling environments you don't have the nodes until the workload is admitted (so kind of a chicken and egg problem?).

> I guess the challenge with either approach is there will be Pods on every ndoe (DaemonSets), that won't necessarily consume quotas from ClusterQueue, we would need user input to know how much resources from each node can be allocated to the quota

Yeah, for TAS we plan to scrape the information about the Pod usage from DaemonSets. Either by watching DaemonSets or Pods directly.

### 2024-10-03T17:13:33Z · @andrewsykim commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2391923920)

Thanks @mimowo, great to hear you're already thinking about this

### 2024-10-11T09:19:34Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2406996616)

> An alternative approach is allowing quotas to specify percentages instead of strict resource quantites

For this idea, you can achieve something very close to it with fair sharing. You can basically have a cohort, and assign fair sharing weights to the ClusterQueues within the cohort. The weights denote for priorities, and would translate for "percentages". For example, if you have 3 CQs, and you want them to share load in roughly 10%,20%,70% proportions you can assign the fair sharing weights as: 10, 20, 70. One reason these are weights rather than percenates is that it allows to mutating the values and the set of CQs without violating the sum to 100.

### 2024-10-11T12:53:40Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2407354444)

As alternatively, I'm wondering if we can obtain the simulation result from the CA. Because AFAIK, the CA has Pod scheduling simulation mechanism, and the CA will resize the cluster based on the simulation result, right?

So, I'm curious if we can obtain the Pod Scheduling simulation result and auto-adjust the CQ configuration.

But, for the solution, we may need to pay massive development costs, I guess...

### 2025-01-07T16:37:38Z · @CecileRobertMichon commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2575752495)

> For this idea, you can achieve something very close to it with fair sharing

@mimowo wouldn't you still need to assign total nominal quota to match the available capacity somewhere so Kueue knows what quota is available to borrow in the cohort? If nominal quota is higher than capacity, pods risk getting admitted but staying stuck in unschedulable, but it quota is lower than capacity Kueue won't admit workloads to make use of the full available capacity. Wonder if I'm missing something here.

- 2025-04-07T17:24:23Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2784068283)
- 2025-04-07T17:24:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-05-07T18:21:19Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2859775575)
- 2025-05-07T18:21:22Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-06-06T19:05:06Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2950279410)
- 2025-06-06T19:05:11Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/3183#issuecomment-2950280120)
- 2025-06-06T19:05:11Z · @k8s-ci-robot closed this (not_planned)
