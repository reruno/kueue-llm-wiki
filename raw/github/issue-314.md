---
kind: issue
number: 314
title: "Allow the upscale but block the downscale in clusterQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/314"
state: open
author: kerthcet
author_association: MEMBER
created: 2022-08-08T04:15:43Z
updated: 2022-08-11T20:55:00Z
closed: null
labels: ["kind/feature", "priority/backlog", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #314: Allow the upscale but block the downscale in clusterQueue

## Description

**What would you like to be added**:

We should : 

1. Allow the upscale in clusterQueue, like 
- [ ] Add new resources/flavors
- [ ] Scale up the size of flavors

2. Block the downscale in clusterQueue, like 
- [ ] Remove resources, including flavors unless the flavor is not in use.
- [ ] Scale down the size of flavors unless the flavor is not in use.

We can check that in `cq.UsedResources`.

**Why is this needed**:

More scaleable.

**Completion requirements**:

This enhancement requires the following artifacts:

- [x] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-08-08T04:15:43Z · @kerthcet labels: added `kind/feature`
- 2022-08-08T10:35:51Z · @kerthcet changed the title from "Ensure the upscale but the downscale in clusterQueue "
- 2022-08-08T10:36:00Z · @kerthcet changed the title from "Allow the upscale block the downscale in clusterQueue "

### 2022-08-08T14:49:43Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/314#issuecomment-1208230354)

I don't think we should block downscale, or at least it should be more flexible.

Once we have preemption support, when downscaling, we could start suspending some workloads if the quota is being violated.

Maybe we could look at the current state of the cache and only allow dowscale if the quota wouldn't be violated with the active workloads, as you say. However, we would be limiting the ability of a cluster administrator to quickly scale down resources if there is some sort of emergency.

### 2022-08-09T00:29:23Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/314#issuecomment-1208756970)

Well, it's just a startup and based on the current implements. Maybe we can delay this until we implement the preemption.

### 2022-08-11T20:54:58Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/314#issuecomment-1212483239)

/lifecycle frozen
/priority backlog

- 2022-08-11T20:55:00Z · @k8s-ci-robot labels: added `priority/backlog`, `lifecycle/frozen`
- 2023-05-05T18:48:15Z · @tenzen-y referenced in issue [#746](https://github.com/kubernetes-sigs/kueue/issues/746)
