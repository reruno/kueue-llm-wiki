---
kind: issue
number: 467
title: "Handle changing Job parallelism"
url: "https://github.com/kubernetes-sigs/kueue/issues/467"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-12-09T15:59:20Z
updated: 2023-01-04T16:17:12Z
closed: 2023-01-04T16:17:11Z
labels: ["kind/feature"]
milestone: null
assignees: ["mwielgus"]
participants: ["ahg-g", "alculquicondor", "mwielgus"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #467: Handle changing Job parallelism

## Description

**What would you like to be added**:

Handle the change in parallelism. Before admission, this is simple: we need to update the workload.

What if the workload is already admitted? If there is enough quota, we could directly update the workload, even though that might violate FIFO semantics. Perhaps we will need to use scheduling gates to hold pods. 

**Why is this needed**:

Parallelism is a mutable field. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-12-09T15:59:20Z · @alculquicondor labels: added `kind/feature`
- 2022-12-09T16:12:51Z · @alculquicondor referenced in PR [#460](https://github.com/kubernetes-sigs/kueue/pull/460)

### 2022-12-14T15:52:59Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1351677309)

We could have a short term solution: handle scale down properly and disallow scale up via webhook.

### 2022-12-15T15:30:06Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1353272251)

Note that in the job controller, if parallelism changes, the job gets suspended and the workload object gets deleted, and so forcing re-queueing the job.

https://github.com/kubernetes-sigs/kueue/blob/705915169f5045c91e033acc1fa59af77bec4e72/pkg/controller/workload/job/job_controller.go#L523

### 2023-01-04T13:42:56Z · @mwielgus commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1370945340)

/assign @mwielgus

- 2023-01-04T13:42:57Z · @k8s-ci-robot assigned @mwielgus

### 2023-01-04T15:36:25Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1371083309)

This is already handled, what else do we want to do with this one?

### 2023-01-04T15:45:27Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1371094267)

I think we want to think of this in the context of https://github.com/kubernetes-sigs/kueue/issues/77, not as a separate issue.

### 2023-01-04T16:16:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1371133571)

I had an offline discussion with @mwielgus and we agreed that it's probably not worth doing anything in this space until scheduling readiness gates are GA.

So yes, closing in favor of #77.

### 2023-01-04T16:17:06Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1371133995)

/close

- 2023-01-04T16:17:11Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/467#issuecomment-1371134106)
- 2023-01-04T16:17:11Z · @k8s-ci-robot closed this (completed)
- 2023-03-22T17:23:49Z · @alculquicondor referenced in issue [#658](https://github.com/kubernetes-sigs/kueue/issues/658)
