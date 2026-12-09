---
kind: issue
number: 1420
title: "code refactor for `findFlavorForResourceGroup`"
url: "https://github.com/kubernetes-sigs/kueue/issues/1420"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2023-12-07T09:23:09Z
updated: 2024-02-15T12:19:48Z
closed: 2024-02-15T12:19:48Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "kerthcet", "lowang-bh"]
mentioned: ["lowang-bh"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1718]
reactions: 0
comments: 3
---

# Issue #1420: code refactor for `findFlavorForResourceGroup`

## Description

**What would you like to be cleaned**:

This is how this function looks like:
```
func (a *Assignment) findFlavorForResourceGroup(
	log logr.Logger,
	rg *cache.ResourceGroup,
	requests workload.Requests,
	resourceFlavors map[kueue.ResourceFlavorReference]*kueue.ResourceFlavor,
	cq *cache.ClusterQueue,
	spec *corev1.PodSpec,
	lastAssignment int) (ResourceAssignment, *Status) {
}
```

So many parameters and the naming is meaningless, which make the code hard to read now, we should try to reduce the parameters or at least make this field names easy for understanding.

**Why is this needed**:

Maintainability.

## Timeline

- 2023-12-07T09:23:10Z · @kerthcet labels: added `kind/cleanup`

### 2023-12-07T09:23:39Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1420#issuecomment-1844982178)

There maybe other functions as well.

### 2023-12-10T14:41:08Z · @lowang-bh commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1420#issuecomment-1848983726)

/assign

- 2023-12-10T14:41:10Z · @k8s-ci-robot assigned @lowang-bh

### 2024-02-09T20:00:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1420#issuecomment-1936526066)

/unassign @lowang-bh 
/assign

- 2024-02-09T20:00:17Z · @k8s-ci-robot unassigned @lowang-bh
- 2024-02-09T20:00:17Z · @k8s-ci-robot assigned @alculquicondor
- 2024-02-09T20:08:36Z · @alculquicondor referenced in PR [#1718](https://github.com/kubernetes-sigs/kueue/pull/1718)
- 2024-02-15T12:19:48Z · @k8s-ci-robot closed this (completed)
