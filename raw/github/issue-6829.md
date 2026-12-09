---
kind: issue
number: 6829
title: "ElasticJobs: support for ProvisioningRequests"
url: "https://github.com/kubernetes-sigs/kueue/issues/6829"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-15T09:02:50Z
updated: 2026-11-06T10:49:10Z
closed: 2026-11-06T10:49:09Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["MichalZylinski", "mimowo", "neilb-dotcom", "tenzen-y", "yaroslava-serdiuk"]
mentioned: ["michalzylinski", "mwysokin", "yaroslava-serdiuk"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 15
---

# Issue #6829: ElasticJobs: support for ProvisioningRequests

## Description

**What would you like to be added**:

Support for Provisioning requests, for example for RayClusters.

Assume scenario that user has a Workload for 5 GPUs backed by a ProvisioningRequest and wants to scale up to 10 GPUs.

Ideally "ProvisioningRequest" in ClusterAutoscaler would provide the semantic for resize.

However, we may just in Kueue consider  creating a new ProvisioningRequest for the 'delta' 5 GPU.

Maybe 

**Why is this needed**:

To support elastic Ray clusters (and other Jobs) in autoscalable environments.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-09-15T09:02:51Z · @mimowo labels: added `kind/feature`

### 2025-09-15T09:03:17Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-3291139994)

cc @mwysokin @MichalZylinski

- 2025-12-14T09:14:08Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-3650561360)
- 2025-12-14T09:14:10Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-01-13T09:56:42Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-3743348893)
- 2026-01-13T09:56:45Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-01-13T11:06:24Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-3743727394)

/remove-lifecycle rotten
/assign @yaroslava-serdiuk 
I think she is already looking into that

- 2026-01-13T11:06:26Z · @k8s-ci-robot assigned @yaroslava-serdiuk
- 2026-01-13T11:06:26Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2026-02-04T14:24:27Z · @yaroslava-serdiuk referenced in PR [#8984](https://github.com/kubernetes-sigs/kueue/pull/8984)
- 2026-04-13T11:08:50Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-4235908382)
- 2026-04-13T11:08:52Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2026-05-13T11:15:07Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-4440340236)
- 2026-05-13T11:15:09Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2026-05-22T17:02:44Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-4520928782)

/remove-lifecycle rotten

- 2026-05-22T17:02:47Z · @k8s-ci-robot labels: removed `lifecycle/rotten`

### 2026-08-13T08:46:30Z · @yaroslava-serdiuk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-5278094060)

/unassign

- 2026-08-13T08:46:32Z · @kubernetes-prow unassigned @yaroslava-serdiuk
- 2026-08-13T08:47:54Z · @yaroslava-serdiuk referenced in PR [#14316](https://github.com/kubernetes-sigs/kueue/pull/14316)
- 2026-08-13T12:56:57Z · @neilb-dotcom referenced in PR [#13975](https://github.com/kubernetes-sigs/kueue/pull/13975)

### 2026-08-13T12:57:37Z · @neilb-dotcom commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-5280716919)

Related to: #13975, #14240, #14316

### 2026-09-18T11:03:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-5729078811)

For x-referencing: https://github.com/kubernetes-sigs/kueue/issues/14615

### 2026-09-18T11:04:36Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-5729085691)

The KEP: https://github.com/kubernetes-sigs/kueue/pull/14616

### 2026-09-24T16:55:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-5818456355)

Implementations: https://github.com/kubernetes-sigs/kueue/pull/14316

### 2026-11-06T10:49:03Z · @MichalZylinski commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-6683085453)

Support for ProvisioningRequests with elastic workloads was implemented and merged via PR #14316 (following KEP #14616) behind the ElasticJobsViaWorkloadSlicesForProvisioningRequests feature gate.

/close

- 2026-11-06T10:49:09Z · @kubernetes-prow closed this (completed)

### 2026-11-06T10:49:10Z · @MichalZylinski commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-6683087420)

Support for ProvisioningRequests with elastic workloads was implemented and merged via PR #14316 (following KEP #14616) behind the `ElasticJobsViaWorkloadSlicesForProvisioningRequests` feature gate.

/close

- 2026-11-06T10:49:10Z · @kubernetes-prow (bot): @MichalZylinski: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6829#issuecomment-6683087443)
