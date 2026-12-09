---
kind: issue
number: 59
title: "Flavors with matching names should have identical labels/taints"
url: "https://github.com/kubernetes-sigs/kueue/issues/59"
state: closed
state_reason: completed
author: "ahg-g"
author_association: MEMBER
created: 2022-02-24T02:47:25Z
updated: 2022-03-21T22:22:47Z
closed: 2022-03-21T22:22:47Z
labels: ["kind/feature", "priority/important-longterm"]
milestone: null
assignees: ["ahg-g"]
participants: ["ahg-g", "alculquicondor"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [133]
reactions: 0
comments: 7
---

# Issue #59: Flavors with matching names should have identical labels/taints

## Description

A capacity can borrow resources from flavors matching the names of ones defined in the capacity. Those flavors with matching names should also have identical labels and taints.

One solution is to define a cluster-scoped object API that represents resource flavors that capacities refer to by name when setting a quota. It would look like this:

```
type ResourceFlavorSpec struct {  
  // the object name serves as the flavor name, e.g., nvidia-tesla-k80. 

  // resource is the resource name, e.g., nvidia.com/gpus.   
  Resource v1.ResourceName  

  // labels associated with this flavor. Those labels are matched against or  
  // converted to node affinity constraints on the workload’s pods.  
  // For example, cloud.provider.com/accelerator: nvidia-tesla-k80.  
  Labels map[string]string  

  // taints associated with this constraint that workloads must explicitly   
  // “tolerate” to be able to use this flavor.  
  // e.g., cloud.provider.com/preemptible="true":NoSchedule  
  Taints      []Taint
}
```

This will avoid duplicating labels/taints on each capacity and so makes it easier to create a cohort of capacities with similar resources. 

The downside is of course now we have another resource that the batch admin needs to deal with. But I expect that the number of flavors will typically be small.

## Timeline

- 2022-02-24T02:47:26Z · @ahg-g labels: added `kind/feature`, `priority/important-longterm`

### 2022-02-24T14:41:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1049928541)

I would add that the ResourceFlavor shouldn't be mandatory.

OTOH, that means that we should proceed with scheduling even if we can't find a matching ResourceFlavor object. This can lead to jobs scheduling on flavors they shouldn't, specially during restarts. Is this acceptable?

- 2022-02-24T16:38:51Z · @alculquicondor referenced in issue [#63](https://github.com/kubernetes-sigs/kueue/issues/63)

### 2022-03-01T20:47:03Z · @alculquicondor commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1055843518)

Are we settled on having a ResourceFlavor CRD?

### 2022-03-01T20:57:08Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1055849964)

I think we should do that, yes.

### 2022-03-01T21:00:28Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1055852181)

/assign

- 2022-03-01T21:00:29Z · @k8s-ci-robot assigned @alculquicondor
- 2022-03-02T18:50:29Z · @alculquicondor referenced in issue [#58](https://github.com/kubernetes-sigs/kueue/issues/58)

### 2022-03-02T18:57:11Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1057272427)

/unassign

leaving this for now (feel free to take it)

- 2022-03-02T18:57:11Z · @k8s-ci-robot unassigned @alculquicondor

### 2022-03-08T21:09:07Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1062211341)

/assign

- 2022-03-08T21:09:08Z · @k8s-ci-robot assigned @ahg-g

### 2022-03-14T17:47:30Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/59#issuecomment-1067112910)

I would delay this until after 0.0.1; I think it is more important to focus on testing and verifying scale now.

- 2022-03-17T02:20:12Z · @ahg-g referenced in PR [#123](https://github.com/kubernetes-sigs/kueue/pull/123)
- 2022-03-18T15:15:19Z · @ahg-g referenced in PR [#127](https://github.com/kubernetes-sigs/kueue/pull/127)
- 2022-03-19T16:56:18Z · @ahg-g referenced in PR [#133](https://github.com/kubernetes-sigs/kueue/pull/133)
- 2022-03-21T22:22:47Z · @k8s-ci-robot closed this (completed)
- 2022-08-03T20:08:55Z · @alculquicondor referenced in issue [#308](https://github.com/kubernetes-sigs/kueue/issues/308)
