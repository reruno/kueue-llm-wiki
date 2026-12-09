---
kind: issue
number: 85
title: "Rename Capacity to ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/85"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-03-02T14:58:36Z
updated: 2022-03-07T18:26:55Z
closed: 2022-03-07T18:26:55Z
labels: ["priority/important-soon"]
milestone: null
assignees: ["alculquicondor"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez", "denkensk"]
mentioned: ["arangogutierrez"]
issue_type: null
parent: null
sub_issues: []
closed_by: [95]
reactions: 0
comments: 21
---

# Issue #85: Rename Capacity to ClusterQueue

## Description

Capacity not only defines usage limits for a set of tenants, but it is the level at which ordering will be done for workloads submitted to queues sharing a capacity.

Renaming Capacity to ClusterQueue could provide clarify, with Queue being the namespaced equivalent serving two purposes:

1. discoverability: tenants can simply list the queues that exist in their namespace to find which ones they can submit their workloads to, so it is simply a pointer to the cluster-scoped ClusterQueue.
2. address the use case where a tenant is running an experiment and want to define usage limits for that experiment; in this use case an experiment is modeled as a queue; which means tenants should be able to create/delete queues as they see fit.

## Timeline

- 2022-03-02T14:58:36Z · @ahg-g labels: added `priority/important-soon`
- 2022-03-02T14:59:15Z · @ahg-g referenced in PR [#80](https://github.com/kubernetes-sigs/kueue/pull/80)

### 2022-03-02T15:07:39Z · @denkensk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057036995)

1. Are we thinking of creating a default Queue after the ClusterQueue created?  It may be difficult because we don't know the namespace, maybe in default?  But this will make it easier for users to use

2. We need a more precise and detailed description so that users can distinguish between Queue and ClusterQueue when they first try to use Kueue.

### 2022-03-02T16:24:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057116440)

1. I don't think we should
2. For the most part, end users should only care about Queue. But yes, we need to make it clear in the documentation for admins to understand the difference.

+1 on renaming.

FYI @ArangoGutierrez for extra input.

### 2022-03-02T16:47:58Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057144339)

In HPC/Academia this is known as "Partitions" (see: https://slurm.schedmd.com/scontrol.html#lbAN) 

+1 renaming, just not to `ClusterQueue`

### 2022-03-02T16:51:18Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057147953)

But Partition is just limited to Slurm, I wouldn't say it is a common term.

What is the concern with ClusterQueue? we still want to align with k8s nomenclature

### 2022-03-02T17:32:17Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057192505)

I am thinking that this will look similar to RBAC role/ClusterRole implementation, and by doing so, I like the idea.

### 2022-03-02T17:42:07Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057201188)

yeah, we also have ResourceQuota and ClusterResourceQuota (from openshift)

### 2022-03-02T17:44:29Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057203231)

but that got me thinking, should they look similar? or at least share some fields in the API, similar to role/ClusterRole and the likes

### 2022-03-02T17:55:29Z · @ArangoGutierrez commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057212997)

Right now capacity and queue have a master-worker relation
- E.g like a ServiceAccount get's assigned to a Role via a RoleBinding

But planning the name be `ClusterQueue` , is based on the ClusterScoped/Namespaced point of view, so we should address that as well. 

- E.g you can not assign a Role to a ClusterRole

So moving to `ClusterQueue` name, to honor k8s naming conventions, should also consider the above

### 2022-03-02T18:06:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057223502)

Did you mean to say that QueuedWorkloads should only point to Queues, and not ClusterQueues? If so, I agree.

### 2022-03-02T18:07:54Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057224870)

> but that got me thinking, should they look similar?

I think they will look more similar when we implement Queue limits and budgets. However, maybe we wouldn't have all the flavor options, just total resources.

### 2022-03-02T18:08:23Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057225239)

not to derail the conversation but, `QueuedWorkloads` could be just `Workloads` that you assign to a Q (TODO conversation)

### 2022-03-02T18:22:11Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057240150)

We discussed this before and are planning to change it; I didn't do it yet because Workload is quite an overloaded term. QW is still easy to understand what we are referring to and replace in the code once we decide on a proper name. Any suggestions?

### 2022-03-02T18:27:38Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057244824)

If we rename to `ClusterQueue`, does it still make sense for a QW to be "assigned to a ClusterQueue"? Maybe the `QueuedWorkloadSpec` field could be renamed to `AssignedByClusterQueue`?

It makes a lot of sense for the field to just be a boolean to signal whether the QW is "assigned", but we need to store the name of the ClusterQ in case the Queue is deleted.

### 2022-03-02T18:35:10Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057252288)

Here is my proposal:
1. Rename `Capacity` to `ClusterQueue`
2. Introduce a field `assignment` in `QueuedWorkload`

```go
type QueuedWorkloadSpec struct {
  assignment *Assignment
}

type Assignment struct {
  ClusterQueue string
  PodFlavors []PodFlavor
}

type PodFlavor struct {
  Name string  // same names as spec.Pods
  ResourceFlavors map[corev1.ResourceName]string
}
```

### 2022-03-02T18:42:08Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057260876)

sounds good to me, I like the grouping of assignment into one place.

### 2022-03-02T18:56:49Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057272142)

if a queue is to a namespace, what a job is to a QW, why do we want to store the CQ in the WQ? 
I think we should be OK, with assuming that if a Q is deleted, it's WQ will be gone as well, no? as how jobs in a NS get deleted when the NS is deleted

### 2022-03-02T18:57:45Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057272938)

/assign
People can still comment while I'm on it, but I think I rather address this and #87 as part of the same effort.

- 2022-03-02T18:57:45Z · @k8s-ci-robot assigned @alculquicondor

### 2022-03-02T18:59:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057274453)

> I think we should be OK, with assuming that if a Q is deleted, it's WQ will be gone as well, no? as how jobs in a NS get deleted when the NS is deleted

Yes, I think they should be "gone" (more accurately, they are not considered in scheduling). But "assigned" workloads should continue running and being accounted for the CQ.

### 2022-03-02T19:04:48Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057278464)

oh running ones, sure, agree 
+1

### 2022-03-02T21:01:05Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057375649)

actually, should we rename `assignment`/`assigned` by `admission`/`admitted`?

### 2022-03-02T21:07:45Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/85#issuecomment-1057389342)

I have no complains about it

- 2022-03-04T20:29:57Z · @ahg-g changed the title from "Consider renaming Capacity to ClusterQueue"
- 2022-03-04T20:57:58Z · @alculquicondor referenced in PR [#95](https://github.com/kubernetes-sigs/kueue/pull/95)
- 2022-03-07T18:26:55Z · @k8s-ci-robot closed this (completed)
