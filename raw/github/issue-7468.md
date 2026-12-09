---
kind: issue
number: 7468
title: "v1beta2: change .spec.flavorFungibility, .spec.preemption, .spec.preemption.borrowWithinCohort type from pointer to value"
url: "https://github.com/kubernetes-sigs/kueue/issues/7468"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-10-31T00:57:44Z
updated: 2025-10-31T07:28:30Z
closed: 2025-10-31T07:28:29Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: ["irvingmg", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #7468: v1beta2: change .spec.flavorFungibility, .spec.preemption, .spec.preemption.borrowWithinCohort type from pointer to value

## Description

**What would you like to be cleaned**:
As we discussed [here](https://github.com/kubernetes-sigs/kueue/issues/768#issuecomment-2056975821) we should change .spec.flavorFungibility, .spec.preemption, .spec.preemption.borrowWithinCohort type from pointer to value for ClusterQueueSpec.

**Why is this needed**:
To avoid using `// +kubebuilder:default={}`.

## Timeline

- 2025-10-31T00:57:45Z · @mbobrovskyi labels: added `kind/cleanup`

### 2025-10-31T00:57:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7468#issuecomment-3470882189)

/cc @IrvingMg @mimowo

### 2025-10-31T06:03:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7468#issuecomment-3471456248)

We are planning to keep those fields as pointers. Please see this one: https://docs.google.com/document/d/1VpSKMZP5cWXvr7NbVM2ay2HyQA6XeymwVGXxdqdhE6Q/edit?resourcekey=0-Eh7NXzwXtZnyAqKlOeTKmA&disco=AAABs86RKxc

### 2025-10-31T07:28:21Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7468#issuecomment-3471626088)

Ah, I see. Thank you!

### 2025-10-31T07:28:24Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7468#issuecomment-3471626238)

/close

- 2025-10-31T07:28:29Z · @k8s-ci-robot closed this (completed)
- 2025-10-31T07:28:30Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7468#issuecomment-3471626474)
