---
kind: issue
number: 1762
title: "Cleanup Failed pods once replacement Pods are present"
url: "https://github.com/kubernetes-sigs/kueue/issues/1762"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-02-21T21:08:12Z
updated: 2024-03-04T20:30:54Z
closed: 2024-03-04T20:30:54Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "kannon92", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [1766]
reactions: 0
comments: 3
---

# Issue #1762: Cleanup Failed pods once replacement Pods are present

## Description

**What would you like to be added**:

Cleanup Failed pods once there is a level of confidence that replacement Pods exist and the Workload object wouldn't be garbage collected.

We need to be mindful of possible race conditions that could end up finalizing all Pods too early. Integration and E2E tests are a must. 

**Why is this needed**:

Keeping the terminated pods was a conscious design decision for pod groups for a first implementation https://github.com/kubernetes-sigs/kueue/tree/main/keps/976-plain-pods

However, in a busy system where lots of preemptions could happen, the unfinalized pods could cause unnecessary load in the etcd+apiserver.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc: Update KEP with the proposed design
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-02-21T21:08:12Z · @alculquicondor labels: added `kind/feature`

### 2024-02-22T15:20:29Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1762#issuecomment-1959673574)

/assign

- 2024-02-22T15:20:31Z · @k8s-ci-robot assigned @trasc

### 2024-02-22T15:56:51Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1762#issuecomment-1959748613)

A relevant upstream issue that could be a good long term solution: https://github.com/kubernetes/kubernetes/issues/122187

Not sure if its that related as this would probably not know about replacement pods being present.

### 2024-02-22T16:44:04Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1762#issuecomment-1959843759)

Not related. Whatever k/k does, it shouldn't get in the way of finalizers, which we are using here.

- 2024-02-23T15:26:33Z · @trasc referenced in PR [#1766](https://github.com/kubernetes-sigs/kueue/pull/1766)
- 2024-03-04T20:30:54Z · @k8s-ci-robot closed this (completed)
