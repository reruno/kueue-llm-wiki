---
kind: issue
number: 2552
title: "Support Kubeflow Jobs in MultiKueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/2552"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-07-08T15:06:31Z
updated: 2025-02-14T10:04:23Z
closed: 2025-02-14T10:04:23Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["alculquicondor", "kannon92", "mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mimowo", "mszadkow", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2880, 4254]
reactions: 0
comments: 18
---

# Issue #2552: Support Kubeflow Jobs in MultiKueue

## Description

**What would you like to be added**:

Support for Kubeflow Jobs in MultiKueue, in particular, for TFJob and PyTorchJob.
Ideally, the implementation should be mostly common among all job types.

Kubeflow Job doesn't have support for managedBy, so, for now, we can only support the scenario where the manager cluster doesn't have the controller installed.

**Why is this needed**:

To continue the incremental improvement of MK and satisfy the needs of early adopters.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-07-08T15:06:31Z · @alculquicondor labels: added `kind/feature`

### 2024-07-08T15:07:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2214386705)

/assign @mszadkow

- 2024-07-08T15:07:12Z · @k8s-ci-robot assigned @mszadkow

### 2024-07-15T12:33:49Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2228400016)

The hope is to implement a new version of Trainingoperator called TrainJob that would use JobSet as the base.

I think if rhat is done then one could use the ManagedField in JobSet for this.

### 2024-07-15T15:24:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2228772028)

Right, but we have users requesting this feature today.

### 2024-07-15T15:45:29Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2228818608)

Should there be some work done to add managedField to the KubeFlow API? Or are we trying to avoid that to satisfy a solution that bypasses KubeFlow releases?

### 2024-07-15T17:00:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2228980585)

We don't need it in the current version of MultiKueue. We can just recommend users not to install the operator in the dispatcher cluster.

- 2024-07-16T13:27:21Z · @mszadkow referenced in PR [#2626](https://github.com/kubernetes-sigs/kueue/pull/2626)
- 2024-07-31T15:53:20Z · @mszadkow referenced in PR [#2735](https://github.com/kubernetes-sigs/kueue/pull/2735)
- 2024-08-01T12:00:43Z · @mszadkow referenced in PR [#2744](https://github.com/kubernetes-sigs/kueue/pull/2744)
- 2024-08-01T14:37:16Z · @mszadkow referenced in PR [#2746](https://github.com/kubernetes-sigs/kueue/pull/2746)
- 2024-08-05T08:09:43Z · @mimowo referenced in kubeflow/mpi-operator issue [#646](https://github.com/kubeflow/mpi-operator/issues/646)
- 2024-08-05T08:10:24Z · @mimowo referenced in kubeflow/trainer issue [#2193](https://github.com/kubeflow/trainer/issues/2193)
- 2024-08-07T15:27:10Z · @mszadkow referenced in PR [#2795](https://github.com/kubernetes-sigs/kueue/pull/2795)
- 2024-08-21T08:30:10Z · @mszadkow referenced in PR [#2869](https://github.com/kubernetes-sigs/kueue/pull/2869)
- 2024-08-23T11:34:50Z · @mszadkow referenced in PR [#2880](https://github.com/kubernetes-sigs/kueue/pull/2880)
- 2024-09-12T02:03:14Z · @k8s-ci-robot closed this (completed)

### 2024-09-12T07:06:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2345435267)

/reopen
Let's close it when the ongoing effort of supporting `managedBy` is complete for the `training-operator` and MPIJob.

- 2024-09-12T07:06:07Z · @k8s-ci-robot reopened this
- 2024-09-12T07:06:08Z · @k8s-ci-robot (bot): @mimowo: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2345435386)

### 2024-09-18T18:15:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2359121789)

FYI: https://github.com/kubeflow/training-operator/pull/2203 was merged right now.
We will include the feature in the next training-operator minor release.

RC.0 with the managedBy feature will be released on January 20th, 2025.

- 2024-12-17T19:13:51Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2549394743)
- 2024-12-17T19:13:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-12-18T07:33:47Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2550565485)

/remove-lifecycle stale

- 2024-12-18T07:33:50Z · @k8s-ci-robot labels: removed `lifecycle/stale`

### 2024-12-18T07:34:38Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2550566756)

> RC.0 with the managedBy feature will be released on January 20th, 2025.

@tenzen-y does the plan for Jan 20th still holds?

cc @mszadkow

### 2024-12-18T15:10:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2551575655)

> /reopen Let's close it when the ongoing effort of supporting `managedBy` is complete for the `training-operator` and MPIJob.

We plan to release the final Kubeflow v1 API release within this year.

### 2025-01-23T10:44:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2609472952)

FYI we already have the training-operator rc1 with the managedBy field: https://github.com/kubeflow/training-operator/releases/tag/v1.9.0-rc.0. 

So, we can prepare the PR for the integration already. Depending on the timeline of the full release we can either merge the support using rc1 or wait for the full release, but starting the work early and discovering potential roadblocks would be great.

cc @mszadkow

- 2025-01-23T11:34:27Z · @mimowo referenced in kubeflow/website PR [#3956](https://github.com/kubeflow/website/pull/3956)

### 2025-01-27T09:06:27Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2615191821)

> FYI we already have the training-operator rc1 with the managedBy field: https://github.com/kubeflow/training-operator/releases/tag/v1.9.0-rc.0.
> 
> So, we can prepare the PR for the integration already. Depending on the timeline of the full release we can either merge the support using rc1 or wait for the full release, but starting the work early and discovering potential roadblocks would be great.
> 
> cc [@mszadkow](https://github.com/mszadkow)

ACK

- 2025-01-27T11:11:20Z · @mszadkow referenced in PR [#4066](https://github.com/kubernetes-sigs/kueue/pull/4066)
- 2025-01-28T12:10:33Z · @mszadkow referenced in PR [#4077](https://github.com/kubernetes-sigs/kueue/pull/4077)
- 2025-01-31T15:49:58Z · @mszadkow referenced in PR [#4116](https://github.com/kubernetes-sigs/kueue/pull/4116)
- 2025-02-12T15:05:14Z · @mimowo referenced in issue [#4249](https://github.com/kubernetes-sigs/kueue/issues/4249)

### 2025-02-12T17:58:20Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2654466163)

I guess that this has already been completed. @mszadkow @mimowo Do you have any remaining tasks?

### 2025-02-13T08:03:45Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2655801613)

I think only documentation left, I will push PR today.

### 2025-02-13T08:11:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2655818680)

Please also x-ref the documentation in Kueue with the pending PR for the documentation in kubeflow: https://github.com/kubeflow/website/pull/3956

### 2025-02-13T08:13:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2552#issuecomment-2655821923)

> I think only documentation left, I will push PR today.

Thank you!

- 2025-02-13T16:12:19Z · @mszadkow referenced in PR [#4254](https://github.com/kubernetes-sigs/kueue/pull/4254)
- 2025-02-14T10:04:23Z · @k8s-ci-robot closed this (completed)
- 2026-06-22T08:19:15Z · @vtj-ttanaka referenced in kubeflow/trainer issue [#3632](https://github.com/kubeflow/trainer/issues/3632)
