---
kind: issue
number: 2320
title: "[MultiKueue] When a JobSet is deleted on management cluster it takes up to 1min to delete from workers"
url: "https://github.com/kubernetes-sigs/kueue/issues/2320"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-05-29T15:32:33Z
updated: 2024-06-12T12:57:00Z
closed: 2024-06-04T11:30:37Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "tenzen-y", "trasc"]
mentioned: ["alculquicondor", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2347]
reactions: 0
comments: 12
---

# Issue #2320: [MultiKueue] When a JobSet is deleted on management cluster it takes up to 1min to delete from workers

## Description

**What happened**:

When running a MultiKueue environment you delete a JobSet on the manager it is not deleted instantly on the worker.
It takes up to 1min to delete the JobSet on worker by the garbage collector.

**What you expected to happen**:

When a user deleted the JobSet on manager it should be deleted instantaneously on a worker. 
Only if the delete request fails we fallback to the Garbage-collector mechanism

**How to reproduce it (as minimally and precisely as possible)**:

1. Setup a MultiKueue environment. Single worker is enough for reproduction.
2. Create a JobSet
3. Delete the jobset on the management cluster

**Issue**: the mirror JobSet remains running on the worker for a prolonged amount of time.

## Timeline

- 2024-05-29T15:32:34Z · @mimowo labels: added `kind/bug`

### 2024-05-29T15:32:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2137704446)

/cc @alculquicondor @trasc

### 2024-05-29T15:50:18Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2137741677)

This is not a bug it's a known limitation, the multikueue workload reconciler it's unable to know if a workload that is currently not found was the subject of delegation. 

Sure we can try to work around this (by using a finalizer, try to detect this in the Delete event predicate...).

/assign

- 2024-05-29T15:50:20Z · @k8s-ci-robot assigned @trasc

### 2024-05-29T15:53:53Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2137748978)

I didn't know this is known. 

I think this is certainly a bug-like behavior from the user perspective. If the improvement does not require API change I think we can categorize as a bugfix rather than new feature.

EDIT: I think one advantage of categorizing as a bug is that we could cherry-pick for 0.7.1 if the fix does not make for 0.7.0. We don't cherry-pick new features.

### 2024-05-29T16:29:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2137820778)

Maybe we can avoid the use of finalizers. 

I think based on the delete event we could enqueue cleanup of the worker clusters? So we would have a in-memory queue of workloads to clean. Sure, if the kueue controller is restarted it means fallback to the regular garbage-collector, but this is fine.

### 2024-05-29T16:32:22Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2137826183)

I'm thinking about a queue-based mechanism, something similar as we use in the Job controller to cleanup the orphan pods, [ref](https://github.com/kubernetes/kubernetes/blob/1cfaa95cab0f69ecc62ad9923eec2ba15f01fc2a/pkg/controller/job/job_controller.go#L115-L116).  

EDIT : I'm open to something more involving or simpler if we have other ideas.

- 2024-06-03T14:24:20Z · @trasc referenced in PR [#2347](https://github.com/kubernetes-sigs/kueue/pull/2347)

### 2024-06-03T14:29:31Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2145352113)

> EDIT: I think one advantage of categorizing as a bug is that we could cherry-pick for 0.7.1 if the fix does not make for 0.7.0. We don't cherry-pick new features.

I don't see any issues with backporting small features, we did it in the past (v0.6.3, v0.6.1).

- 2024-06-04T11:30:37Z · @k8s-ci-robot closed this (completed)

### 2024-06-04T11:40:15Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2147317323)

I was surprised by the delay, and I expect other users who are not intimately familiar with MultiKueue code to consider the delay as a bug,. AFAIK this isn't documented as known as a limitation, so not sure how users would know that.

Having said that I'm fine either way, I will leave the final tagging to @alculquicondor, who anyway updates tagging when preparing release notes.

- 2024-06-05T07:21:29Z · @trasc referenced in PR [#2355](https://github.com/kubernetes-sigs/kueue/pull/2355)

### 2024-06-12T12:19:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2162868384)

> I was surprised by the delay, and I expect other users who are not intimately familiar with MultiKueue code to consider the delay as a bug,. AFAIK this isn't documented as known as a limitation, so not sure how users would know that.
> 
> Having said that I'm fine either way, I will leave the final tagging to @alculquicondor, who anyway updates tagging when preparing release notes.

I wonder that mentioning this limitation in the troubleshooting guide would be worth it.

### 2024-06-12T12:49:58Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2162929274)

> I wonder that mentioning this limitation in the troubleshooting guide would be worth it.

I'm not sure, this is still an alpha feature, so probably some small issues are acceptable. We have also cherry-picked the fix on 0.7 branch

### 2024-06-12T12:52:37Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2162935919)

> > I wonder that mentioning this limitation in the troubleshooting guide would be worth it.
> 
> I'm not sure, this is still an alpha feature, so probably some small issues are acceptable. We have also cherry-picked the fix on 0.7 branch

I agree with you. It would be better to mention this limitation when the MultiKueue graduates to beta.

### 2024-06-12T12:54:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2162940518)

Yeah, but it is fixed already, so imo nothing to be mentioned.

### 2024-06-12T12:56:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2320#issuecomment-2162944976)

> Yeah, but it is fixed already, so imo nothing to be mentioned.

Oh, I didn't find that :) NVM
Thank you!
