---
kind: issue
number: 5176
title: "Support option to preempt admitted workload that exceed quota"
url: "https://github.com/kubernetes-sigs/kueue/issues/5176"
state: closed
state_reason: completed
author: "ACW101"
author_association: NONE
created: 2025-05-06T16:45:22Z
updated: 2025-05-07T22:08:16Z
closed: 2025-05-07T17:59:40Z
labels: ["kind/support"]
milestone: null
assignees: []
participants: ["ACW101", "tenzen-y"]
mentioned: ["acw101", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #5176: Support option to preempt admitted workload that exceed quota

## Description

**What would you like to be added**:
When cluster queue quota is adjusted down, the already admitted job/pod will stay admitted and possibly resulted in negative quota. This is less of an issue for a job that eventually runs to completion but for deployment pod that runs indefinitely it will be stuck at negative quota. I am able to fix this by manually deleting the extra pods that don't fit in current quota, but it would be nice to have kueue do this automatically.

**Why is this needed**:
To give a more concrete use case where this is useful, I have a MultiKueue setup with clusters spread across different cloud regions. Since a region may be out of compute resource at any point in time, we need to handle these stockout events by moving pods from one region to the other. Due to the issue above, this will involve changing the quota AND manually delete the UNSCHEDUABLE pods with by hand or with a script. With this option added, the latter will be eliminated.

**Completion requirements**:
Support an option to enable preemption on already admitted pod when quota changes resulted in negative quota. 

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-05-06T16:45:24Z · @ACW101 labels: added `kind/feature`

### 2025-05-07T15:36:28Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5176#issuecomment-2859079130)

@ACW101 Did you evaluate CQ stop policy?
https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#stoppolicy

### 2025-05-07T17:59:40Z · @ACW101 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5176#issuecomment-2859679567)

@tenzen-y Thank you for pointing out CQ stop policy. That indeed works perfectly. I'll close the issue since it's already implemented.

- 2025-05-07T17:59:40Z · @ACW101 closed this (completed)

### 2025-05-07T22:08:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5176#issuecomment-2860521507)

/remove-kind feature
/kind support

- 2025-05-07T22:08:15Z · @k8s-ci-robot labels: added `kind/support`; removed `kind/feature`
