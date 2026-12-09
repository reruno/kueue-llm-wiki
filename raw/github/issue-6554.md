---
kind: issue
number: 6554
title: "TAS: support balanced placement"
url: "https://github.com/kubernetes-sigs/kueue/issues/6554"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-12T08:20:34Z
updated: 2025-11-13T07:17:39Z
closed: 2025-11-13T07:17:39Z
labels: ["kind/feature"]
milestone: null
assignees: ["pajakd"]
participants: ["mimowo", "mwysokin", "pajakd", "tenzen-y", "YamasouA"]
mentioned: ["klueska", "mimowo", "mwysokin", "pajakd", "pbundyra", "tenzen-y", "yamasoua"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6851]
reactions: 0
comments: 11
---

# Issue #6554: TAS: support balanced placement

## Description

**What would you like to be added**:

The new option aside from BestFit for balanced placement which tries to "balance" the split for the number of Pods between a pair of domains. 

For example, assume we have a Job with 16 Pods which cannot all fit into a single rack, but two.

We found experimentally that the split 8:8 into racks performs better than 1:15.

Some open questions which would be good to clarify:
- what to do if perfect split is not possible, for example, should we go with 9:7 or 10:6?
- is 3 racks "balanced"  6:6:4 better than two skewed 15:1?
- what to do about 2-level scheduling, should we balance at the level of Pods or PodSlices?

We can already start prototyping to guide some of the decisions to see what is easily available and assessing the gain  / effort ration.

However, I expect a KEP update with the finalized proposal regarding the open-questions. 

We can introduce the new policy behind an Alpha feature gate to collect feedback.

**Why is this needed**:

To optimize performance by balancing the counts of Pods when possible.

## Timeline

- 2025-08-12T08:20:35Z · @mimowo labels: added `kind/feature`

### 2025-08-12T08:20:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3178247394)

cc @mwysokin @tenzen-y @PBundyra

### 2025-08-12T08:30:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3178293102)

Basically, LGTM. Actually, I requested a similar profile, previously, for Inference workloads.
What is the key difference from the previous TASProfileLeastFreeCapacity profile?

### 2025-08-12T15:26:52Z · @mwysokin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3179837495)

@tenzen-y The main motivation is to provide great default experience for GB200. According to our internal research the difference in performance is really significant based on whether compact placement (BestFit) or some kind of Balanced/Symmetrical placement is used. Some NCCL primitives seem to be really sensitive to how many host network interfaces are available in multi-NVL72 setups and cross-rack traffic. This of course comes at a price of cluster fragmentation that's why we should probably start with the feature hidden behind a feature flag and if we see some positive feedback we could maybe allow to configure placement policies at the topology level to support heterogenous clusters. I can imagine that future hardware architectures are going to be more and more convoluted. WDYT?

For the required topology request this is probably not needed since an expert AI engineer who's using the required mode should do some kind of direct mapping of PodSlices/WorkerGroups to NVL72 domains. But for preferred and unconstrained (implicit) this would provide great default experience.

Some examples of what we currently think this should behave like:

```py
  # balanced placement pseudo function accepts a list of blocks with racks with available GPUs as values of each block list
  >>> balanced_placement(blocks=[[18, 18]], requested_gpu_blocks=20)
  [[10, 10]]
  >>> balanced_placement(blocks=[[18, 2]], requested_gpu_blocks=20)
  [[18, 2]]
  >>> balanced_placement(blocks=[[18, 18], [18, 18, 18], [18]], requested_gpu_blocks=54)
  [[0, 0], [18, 18, 18], [0]]
  >>> balanced_placement(blocks=[[18, 15, 10]], requested_gpu_blocks=25)
  [[0, 15, 10]]
```

### 2025-08-13T15:27:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3184390389)

