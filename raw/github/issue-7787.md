---
kind: issue
number: 7787
title: "v1beta2: Decouple FairSharingStatus from LocalQueue"
url: "https://github.com/kubernetes-sigs/kueue/issues/7787"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-11-20T20:19:53Z
updated: 2025-11-21T07:10:35Z
closed: 2025-11-21T07:10:35Z
labels: ["kind/feature"]
milestone: null
assignees: ["tenzen-y"]
participants: ["tenzen-y"]
mentioned: ["mimowo", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7793]
reactions: 0
comments: 3
---

# Issue #7787: v1beta2: Decouple FairSharingStatus from LocalQueue

## Description

**What would you like to be added**:
I would propose uncommonizing FaireSharingStatus: https://github.com/kubernetes-sigs/kueue/blob/8c3ed54cacceec656dea21fc615adf41e251e0c8/apis/kueue/v1beta2/fairsharing_types.go#L49-L63

So, my proposal is introducing the following typed:

1. The LocalQueueFairSharingStatus for LocalQueue.

```go
// LocalQueueFairSharingStatus contains the information about the current status of Fair Sharing.
type LocalQueueFairSharingStatus struct {
	// weightedShare represents the maximum of the ratios of usage
	// above nominal quota to the lendable resources in the
	// Cohort, among all the resources provided by the Node, and
	// divided by the weight.  If zero, it means that the usage of
	// the Node is below the nominal quota.  If the Node has a
	// weight of zero and is borrowing, this will return
	// 9223372036854775807, the maximum possible share value.
	// +required
	WeightedShare int64 `json:"weightedShare"`

	// admissionFairSharingStatus represents information relevant to the Admission Fair Sharing
	// +optional
	AdmissionFairSharingStatus *AdmissionFairSharingStatus `json:"admissionFairSharingStatus,omitempty"`
}
```

1. The FairSharingStatus for ClusterQueue and Cohort

```go
// FairSharingStatus contains the information about the current status of Fair Sharing.
type FairSharingStatus struct {
	// weightedShare represents the maximum of the ratios of usage
	// above nominal quota to the lendable resources in the
	// Cohort, among all the resources provided by the Node, and
	// divided by the weight.  If zero, it means that the usage of
	// the Node is below the nominal quota.  If the Node has a
	// weight of zero and is borrowing, this will return
	// 9223372036854775807, the maximum possible share value.
	// +required
	WeightedShare int64 `json:"weightedShare"`
}
```

**Why is this needed**:
Currently, LocalQueue, ClusterQueue, and Cohort use a commonized `FairSharingStatus` object, but in the ClusterQueue and Cohort cases, the `admissionFairSharingStatus` has never been used.

We should remove the never-used fields.
However, these fields have already been released for the v1beta1 API. So, we can work on this improvement only for v1beta2.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-11-20T20:19:54Z · @tenzen-y labels: added `kind/feature`

### 2025-11-20T20:20:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7787#issuecomment-3559900235)

cc @mimowo @PBundyra

### 2025-11-20T20:25:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7787#issuecomment-3559917976)

The LocalQueue controller has AFS status involving mechanism in https://github.com/kubernetes-sigs/kueue/blob/8c3ed54cacceec656dea21fc615adf41e251e0c8/pkg/controller/core/localqueue_controller.go#L263-L274

But, ClusterQueue and Cohort controllers do not have such mechanisms:
https://github.com/kubernetes-sigs/kueue/blob/8c3ed54cacceec656dea21fc615adf41e251e0c8/pkg/controller/core/cohort_controller.go#L169-L177
https://github.com/kubernetes-sigs/kueue/blob/8c3ed54cacceec656dea21fc615adf41e251e0c8/pkg/controller/core/clusterqueue_controller.go#L564-L578
because AFS will be computed based on LocalQueue usage.

### 2025-11-20T21:05:48Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7787#issuecomment-3560044841)

tentatively
/assign

- 2025-11-20T21:05:50Z · @k8s-ci-robot assigned @tenzen-y
- 2025-11-20T23:49:43Z · @tenzen-y referenced in PR [#7793](https://github.com/kubernetes-sigs/kueue/pull/7793)
- 2025-11-21T07:10:35Z · @k8s-ci-robot closed this (completed)
