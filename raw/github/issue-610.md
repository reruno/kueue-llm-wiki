---
kind: issue
number: 610
title: "WaitForPodsReady: a mode where jobs don't block the queue head"
url: "https://github.com/kubernetes-sigs/kueue/issues/610"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2023-03-06T20:48:55Z
updated: 2023-05-16T19:01:39Z
closed: 2023-05-16T19:01:38Z
labels: ["kind/feature"]
milestone: null
assignees: ["KunWuLuan"]
participants: ["ahg-g", "alculquicondor", "KunWuLuan", "trasc"]
mentioned: ["ahg-g", "alculquicondor", "kunwuluan", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #610: WaitForPodsReady: a mode where jobs don't block the queue head

## Description

**What would you like to be added**:
A mode of operation for WaitForPodsReady where jobs don't block the head of the queue, but still get suspended if they aren't ready after a while.

**Why is this needed**:
Blocking the queue until a Job is ready guarantees all-or-nothing scheduling, but it is slow at scale. Consider the case where a large number of jobs are awaiting to be scheduled and suddenly lots of resources become available (e.g., a large job finishes, releasing significant amount of resources).

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-06T20:48:55Z · @ahg-g labels: added `kind/feature`
- 2023-03-15T15:59:24Z · @alculquicondor referenced in issue [#636](https://github.com/kubernetes-sigs/kueue/issues/636)

### 2023-04-12T18:52:20Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1505767779)

We probably would start optimistically admitting every workload and then setting some kind of backoff when resources are unavailable.

Should the backoff be per flavor?

Note: not expecting an answer... just dumping my current open questions :)

### 2023-04-18T07:28:55Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1512588976)

Hi, I think we can do two more things to help solve the problem:
1. continue admitting more workloads until there is no more resources in cohort
2. requeue the current workload if it wait too long for pods ready

How do you think? @alculquicondor @ahg-g

### 2023-04-18T07:37:03Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1512599474)

/assign

- 2023-04-18T07:37:04Z · @k8s-ci-robot assigned @KunWuLuan

### 2023-04-19T14:26:48Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1514837287)

Hi @KunWuLuan,

> 2\. requeue the current workload if it wait too long for pods ready

is done in #599 / #689 .

I think, what we need to, is to investigate the effect of dropping the `s.cache.WaitForPodsReady(ctx) ` in 
https://github.com/kubernetes-sigs/kueue/blob/9ca57c86cf06c11a94a2d5b7badf60233a51a2f2/pkg/scheduler/scheduler.go#L179-L189 

and continue from there.

### 2023-04-20T01:45:57Z · @KunWuLuan commented · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1515595978)

Hi, @trasc  I think you are right. 💯 

Moreover, maybe we can add a switch to let user choose whether to block the admission while still waiting for pods ready.
If false, we just skip all these checking in 
https://github.com/kubernetes-sigs/kueue/blob/9ca57c86cf06c11a94a2d5b7badf60233a51a2f2/pkg/scheduler/scheduler.go#L178-L189
. Then the other jobs can continue being admitted until resources are exhausted. WDYT?

@alculquicondor If you have time, you can also participate in the discussion, which will be of great help. Thank you very much. 😆 👍

- 2023-04-20T02:22:50Z · @KunWuLuan referenced in PR [#708](https://github.com/kubernetes-sigs/kueue/pull/708)

### 2023-04-20T14:48:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1516464334)

@KunWuLuan thanks for your feedback. I'm currently with limited availability as I'm attending kubecon. I'll get back to this thread next week.
If you have some time, feel free to review the open PRs listed above.

But in general, this feature should be optional.

- 2023-04-27T12:18:18Z · @alculquicondor referenced in PR [#689](https://github.com/kubernetes-sigs/kueue/pull/689)

### 2023-05-16T19:01:34Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1550203715)

/close
Fixed in #708

- 2023-05-16T19:01:38Z · @k8s-ci-robot closed this (completed)
- 2023-05-16T19:01:39Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/610#issuecomment-1550203806)
