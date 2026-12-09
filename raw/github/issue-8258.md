---
kind: issue
number: 8258
title: "TAS NodeHotSwap: Kueue scheduler tries to indefinitely evict the workload using old version"
url: "https://github.com/kubernetes-sigs/kueue/issues/8258"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-12-16T10:58:51Z
updated: 2025-12-19T09:34:49Z
closed: 2025-12-19T09:30:09Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi", "sohankunkerkar"]
participants: ["mbobrovskyi", "mimowo", "PBundyra", "sohankunkerkar"]
mentioned: ["mbobrovskyi", "pajakd", "pbundyra", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 20
---

# Issue #8258: TAS NodeHotSwap: Kueue scheduler tries to indefinitely evict the workload using old version

## Description

**What happened**:

When using TAS NodeHotSwap in Kueue 0.15.1 I can see for some workloads Kueue scheduler goes into indefinite loop for trying to evict the workload, but it fails each time due to old ResourceVersion

I see in logs:

```
{"caller":"scheduler/scheduler.go:243", "clusterQueue":{…}, "error":"Operation cannot be fulfilled on workloads.kueue.x-k8s.io "job-xyz-abcdef": the object has been modified; please apply your changes to the latest version and try again", "id":"1111111-2222-3333-4444-5555555555555", "kubernetes":{…}, "level":"error", "logger":"scheduler", "msg":"Failed to evict workload after failed try to find a node replacement", "parentCohort":{…}, "rootCohort":{…}, "schedulingCycle":426, "stacktrace":"sigs.k8s.io/kueue/pkg/scheduler.(*Scheduler).schedule
```

**What you expected to happen**:
The workload used by scheduler in cache has the latest ResourceVersion.

**Investigation**

I looked at the code, and I think the problem is in workload_controller, that we don't update the workload kept in the cache:

https://github.com/kubernetes-sigs/kueue/blob/a5cfb137da2066e432036b1320f6100a0fafa9b8/pkg/controller/core/workload_controller.go#L966-L977

We should fire the case when "NodeToReplace" is changed.

## Timeline

- 2025-12-16T10:58:52Z · @mimowo labels: added `kind/bug`

### 2025-12-16T10:59:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3659954769)

cc @mbobrovskyi @sohankunkerkar @PBundyra @pajakd

### 2025-12-17T00:38:36Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3663059020)

/assign

- 2025-12-17T00:38:37Z · @k8s-ci-robot assigned @sohankunkerkar

### 2025-12-17T10:42:20Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3664755020)

/assign

- 2025-12-17T10:42:22Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-12-17T10:43:25Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3664758645)

@sohankunkerkar I asked @mbobrovskyi to work on this issue too, as this is important for us. Feel free to review / sync or share some code. Let us know where you are.

### 2025-12-17T11:52:09Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3664996923)

Probably https://github.com/kubernetes-sigs/kueue/pull/7933 should partially fix this issue. We are using EvictWithLooseOnApply and EvictWithRetryOnConflictForPatch.

### 2025-12-17T11:53:45Z · @mbobrovskyi commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3665002537)

> We should fire the case when "NodeToReplace" is changed.

Shouldn’t it be updated in the default case?

https://github.com/kubernetes-sigs/kueue/blob/a5cfb137da2066e432036b1320f6100a0fafa9b8/pkg/controller/core/workload_controller.go#L979-L985

### 2025-12-17T12:15:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3665082213)

Hm yeah it could help, I can probably cherrypick that. but it will not fix the issue for using Patch. Also, I'm not sure how easy it would be to cherrypick to 0.14

### 2025-12-17T16:12:41Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3666081197)

