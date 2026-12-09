---
kind: issue
number: 1538
title: "Add resource check before dispatching workloads"
url: "https://github.com/kubernetes-sigs/kueue/issues/1538"
state: closed
state_reason: not_planned
author: "asm582"
author_association: CONTRIBUTOR
created: 2024-01-02T14:42:22Z
updated: 2024-09-29T17:56:29Z
closed: 2024-09-29T17:56:28Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["alculquicondor", "asm582", "tenzen-y"]
mentioned: ["asm582"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 1
comments: 16
---

# Issue #1538: Add resource check before dispatching workloads

## Description

**What would you like to be added**:

When quotas are not resources it could be the case that the user has enough quota but the cluster does not have enough physical hardware resources to launch the job. This could cause a premature dispatch and lead to the creation of pending pods. In the worst case, this could lead to resource hogging in the cluster.

**Why is this needed**:
This feature is needed to ensure that we have guaranteed workload execution post-workload dispatch.

**Completion requirements**:

This requirement would need modification on Kueue core dispatch logic. 

This enhancement requires the following artifacts:

- [X] Design doc
- [X] API change
- [X] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2024-01-02T14:42:22Z · @asm582 labels: added `kind/feature`

### 2024-01-02T20:08:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874493154)

I'm assuming you are asking for Kueue to check the resources in the existing nodes. We don't plan to do this. Kueue's responsibility is quota.

That said, we have a mechanism to extend kueue, called admission checks. We have one admission check that cluster-autoscaler implements. https://kueue.sigs.k8s.io/docs/admission-check-controllers/provisioning/

Then cluster-autoscaler is responsible for checking the nodes or doing a scale up.

### 2024-01-02T20:10:31Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874494987)

Btw, in general, quota management is already a good approximation for what is available in a cluster and people are using Kueue in non-autoscaled environments in production just based on that.

### 2024-01-02T20:20:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874504196)

Since you are coming from DRA, I think we can make this feature request about DRA.
Then, what we would need is a quota model for DRA resources. Not sure if this makes sense at all. But it's definitely not possible without a numeric model.

### 2024-01-02T20:23:22Z · @asm582 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874507352)

> Btw, in general, quota management is already a good approximation for what is available in a cluster and people are using Kueue in non-autoscaled environments in production just based on that.

ok, so the assumption is that quotas are resources in the cluster

### 2024-01-02T20:25:10Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874509084)

In a fixed sized cluster, yes. In an autoscaled cluster, it's the maximum size that the cluster can reach.

### 2024-01-02T20:30:42Z · @asm582 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874514366)

> Since you are coming from DRA, I think we can make this feature request about DRA. Then, what we would need is a quota model for DRA resources. Not sure if this makes sense at all. But it's definitely not possible without a numeric model.

With DRA I think quota and physical resources may not be 1:1 and in such a scenario a quota check may pass, for instance user has a quota to acquire a slice of GPU but on the physical hardware such a slice is not realized causing a false positive dispatch if that makes sense. 

I am not sure if the numeric model provides a gaurantee that a user requested slice would be made available on the node.

### 2024-01-02T20:45:34Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1874527833)

FYI: @asm582

I have a similar situation in the required multiple GPUs per pods. We can imagine the following situation:

- The job has 2 parallelisms and requires the sum of 10 GPUs, which means every pod requires 5 GPUs.
- Every node has only 3 GPUs although the cluster has 10 GPUs.

I'm preparing the new requeueing strategy KEP to prevent infinity re-dispatching the above jobs.

https://github.com/kubernetes-sigs/kueue/pull/1311#issuecomment-1870531528

### 2024-01-03T15:14:53Z · @asm582 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-1875531334)

> FYI: @asm582
> 
> I have a similar situation in the required multiple GPUs per pods. We can imagine the following situation:
> 
> * The job has 2 parallelisms and requires the sum of 10 GPUs, which means every pod requires 5 GPUs.
> * Every node has only 3 GPUs although the cluster has 10 GPUs.
> 
> I'm preparing the new requeueing strategy KEP to prevent infinity re-dispatching the above jobs.
> 
> [#1311 (comment)](https://github.com/kubernetes-sigs/kueue/pull/1311#issuecomment-1870531528)

Thanks, I think this still is a case of false positive dispatch because of a lack of resource checks.

- 2024-04-02T15:34:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2032396052)
- 2024-04-02T15:34:08Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-05-02T15:44:44Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2090847898)
- 2024-05-02T15:44:46Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2024-05-02T16:11:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2090921943)

@asm582 is still fair to say that the request is for Kueue to support DRA?

OTOH, some of these "checks" can be achieved via ProvisioningRequest, once cluster-autoscaler supports DRA.
Or via pod group in kube-scheduler, if the proposal progresses https://github.com/kubernetes/enhancements/pull/3371

### 2024-05-02T16:11:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2090923769)

/remove-lifecycle rotten

- 2024-05-02T16:11:41Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2024-07-31T17:02:32Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2260971780)
- 2024-07-31T17:02:34Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2024-08-30T14:26:58Z · @alculquicondor referenced in issue [#2941](https://github.com/kubernetes-sigs/kueue/issues/2941)
- 2024-08-30T17:12:26Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2322004798)
- 2024-08-30T17:12:28Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2024-09-29T17:56:25Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2381444010)
- 2024-09-29T17:56:28Z · @k8s-ci-robot closed this (not_planned)
- 2024-09-29T17:56:29Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/1538#issuecomment-2381444026)
