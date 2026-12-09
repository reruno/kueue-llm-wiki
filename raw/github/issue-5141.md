---
kind: issue
number: 5141
title: "MultiKueue dispatcher API"
url: "https://github.com/kubernetes-sigs/kueue/issues/5141"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2025-04-28T21:32:06Z
updated: 2025-07-25T17:40:28Z
closed: 2025-07-25T17:40:28Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "mwielgus", "pramodbindal", "tenzen-y"]
mentioned: ["dgrove-oss", "mimowo", "mszadkow", "mwielgus", "pramodbindal", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5410, 5782]
reactions: 0
comments: 17
---

# Issue #5141: MultiKueue dispatcher API

## Description

**What would you like to be added**:

An api through which an external controller can tell, per workload, which of the worker clusters (out of all configured for the given ClusterQueue) should be attempted for that specific workload.

**Why is this needed**:

Currently MK tires all clusters configured for a ClusterQueue at the very same time, leading to problems when the number of clusters is large (for example 40). 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-28T21:32:06Z · @mwielgus labels: added `kind/feature`

### 2025-05-01T06:03:29Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2844167216)

> Currently MK tires all clusters configured for a ClusterQueue at the very same time, leading to problems when the number of clusters is large (for example 40).

Does the problem indicate performance or else?

### 2025-05-27T12:22:17Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2912310263)

Both performance (distributing and keeping 40 copies of workload in cluster informers can be expensive) and practical (trying all 40 clusters at the very same time can lead to lots of unnecessary preemptions).

### 2025-05-27T12:30:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2912334957)

> Both performance (distributing and keeping 40 copies of workload in cluster informers can be expensive) and practical (trying all 40 clusters at the very same time can lead to lots of unnecessary preemptions).

That makes sense. I can imagine a lot of workload copies cause the delayed informer sync.
For a practical problem, what are the differences between this proposal and https://github.com/kubernetes-sigs/kueue/issues/3757?
#3757 proposes the dispatching mechanism as well.

### 2025-05-27T15:58:50Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2913122964)

/assign

- 2025-05-27T15:58:52Z · @k8s-ci-robot assigned @mszadkow

### 2025-05-29T06:42:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2918472195)

Yeah, I would probably call one of them a duplicate, I'm to close mine, wdyt @mwielgus ?

- 2025-05-29T07:37:12Z · @mszadkow referenced in PR [#5410](https://github.com/kubernetes-sigs/kueue/pull/5410)

### 2025-06-02T06:49:26Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2929083502)

Actually, when I thought about the proposed KEP https://github.com/kubernetes-sigs/kueue/pull/5410 I realize there is a difference @tenzen-y . 

Both issues mitigate the issue with too many preemptions, and performance, but:
1. in the issue https://github.com/kubernetes-sigs/kueue/issues/3757m the admin only configures strategy as sequential. Kueue could use the order of declaration of the clusters.
2. in this issue the admin needs to provide an external controller for the load-balancing.

I think both are useful, and would prefer keeping them in mind when designing the solution.

Maybe we could extend the MultiKueue AC with MultiKueueConfig, analogous to ProvisioningRequestConfig. Inside we could set 
```yaml
dispatcherMode: default / sequential
sequentialDispatcherTimeout: 5min
sequentialDispatcherName: example.com/mydispatcher
```
- If dispatcherMode: default or empty, then we get current behavior.
- If `dispatcherMode: sequential` then we use built-in sequential dispatching one-by-one. 
- If `sequentialDispatcherName` is set then external dispatcher can be used

For the needs of the dispatcher we probably will need on workload `workload.status.multiKueueNominatedCluster`.

wdyt @tenzen-y @mwielgus @mszadkow ?

### 2025-06-02T10:26:06Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2929902500)

IIUC

Whatever WorkloadReconciler did so far gets divided in 2 steps.
1. a) Determine where to clone workload from the local.
    b) skip it if it's done by external controller.
2. Clone workload from local to the remote based on the `workload.status.multiKueueNominatedCluster`.

### 2025-06-02T10:28:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-2929917003)

> Whatever WorkloadReconciler did so far gets divided in 2 steps.

yes, assuming you mean Multikueue Workload Controller.

- 2025-06-23T09:38:43Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-06-27T17:37:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3013894285)

