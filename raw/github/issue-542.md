---
kind: issue
number: 542
title: "Report resource usage in LocalQueues"
url: "https://github.com/kubernetes-sigs/kueue/issues/542"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2023-02-01T22:40:32Z
updated: 2023-05-08T17:23:42Z
closed: 2023-05-08T17:23:42Z
labels: ["kind/feature"]
milestone: null
assignees: ["tenzen-y"]
participants: ["alculquicondor", "tenzen-y"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [737]
reactions: 0
comments: 11
---

# Issue #542: Report resource usage in LocalQueues

## Description

**What would you like to be added**:

Add resource usage fields in the LocalQueueStatus. We currently only add the number of admitted and pending workloads.

**Why is this needed**:

To improve observability.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [x] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2023-02-01T22:40:32Z · @alculquicondor labels: added `kind/feature`
- 2023-02-01T22:47:58Z · @alculquicondor referenced in PR [#532](https://github.com/kubernetes-sigs/kueue/pull/532)

### 2023-03-14T12:33:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1468022795)

@alculquicondor, Can I take this?

### 2023-03-14T13:38:31Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1468121640)

I'm a bit hesitant to do this in 0.3, given that it would require a few changes in the cache. Unless it's rather small?

### 2023-03-14T14:05:11Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1468166650)

> I'm a bit hesitant to do this in 0.3, given that it would require a few changes in the cache. Unless it's rather small?

IIRC, we plan to release v0.3 this week, right? If so, it might be better to stop adding this feature now.

However, it might be worth moving the discussion about API changes forward.

### 2023-03-14T14:37:12Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1468220037)

sgtm

### 2023-03-22T17:01:07Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1479939747)

For now, I will move the API design forward in this issue. I will create a PR for implementation after we cut v0.3.
/assign

- 2023-03-22T17:01:08Z · @k8s-ci-robot assigned @tenzen-y

### 2023-03-23T09:18:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1480845347)

@alculquicondor  My API design proposal is here. Maybe, we have two options:

1. Create new APIs.

```go
// LocalQueueStatus defines the observed state of LocalQueue
type LocalQueueStatus struct {
...
	// queueUsage are the used quotas, by flavor currently in use by the
	// workloads assigned to this LocalQueue.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	// +optional
	QueueUsage []QueueUsage `json:"queueUsage"`  
}

type QueueUsage struct {
	// name of the flavor.
	Name ResourceFlavorReference `json:"name"`

	// resources lists the quota usage for the resources in this flavor.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	Resources []QueueResourceUsage `json:"resources"`
}

type QueueResourceUsage struct {
	// name of the resource
	Name corev1.ResourceName `json:"name"`

	// total is the total quantity of used quota.
	Total resource.Quantity `json:"total,omitempty"`
}
```

2. Reuse [FlavorUsage](https://github.com/kubernetes-sigs/kueue/blob/a974aa2216e972c64253b2bb80ce7beaade9b966/apis/kueue/v1beta1/clusterqueue_types.go#L207-L216), although we don't set any value to `flavorUsage.resources.borrowed`.

```go
// LocalQueueStatus defines the observed state of LocalQueue
type LocalQueueStatus struct {
...
	// flavorsUsage are the used quotas, by flavor, currently in use by the
	// workloads assigned to this LocalQueue.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	// +optional
	FlavorsUsage []FlavorUsage `json:"flavorsUsage"`  
}
```

wdyt?

### 2023-03-23T13:26:08Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1481192211)

It makes sense to have a different set of structs because Borrowed doesn't make sense in LocalQueue. But I would still make all the field names match.

### 2023-03-23T14:26:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1481296670)

> It makes sense to have a different set of structs because Borrowed doesn't make sense in LocalQueue. But I would still make all the field names match.

It sounds good. We can take the first option by matching field names with ClusterQueueStatus.

Note: Add 'Queue' to the name of structs as a prefix to avoid collision with ClusterQueueStatus.

```go
// LocalQueueStatus defines the observed state of LocalQueue
type LocalQueueStatus struct {
...
	// flavorUsage are the used quotas, by flavor currently in use by the
	// workloads assigned to this LocalQueue.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	// +optional
	FlavorUsage []QueueFlavorUsage `json:"flavorUsage"`
}

type QueueFlavorUsage struct {
	// name of the flavor.
	Name ResourceFlavorReference `json:"name"`

	// resources lists the quota usage for the resources in this flavor.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	Resources []QueueResourceUsage `json:"resources"`
}

type QueueResourceUsage struct {
	// name of the resource
	Name corev1.ResourceName `json:"name"`

	// total is the total quantity of used quota.
	Total resource.Quantity `json:"total,omitempty"`
}
```

### 2023-03-23T14:31:21Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1481303739)

make it `LocalQueue`

### 2023-03-23T14:35:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1481309623)

Updated.

```go
// LocalQueueStatus defines the observed state of LocalQueue
type LocalQueueStatus struct {
...
	// flavorUsage are the used quotas, by flavor currently in use by the
	// workloads assigned to this LocalQueue.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	// +optional
	FlavorUsage []LocalQueueFlavorUsage `json:"flavorUsage"`
}

type LocalQueueFlavorUsage struct {
	// name of the flavor.
	Name ResourceFlavorReference `json:"name"`

	// resources lists the quota usage for the resources in this flavor.
	// +listType=map
	// +listMapKey=name
	// +kubebuilder:validation:MaxItems=16
	Resources []LocalQueueResourceUsage `json:"resources"`
}

type LocalQueueResourceUsage struct {
	// name of the resource
	Name corev1.ResourceName `json:"name"`

	// total is the total quantity of used quota.
	Total resource.Quantity `json:"total,omitempty"`
}
```

### 2023-03-23T14:36:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/542#issuecomment-1481311472)

LGTM

- 2023-04-28T17:36:27Z · @tenzen-y referenced in PR [#736](https://github.com/kubernetes-sigs/kueue/pull/736)
- 2023-04-28T19:37:10Z · @tenzen-y referenced in PR [#737](https://github.com/kubernetes-sigs/kueue/pull/737)
- 2023-05-08T17:23:43Z · @k8s-ci-robot closed this (completed)
