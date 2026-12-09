---
kind: issue
number: 6514
title: "Provide configuration for the Node Hot Swap feature"
url: "https://github.com/kubernetes-sigs/kueue/issues/6514"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-11T07:24:30Z
updated: 2025-12-16T14:32:55Z
closed: 2025-12-16T14:32:53Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["gabesaba", "mimowo", "PBundyra", "tenzen-y"]
mentioned: ["gabesaba", "pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 9
---

# Issue #6514: Provide configuration for the Node Hot Swap feature

## Description

**What would you like to be added**:

Currently TASReplaceNodeOnPodTermination is used to switch between two heuristics for evicting workloads on failed nodes: https://github.com/kubernetes-sigs/kueue/blob/6377f6539f023ed861b5e156d1be5f8cbe7ef527/keps/2724-topology-aware-scheduling/README.md?plain=1#L952-L956

I can see two paths forward:
1. combine the heuristics into one: 30s OR terminating Pods
2. introduce configuration in the API to switch between heuristics
3. drop one of the heuristics

I'm leaning towards (1.) as simplest. I think (2.) might be tricky for users to fully understand which heuristic they should use. I think both heuristics seem useful so I'm hesitant about (3.).

**Why is this needed**:

To unblock graduation of TASReplaceNodeOnPodTermination

## Timeline

- 2025-08-11T07:24:31Z · @mimowo labels: added `kind/feature`

### 2025-08-11T07:24:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3173554120)

cc @pajakd @PBundyra

### 2025-08-11T09:54:15Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3174010529)

cc @gabesaba

### 2025-09-01T12:43:10Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3242220003)

Can there be cases where we have a _transient_ node failure (NotReady), which results in the pods crashing/failing? If these exist, then I'm hesitant about combining the heuristics (option 1), as we may do some false positive evictions, when some users may want the more conservative option (simply waiting a certain amount of time).

OTOH, if this failure controller is always going to be guarded by either configuration or a flag, I am more open to more aggressive evictions/false-positives.

### 2025-09-01T14:04:26Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3242507077)

>  if this failure controller is always going to be guarded by either configuration or a flag

feature gate flags are never to guard something "always", they are transient by definition. Thus we need to figure out how the API will look in the long run.

> Can there be cases where we have a transient node failure (NotReady), which results in the pods crashing/failing?

It can happen, both approaches are just heuristics and workloads can recover despite some pods terminating. For example, IIUC torchft has capability of recovering despite some pods (replicas) failing transiently.

Certainly (2.) is an option, eg. we could have a configuration map enum like `tas.evictionTrigger` with values `Timeout`, `TerminatingPods`, or `TimoutOrTerminatingPods`. I was proposing (1.) just hoping for smaller API surface to maintain. I would assume that for most users `TimoutOrTerminatingPods` is what they actually need (not implemented currently).

EDIT: if we foresee some users may want to use just `Timeout` or just `TerminatingPods` , then I'm ok with the new configuration enum. It will not add too much complexity I think as this will translate to just simple "if" enabling some checks.

### 2025-09-01T17:25:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3242974510)

> > if this failure controller is always going to be guarded by either configuration or a flag
> 
> feature gate flags are never to guard something "always", they are transient by definition. Thus we need to figure out how the API will look in the long run.
> 
> > Can there be cases where we have a transient node failure (NotReady), which results in the pods crashing/failing?
> 
> It can happen, both approaches are just heuristics and workloads can recover despite some pods terminating. For example, IIUC torchft has capability of recovering despite some pods (replicas) failing transiently.
> 
> Certainly (2.) is an option, eg. we could have a configuration map enum like `tas.evictionTrigger` with values `Timeout`, `TerminatingPods`, or `TimoutOrTerminatingPods`. I was proposing (1.) just hoping for smaller API surface to maintain. I would assume that for most users `TimoutOrTerminatingPods` is what they actually need (not implemented currently).
> 
> EDIT: if we foresee some users may want to use just `Timeout` or just `TerminatingPods` , then I'm ok with the new configuration enum. It will not add too much complexity I think as this will translate to just simple "if" enabling some checks.

The horovod and torchrun surely support resiliency. But, that depends on training code implementations. Additionally, the basic MPI implementations do not support resiliency which is still leveraged in various field today.

So, I think that whether or not the distributed Training Job supports resiliency deeply depends on the Application, which means that it is not the same within a cluster. Hence, I'm wondering if we can provide any knob as an annotation and global config.

The annotation declares enabling TASFailedNodeReplacement, the global config declares the TASFailedNodeReplacement mode as Michal proposed in the above:

> Certainly (2.) is an option, eg. we could have a configuration map enum like tas.evictionTrigger with values Timeout, TerminatingPods, or TimoutOrTerminatingPods. I was proposing (1.) just hoping for smaller API surface to maintain. I would assume that for most users TimoutOrTerminatingPods is what they actually need (not implemented currently).
> 
> EDIT: if we foresee some users may want to use just Timeout or just TerminatingPods , then I'm ok with the new configuration enum. It will not add too much complexity I think as this will translate to just simple "if" enabling some checks.

### 2025-09-17T14:24:50Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3303267316)

Let me rename to use this issue the more generic goal of defining the configuration for the Node Hot Swap

/retitle Provide configuration for the Node Hot Swap feature

- 2025-09-17T14:24:53Z · @k8s-ci-robot changed the title from "Unblock graduation of TASReplaceNodeOnPodTermination"
- 2025-09-17T14:26:01Z · @mimowo referenced in issue [#3450](https://github.com/kubernetes-sigs/kueue/issues/3450)
- 2025-12-16T14:29:05Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3660843237)
- 2025-12-16T14:29:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-16T14:32:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3660861699)

/close
does not seem needed currently, let's close to avoid distractions. We can reopen it when some users need it

- 2025-12-16T14:32:53Z · @k8s-ci-robot closed this (completed)
- 2025-12-16T14:32:55Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6514#issuecomment-3660862184)
