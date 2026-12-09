---
kind: issue
number: 6489
title: "Stopgap to prevent a CQ from being blocked by head - Implement timeout"
url: "https://github.com/kubernetes-sigs/kueue/issues/6489"
state: closed
state_reason: completed
author: amy
author_association: MEMBER
created: 2025-08-06T21:04:16Z
updated: 2025-09-23T21:31:31Z
closed: 2025-09-23T21:31:30Z
labels: ["kind/feature"]
milestone: null
assignees: ["amy"]
participants: ["amy", "mimowo", "mwysokin", "rphillips"]
mentioned: ["amy", "rphillips"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 7
---

# Issue #6489: Stopgap to prevent a CQ from being blocked by head - Implement timeout

## Description

**What would you like to be added**:
Because CQ heads are blocking, pending preemption of the preemption target, we have this scenario in production:

- We have a pod stuck in terminating. This blocks its own CQ for hours.
- let's implement a timeout where if the pod has been stuck in terminating beyond a specific duration, we remove it from being considered as a preemption target

**Why is this needed**:
We need a way for a CQ to progress past the CQ head and not hold back the entire queue.

Note: This does NOT solve that CQ admission is incredibly slow if every reclamation needs to involve a preemption.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-08-06T21:04:18Z · @amy labels: added `kind/feature`
- 2025-08-06T21:04:44Z · @amy referenced in issue [#6143](https://github.com/kubernetes-sigs/kueue/issues/6143)
- 2025-08-06T21:07:03Z · @amy referenced in issue [#6490](https://github.com/kubernetes-sigs/kueue/issues/6490)

### 2025-08-06T21:49:24Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3161734017)

/assign

- 2025-08-06T21:49:25Z · @k8s-ci-robot assigned @amy
- 2025-08-08T11:20:58Z · @amy referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)

### 2025-08-08T11:29:16Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3167556005)

I think this deserves a KEP, because:
- the new timeout likely requires API configuration
- it is not clear for me atm how to measure it
- maybe instead of a Pod we could consider Workload as the unit of preemption for which we measure the timeout. Then, maybe this is equivalent with waiting for `Eviction=True` until `QuotaReserved=False || Deactivated || Finished`.

### 2025-08-12T20:30:54Z · @rphillips commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3180931252)

Perhaps consider using the pod's terminatonGracePeriodSeconds timeout + some fudge factor. Kueue might not need an API change.

### 2025-08-12T20:37:13Z · @amy commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3180949634)

@rphillips what is fudge factor?

And this is specific to when we do use terminationGracePeriodSeconds timeout + prestop lifecycle hooks on pods + pod workload type. You can see the full context here (context is long so feel free to ask any clarifying questions, ended up splitting 6143 into 6143 + 2 other issues): https://github.com/kubernetes-sigs/kueue/issues/6143

TLDR; this problem would be solved if we used Job workload type. But we can't. Kueue will block on preemption until the workload is preempted. And in this case, if you have zombie pods, the workload never gets preempted blocking the entire cq queue.

### 2025-09-23T14:42:41Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3324333012)

@amy Has this issue been resolved with https://github.com/kubernetes-sigs/kueue/pull/6872? Or is there more to it?

### 2025-09-23T21:31:25Z · @amy commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3325621193)

yup! Its resolved. Closing!

/close

- 2025-09-23T21:31:30Z · @k8s-ci-robot closed this (completed)
- 2025-09-23T21:31:31Z · @k8s-ci-robot (bot): @amy: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6489#issuecomment-3325621385)
- 2026-07-28T00:20:51Z · @amy referenced in PR [#13556](https://github.com/kubernetes-sigs/kueue/pull/13556)
