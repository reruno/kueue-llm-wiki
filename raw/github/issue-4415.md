---
kind: issue
number: 4415
title: "Enable sorting of queue items based on a custom timestamp extracted from an annotation"
url: "https://github.com/kubernetes-sigs/kueue/issues/4415"
state: closed
state_reason: not_planned
author: gbenhaim
author_association: NONE
created: 2025-02-26T12:55:54Z
updated: 2025-08-26T11:04:43Z
closed: 2025-08-01T23:35:37Z
labels: ["kind/feature", "lifecycle/rotten"]
milestone: null
assignees: []
participants: ["gbenhaim", "kannon92", "tenzen-y"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #4415: Enable sorting of queue items based on a custom timestamp extracted from an annotation

## Description

**What would you like to be added**:

Enable sorting of queue items based on a custom timestamp extracted from an annotation.

**Why is this needed**:

Queuing plain pods created by Tekton can be highly beneficial for sharing quotas and achieving more consistent scheduling (FIFO based on the pod's creation timestamp). A short demo on this topic can be found [here](https://www.youtube.com/watch?v=lPWkvGHr6wI&t=3s).

The experience could be further improved by allowing pods in the queue to be sorted based on the creation timestamp of the Tekton PipelineRun they belong to.

This would prioritize pods associated with "older" pipelines, helping them complete first and reducing timeouts.

**Completion requirements**:

1. Kueue should be able to read a timestamp from an annotation set on the workload and use it for sorting workloads in the queue.

2. It should be possible to copy annotations from the Job to the Workload, similar to how labels can be copied.

3. Tekton should set the creation timestamp of the PipelineRun as an annotation on the pods belonging to that PipelineRun (this should be implemented in Tekton).

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-02-26T12:55:54Z · @gbenhaim labels: added `kind/feature`
- 2025-02-26T12:57:10Z · @gbenhaim changed the title from "Enable sorting of queue items based on a custom timestamp extracted from an annotation."

### 2025-02-27T17:44:38Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-2688672946)

I am a bit confused.

https://cloud.google.com/kubernetes-engine/docs/tutorials/kueue-intro

This seems to say that we have support of FIFO for queueing.

### 2025-02-27T17:50:06Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-2688684814)

https://kueue.sigs.k8s.io/docs/concepts/cluster_queue/#queueing-strategy

### 2025-02-27T18:26:18Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-2688767767)

We have received similar requests many times. However, we could not accept it since such custom timestamp could violate fairness. All workloads should be fair under the Kueue algorithms.

Such annotation allows evil users to prioritize their tasks.

### 2025-03-02T10:27:27Z · @gbenhaim commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-2692664189)

@tenzen-y thank you for your response. The feature I'm suggesting can be disabled by default and enabled by an administrator that would like it. The annotation on the Job which contains the cusotm timestamp, for example, can be protected by an admission web hook that will allow only specific controllers to set it or by using RBAC. Another example, in a multi tenant scenario, if each tenant has its own ClusterQueue, tenants can't prioritize their Workloads over other other tenants.

I think that the fact there were several similar requests is an indication for a real use case.

### 2025-03-04T22:30:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-2699116809)

> The annotation on the Job which contains the cusotm timestamp, for example, can be protected by an admission web hook that will allow only specific controllers to set it or by using RBAC. 

I think the current priority and creation timestamp base queuing is a guardrail to keep consistency across all Kueue features.
If we allow them to disable it by this feature request, we will probably lose stability based on both development and User PoV.

> Another example, in a multi tenant scenario, if each tenant has its own ClusterQueue, tenants can't prioritize their Workloads over other other tenants.

Is there any reason why WorkloadPriorityClass and core PriorityClass do not satisfy this case?

- 2025-06-02T22:54:03Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-2932789960)
- 2025-06-02T22:54:08Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2025-07-02T23:21:40Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d… · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-3029630468)
- 2025-07-02T23:21:43Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`
- 2025-08-01T23:35:33Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of… · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-3146008914)
- 2025-08-01T23:35:37Z · @k8s-ci-robot closed this (not_planned)
- 2025-08-01T23:35:38Z · @k8s-ci-robot (bot): @k8s-triage-robot: Closing this issue, marking it as "Not Planned". · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-3146008991)

### 2025-08-24T16:26:07Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-3218219829)

@tenzen-y would it be possible to use [AdmissionFairSharing](https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/) for this ask?

### 2025-08-26T11:04:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4415#issuecomment-3223701085)

> [@tenzen-y](https://github.com/tenzen-y) would it be possible to use [AdmissionFairSharing](https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/) for this ask?

I'm not sure since I'm not familiar with Tekton. The AFS orders the workloads in the queue based on the usage history.