> [@tenzen-y](https://github.com/tenzen-y) The main motivation is to provide great default experience for GB200. According to our internal research the difference in performance is really significant based on whether compact placement (BestFit) or some kind of Balanced/Symmetrical placement is used. Some NCCL primitives are really sensitive to how many host network interfaces are available and . This of course come at a price of cluster fragmentation that's why we should probably start with the feature hidden behind a feature flag and if we see some positive feedback we could maybe allow to configure placement policies at the topology level to support heterogenous clusters. I can imagine that future hardware architectures are going to be more and more convoluted. WDYT?

@mwysokin Thank you for sharing an interesting performance problem for GB200. I didn't know that the GB200 interconnect architecture does not have full bisection bandwidth. Does that mean GB200 has oversubsdcibed bandwidth, right?
Anyway, I'm fine with introducing new TAS profile and FG to enable / disable the profile across cluster-wise, first.

> > For the required topology request this is probably not needed since an expert AI engineer who's using the required mode should do some kind of direct mapping of PodSlices/WorkerGroups to NVL72 domains. But for preferred and unconstrained (implicit) this would provide great default experience.

That makes sense. Let's consider that as another feature request. I think we could consider that as a finegrained Topology Assignment Algorithm per Workload as opposed to the current cluster-wide one.

### 2025-08-13T16:16:00Z · @mwysokin commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3184566384)

> [@mwysokin](https://github.com/mwysokin) Thank you for sharing an interesting performance problem for GB200. I didn't know that the GB200 interconnect architecture does not have full bisection bandwidth. Does that mean GB200 has oversubsdcibed bandwidth, right? Anyway, I'm fine with introducing new TAS profile and FG to enable / disable the profile across cluster-wise, first.

Sounds great. I don't know full technical details behind this behavior. But we've seen it in our internal benchmarks.
Maybe @klueska could shed some light on it. I think he's involved in GB200 and DRA work.

> 
> > > For the required topology request this is probably not needed since an expert AI engineer who's using the required mode should do some kind of direct mapping of PodSlices/WorkerGroups to NVL72 domains. But for preferred and unconstrained (implicit) this would provide great default experience.
> 
> That makes sense. Let's consider that as another feature request. I think we could consider that as a finegrained Topology Assignment Algorithm per Workload as opposed to the current cluster-wide one.

SGTM 🖖

### 2025-08-24T12:06:28Z · @YamasouA commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3218055904)

Hello, I'd like to work on this feature.

@mimowo @tenzen-y @mwysokin 
Can I discuss it here and start implementation? or need KEP?
I have no experience of KEP, so, I may not be the right person for this, if we need KEP. (Of course, I'd like to challenge, if it is OK.)

/assign

- 2025-08-24T12:06:30Z · @k8s-ci-robot assigned @YamasouA

### 2025-08-25T20:20:53Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3221623776)

So in order not to duplicate the effort AFAIK @pajakd is already working on it. I'm not sure why he's not assigned to the task. Maybe both of you could figure out how to divide the scope of this task and work on it together?

There're also multiple follow-ups to this particular task ready to be grabbed like extending the API with configurable placement and refactoring the code to even allow configurable placement in the first place. I think at the moment we have a bit of spaghetti with multiple branches in the same function depending on the placement policy used and it'd be awesome if we could untangle it. The first one though requires updates to the KEP.

Or we could compare both solutions  and potentially take best parts from both but I'm not sure if you'd be interested in that.

### 2025-08-26T09:32:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3223381234)

> Hello, I'd like to work on this feature.
> 
> [@mimowo](https://github.com/mimowo) [@tenzen-y](https://github.com/tenzen-y) [@mwysokin](https://github.com/mwysokin) Can I discuss it here and start implementation? or need KEP? I have no experience of KEP, so, I may not be the right person for this, if we need KEP. (Of course, I'd like to challenge, if it is OK.)
> 
> /assign

@YamasouA Thank you for your interest in this issue. This issue requires much deeper Kueue knowledge based on code. So, this might not match for the first-time contributor. I would like to offer to start with a non-difficult issue.

### 2025-08-26T12:38:49Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3224009877)

Hi as @mwysokin wrote. I already started some work on this (sorry for not assigning myself to it). I hope it is fine @YamasouA 

I'm happy to share the task but I would like to provide the first implementation of the balanced placement algorithm.

/assign

- 2025-08-26T12:38:52Z · @k8s-ci-robot assigned @pajakd

### 2025-08-26T12:43:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3224027764)

> Hi as [@mwysokin](https://github.com/mwysokin) wrote. I already started some work on this (sorry for not assigning myself to it). I hope it is fine [@YamasouA](https://github.com/YamasouA)
> 
> I'm happy to share the task but I would like to provide the first implementation of the balanced placement algorithm.
> 
> /assign

@pajakd Could you update KEP as well?

### 2025-08-26T14:45:41Z · @YamasouA commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6554#issuecomment-3224482396)

Please let me know if there is anything I can help with.

/unassign

- 2025-08-26T14:45:42Z · @k8s-ci-robot unassigned @YamasouA
- 2025-09-16T10:51:36Z · @pajakd referenced in PR [#6851](https://github.com/kubernetes-sigs/kueue/pull/6851)
- 2025-09-26T12:55:26Z · @mimowo referenced in issue [#4570](https://github.com/kubernetes-sigs/kueue/issues/4570)
- 2025-11-13T07:17:39Z · @k8s-ci-robot closed this (completed)
- 2026-02-07T08:41:55Z · @Huang-Wei referenced in issue [#9046](https://github.com/kubernetes-sigs/kueue/issues/9046)
