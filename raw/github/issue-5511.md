---
kind: issue
number: 5511
title: "Deleted workload entry outlives cq in scheduler cache"
url: "https://github.com/kubernetes-sigs/kueue/issues/5511"
state: closed
state_reason: completed
author: mszadkow
author_association: MEMBER
created: 2025-06-05T06:28:12Z
updated: 2025-06-10T12:32:26Z
closed: 2025-06-10T12:32:26Z
labels: ["kind/bug"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "mszadkow"]
mentioned: ["gabesaba", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5587]
reactions: 1
comments: 7
---

# Issue #5511: Deleted workload entry outlives cq in scheduler cache

## Description

As we see in this [log](https://storage.googleapis.com/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5461/pull-kueue-test-integration-baseline-main/1930264942032719872/build-log.txt) and many examples in the #5395.

Workload `wl1` entry from test `Nodes are created before test with the hostname being the lowest level  should evict workload when multiple assigned nodes fail` outlives the test in the scheduler's cache.
That's because it was re-queued for second pass.
Thus it is still visible in test `Preemption is enabled within ClusterQueue  should preempt the low and mid priority workloads to fit the high-priority workload` in result it is considered as possible preemption for `wl2` causing preemption failure
```
  2025-06-04T14:11:53.966698632Z	ERROR	scheduler	scheduler/scheduler.go:271	Failed to preempt workloads	{"schedulingCycle": 167, "workload": {"name":"wl2","namespace":"tas-rjx27"}, "clusterQueue": {"name":"cluster-queue"}, "error": "workloads.kueue.x-k8s.io \"wl1\" not found"}
```
and blocking `wl2` from being admitted.

**What you expected to happen**:
Delete workloads don't get scheduled for second pass, if they do scheduler do not nominates them for preemption.

**How to reproduce it (as minimally and precisely as possible)**:
Here is the reproduction [PR](https://github.com/kubernetes-sigs/kueue/pull/5513)

## Timeline

- 2025-06-05T06:28:14Z · @mszadkow labels: added `kind/bug`
- 2025-06-05T06:28:38Z · @mszadkow referenced in PR [#5461](https://github.com/kubernetes-sigs/kueue/pull/5461)

### 2025-06-05T06:38:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2942948916)

/assign 
tentatively, I hope to have time this week, at least to investigate and propose how to fix

- 2025-06-05T06:38:13Z · @k8s-ci-robot assigned @mimowo

### 2025-06-05T06:40:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2942952380)

@mszadkow could you leave a reference to the repro test that you created? Maybe even leave it as a gist, or reference to your branch.

### 2025-06-05T08:21:33Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2943216577)

> [@mszadkow](https://github.com/mszadkow) could you leave a reference to the repro test that you created? Maybe even leave it as a gist, or reference to your branch.

Added to the issue description

### 2025-06-05T08:53:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2943315065)

thx

- 2025-06-09T08:03:57Z · @mimowo referenced in issue [#5559](https://github.com/kubernetes-sigs/kueue/issues/5559)
- 2025-06-09T08:04:58Z · @mimowo referenced in issue [#5558](https://github.com/kubernetes-sigs/kueue/issues/5558)

### 2025-06-09T08:11:11Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2955024222)

Ok, I have analyzed the issue and I think I understand it. I will describe soonish, and I'm creating follow up issues which I discovered on the way, and which made the investigation harder than it should be, for now: https://github.com/kubernetes-sigs/kueue/issues/5559 and https://github.com/kubernetes-sigs/kueue/issues/5558

- 2025-06-09T08:42:39Z · @mimowo referenced in issue [#5560](https://github.com/kubernetes-sigs/kueue/issues/5560)
- 2025-06-09T09:12:21Z · @mimowo referenced in issue [#5561](https://github.com/kubernetes-sigs/kueue/issues/5561)

### 2025-06-09T09:22:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2955196975)

Other issues which interfere with this bug and make it more difficult:
- we trigger second pass for Evicted or Finished workloads https://github.com/kubernetes-sigs/kueue/issues/5561 (not source of the issue, but making it harder to reason about). The flake still sometimes surfaces
- we use two step eviction https://github.com/kubernetes-sigs/kueue/issues/5560 (not source of the issue, but makes it harder to reason about). The flake would not surface if we did that.
- when  Kueue scheduler fails to preempt (due to the target workload removed) gives up and not retries (I will open soon, still playing to better understand the circumstances around the code [here](https://github.com/kubernetes-sigs/kueue/blob/2b0c22bdeb9ea3d46842820f0d7b46be412a576e/pkg/scheduler/scheduler.go#L266-L274)) cc @gabesaba 
- When forgetWorkload happens in the 1s delay [here](https://github.com/kubernetes-sigs/kueue/blob/2b0c22bdeb9ea3d46842820f0d7b46be412a576e/pkg/queue/manager.go#L793C21-L793C31), then the second pass is rescheduled still (main issue)

- 2025-06-09T13:33:09Z · @mimowo referenced in PR [#5585](https://github.com/kubernetes-sigs/kueue/pull/5585)
- 2025-06-09T14:28:13Z · @mimowo referenced in PR [#5587](https://github.com/kubernetes-sigs/kueue/pull/5587)
- 2025-06-09T15:13:59Z · @mimowo referenced in issue [#5590](https://github.com/kubernetes-sigs/kueue/issues/5590)

### 2025-06-09T15:14:27Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5511#issuecomment-2956098423)

> * when  Kueue scheduler fails to preempt (due to the target workload removed) gives up and not retries (I will open soon, still playing to better understand the circumstances around the code [here](https://github.com/kubernetes-sigs/kueue/blob/2b0c22bdeb9ea3d46842820f0d7b46be412a576e/pkg/scheduler/scheduler.go#L266-L274)) cc [@gabesaba](https://github.com/gabesaba)

Here is the issue: https://github.com/kubernetes-sigs/kueue/issues/5590 along with the repro PR https://github.com/kubernetes-sigs/kueue/pull/5589

- 2025-06-09T15:36:49Z · @mimowo referenced in PR [#5589](https://github.com/kubernetes-sigs/kueue/pull/5589)
- 2025-06-10T12:32:26Z · @k8s-ci-robot closed this (completed)
