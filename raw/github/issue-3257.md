---
kind: issue
number: 3257
title: "Support MPIJob managedBy feature for the MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/3257"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-10-17T14:15:31Z
updated: 2024-10-29T10:56:04Z
closed: 2024-10-29T10:56:01Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mszadkow", "tenzen-y"]
mentioned: ["mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3289]
reactions: 0
comments: 7
---

# Issue #3257: Support MPIJob managedBy feature for the MultiKueue

## Description

**What would you like to be added**:
If we want to use the current MPIJob MultiKueue feature, we need to uninstall the mpi-operator from the management cluster.
But, since the [mpi-operator v0.6.0](https://github.com/kubeflow/mpi-operator/releases/tag/v0.6.0), we started to support the managedBy feature similar to the batch/v1 Job.

Hence, we want to support it by implementing in the following:

1. Implement the `IsJobManagedByKueue`: https://github.com/kubernetes-sigs/kueue/blob/4199c9dd9ce89636eb4e72f5cebb3c9adfba3f0c/pkg/controller/jobs/mpijob/mpijob_multikueue_adapter.go#L89-L91
2. Implement the defaulting webhoooks similar to [Job](https://github.com/kubernetes-sigs/kueue/blob/4199c9dd9ce89636eb4e72f5cebb3c9adfba3f0c/pkg/controller/jobs/job/job_webhook.go#L84-L102) and [JobSet](https://github.com/kubernetes-sigs/kueue/blob/4199c9dd9ce89636eb4e72f5cebb3c9adfba3f0c/pkg/controller/jobs/jobset/jobset_webhook.go#L72-L91): 

And other needed implementations to support it if it exists.

**Why is this needed**:
The MPIJob with managed feature allows us to install the mpi-operator to management and worker clusters so that we can easily introduce multi-cluster MPIJob dispatching and give the possibility of running the MPIJob in the management cluster as well.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-10-17T14:15:31Z · @tenzen-y labels: added `kind/feature`

### 2024-10-17T14:15:54Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2419677918)

cc: @mimowo @mszadkow

- 2024-10-17T14:18:17Z · @tenzen-y referenced in issue [#3192](https://github.com/kubernetes-sigs/kueue/issues/3192)

### 2024-10-17T14:21:24Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2419693858)

/assign

- 2024-10-17T14:21:27Z · @k8s-ci-robot assigned @mszadkow
- 2024-10-17T21:12:31Z · @tenzen-y changed the title from "Suuport MPIJob managedBy feature for the MultiKueue"

### 2024-10-21T10:25:28Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2426262671)

https://github.com/kubernetes-sigs/kueue/pull/3274

- 2024-10-23T06:50:12Z · @mszadkow referenced in PR [#3289](https://github.com/kubernetes-sigs/kueue/pull/3289)
- 2024-10-24T21:00:53Z · @k8s-ci-robot closed this (completed)

### 2024-10-24T21:03:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2436334135)

/reopen 
For documentation.

- 2024-10-24T21:03:38Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2436334282)
- 2024-10-24T21:03:38Z · @k8s-ci-robot reopened this

### 2024-10-29T10:55:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2443889117)

Closed by https://github.com/kubernetes-sigs/kueue/pull/3316
/close

- 2024-10-29T10:56:01Z · @k8s-ci-robot closed this (completed)
- 2024-10-29T10:56:02Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3257#issuecomment-2443889321)
