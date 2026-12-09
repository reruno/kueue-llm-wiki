---
kind: issue
number: 2594
title: "Adding waitForPodsReady capability for all the jobs kueue supports"
url: "https://github.com/kubernetes-sigs/kueue/issues/2594"
state: closed
state_reason: completed
author: "m-mamdouhi"
author_association: NONE
created: 2024-07-12T15:09:27Z
updated: 2024-08-06T18:40:02Z
closed: 2024-07-25T05:06:50Z
labels: []
milestone: null
assignees: []
participants: ["brianng911", "m-mamdouhi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #2594: Adding waitForPodsReady capability for all the jobs kueue supports

## Description

If my implementation is correct the waitForPodsReady capability is limited and not extended to the kubeflow jobs correct? it would be nice to have this "gangscheduling" capability with all of the jobs that kueue supports

## Timeline

- 2024-07-12T15:09:28Z · @m-mamdouhi labels: added `kind/feature`

### 2024-07-25T05:06:00Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2594#issuecomment-2249440205)

/remove-kind feature
/kind help

- 2024-07-25T05:06:02Z · @k8s-ci-robot labels: removed `kind/feature`
- 2024-07-25T05:06:03Z · @k8s-ci-robot (bot): @tenzen-y: The label(s) `kind/help` cannot be applied, because the repository doesn't have them. · [link](https://github.com/kubernetes-sigs/kueue/issues/2594#issuecomment-2249440311)

### 2024-07-25T05:06:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2594#issuecomment-2249441692)

Actually, the `waitForPodsReady` is supported for all Jobs, including the kubeflow jobs.
/close

- 2024-07-25T05:06:50Z · @k8s-ci-robot closed this (completed)
- 2024-07-25T05:06:51Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2594#issuecomment-2249441827)

### 2024-08-06T18:27:17Z · @brianng911 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2594#issuecomment-2271894434)

What is the behavior on "waitForPodsReady" that can help on "Gand Scheduling" use case?

### 2024-08-06T18:40:01Z · @brianng911 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2594#issuecomment-2271916479)

> What is the behavior on "waitForPodsReady" that can help on "Gand Scheduling" use case?

I mean "Gang Scheduling".
