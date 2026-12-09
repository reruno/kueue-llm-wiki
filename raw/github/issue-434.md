---
kind: issue
number: 434
title: "Make ClusterQueue.spec.queuingStrategy immutable"
url: "https://github.com/kubernetes-sigs/kueue/issues/434"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-11-23T19:02:49Z
updated: 2022-12-07T13:19:09Z
closed: 2022-12-07T13:17:20Z
labels: ["kind/feature"]
milestone: null
assignees: ["nayihz"]
participants: ["alculquicondor", "kannon92", "nayihz"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 5
---

# Issue #434: Make ClusterQueue.spec.queuingStrategy immutable

## Description

**What would you like to be added**:

Make the field immutable in the webhook.

**Why is this needed**:

The current implementation doesn't support changing the strategy. Since requeing everything might be costly, it's better to explicitly require the user to recreate the ClusterQueue if that's the desired behavior.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-11-23T19:02:49Z · @alculquicondor labels: added `kind/feature`
- 2022-11-25T18:59:37Z · @ahg-g changed the title from "Make ClusterQueue.spec.queuingStrategy inmutable "

### 2022-12-01T10:29:45Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/434#issuecomment-1333550206)

In k8s 1.25, we can do this by add 
```
--- a/apis/kueue/v1alpha2/clusterqueue_types.go
+++ b/apis/kueue/v1alpha2/clusterqueue_types.go
@@ -134,6 +134,7 @@ type ClusterQueueSpec struct {
        // admitting newer workloads that fit existing quota.
        //
        // +kubebuilder:default=BestEffortFIFO
+       // +kubebuilder:validation:XValidation:rule="self == oldSelf",message="Value is immutable"
        // +kubebuilder:validation:Enum=StrictFIFO;BestEffortFIFO
        QueueingStrategy QueueingStrategy `json:"queueingStrategy,omitempty"`
```
refs: https://kubernetes.io/blog/2022/09/29/enforce-immutability-using-cel/

### 2022-12-01T14:12:48Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/434#issuecomment-1333829332)

That's awesome!
For now, we want to support 1.23+ though.

### 2022-12-01T14:25:33Z · @nayihz commented · [link](https://github.com/kubernetes-sigs/kueue/issues/434#issuecomment-1333846553)

/assign

- 2022-12-01T14:25:34Z · @k8s-ci-robot assigned @nayihz
- 2022-12-03T03:17:47Z · @nayihz referenced in PR [#456](https://github.com/kubernetes-sigs/kueue/pull/456)

### 2022-12-07T13:17:15Z · @kannon92 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/434#issuecomment-1340955447)

I think we can close due to https://github.com/kubernetes-sigs/kueue/pull/456

/close

- 2022-12-07T13:17:20Z · @k8s-ci-robot closed this (completed)
- 2022-12-07T13:17:21Z · @k8s-ci-robot (bot): @kannon92: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/434#issuecomment-1340955580)
- 2023-04-10T11:38:46Z · @nayihz referenced in kubernetes/org issue [#4154](https://github.com/kubernetes/org/issues/4154)
