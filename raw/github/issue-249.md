---
kind: issue
number: 249
title: "resourceFlavor can't be deleted unless no clusterQueue references it"
url: "https://github.com/kubernetes-sigs/kueue/issues/249"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-05-06T02:27:46Z
updated: 2022-07-06T13:34:51Z
closed: 2022-07-06T13:34:51Z
labels: ["kind/feature"]
milestone: null
assignees: ["kerthcet"]
participants: ["kerthcet", "nayihz"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [263]
reactions: 0
comments: 5
---

# Issue #249: resourceFlavor can't be deleted unless no clusterQueue references it

## Description

**What would you like to be added**:
When we deleting resourceFlavor, we should make sure there's no cluster queue references it.

Refer to discussion here: https://github.com/kubernetes-sigs/kueue/pull/230#discussion_r862497340

**Why is this needed**:
Prevent potential bug.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-05-06T02:27:46Z · @kerthcet labels: added `kind/feature`

### 2022-05-06T02:28:11Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/249#issuecomment-1119205728)

/assign

- 2022-05-06T02:28:12Z · @k8s-ci-robot assigned @kerthcet
- 2022-05-06T02:28:46Z · @kerthcet referenced in PR [#230](https://github.com/kubernetes-sigs/kueue/pull/230)

### 2022-05-09T13:18:46Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/249#issuecomment-1121091968)

When we deleting resourceFlavor and find that there is a `ClusterQueue` referencing it, we should add a `finalizer` to it and then watch clusterqueue `Delete Event` until we can delete this `resourceFlavor` completely, is it right?

### 2022-05-10T03:48:51Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/249#issuecomment-1121860784)

> When we deleting resourceFlavor and find that there is a `ClusterQueue` referencing it, we should add a `finalizer` to it and then watch clusterqueue `Delete Event` until we can delete this `resourceFlavor` completely, is it right?

yes and more details:
- [ ] add `finalizer` to resourceFlavor controller, flavors can only be deleted when there's no `ClusterQueue` referencing it
- [ ] only a ClusterQueue which references the flavor has no admitted workloads, then we can delete the flavor.

### 2022-05-10T12:14:31Z · @nayihz commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/249#issuecomment-1122311301)

Thanks for your detailed explanation.
If you haven't started doing it, would you mind letting me try to work on it?

### 2022-05-10T14:19:08Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/249#issuecomment-1122461462)

emm, actually, I have finished most part of the work already.

- 2022-05-14T11:19:41Z · @kerthcet referenced in PR [#263](https://github.com/kubernetes-sigs/kueue/pull/263)
- 2022-07-06T13:34:51Z · @k8s-ci-robot closed this (completed)
