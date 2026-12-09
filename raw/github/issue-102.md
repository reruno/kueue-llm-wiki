---
kind: issue
number: 102
title: "Set pending condition on QueuedWorkload with message"
url: "https://github.com/kubernetes-sigs/kueue/issues/102"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2022-03-08T19:33:20Z
updated: 2022-03-29T20:15:18Z
closed: 2022-03-29T20:15:16Z
labels: ["kind/feature"]
milestone: null
assignees: ["ArangoGutierrez"]
participants: ["ahg-g", "alculquicondor", "ArangoGutierrez"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 14
---

# Issue #102: Set pending condition on QueuedWorkload with message

## Description

A queued workload can be pending for several reasons:

- The Queue doesn't exist
- The ClusterQueue doesn't exist
- The QW's namespace is not allowed by the ClusterQueue
- The workload was attempted for scheduling but it didn't fit.

We need to find a way to set this information.

Probably the first 2 can happen in the queuedworkload_controller, after every update.
The other 2 should probably during scheduling.

/kind feature

## Timeline

- 2022-03-08T19:33:21Z · @k8s-ci-robot labels: added `kind/feature`
- 2022-03-08T19:33:32Z · @alculquicondor referenced in PR [#97](https://github.com/kubernetes-sigs/kueue/pull/97)

### 2022-03-08T21:00:59Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1062204274)

I think this can help with #88 as well

- 2022-03-08T21:14:36Z · @alculquicondor referenced in issue [#91](https://github.com/kubernetes-sigs/kueue/issues/91)

### 2022-03-08T21:20:04Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1062223020)

/help

- 2022-03-08T21:20:07Z · @k8s-ci-robot labels: added `help wanted`

### 2022-03-08T21:24:30Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1062226554)

/assign

- 2022-03-08T21:24:31Z · @k8s-ci-robot assigned @ArangoGutierrez
- 2022-03-09T13:45:07Z · @ArangoGutierrez referenced in PR [#105](https://github.com/kubernetes-sigs/kueue/pull/105)

### 2022-03-16T13:02:44Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1069103620)

is this still in progress?

### 2022-03-16T13:16:55Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1069117877)

yes, will take back on this. I have been busy and #101 distracted me for a bit

### 2022-03-16T13:17:34Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1069118526)

sg, thanks, I will remove the help tag then.

/remove-help

- 2022-03-16T13:17:35Z · @k8s-ci-robot labels: removed `help wanted`

### 2022-03-17T15:27:25Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1070983255)

Working on this today

### 2022-03-17T15:52:39Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1071006257)

Question:
Why  https://github.com/kubernetes-sigs/kueue/blob/main/api/v1alpha1/queuedworkload_types.go#L96 is a map and not an array?

- 2022-03-17T16:18:51Z · @ArangoGutierrez referenced in PR [#125](https://github.com/kubernetes-sigs/kueue/pull/125)

### 2022-03-17T18:27:13Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1071189546)

which field? I think the lines in the file moved.

### 2022-03-17T19:01:59Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1071225205)

```go
// QueuedWorkloadStatus defines the observed state of QueuedWorkload
type QueuedWorkloadStatus struct {
	// conditions hold the latest available observations of the QueuedWorkload
	// current state.
	// +optional
	// +listType=map
	// +listMapKey=type
	Conditions []QueuedWorkloadCondition `json:"conditions,omitempty"`
}
```
Why is a map, if we want to keep the conditions as an array in the order they occur

### 2022-03-17T19:36:04Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1071269907)

And we have been treating that var like an array in places where the conditions are set.

### 2022-03-17T20:09:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1071343782)

The order shouldn't matter. Each condition has a timestamp.

- 2022-03-24T16:12:26Z · @ArangoGutierrez referenced in PR [#147](https://github.com/kubernetes-sigs/kueue/pull/147)

### 2022-03-29T20:15:05Z · @ArangoGutierrez commented · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1082331699)

https://github.com/kubernetes-sigs/kueue/pull/150 should be enough to close this one
/close

- 2022-03-29T20:15:16Z · @k8s-ci-robot closed this (completed)
- 2022-03-29T20:15:17Z · @k8s-ci-robot (bot): @ArangoGutierrez: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/102#issuecomment-1082331854)
