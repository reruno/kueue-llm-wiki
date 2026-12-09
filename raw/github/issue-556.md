---
kind: issue
number: 556
title: "Introduce an annotation to ignore a job by Kueue for scheduling"
url: "https://github.com/kubernetes-sigs/kueue/issues/556"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-02-07T08:34:48Z
updated: 2023-02-14T17:09:44Z
closed: 2023-02-14T17:09:42Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo"]
participants: ["mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #556: Introduce an annotation to ignore a job by Kueue for scheduling

## Description

**What would you like to be added**:

An annotation to ignore a workload by Kueue for scheduling. 

**Why is this needed**:

This is needed for [MPI operator](https://github.com/kubeflow/mpi-operator/) to instruct Kueue to do not queue the Launcher Job separately from the main `MPIJob`. The annotation can be added when creating the Launcher `Job`: https://github.com/kubeflow/mpi-operator/blob/31d4575066770756cc8ca347cc6d5ba3113b1e02/pkg/controller/mpi_job_controller.go#L1382.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-07T08:34:48Z · @mimowo labels: added `kind/feature`
- 2023-02-08T11:58:40Z · @mimowo referenced in PR [#558](https://github.com/kubernetes-sigs/kueue/pull/558)

### 2023-02-14T17:05:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/556#issuecomment-1430085269)

/assign @mimowo

- 2023-02-14T17:05:56Z · @k8s-ci-robot assigned @mimowo

### 2023-02-14T17:09:39Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/556#issuecomment-1430091114)

/close
As https://github.com/kubernetes-sigs/kueue/pull/561 is merged now.

- 2023-02-14T17:09:42Z · @k8s-ci-robot closed this (completed)
- 2023-02-14T17:09:43Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/556#issuecomment-1430091211)
