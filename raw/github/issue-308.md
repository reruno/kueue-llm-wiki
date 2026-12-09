---
kind: issue
number: 308
title: "Validate resources that share the same flavors in a ClusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/308"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-07-29T20:20:32Z
updated: 2022-08-15T14:54:14Z
closed: 2022-08-15T14:54:14Z
labels: ["kind/feature", "priority/important-soon"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [326]
reactions: 0
comments: 7
---

# Issue #308: Validate resources that share the same flavors in a ClusterQueue

## Description

This is a spinoff from https://github.com/kubernetes-sigs/kueue/issues/167#issuecomment-1180786466, and a pre-requisite for #296

We need to validate that, in a ClusterQueue *two resources either have completely different flavors or they must share all flavors, in the same order*

## Timeline

### 2022-07-29T20:21:20Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1199917549)

/kind feature

- 2022-07-29T20:21:21Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-07-29T20:22:05Z · @alculquicondor referenced in PR [#296](https://github.com/kubernetes-sigs/kueue/pull/296)

### 2022-08-01T11:22:15Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1201069497)

> in a ClusterQueue two resources either have completely different flavors

Why? This is too strict. I think this is similar to cluster autoscaler, when scaling up, we may have some kinds of nodes as the first choice, but we may still have fallback choices in case of insufficient of the preference ones. They maybe general nodes(compared to high-performance nodes), pay-as-you-go ones or preemptible instances. This kind of nodes can be shared by different node pools. 

In terms of flavors, it's same, we may have some kinds of nodes for general usage which referenced by a special flavor and meets the requirements of different resources.

Some immature ideas, is it possible to add `quota` to resourceFlavor instead of clusterQueue, the resourceFlavor refers to special type of resources, quota can also be part of the resource properties. Currently, resourceFlavor only plays a role as `nodeAffinity`, which can also achieved by other ways like pod's selector. It seems we haven't leverage it totally.

### 2022-08-03T20:08:55Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1204423771)

I think the idea wasn't clear. With the proposal, this should be possible (removing the quotas just to show the point):

```yaml
  resources:
  - name: "cpu"
    flavors: ["spot", "ondemand"]
  - name: "memory"
    flavors: ["spot", "ondemand"]
  - name: "example.com/gpu"
    flavors: ["a100", "t4", "k80"]
```

In this case, CPU and memory are coupled together. When a workload is assigned to this ClusterQueue, it would be given the same flavor for CPU and memory. The next workload could get a different flavor, but it needs to be the same for CPU and memory as well.

Achieving this coupling would be difficult if we allowed something like this:

```yaml
  - name: "cpu"
    flavors: ["spot", "ondemand"]
  - name: "memory"
    flavors: ["spot", "default"]
```

Note that the limitation is within one ClusterQueue. If there is another ClusterQueue in which CPU and memory don't need to be coupled, they can use different flavors.

> Some immature ideas, is it possible to add quota to resourceFlavor instead of clusterQueue, the resourceFlavor refers to special type of resources, quota can also be part of the resource properties. Currently, resourceFlavor only plays a role as nodeAffinity, which can also achieved by other ways like pod's selector. It seems we haven't leverage it totally.

See the motivation for ResourceFlavor here: https://github.com/kubernetes-sigs/kueue/issues/59

Basically putting the node labels in a separate object prevents multiple ClusterQueues from definining the same flavor but with different labels.

### 2022-08-09T08:03:18Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1209048164)

Still think we should allow this configurations.
```
  - name: "cpu"
    flavors: ["spot", "on-demand"]
  - name: "memory"
    flavors: ["spot", "default", "on-demand"]
```
This is actually a fallback strategy, common in use.

pseudo-code below:
```
loop:
for podSet in TotalRequests {
    qualifiedFlavors, ok := findFlavorsMeetThePodSetResourceRequirements()
    if !ok {
        return error
    }
    
    for flavor in qualifiedFlavors {
            if meetResourceQuotaRequirements {
                assignFlavors()
                break loop
            } else {
                continue
            }
    }

    if haveCohort {
        for flavor in qualifiedFlavors {
              ok = borrowFlavorSpecifiedResources()
              if ok {
                  assignFlavors()
                      break loop
                  }
               return error
        }
    }
}
```

### 2022-08-09T13:51:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1209410411)

That particular example doesn't make sense to me: "spot" and "on-demand" are the opposite, and thus they cover all the possibilities. Also, why wouldn't "cpu": ["spot", "default", "on-demand"] not make sense?
In which case you could assign "cpu": "spot", "memory": "default"?

### 2022-08-11T20:02:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1212432183)

/assign

- 2022-08-11T20:02:13Z · @k8s-ci-robot assigned @alculquicondor
- 2022-08-11T20:04:31Z · @alculquicondor referenced in issue [#222](https://github.com/kubernetes-sigs/kueue/issues/222)

### 2022-08-11T20:55:41Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/308#issuecomment-1212483852)

/priority important-soon

- 2022-08-11T20:55:43Z · @k8s-ci-robot labels: added `priority/important-soon`
- 2022-08-12T16:03:24Z · @alculquicondor referenced in PR [#326](https://github.com/kubernetes-sigs/kueue/pull/326)
- 2022-08-15T14:54:14Z · @k8s-ci-robot closed this (completed)
