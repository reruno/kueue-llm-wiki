---
kind: issue
number: 58
title: "Validating that flavors of a resource are different"
url: "https://github.com/kubernetes-sigs/kueue/issues/58"
state: open
author: "ahg-g"
author_association: MEMBER
created: 2022-02-24T02:25:35Z
updated: 2022-07-14T14:52:47Z
closed: null
labels: ["kind/feature", "priority/important-soon", "lifecycle/frozen"]
milestone: null
assignees: []
participants: ["ahg-g", "alculquicondor", "denkensk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #58: Validating that flavors of a resource are different

## Description

What if we validate that the flavors of a resource in a capacity have at least on common label key with different values?

This practically forces that each flavor is pointing to different sets of nodes.

## Timeline

- 2022-02-24T02:25:35Z · @ahg-g labels: added `kind/feature`, `priority/important-soon`

### 2022-02-24T02:52:07Z · @denkensk commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1049443035)

Is the "common label key" officially defined or user-defined ?

### 2022-02-24T13:03:37Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1049837317)

User defined, we can validate that on create.

### 2022-02-24T15:15:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1049961876)

I worry that this could be limiting. In GKE, we don't have a label for non-spot VMs. They are rather defined by the absence of the label. Should we add a label selector instead?

I suspect there might be similar scenarios in other environments.

### 2022-03-01T19:34:06Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1055787320)

Let me state the problem that I am trying to solve with this: 

We need to force the scheduler to place the pods on the selected flavor; currently this is done by injecting node affinity of the selected flavor labels, if a common label doesn't exist, then there is nothing forcing the scheduler to comply with Kueue's decision.

We discussed adding a selector to flavors instead of labels at the beginning; which would allow having `NotIn` selectors for the flavors that don't have the selected label, but I think selector is not intuitive to think about in this context and is not synonym with how we do that for nodes (which in a sense represent resource flavors).

Ideally flavors should have labels that uniquely distinguishes them, perhaps for flavors with missing labels we inject `NotIn` affinity constraints.

### 2022-03-02T18:50:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1057267571)

We can have "flavors have labels that uniquely distinguish them" as a best practice, but it's actually not trivial to enforce if we add a ResourceFlavor CRD #59.

To increase generality of the API, we could still have a label selector but limit the operators to the ones that make sense.

>  is not synonym with how we do that for nodes (which in a sense represent resource flavors).

Can you expand on this?

### 2022-03-15T21:15:48Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1068480542)

My problem is this: flavors look very artificial if we don't force that they are distinct and map to different types of nodes.  For example, even if we define a taint for spot flavor, without unique labels, jobs assigned to this flavor could land on on-demand nodes, this is not a good experience.

> To increase generality of the API, we could still have a label selector but limit the operators to the ones that make sense.

hmm, this will allow flavors with overlapping nodes and not necessarily force that flavors are different.

> Can you expand on this?

I think of different flavors as different types of nodes. We don't identify nodes with selectors, we do with labels.

Mapping flavors to different node types will be the most common case to using flavors, and I feel we need to be opinionated about it and I also think this will offer better out of the box experience.

### 2022-03-16T13:03:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1069104665)

> I feel we need to be opinionated about it and I also think this will offer better out of the box experience.

How much of it should actually be enforced vs stated as best practices.

Since we are going to split ResourceFlavors into a CRD, it don't think it's easy to enforce.

### 2022-03-16T13:10:31Z · @ahg-g commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1069111052)

> How much of it should actually be enforced vs stated as best practices.

I think it needs to be enforced, at least the default should be to enforce it.

> Since we are going to split ResourceFlavors into a CRD, it don't think it's easy to enforce.

A bit aggressive, but we can do the following: each flavor will have a label added using a common key (`flavor.kueue.x-k8s.io/${resource}`) and a value of the flavor name (were ${resource} is "cpu", "memory" etc.).

- 2022-06-14T14:11:47Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1155241821)
- 2022-06-14T14:11:49Z · @k8s-ci-robot labels: added `lifecycle/stale`
- 2022-07-14T14:46:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1184539649)
- 2022-07-14T14:46:54Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2022-07-14T14:52:46Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/58#issuecomment-1184545992)

/lifecycle frozen

- 2022-07-14T14:52:47Z · @k8s-ci-robot labels: added `lifecycle/frozen`; removed `lifecycle/rotten`
