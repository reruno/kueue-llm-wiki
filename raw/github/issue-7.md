---
kind: issue
number: 7
title: "Add info to ClusterQueue status"
url: "https://github.com/kubernetes-sigs/kueue/issues/7"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-17T22:11:46Z
updated: 2022-03-11T21:14:44Z
closed: 2022-03-11T21:14:44Z
labels: ["kind/feature", "help wanted", "priority/important-soon", "size/M"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "xieydd"]
mentioned: ["alculquicondor", "arangogutierrez"]
issue_type: null
parent: null
sub_issues: []
closed_by: [57]
reactions: 0
comments: 19
---

# Issue #7: Add info to ClusterQueue status

## Description

Suggestions:
- [x] admitted workloads
- [x] pending workloads
- [x] Capacity allocated
- [x] Capacity borrowed

/kind feature

## Timeline

- 2022-02-17T22:11:47Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-02-18T13:48:54Z · @ahg-g labels: added `priority/important-soon`
- 2022-02-18T13:51:15Z · @ahg-g labels: added `size/M`

### 2022-02-22T19:15:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1048127369)

/assign

- 2022-02-22T19:15:21Z · @k8s-ci-robot assigned @alculquicondor
- 2022-02-23T18:46:54Z · @alculquicondor referenced in PR [#55](https://github.com/kubernetes-sigs/kueue/pull/55)
- 2022-02-23T22:25:28Z · @alculquicondor referenced in PR [#57](https://github.com/kubernetes-sigs/kueue/pull/57)
- 2022-02-24T16:38:51Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)
- 2022-02-28T16:40:58Z · @k8s-ci-robot closed this (completed)

### 2022-03-01T22:01:25Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1055902854)

Should we add pending workloads to capacity as well?

### 2022-03-01T22:17:19Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1055914009)

Aggregating the sizes of all the queues pointing to it? We should be able to implement that efficiently, but could it be confusing?

### 2022-03-01T22:59:26Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1055944687)

Why would it be confusing? The pending workloads at a queue level isn't really that useful i would say for an admin to look at compared to an aggregated view at the capacity level

### 2022-03-02T18:11:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1057230392)

/reopen

Sounds good. Although I will tackle this after https://github.com/kubernetes-sigs/kueue/pull/80#issuecomment-1057113242

- 2022-03-02T18:11:36Z · @k8s-ci-robot (bot): @alculquicondor: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1057230698)
- 2022-03-02T18:11:36Z · @k8s-ci-robot reopened this
- 2022-03-02T18:29:33Z · @ahg-g referenced in issue [#86](https://github.com/kubernetes-sigs/kueue/issues/86)

### 2022-03-08T19:52:14Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062145087)

I strongly disagree with 

>The pending workloads at a queue level isn't really that useful 

For users, is the most important after deploying, if queues are going to be a user managed object, we need to provide as much valuable information to them at the namespace lvl.

As an admin all I care is big numbers and usage. I think we are looking at this with an admin/cloud provider point of view and not from the end user. 

we need to think as a cascade here 

CQ -> Q -> QW

### 2022-03-08T19:53:19Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062145961)

`pending workloads at a queue level` are one of THE most important reasons why people want to have a queuing mechanism in kubernetes.

### 2022-03-08T19:54:41Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062147038)

/retitle Add info to ClusterQueue status

- 2022-03-08T19:54:42Z · @k8s-ci-robot changed the title from "Add info to Capacity status"

### 2022-03-08T20:10:41Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062165323)

sg, I already proposed a way to track the number of admitted workloads at Q level

### 2022-03-08T20:12:14Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062166532)

oh, you are referring to the count of pending workloads; I guess I agree in general the the more info we can surface the better

### 2022-03-09T10:46:22Z · @xieydd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062790773)

I agree with the  comment from @ArangoGutierrez . 
Considering the cascade of CQ, Q and QW, we need the more info we can of workload , we can aggregate some info for Q and CQ.

### 2022-03-09T11:19:12Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062817277)

sg, then with regards to this issue we need two things in CQ status:

- [x] Rename AssignedWorkloads to AdmittedWorkloads
- [ ] Pending workloads

/help
/unassign @alculquicondor

- 2022-03-09T11:19:13Z · @k8s-ci-robot (bot): @ahg-g: This request has been marked as needing help from a contributor. ### Guidelines Please ensure that the issue body includes answers to the following questions: - Why are we solving this issue? - To address this issue, are there any… · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1062817291)
- 2022-03-09T11:19:13Z · @k8s-ci-robot unassigned @alculquicondor
- 2022-03-09T11:19:14Z · @k8s-ci-robot labels: added `help wanted`
- 2022-03-10T01:21:24Z · @ArangoGutierrez referenced in PR [#110](https://github.com/kubernetes-sigs/kueue/pull/110)

### 2022-03-10T01:40:21Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1063566402)

> sg, then with regards to this issue we need two things in CQ status:
> 
> * [ ]  Rename AssignedWorkloads to AdmittedWorkloads
> * [ ]  Pending workloads
> 
> /help /unassign @alculquicondor

Check first one #110

### 2022-03-10T20:12:59Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1064462054)

For `Pending workloads` do we still want to track that on kueue.clusterqueue.Status? 
as it is right now, a workload has to be admitted into a clusterqueue, so to the eyes of clusterqueue it is never pending, pending feels better at the kueue.queue lvl, tracking workloads that have not yet been admitted, right? 
if yes we can close this issue as done, and focus on #5 only

### 2022-03-10T20:33:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1064478439)

Pending workloads are the workloads that are still in the heap, so they haven't been admitted.

Yes, we should add that field to clusterQueue.status

- 2022-03-11T15:01:15Z · @ArangoGutierrez referenced in PR [#115](https://github.com/kubernetes-sigs/kueue/pull/115)

### 2022-03-11T21:14:33Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1065534588)

/close

- 2022-03-11T21:14:44Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/7#issuecomment-1065535055)
- 2022-03-11T21:14:44Z · @k8s-ci-robot closed this (completed)
- 2025-07-23T17:25:31Z · @mimowo referenced in PR [#6133](https://github.com/kubernetes-sigs/kueue/pull/6133)
- 2025-10-20T10:34:01Z · @mimowo referenced in issue [#6777](https://github.com/kubernetes-sigs/kueue/issues/6777)
