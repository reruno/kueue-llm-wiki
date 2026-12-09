---
kind: issue
number: 1145
title: "Allow AdmissionChecks controllers to set additional annotations, labels, node selectors and taints on workload pods."
url: "https://github.com/kubernetes-sigs/kueue/issues/1145"
state: closed
state_reason: completed
author: mwielgus
author_association: MEMBER
created: 2023-09-21T15:10:04Z
updated: 2023-10-24T06:46:29Z
closed: 2023-10-24T06:46:28Z
labels: ["kind/feature"]
milestone: null
assignees: ["mimowo", "trasc"]
participants: ["mimowo", "mwielgus", "tenzen-y", "trasc"]
mentioned: ["tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1152]
reactions: 0
comments: 7
---

# Issue #1145: Allow AdmissionChecks controllers to set additional annotations, labels, node selectors and taints on workload pods.

## Description

**What would you like to be added**:

An additional field(s) in `Workload` and integration framework changes to allow setting additional
annotations, labels, node selector and taints on pods that belong to a particular `Workload`.

**Why is this needed**:

Some admission checks may want to narrow down the nodes on which the workload pods should be run. 

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [x] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-09-21T15:10:04Z · @mwielgus labels: added `kind/feature`
- 2023-09-22T13:10:34Z · @mwielgus referenced in PR [#1152](https://github.com/kubernetes-sigs/kueue/pull/1152)

### 2023-10-02T06:01:53Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1742438328)

/assign 
for API change

- 2023-10-02T06:01:55Z · @k8s-ci-robot assigned @trasc

### 2023-10-02T12:29:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1742927208)

/assign
For propagating and restoring the labels, annotations & tolerations

- 2023-10-02T12:29:56Z · @k8s-ci-robot assigned @mimowo
- 2023-10-02T12:31:17Z · @trasc referenced in PR [#1174](https://github.com/kubernetes-sigs/kueue/pull/1174)
- 2023-10-04T15:01:08Z · @mimowo referenced in PR [#1180](https://github.com/kubernetes-sigs/kueue/pull/1180)
- 2023-10-06T12:57:16Z · @k8s-ci-robot closed this (completed)

### 2023-10-06T12:57:57Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1750637539)

/reopen

- 2023-10-06T12:58:01Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1750637709)
- 2023-10-06T12:58:01Z · @k8s-ci-robot reopened this
- 2023-10-09T14:01:28Z · @mimowo referenced in issue [#1187](https://github.com/kubernetes-sigs/kueue/issues/1187)

### 2023-10-24T06:44:28Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1776620615)

@tenzen-y I think this should be closed

### 2023-10-24T06:46:25Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1776622429)

> @tenzen-y I think this should be closed

It makes sense.
/close

- 2023-10-24T06:46:29Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1145#issuecomment-1776622490)
- 2023-10-24T06:46:29Z · @k8s-ci-robot closed this (completed)
