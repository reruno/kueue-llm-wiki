---
kind: issue
number: 2423
title: "ClientConnection.QPS applies to individual API types"
url: "https://github.com/kubernetes-sigs/kueue/issues/2423"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-06-17T11:34:10Z
updated: 2024-06-25T15:09:39Z
closed: 2024-06-25T15:09:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["gabesaba", "trasc"]
mentioned: ["gabesaba"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2462]
reactions: 0
comments: 6
---

# Issue #2423: ClientConnection.QPS applies to individual API types

## Description

**What happened**:
When setting [ClientConnection.QPS](https://github.com/kubernetes-sigs/kueue/blob/e8e0810115f3bef7518b4c07eb4c2e2579660060/apis/config/v1beta1/configuration_types.go#L301), the limit applies to each type (e.g. pod, workload, status, clusterqueue, etc)

**What you expected to happen**:
This should be a global limit. Otherwise, it is hard for administrators to know exactly how many queries per second Kueue will be making to the API Server.

**How to reproduce it (as minimally and precisely as possible)**:
Set to a very low limit (e.g. 1), with burst set to same as the limit. Observe that Kueue is making more than 1 call per second to the API Server.

## Timeline

- 2024-06-17T11:34:10Z · @gabesaba labels: added `kind/bug`

### 2024-06-17T13:35:14Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2423#issuecomment-2173415984)

/assign

- 2024-06-17T13:35:16Z · @k8s-ci-robot assigned @trasc

### 2024-06-20T10:40:23Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2423#issuecomment-2180363889)

> Set to a very low limit (e.g. 1), with burst set to same as the limit. Observe that Kueue is making more than 1 call per second to the API Server.

@gabesaba How many calls do you observe?

### 2024-06-20T11:27:21Z · @gabesaba commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/2423#issuecomment-2180444133)

> > Set to a very low limit (e.g. 1), with burst set to same as the limit. Observe that Kueue is making more than 1 call per second to the API Server.
> 
> @gabesaba How many calls do you observe?

it should be on the O(#API types). I didn't check if this was multiplied by namespaces, for namespaced types. So in the case of 1qps, at least CQ, LQ, Workload, Pod, Event (and others I may be missing) = 5qps.

### 2024-06-20T11:41:49Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2423#issuecomment-2180467855)

> > > Set to a very low limit (e.g. 1), with burst set to same as the limit. Observe that Kueue is making more than 1 call per second to the API Server.
> > 
> > 
> > @gabesaba How many calls do you observe?
> 
> it should be on the O(#API types). I didn't check if this was multiplied by namespaces, for namespaced types. So in the case of 1qps, at least CQ, LQ, Workload, Pod, Event (and others I may be missing) = 5qps.

How do you "mesure" this?

### 2024-06-20T12:14:42Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2423#issuecomment-2180523866)

I'm not sure what development environment you're using, but generally: 

- access k8 apiserver logs
- filter requests from Kueue
- add some load to Kueue so that it's making enough API calls
- group by time observe that in a given window (e.g. 60 seconds), there are more than 60 calls (if qps=1)
- additionally, group by API type (Workload/Pod/CQ) - observe that qps is at most the limit you set

- 2024-06-21T11:06:18Z · @trasc referenced in PR [#2462](https://github.com/kubernetes-sigs/kueue/pull/2462)

### 2024-06-21T11:12:35Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2423#issuecomment-2182546553)

@gabesaba It took some time but I found the cause, #2462 should fix it, please let me know if you can confirm the fix on your side as well.

- 2024-06-25T15:09:40Z · @k8s-ci-robot closed this (completed)
- 2025-07-29T16:16:35Z · @tenzen-y referenced in issue [#6256](https://github.com/kubernetes-sigs/kueue/issues/6256)
- 2026-09-14T05:42:11Z · @KR-Ravindra referenced in issue [#15537](https://github.com/kubernetes-sigs/kueue/issues/15537)
