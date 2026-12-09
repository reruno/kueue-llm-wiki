---
kind: issue
number: 5004
title: "Update Workload priority based on update of the `kueue.x-k8s.io/priority-class` label"
url: "https://github.com/kubernetes-sigs/kueue/issues/5004"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-04-16T12:09:48Z
updated: 2025-05-13T08:31:19Z
closed: 2025-05-13T08:31:19Z
labels: ["kind/feature"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "PBundyra", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5197]
reactions: 2
comments: 4
---

# Issue #5004: Update Workload priority based on update of the `kueue.x-k8s.io/priority-class` label

## Description

**What would you like to be added**:
Adjust Workload's priority when the owner (e.g. batch Job) updates `kueue.x-k8s.io/priority-class` label

**Why is this needed**:
Currently we allow users to mutate Workload's priority directly, but ideally we would like to hide Workload's object from the users and allow them to interact only with job objects.

If a user wants to increase priority of a Workload so it's get admitted quicker, they should have ability to change the value of the `kueue.x-k8s.io/priority-class` label in the job object, which then will be taken into account, and reflected in update Workload's `.spec.priority'

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Logic changes
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-16T12:09:48Z · @PBundyra labels: added `kind/feature`

### 2025-04-16T12:09:55Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5004#issuecomment-2809383363)

cc @mimowo

### 2025-04-16T14:57:08Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5004#issuecomment-2809858807)

Isn't `kueue.x-k8s.io/priority-class` label in Job already mutable?

> This label is always mutable because it might be useful for the preemption.

https://github.com/kubernetes-sigs/kueue/tree/main/keps/973-workload-priority#how-to-use-workloadpriorityclass-on-job

### 2025-04-17T08:15:01Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5004#issuecomment-2812139331)

> Isn't `kueue.x-k8s.io/priority-class` label in Job already mutable?
> 
> > This label is always mutable because it might be useful for the preemption.
> 
> https://github.com/kubernetes-sigs/kueue/tree/main/keps/973-workload-priority#how-to-use-workloadpriorityclass-on-job

It is, but changes in the label aren't reflected in Workload's `.spec.priority`

### 2025-04-24T10:21:58Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5004#issuecomment-2827100141)

/assign

- 2025-04-24T10:22:00Z · @k8s-ci-robot assigned @IrvingMg
- 2025-05-08T08:45:29Z · @IrvingMg referenced in PR [#5197](https://github.com/kubernetes-sigs/kueue/pull/5197)
- 2025-05-08T19:53:21Z · @IrvingMg referenced in issue [#5148](https://github.com/kubernetes-sigs/kueue/issues/5148)
- 2025-05-13T08:31:19Z · @k8s-ci-robot closed this (completed)
- 2025-05-16T03:03:29Z · @tenzen-y referenced in PR [#5264](https://github.com/kubernetes-sigs/kueue/pull/5264)
