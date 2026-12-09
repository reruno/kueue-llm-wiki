---
kind: issue
number: 1387
title: "Add an event in the Job when the workload is declared Finished"
url: "https://github.com/kubernetes-sigs/kueue/issues/1387"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-11-30T15:51:44Z
updated: 2024-01-12T05:35:15Z
closed: 2024-01-12T05:35:15Z
labels: ["kind/feature"]
milestone: null
assignees: ["achernevskii"]
participants: ["achernevskii", "alculquicondor", "stuton", "tenzen-y"]
mentioned: ["achernevskii", "nstogner", "stuton"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1483]
reactions: 0
comments: 4
---

# Issue #1387: Add an event in the Job when the workload is declared Finished

## Description

**What would you like to be added**:

An event for the job (Job, MPIJob, Pods, etc), probably through the generic reconciler, that triggers when Kueue declares the workload Finished.

We can probably do this once here https://github.com/kubernetes-sigs/kueue/blob/8431cbd69a14882f2c465be6c56e006494093be2/pkg/controller/jobframework/reconciler.go#L242

**Why is this needed**:

This is especially important when an AdmissionCheck is Rejected. So that the user can react accordingly, by either:
- deleting the job
- deleting the workload (to essentially trigger a requeue)

## Timeline

- 2023-11-30T15:51:44Z · @alculquicondor labels: added `kind/feature`

### 2023-11-30T15:52:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1387#issuecomment-1834043306)

/assign @stuton 
cc @nstogner

- 2023-11-30T15:52:16Z · @k8s-ci-robot assigned @stuton

### 2023-11-30T16:05:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1387#issuecomment-1834067535)

It will be useful to distinguish between a "regular" finish (when the job ends) versus another kind of failure, in a machine readable way.

For this, it might be useful to move from `record.EventRecorder` to `events.EventRecorder`, which has extra machine-readable fields https://github.com/kubernetes/client-go/blob/84a6fe7e4032ae1b8bc03b5208e771c5f7103549/tools/events/interfaces.go#L29

- 2023-11-30T19:43:47Z · @alculquicondor referenced in kubernetes-sigs/controller-runtime issue [#2141](https://github.com/kubernetes-sigs/controller-runtime/issues/2141)

### 2023-12-04T15:02:03Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1387#issuecomment-1838831146)

/assign @achernevskii

- 2023-12-04T15:02:05Z · @k8s-ci-robot assigned @achernevskii
- 2023-12-18T15:19:48Z · @achernevskii referenced in issue [#1481](https://github.com/kubernetes-sigs/kueue/issues/1481)
- 2023-12-18T15:42:41Z · @achernevskii referenced in PR [#1483](https://github.com/kubernetes-sigs/kueue/pull/1483)

### 2024-01-04T10:14:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1387#issuecomment-1876838656)

/unassign @stuton

- 2024-01-04T10:14:01Z · @k8s-ci-robot unassigned @stuton
- 2024-01-12T05:35:15Z · @k8s-ci-robot closed this (completed)
