---
kind: issue
number: 1224
title: "Support guaranteed resources in kueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/1224"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-10-19T10:27:08Z
updated: 2024-05-20T05:57:49Z
closed: 2024-05-20T05:57:47Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: ["B1F030"]
participants: ["alculquicondor", "B1F030", "kerthcet", "KunWuLuan", "tenzen-y"]
mentioned: ["b1f030"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 18
---

# Issue #1224: Support guaranteed resources in kueue

## Description

**What would you like to be added**:

Based on the current implementation, one clusterQueue's resources can be consumed totally by another clusterQueue(within the same cohort), we have the borrowingLimit, but as a consumer, I hope I can use as much resources as possible and it's hard to decide how much I want to borrow. On the contrary, as a provider, I hope I have some resources not shard with others, so I need a guaranteed resource pool. 

**Why is this needed**:

Better resource management among different teams.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-10-19T10:27:08Z · @kerthcet labels: added `kind/feature`

### 2023-10-19T15:24:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1771215839)

Are you suggesting the opposite of BorrowingLimit? That is, a ClusterQueue can say: I only want others to borrow up to x of my nominalQuota?

Otherwise.... guaranteed resources are already possible in kueue, like:
- Do not put the CQ in a cohort :)
- Enable preemption (reclaimWithinCohort: Any)

### 2023-10-20T01:55:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1771953042)

> Are you suggesting the opposite of BorrowingLimit? That is, a ClusterQueue can say: I only want others to borrow up to x of my nominalQuota?

No, what I mean is I hope I can reserve resource and no other clusterQueues can borrow.

> Do not put the CQ in a cohort :)

I do want the resource sharing for improving resource utilization.

### 2023-10-20T07:29:48Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1772225390)

Workloads in CQs can reclaim the resources that be borrowed by others by preemption.
Is there any problems if the resources were reclaimed?

### 2023-10-20T08:26:36Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1772301780)

What I mean is I want to reserve some resources that can't be borrowed.

### 2023-10-20T11:08:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1772542517)

You mean that CQ with guaranteed mode can borrow resources from other CQs, and that CQ isn't stolen resources from other CQs?

### 2023-10-20T11:13:27Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1772548535)

It might be useful for serving model use cases.
I think serving needs to have more resources to scale out to prepare spiking requests. So we should guarantee resources.

### 2023-10-20T14:16:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1772823426)

> > Are you suggesting the opposite of BorrowingLimit? That is, a ClusterQueue can say: I only want others to borrow up to x of my nominalQuota?
> 
> No, what I mean is I hope I can reserve resource and no other clusterQueues can borrow.

Then you would set x=0. I'm trying to generalize.
Is that what you want?

- 2023-10-27T20:20:17Z · @alculquicondor referenced in issue [#1269](https://github.com/kubernetes-sigs/kueue/issues/1269)

### 2023-11-07T09:12:11Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1798094675)

> Then you would set x=0. I'm trying to generalize.

Set borrow to zero means I won't borrow any resource from other clusterQueues, but what I want is I hope to reserve x resources that won't be borrowed by other clusterQueues, it generally looks like:
```
  resourceGroups:
  - coveredResources: ["cpu", "memory"]
    flavors:
    - name: "default-flavor"
      resources:
      - name: "cpu"
        nominalQuota: 9
        BorrowingLimit: 5
        guaranteedQuota: 8
```
Then it means the clusterQueue has at least 9 cpus, and can borrow up to 5 then we have 14 cpus at the most, but when being borrowed by other clusterQueues, only 9-8 = 1 cpu is allowed.

### 2023-11-07T15:00:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1798784304)

We are suggesting the same thing but with different names :)
Lending limit means how much you allow others to borrow from you.

### 2023-11-13T02:29:44Z · @B1F030 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1807384477)

/assign
I'm working on this, writing a KEP based on LendingLimit.

- 2023-11-13T02:29:45Z · @k8s-ci-robot assigned @B1F030
- 2023-11-14T05:06:47Z · @B1F030 referenced in PR [#1331](https://github.com/kubernetes-sigs/kueue/pull/1331)

### 2023-11-15T07:51:01Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1811961325)

By the way, with lendingLimit introduced, do we need the borrowingLimit anymore? ClusterQueue can claim the guaranteed resources and all the neighbors can borrowing as much as possible.

### 2023-11-15T13:27:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1812537329)

For backwards compatibility, yes.

I think both knobs are useful anyways.

- 2023-11-30T08:38:33Z · @B1F030 referenced in PR [#1385](https://github.com/kubernetes-sigs/kueue/pull/1385)
- 2024-02-04T03:20:18Z · @B1F030 referenced in kubernetes/org issue [#4732](https://github.com/kubernetes/org/issues/4732)
- 2024-02-13T14:14:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1941611605)
- 2024-02-13T14:14:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-02-13T14:36:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1941653875)

/remove-lifecycle stale

@B1F030 Could you add documentation?

- 2024-02-13T14:36:52Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-02-18T01:25:10Z · @B1F030 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-1950714573)

> @B1F030 Could you add documentation?

Sure.

- 2024-02-18T01:54:59Z · @B1F030 referenced in PR [#1751](https://github.com/kubernetes-sigs/kueue/pull/1751)
- 2024-05-18T01:43:20Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-2118558118)
- 2024-05-18T01:43:22Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-20T05:57:43Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-2119723266)

/close
As completed.

- 2024-05-20T05:57:47Z · @k8s-ci-robot closed this (completed)
- 2024-05-20T05:57:48Z · @k8s-ci-robot (bot): @kerthcet: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1224#issuecomment-2119723352)