I dug into this issue. I think the second pass queue holds a copy of the workload when it's queued. If the workload gets updated again before the scheduler picks it up, that copy becomes stale.
PR #7933 added `EvictWithRetryOnConflictForPatch()` which should handle this, but the retry logic only kicks in when `WorkloadRequestUseMergePatch` is enabled (which is off by default). So when the feature is off, we fall through to the SSA patch path which ignores the retry option entirely.
I think we should add `|| opts.RetryOnConflictForPatch` [here](https://github.com/kubernetes-sigs/kueue/blob/main/pkg/workload/workload.go#L1044), which ensures the retry logic is used whenever `RetryOnConflictForPatch` is requested, regardless of the feature gate.

- 2025-12-18T07:29:41Z · @mbobrovskyi referenced in PR [#7933](https://github.com/kubernetes-sigs/kueue/pull/7933)

### 2025-12-18T07:38:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3668811174)

> PR https://github.com/kubernetes-sigs/kueue/pull/7933 added EvictWithRetryOnConflictForPatch() which should handle this, but the retry logic only kicks in when WorkloadRequestUseMergePatch is enabled (which is off by default). So when the feature is off, we fall through to the SSA patch path which ignores the retry option entirely.

Indeed, thank you @sohankunkerkar and @mbobrovskyi for exploring this. I have decided to go with the recommendation of using https://github.com/kubernetes-sigs/kueue/pull/7933 to solve this problem.

### 2025-12-18T08:03:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3668919326)

I think I have a likely scenario for the problem with stale second pass queue, consider this:
1. a node is unhealthy so the node_failure_controller added unhealthyNodes, and workload_controller added it to secondPassQueue
2. the node got healthy, and so node_failure_controller removed the node from unhealthy nodes
3. the stale entry stays in secondPassQueue, because the only scenario when we delete is [workload deletion](https://github.com/kubernetes-sigs/kueue/blob/00420464afed0ff31a39125e1a6cc51f38d33ae5/pkg/controller/core/workload_controller.go#L867) or workload [losing reservation](https://github.com/kubernetes-sigs/kueue/blob/00420464afed0ff31a39125e1a6cc51f38d33ae5/pkg/controller/core/workload_controller.go#L964). However, if the node became healthy we didn't lose reservation, so we still have the workload in the second pass queue. As a result scheduler keeps retrying to evict the workload.

### 2025-12-18T08:03:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3668921576)

cc @PBundyra @mbobrovskyi @pajakd @sohankunkerkar

### 2025-12-18T12:14:48Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670001938)

Makes sense! We should delete the workload from secondPassQueue if it's there and it doesn't have any unhealthy nodes in its status

### 2025-12-18T12:59:54Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670176588)

After looking into it I think we actually do delete the workload from the secondPassQueue here: https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/scheduler.go#L435

The workload no longer needs the second pass so it's skipped

### 2025-12-18T13:16:51Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670256377)

I have an alternative explanation of this stale resource version issue. I think we might be lacking update to `queues` in the default case of this switch

> > We should fire the case when "NodeToReplace" is changed.
> 
> Shouldn’t it be updated in the default case?
> 
> [kueue/pkg/controller/core/workload_controller.go](https://github.com/kubernetes-sigs/kueue/blob/a5cfb137da2066e432036b1320f6100a0fafa9b8/pkg/controller/core/workload_controller.go#L979-L985)
> 
> Lines 979 to 985 in [a5cfb13](/kubernetes-sigs/kueue/commit/a5cfb137da2066e432036b1320f6100a0fafa9b8)
> 
>  default: 
>  	// Workload update in the cache is handled here; however, some fields are immutable 
>  	// and are not supposed to actually change anything. 
>  	if err := r.cache.UpdateWorkload(log, e.ObjectOld, wlCopy); err != nil { 
>  		log.Error(err, "Updating workload in cache") 
>  	} 
>  }

We update only `cache`. A similar update to `queues` is done here:

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/controller/core/workload_controller.go#L918-L927

But the workload with an unhealthy node is admitted so it skips this logic branch

### 2025-12-18T13:19:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670265984)

Yeah, doing this in default case is one idea, but it seems better to me to generalize QueueSecondPassIfNeeded  to delete if no longer should be queued: https://github.com/kubernetes-sigs/kueue/blob/a5cfb137da2066e432036b1320f6100a0fafa9b8/pkg/controller/core/workload_controller.go#L986

### 2025-12-18T13:20:31Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670270165)

Well, maybe in this case it still needed to be queued, but the object has changed

### 2025-12-18T13:23:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670283352)

> Well, maybe in this case it still needed to be queued, but the object has changed

Yes, it is possible that it still needs to be queued, then we just update (this is what we already do). 

However, we can detect it no longer needs to be queued, and deleted. 

So we would rename if from `QueueSecondPassIfNeeded` to `UpdateSecondPassIfNeeded` (for example)

### 2025-12-18T13:24:30Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3670285310)

> I have an alternative explanation of this stale resource version issue. I think we might be lacking update to `queues` in the default case of this switch

Actually we might not be lacking this, we already do it in `QueueSecondPassIfNeeded`

### 2025-12-19T09:30:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3674280892)

I think cherrypicking https://github.com/kubernetes-sigs/kueue/pull/7933 will effectively solve the problem. 

Still, I think it would be good to follow up making sure QueueSecondPassIfNeeded removes if no longer needed. At this point this feels like a cleanup. So let me close this issue, and open follow up.

- 2025-12-19T09:30:09Z · @mimowo closed this (completed)
- 2025-12-19T09:34:38Z · @mimowo referenced in issue [#8357](https://github.com/kubernetes-sigs/kueue/issues/8357)

### 2025-12-19T09:34:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8258#issuecomment-3674295348)

Opened: https://github.com/kubernetes-sigs/kueue/issues/8357

- 2026-11-16T19:12:26Z · @anguszzzz referenced in issue [#18920](https://github.com/kubernetes-sigs/kueue/issues/18920)
