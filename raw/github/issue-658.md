---
kind: issue
number: 658
title: "Restrict scaling out MPIJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/658"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2023-03-22T16:15:59Z
updated: 2024-05-01T11:31:08Z
closed: 2024-05-01T11:31:06Z
labels: ["kind/feature", "lifecycle/stale"]
milestone: null
assignees: []
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor", "mimowo", "mwielgus"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 10
---

# Issue #658: Restrict scaling out MPIJob

## Description

**What would you like to be added**:
I would like to restrict scaling out MPIJob in admission webhooks when clusterQueue lacks resources.

**Why is this needed**:
MPIJob supports scaling out workers by updating replicas.
Currently, if we scale out MPIJob that uses under-resourced clusterQueue, kueue sets suspend=true to MPIJob, and then the mpi-operator kills all MPIJob replicas.

However, I don't think that users want to kill all MPI replicas in that case.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-03-22T16:15:59Z · @tenzen-y labels: added `kind/feature`

### 2023-03-22T16:16:33Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1479870300)

/cc @mimowo @alculquicondor

### 2023-03-22T17:23:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1479975376)

We discussed this before in the context of Job #467

I think it makes sense to just restrict this via webhooks while we don't have the support.

@mwielgus do you think this is still not worth since we will eventually remove this piece of code?

### 2023-03-22T18:31:12Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1480069830)

> We discussed this before in the context of Job #467
> 
> I think it makes sense to just restrict this via webhooks while we don't have the support.
> 
> @mwielgus do you think this is still not worth since we will eventually remove this piece of code?

It's reasonable. For the first step, we can introduce webhooks for both batch/job and mpijob.

- 2023-06-20T19:01:57Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1599352587)
- 2023-06-20T19:01:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2023-06-20T19:03:19Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1599354399)

/remove-lifecycle stale

- 2023-06-20T19:03:20Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-01-23T01:40:04Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1905137682)
- 2024-01-23T01:40:07Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-01-23T05:29:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-1905319379)

I think this still could be possible although we can close this once https://github.com/kubernetes-sigs/kueue/issues/77 is realized.

/remove-lifecycle stale

- 2024-01-23T05:29:44Z · @k8s-ci-robot labels: removed `lifecycle/stale`
- 2024-04-22T06:22:56Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-2068579217)
- 2024-04-22T06:22:58Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2024-05-01T11:31:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-2088318657)

This would be resolved by https://github.com/kubernetes-sigs/kueue/issues/77.
Considering the current effort for #77, we can close this issue for now.
/close

- 2024-05-01T11:31:06Z · @k8s-ci-robot closed this (completed)
- 2024-05-01T11:31:07Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/658#issuecomment-2088318723)