> Actually, when I thought about the proposed KEP [#5410](https://github.com/kubernetes-sigs/kueue/pull/5410) I realize there is a difference [@tenzen-y](https://github.com/tenzen-y) .
> 
> Both issues mitigate the issue with too many preemptions, and performance, but:
> 
> 1. in the issue https://github.com/kubernetes-sigs/kueue/issues/3757m the admin only configures strategy as sequential. Kueue could use the order of declaration of the clusters.
> 2. in this issue the admin needs to provide an external controller for the load-balancing.
> 
> I think both are useful, and would prefer keeping them in mind when designing the solution.
> 
> Maybe we could extend the MultiKueue AC with MultiKueueConfig, analogous to ProvisioningRequestConfig. Inside we could set
> 
> dispatcherMode: default / sequential
> sequentialDispatcherTimeout: 5min
> sequentialDispatcherName: example.com/mydispatcher
> * If dispatcherMode: default or empty, then we get current behavior.
> * If `dispatcherMode: sequential` then we use built-in sequential dispatching one-by-one.
> * If `sequentialDispatcherName` is set then external dispatcher can be used
> 
> For the needs of the dispatcher we probably will need on workload `workload.status.multiKueueNominatedCluster`.
> 
> wdyt [@tenzen-y](https://github.com/tenzen-y) [@mwielgus](https://github.com/mwielgus) [@mszadkow](https://github.com/mszadkow) ?

Thank you for describing that. IIUC, this issue aims to provide interface for providing dispatching algorightm, right?
And #3757 will provide the sequential strategy on top of this dispatcher API, right?

### 2025-06-27T17:40:46Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3013900241)

Correct. We will introduce the new sequenial strategy with hardcoded params for now, for simplicity, on top of the generic dispatching alogithm. The current strategy will also be selectable as a special case dispatcher.

### 2025-06-27T17:42:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3013904163)

> Correct. We will introduce the new sequenial strategy with hardcoded params for now, for simplicity, on top of the generic dispatching alogithm. The current strategy will also be selectable as a special case dispatcher.

That makes sense. In that case, let us keep both issues.

- 2025-06-27T19:36:00Z · @mszadkow referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)

### 2025-07-09T06:46:11Z · @pramodbindal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3051375530)

+1
There certain use-cases when we want a workload to be picked by specific cluster only.

### 2025-07-09T06:52:52Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3051393584)

@pramodbindal thank you for the input. IIUC with the with this new Workload's nominatedClusterNames you can restrict the set of clusters to only a subset. Does it cover your use-case?

### 2025-07-09T07:08:25Z · @pramodbindal commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3051432563)

@mimowo . Will check this one
I have different challenge right now.

I am not able to admit my workload into multiKueue :-(

Mine is custom workload tekton/PIpelineRun which I want to manage via MultiKueue but did not find any support for External Frameworks in MultiKueue

Am i misssing something

### 2025-07-09T07:12:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3051442587)

> Mine is custom workload tekton/PIpelineRun which I want to manage via MultiKueue but did not find any support for External Frameworks in MultiKueue

External frameworks aren't currently supported in MultiKueue :(, we have an issue open about it https://github.com/kubernetes-sigs/kueue/issues/2349.

As a workaround you may try using [AppWrapper](https://kueue.sigs.k8s.io/docs/tasks/run/multikueue/appwrapper/), or [PodGroups](https://kueue.sigs.k8s.io/docs/tasks/run/multikueue/plain_pods/) which are both supported solutions. 

cc @dgrove-oss

- 2025-07-17T12:54:26Z · @k8s-ci-robot closed this (completed)

### 2025-07-17T13:06:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3084005625)

/reopen

- 2025-07-17T13:06:05Z · @k8s-ci-robot reopened this
- 2025-07-17T13:06:06Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5141#issuecomment-3084006041)
- 2025-07-21T10:09:53Z · @mbobrovskyi referenced in PR [#6113](https://github.com/kubernetes-sigs/kueue/pull/6113)
- 2025-07-21T10:31:02Z · @mbobrovskyi referenced in PR [#6114](https://github.com/kubernetes-sigs/kueue/pull/6114)
- 2025-07-23T11:00:54Z · @haoqing0110 referenced in issue [#6118](https://github.com/kubernetes-sigs/kueue/issues/6118)
- 2025-07-25T17:40:29Z · @k8s-ci-robot closed this (completed)
- 2025-07-28T11:37:04Z · @mimowo referenced in issue [#6202](https://github.com/kubernetes-sigs/kueue/issues/6202)
