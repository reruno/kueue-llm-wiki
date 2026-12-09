---
kind: issue
number: 891
title: "Add nodeSelectors when ClusterQueue has quota for Pods"
url: "https://github.com/kubernetes-sigs/kueue/issues/891"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-06-22T19:26:25Z
updated: 2023-06-26T15:28:32Z
closed: 2023-06-26T15:28:31Z
labels: ["kind/feature"]
milestone: null
assignees: ["trasc"]
participants: ["alculquicondor", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [895]
reactions: 0
comments: 8
---

# Issue #891: Add nodeSelectors when ClusterQueue has quota for Pods

## Description

**What would you like to be added**:

If a ClusterQueue defines quota for pods, and the ResourceFlavor has nodeLabels, the nodeSelectors should be applied to the Job.

**Why is this needed**:

It is already surprising that we don't add nodeSelectors if a Job doesn't define requests. But this is semantically correct, because flavors are ssociated to specific resources.

But if the ClusterQueue is managing quota for pods explicitly, then we should apply the nodeSelectors because the Pod itself is a resource.

**Completion requirements**:

Add an integration test for this.

And documentation.

## Timeline

- 2023-06-22T19:26:25Z · @alculquicondor labels: added `kind/feature`

### 2023-06-22T19:26:37Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1603200938)

/assign @trasc

- 2023-06-22T19:26:39Z · @k8s-ci-robot assigned @trasc
- 2023-06-23T10:00:37Z · @trasc referenced in PR [#895](https://github.com/kubernetes-sigs/kueue/pull/895)

### 2023-06-23T10:16:29Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1604059201)

#895 adds some tests (e2e and integration) to check this, it works as expected.

The bigger problem in my opinion is 
> It is already surprising that we don't add nodeSelectors if a Job doesn't define requests. But this is semantically correct, because flavors are ssociated to specific resources.

case in which, for me is more logical to have  kueue admit the workload in the first available flavor and propagate the node selectors instead of letting the job "run wild" in the cluster.

### 2023-06-23T12:44:39Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1604231754)

Yes, but flavors are associated to resource requests. We don't have any flavors to assign if the Job doesn't require any requests.

Hence why we added support for pod quota.

### 2023-06-23T14:34:19Z · @trasc commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1604372160)

Having two actors `A` and `B` sharing the same cluster and having `cqA` and `cqB` which are using resource flavors `rfA` and `rfB`, which will identify two different sets of nodes `nodesA` and `nodesB`. When a workload associated `A` is admitted it should go to one of the nodes in `nodesA` , regardless of the declared resource usage since the actual (runtime) usage will never be 0.

### 2023-06-23T14:35:07Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1604373184)

But where should we deduce the flavors from?

### 2023-06-23T14:35:49Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1604374128)

Just get the first one  (for start).

### 2023-06-23T14:38:47Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1604378298)

I'm not a fan of such an implicit behavior. Users should be setting pod quota if they really don't care about requests.

### 2023-06-26T08:36:30Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/891#issuecomment-1606978286)

The problem in this scenario is the the lack of configuration by `A` can have runtime side effects for `B`.

- 2023-06-26T15:28:32Z · @k8s-ci-robot closed this (completed)
