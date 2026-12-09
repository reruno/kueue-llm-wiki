---
kind: issue
number: 7656
title: "v1beta2: change default for waitForPodsReady.blockAdmission to false"
url: "https://github.com/kubernetes-sigs/kueue/issues/7656"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-11-14T09:06:32Z
updated: 2025-11-17T07:59:44Z
closed: 2025-11-17T07:59:44Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["kannon92", "mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7687]
reactions: 0
comments: 8
---

# Issue #7656: v1beta2: change default for waitForPodsReady.blockAdmission to false

## Description

**What would you like to be cleaned**:

I would like to change the default for blockAdmission to false

Before we change the logic it would be nice to send a preparatory PR to documenation which already suggests using `blockAdmission: false` in most places.

Part of https://github.com/kubernetes-sigs/kueue/issues/7113

**Why is this needed**:

blockAdmission=true is used more rarely because:
- it blocks admission during 2-phase scheduling, so it is not useable with AdmissionChecks essentially, which is surprising to users 
- it is very slow to schedule workloads sequentially completly
- blockAdmission=true was introduced to prevent deadlocks which now can be avoided better with TopologyAwareScheduling

## Timeline

- 2025-11-14T09:06:33Z · @mimowo labels: added `kind/cleanup`

### 2025-11-14T09:06:40Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3531700389)

cc @tenzen-y @mbobrovskyi

- 2025-11-14T09:07:47Z · @mimowo referenced in issue [#7113](https://github.com/kubernetes-sigs/kueue/issues/7113)
- 2025-11-14T09:08:20Z · @mimowo referenced in PR [#7628](https://github.com/kubernetes-sigs/kueue/pull/7628)

### 2025-11-14T15:00:07Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3533175670)

It sounds like you really actually want to deprecate blockAdmission: true?

### 2025-11-14T15:11:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3533218198)

> It sounds like you really actually want to deprecate blockAdmission: true?

Good question, I didn't think about it. I think for that we need additional feedback from the community. 

However, all installations I've seen so far use `blockAdmission: false`.

### 2025-11-14T17:21:57Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3533789039)

> blockAdmission=true was introduced to prevent deadlocks which now can be avoided better with TopologyAwareScheduling

This is saying that our recommendation would be to use TAS anyway?

### 2025-11-14T17:31:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3533828989)

I think so, I think TAS is pretty good these days, and solves the important issue of fragmentation, essentially providing gang scheduling.

Sure some users don't know the datacenter topology, but then they can just use `kubernetes.io/hostname` as a single level.

### 2025-11-14T18:27:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3534024146)

/assign @mbobrovskyi 
ptal

- 2025-11-14T18:27:31Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-11-14T20:31:22Z · @kannon92 referenced in PR [#7676](https://github.com/kubernetes-sigs/kueue/pull/7676)

### 2025-11-14T20:32:14Z · @kannon92 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3534465883)

> Before we change the logic it would be nice to send a preparatory PR to documenation which already suggests using blockAdmission: false in most places.

https://github.com/kubernetes-sigs/kueue/pull/7676

We do set blockAdmission: true in WaitForPodsReady documentation but from what I can tell that is intential for our example.

So I left that one alone.

### 2025-11-14T20:53:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7656#issuecomment-3534521138)

I'm ok with changing the default value to `true`. But, I think that the `blockAdmission` functionality is still valuable.
So, keeping both of TAS and blockAdmission sounds reasonable.

- 2025-11-17T06:08:21Z · @mbobrovskyi referenced in PR [#7687](https://github.com/kubernetes-sigs/kueue/pull/7687)
- 2025-11-17T07:59:44Z · @k8s-ci-robot closed this (completed)
