---
kind: issue
number: 9
title: "Add events that tracks a workload's status"
url: "https://github.com/kubernetes-sigs/kueue/issues/9"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-17T22:21:54Z
updated: 2022-02-23T18:34:20Z
closed: 2022-02-23T18:34:20Z
labels: ["kind/feature", "priority/important-soon", "size/M"]
milestone: null
assignees: ["denkensk"]
participants: ["ahg-g", "alculquicondor", "denkensk"]
mentioned: ["ahg-g"]
issue_type: null
parent: null
sub_issues: []
closed_by: [36]
reactions: 0
comments: 5
---

# Issue #9: Add events that tracks a workload's status

## Description

Two possible locations to issue events:
- when it is assigned a capacity in the scheduling loop.
- in the job-controller when a corresponding workload is created.

/kind feature

## Timeline

- 2022-02-17T22:21:55Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-02-18T13:51:40Z · @ahg-g labels: added `priority/important-soon`, `size/M`

### 2022-02-18T14:39:33Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9#issuecomment-1044627785)

/assign

- 2022-02-18T14:39:35Z · @k8s-ci-robot assigned @denkensk

### 2022-02-18T15:15:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9#issuecomment-1044683867)

also when a workload fails to schedule? Although it might be too noisy now as we don't have a backoff policy.

### 2022-02-18T15:18:50Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9#issuecomment-1044689565)

I think we can start by providing the assigned event. 
Scheduling Failed is easy to add after we have a backoff policy. Step by step.

- 2022-02-18T17:16:21Z · @denkensk referenced in PR [#26](https://github.com/kubernetes-sigs/kueue/pull/26)

### 2022-02-19T00:22:35Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9#issuecomment-1045418037)

> in the job-controller when a corresponding workload is created.

 Is the created event patched to `job`, right? @ahg-g

- 2022-02-19T03:32:15Z · @denkensk referenced in PR [#36](https://github.com/kubernetes-sigs/kueue/pull/36)

### 2022-02-19T03:36:05Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9#issuecomment-1045667655)

1. when it is assigned a capacity in the scheduling loop #26 
2. in the job-controller when a corresponding workload is created. #36

- 2022-02-23T18:34:20Z · @k8s-ci-robot closed this (completed)
