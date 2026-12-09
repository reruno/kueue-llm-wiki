---
kind: issue
number: 603
title: "Swap Admitted condition value when setting .status.admission"
url: "https://github.com/kubernetes-sigs/kueue/issues/603"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-03-03T17:03:17Z
updated: 2023-04-04T17:05:44Z
closed: 2023-04-04T17:05:44Z
labels: ["kind/feature"]
milestone: null
assignees: ["mcariatm"]
participants: ["alculquicondor", "mcariatm", "mwielgus"]
mentioned: ["mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: [654]
reactions: 0
comments: 4
---

# Issue #603: Swap Admitted condition value when setting .status.admission

## Description

**What would you like to be added**:

Set the Admitted condition value in the same API call that sets `.status.admission`.

Currently the admitted condition is set by the workload controller.

- Admission:
    - https://github.com/kubernetes-sigs/kueue/blob/d5075a345fe0e233c07db4765ea9823c33b4d8e9/pkg/scheduler/scheduler.go#L279
- Eviction:
    - https://github.com/kubernetes-sigs/kueue/blob/d5075a345fe0e233c07db4765ea9823c33b4d8e9/pkg/scheduler/preemption/preemption.go#L131
    - https://github.com/kubernetes-sigs/kueue/blob/d5075a345fe0e233c07db4765ea9823c33b4d8e9/pkg/controller/core/workload_controller.go#L185
- Resetting conditions:
    -  https://github.com/kubernetes-sigs/kueue/blob/d5075a345fe0e233c07db4765ea9823c33b4d8e9/pkg/controller/core/workload_controller.go#L159-L160
    - https://github.com/kubernetes-sigs/kueue/blob/d5075a345fe0e233c07db4765ea9823c33b4d8e9/pkg/controller/core/workload_controller.go#L167

**Why is this needed**:

To reduce complexity in the Workload controller and reduce API usage.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-03T17:03:17Z · @alculquicondor labels: added `kind/feature`
- 2023-03-03T17:05:43Z · @alculquicondor referenced in PR [#604](https://github.com/kubernetes-sigs/kueue/pull/604)

### 2023-03-03T18:07:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/603#issuecomment-1453906179)

Applies to the MPIJob controller as well

### 2023-03-07T16:29:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/603#issuecomment-1458464098)

/assign @mwielgus

- 2023-03-07T16:29:18Z · @k8s-ci-robot assigned @mwielgus
- 2023-03-09T19:32:38Z · @alculquicondor referenced in PR [#615](https://github.com/kubernetes-sigs/kueue/pull/615)
- 2023-03-13T19:41:57Z · @alculquicondor referenced in PR [#628](https://github.com/kubernetes-sigs/kueue/pull/628)

### 2023-03-14T10:19:20Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/603#issuecomment-1467810825)

/assign

- 2023-03-14T10:19:21Z · @k8s-ci-robot assigned @mcariatm

### 2023-03-14T13:34:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/603#issuecomment-1468115624)

/unassign @mwielgus

- 2023-03-14T13:34:44Z · @k8s-ci-robot unassigned @mwielgus
- 2023-03-20T13:20:42Z · @mcariatm referenced in PR [#654](https://github.com/kubernetes-sigs/kueue/pull/654)
- 2023-04-04T17:05:44Z · @k8s-ci-robot closed this (completed)
