---
kind: issue
number: 2237
title: "support deployment object"
url: "https://github.com/kubernetes-sigs/kueue/issues/2237"
state: closed
state_reason: completed
author: inforly
author_association: NONE
created: 2024-05-20T12:49:15Z
updated: 2024-06-25T21:00:29Z
closed: 2024-06-25T21:00:28Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["alculquicondor", "inforly"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2237: support deployment object

## Description

**What would you like to be added**:
Can Kueue add the support to K8s deployment object, so that the online services (deployments) can work together with the offline jobs together under one namespace. 

**Why is this needed**:
Usually, one namespace has both online services and offline jobs running, so needs a unified queue system to manage the resource and the scheduling, then the features like deployment autoscaling/preemption can be implemented based on this, without blocking by the resource quota (admission controller).

**Completion requirements**:

This enhancement requires the following artifacts:

- [*] Design doc
- [*] API change
- [*] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-05-20T12:49:15Z · @inforly labels: added `kind/feature`

### 2024-05-22T14:31:33Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2237#issuecomment-2124955482)

Can you clarify what your expectations are in terms of atomicity?

Should all pods of the Deployment be admitted at the same time? If not, the pod integration might be a good way to Kueue support services today.

Also see #635

### 2024-06-25T21:00:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2237#issuecomment-2189961908)

/close
Duplicate of #867

- 2024-06-25T21:00:28Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2237#issuecomment-2189962010)
- 2024-06-25T21:00:28Z · @k8s-ci-robot closed this (completed)
