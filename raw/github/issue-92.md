---
kind: issue
number: 92
title: "Make sure assumed workloads are deleted when the object is deleted"
url: "https://github.com/kubernetes-sigs/kueue/issues/92"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-03T19:16:04Z
updated: 2022-03-09T14:47:13Z
closed: 2022-03-09T14:47:12Z
labels: ["kind/bug"]
milestone: null
assignees: ["denkensk"]
participants: ["alculquicondor", "denkensk"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #92: Make sure assumed workloads are deleted when the object is deleted

## Description

Since the scheduler works on a snapshot, it's possible that a workload is deleted between the time we get it from a queue and when we assume it.

We should check the client cache before Assuming a workload to make sure it still exists.

Also, when a workload is deleted, we should clear the cache even if the workload API object is not assigned (regardless of DeleteStateUnknown). This is because the workload could be deleted between the time the scheduler Assumes a workload and it updates the assignment in the API.

/kind bug

## Timeline

- 2022-03-03T19:16:05Z · @k8s-ci-robot labels: added `kind/bug`

### 2022-03-08T03:18:28Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/92#issuecomment-1061364456)

/assign

- 2022-03-08T03:18:29Z · @k8s-ci-robot assigned @denkensk
- 2022-03-08T03:58:12Z · @denkensk referenced in PR [#100](https://github.com/kubernetes-sigs/kueue/pull/100)

### 2022-03-09T02:44:10Z · @denkensk commented · [link](https://github.com/kubernetes-sigs/kueue/issues/92#issuecomment-1062499511)

Is it still needed ?

### 2022-03-09T14:47:02Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/92#issuecomment-1062996735)

I think I'm convinced now that there is no bug, because we Forget the assumption if the API update fails.

/close

- 2022-03-09T14:47:12Z · @k8s-ci-robot closed this (completed)
- 2022-03-09T14:47:13Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/92#issuecomment-1062996901)
