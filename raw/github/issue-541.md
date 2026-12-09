---
kind: issue
number: 541
title: "Consider LimitRanges when calculating Workload usage"
url: "https://github.com/kubernetes-sigs/kueue/issues/541"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-02-01T21:50:57Z
updated: 2023-03-18T06:43:21Z
closed: 2023-03-17T21:27:18Z
labels: ["kind/feature"]
milestone: null
assignees: ["mcariatm"]
participants: ["alculquicondor", "kerthcet", "mcariatm", "trasc"]
mentioned: ["alculquicondor", "kerthcet"]
issue_type: null
parent: null
sub_issues: []
closed_by: [600]
reactions: 0
comments: 9
---

# Issue #541: Consider LimitRanges when calculating Workload usage

## Description

**What would you like to be added**:

Administrators can setup [LimitRanges](https://kubernetes.io/docs/concepts/policy/limit-range/#constraints-on-resource-limits-and-requests) per namespace to set default requests for Pods.

We should consider these defaults when creating a Workload.
It can be done in the Workload webhook so that it applies to any custom job, similar to #316.

Caveat: if a LimitRange is created after the Workload object is created, we will not have an accurate calculation of requests.

This issue is an spinoff from #485

**Why is this needed**:

LimitRanges are a common tool for admins to set defaults for a namespace.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-01T21:50:57Z · @alculquicondor labels: added `kind/feature`
- 2023-02-01T21:51:44Z · @alculquicondor referenced in issue [#485](https://github.com/kubernetes-sigs/kueue/issues/485)

### 2023-02-27T14:48:47Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1446466300)

/assign

### 2023-02-27T14:49:32Z · @mcariatm commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1446467481)

/assign

- 2023-02-27T14:49:33Z · @k8s-ci-robot assigned @mcariatm

### 2023-02-28T15:28:55Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1448385296)

@alculquicondor  Maybe the workload web-hook is not the best way to add this, since we'll need tho adapt the fix for #590. 
There will a lot easier if:
a.  the  defaulting (both for "limits to requests" and LimitsRanges ) is done in the job web-hook
or
b. the job to workload equality ignores the resources needs of the containers

### 2023-02-28T15:41:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1448404302)

a. This means that we would have to do the same for every custom job API (mpi, ray, etc), which adds more complexity to integrations.
b. We cannot completely ignore the resources, because that means that we are not calculating the most up-to-date quota.

You can work independently from #590. Whichever PR is ready later will have to rebase.

- 2023-03-01T13:44:32Z · @trasc referenced in PR [#600](https://github.com/kubernetes-sigs/kueue/pull/600)
- 2023-03-07T07:39:43Z · @trasc referenced in issue [#611](https://github.com/kubernetes-sigs/kueue/issues/611)
- 2023-03-07T07:58:30Z · @trasc referenced in issue [#612](https://github.com/kubernetes-sigs/kueue/issues/612)
- 2023-03-10T13:59:34Z · @alculquicondor referenced in issue [#360](https://github.com/kubernetes-sigs/kueue/issues/360)

### 2023-03-14T15:26:17Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1468316274)

cc @kerthcet 

After some offline discussion, we believe it's better to have a "totalRequests" field in the status. This can be calculated during admission and added in the same API call. This means we don't need to recreate or update the Workloads if LimitRanges or RuntimeClass changes.

### 2023-03-15T11:09:18Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1469808455)

So we'll only update the totalRequests in admission, and after admission, we'll skip the calculation to avoid querying the limitRange, right? Then we can also solve the bug here https://github.com/kubernetes-sigs/kueue/issues/590

### 2023-03-15T14:06:49Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1470074809)

That is correct, that would solve #590 too. After admission, we would use the calculated requests in the cache.

- 2023-03-17T21:27:19Z · @k8s-ci-robot closed this (completed)

### 2023-03-18T03:01:54Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1474646840)

This is solved? What about the field `totalRequests`? Or this is closed by mistake.

### 2023-03-18T06:43:21Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/541#issuecomment-1474750265)

It is solved. 
This however has two follow-up's #611 and  #612,  In the PR for 611 we'll need to be able to record the requests at the time of admission,  hence we will need some API change for that.

- 2023-03-21T06:16:15Z · @kerthcet referenced in PR [#656](https://github.com/kubernetes-sigs/kueue/pull/656)
