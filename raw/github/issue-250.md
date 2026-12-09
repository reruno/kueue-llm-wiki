---
kind: issue
number: 250
title: "add condition field to ClusterQueueStatus"
url: "https://github.com/kubernetes-sigs/kueue/issues/250"
state: closed
state_reason: completed
author: kerthcet
author_association: MEMBER
created: 2022-05-06T06:15:59Z
updated: 2022-12-22T19:59:28Z
closed: 2022-12-22T19:59:28Z
labels: ["kind/feature", "priority/backlog"]
milestone: null
assignees: ["tenzen-y"]
participants: ["ahg-g", "alculquicondor", "kerthcet", "tenzen-y"]
mentioned: ["ahg-g", "kerthcet", "tenzen-y"]
issue_type: null
parent: null
sub_issues: []
closed_by: [415]
reactions: 0
comments: 17
---

# Issue #250: add condition field to ClusterQueueStatus

## Description

**What would you like to be added**:
Add condition field to ClusterQueueStatus, like `WorkloadCondition`.

**Why is this needed**:
Not distant future, we have ClusterQueue status (pending vs active) in internal(after https://github.com/kubernetes-sigs/kueue/pull/230), we should reflect the status in ClusterQueue object, which is helpful to check the explicit condition of ClusterQueue.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2022-05-06T06:15:59Z · @kerthcet labels: added `kind/feature`
- 2022-05-06T06:19:25Z · @kerthcet referenced in PR [#230](https://github.com/kubernetes-sigs/kueue/pull/230)

### 2022-05-06T14:15:05Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1119670306)

This requires an API change

### 2022-05-15T05:55:39Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1126866851)

API Design details here:
```
type ClusterQueueStatus struct {
	// usedResources are the resources (by flavor) currently in use by the
	// workloads assigned to this clusterQueue.
	// +optional
	UsedResources UsedResources `json:"usedResources"`

	// PendingWorkloads is the number of workloads currently waiting to be
	// admitted to this clusterQueue.
	// +optional
	PendingWorkloads int32 `json:"pendingWorkloads"`

	// AdmittedWorkloads is the number of workloads currently admitted to this
	// clusterQueue and haven't finished yet.
	// +optional
	AdmittedWorkloads int32 `json:"admittedWorkloads"`

	// conditions hold the latest available observations of the ClusterQueue
	// current state.
	// +optional
	// +listType=map
	// +listMapKey=type
	Conditions []ClusterQueueCondition `json:"conditions,omitempty"`
}

type ClusterQueueCondition struct {
	// type of condition could be:
	//
	// ClusterQueuePending: clusterQueue is accepted but not yet active.
	// In this state, it can't admit new workloads and its quota can't be borrowed
	// by other active ClusterQueues in the same same cohort.
	//
	// ClusterQueueActive: clusterQueue can admit new workloads and its quota
	// can be borrowed by other ClusterQueues in the same cohort.
	Type ClusterQueueConditionType `json:"type"`

	// status could be True, False or Unknown.
	Status corev1.ConditionStatus `json:"status"`

	// lastProbeTime is the last time the condition was checked.
	// +optional
	LastProbeTime metav1.Time `json:"lastProbeTime,omitempty"`

	// lastTransitionTime is the last time the condition transit from one status
	// to another.
	// +optional
	LastTransitionTime metav1.Time `json:"lastTransitionTime,omitempty"`

	// reason is a brief reason for the condition's last transition.
	// +optional
	Reason string `json:"reason,omitempty"`

	// message is a human readable message indicating details about last
	// transition.
	// +optional
	Message string `json:"message,omitempty"`
}

type ClusterQueueConditionType string

const (
	// ClusterQueuePending indicates clusterQueue is accepted but not yet active.
	// In this state, it can't admit new workloads and its quota can't be borrowed
	// by other active ClusterQueues in the same same cohort.
	ClusterQueuePending ClusterQueueConditionType = "Pending"

	// ClusterQueueActive indicates clusterQueue can admit new workloads and its quota
	// can be borrowed by other ClusterQueues in the same cohort.
	ClusterQueueActive ClusterQueueConditionType = "Active"
)
```

cc @ahg-g

### 2022-05-21T09:07:24Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1133584713)

/assign

- 2022-05-21T09:07:26Z · @k8s-ci-robot assigned @kerthcet
- 2022-08-19T09:36:53Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d o… · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1220466685)
- 2022-08-19T09:36:54Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2022-08-19T15:48:56Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1220826831)

/close 

this is done

- 2022-08-19T15:49:07Z · @k8s-ci-robot closed this (completed)
- 2022-08-19T15:49:08Z · @k8s-ci-robot (bot): @ahg-g: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1220827020)

### 2022-08-19T15:51:39Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1220829432)

oh, this was referring to reflecting the status in the CQ condition; we have that as a metric now, it might be more appropriate as a metric since the CQ status may flip between active and pending.

- 2022-08-19T15:51:39Z · @ahg-g reopened this

### 2022-08-19T16:34:34Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1220873296)

Metrics need to leverage other components like grafana to display properly, I think status is still necessary.

### 2022-08-19T16:44:32Z · @ahg-g commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1220881923)

There is no serious production environment without metrics infra :)

### 2022-08-19T19:14:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1221017853)

I agree that a condition would be useful, but:

/priority backlog

- 2022-08-19T19:14:31Z · @k8s-ci-robot labels: added `priority/backlog`

### 2022-09-17T14:10:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1250078341)

@kerthcet Do you have any updates?
If you don't have enough time to work on this, I'd like to take this on.

### 2022-09-18T02:08:57Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1250174636)

Thanks, you can take it for free .

### 2022-09-18T14:57:42Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1250325982)

> Thanks, you can take it for free .

Thanks for your response.
I'll work on this.

### 2022-10-03T01:59:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1264832456)

I take this.
/assign

Also, I use [the API design](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1126866851) suggested by @ kerthcet.

- 2022-10-03T01:59:04Z · @k8s-ci-robot assigned @tenzen-y
- 2022-10-10T08:39:19Z · @tenzen-y referenced in PR [#415](https://github.com/kubernetes-sigs/kueue/pull/415)

### 2022-10-11T02:12:57Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1273995594)

/unassign
I think @tenzen-y will take over this.

- 2022-10-11T02:12:58Z · @k8s-ci-robot unassigned @kerthcet
- 2022-11-10T02:32:54Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough active contributors to adequately respond to all issues and PRs. This bot triages issues and PRs according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - Afte… · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1309685926)
- 2022-11-10T02:32:55Z · @k8s-ci-robot labels: added `lifecycle/rotten`; removed `lifecycle/stale`

### 2022-11-10T02:36:03Z · @kerthcet commented · [link](https://github.com/kubernetes-sigs/kueue/issues/250#issuecomment-1309688171)

/remove-lifecycle rotten

- 2022-11-10T02:36:04Z · @k8s-ci-robot labels: removed `lifecycle/rotten`
- 2022-12-22T19:59:28Z · @k8s-ci-robot closed this (completed)
