---
kind: issue
number: 231
title: "maintain the same type of passed in parameters in clusterQueueImpl"
url: "https://github.com/kubernetes-sigs/kueue/issues/231"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-04-26T14:10:08Z
updated: 2022-05-04T14:06:24Z
closed: 2022-05-04T14:06:23Z
labels: ["kind/cleanup"]
milestone: null
assignees: []
participants: ["alculquicondor", "kerthcet", "Shivansh2407"]
mentioned: ["ahg-g", "alculquicondor", "kerthcet", "shivansh2407"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 8
---

# Issue #231: maintain the same type of passed in parameters in clusterQueueImpl

## Description

**What would you like to be cleaned**:
currently the type of enqueue elements in clusterQueueImpl are different as belows., some are `*kueue.Workload`, and the others are `*workload.Info`, should we change to the same type for connsistency?
```
func (c *ClusterQueueImpl) PushOrUpdate(w *kueue.Workload) {
	info := workload.NewInfo(w)
	c.heap.PushOrUpdate(info)
}

func (c *ClusterQueueImpl) Delete(w *kueue.Workload) {
	c.heap.Delete(workload.Key(w))
}

func (c *ClusterQueueImpl) RequeueIfNotPresent(wInfo *workload.Info, _ bool) bool {
	return c.pushIfNotPresent(wInfo)
}
```
**Why is this needed**:

## Timeline

- 2022-04-26T14:10:08Z · @kerthcet labels: added `kind/cleanup`

### 2022-04-26T14:10:40Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1109846995)

cc @ahg-g @alculquicondor

- 2022-04-26T14:11:30Z · @kerthcet changed the title from "maintain the same type of enqueue elements in clusterQueueImpl"
- 2022-04-26T14:11:46Z · @kerthcet changed the title from "maintain the same type of parameters in clusterQueueImpl"

### 2022-05-03T04:07:02Z · @Shivansh2407 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1115722464)

Hey @kerthcet, would like to take up this issue. Let me know if this has been fixed or is being worked upon, else I'll fix it up and raise a PR.

### 2022-05-03T04:11:03Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1115724078)

Thanks @Shivansh2407 , but it's still in discussion, if this is accepted, you can take it as you can. cc @alculquicondor as the first author.

### 2022-05-03T04:41:09Z · @Shivansh2407 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1115736160)

Cool ok, do keep me updated on this. Also, if there is some public discussion on this, I would like to be a part of that as well. Thanks!

### 2022-05-03T13:20:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1116089619)

This is kind of intentional. When inserting an element for the first time, it seemed appropriate to handle the creation of workload.Info within the function.

But when trying to re-queue, you might want to keep the same object, as it might carry number of retries, last scheduling attempt or other metadata that we don't want to override.

### 2022-05-04T14:05:57Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1117356442)

#162 has more details of a complete solution

### 2022-05-04T14:06:14Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1117356767)

/close

Let's move the discussion there.

- 2022-05-04T14:06:24Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/231#issuecomment-1117356948)
- 2022-05-04T14:06:24Z · @k8s-ci-robot closed this (completed)
