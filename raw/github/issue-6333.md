---
kind: issue
number: 6333
title: "TAS: Follow the DUMP principle in node_failure_controller UTs"
url: "https://github.com/kubernetes-sigs/kueue/issues/6333"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-07-31T15:36:48Z
updated: 2025-08-29T09:15:12Z
closed: 2025-08-29T09:15:12Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["olekzabl"]
participants: ["mimowo", "olekzabl", "tenzen-y"]
mentioned: ["mimowo", "pajakd", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6683]
reactions: 1
comments: 3
---

# Issue #6333: TAS: Follow the DUMP principle in node_failure_controller UTs

## Description

**What would you like to be cleaned**:

I would like to dump the test data in https://github.com/kubernetes-sigs/kueue/blob/7afe46898218e1508056dd3344b755c06d183a1d/pkg/controller/tas/node_failure_controller_test.go

We could define the following base node object inside of TestNodeFailureReconciler:

```go
baseNode := testingnode.MakeNode(name).
			StatusConditions(corev1.NodeCondition{
				Type:               corev1.NodeReady,
				Status:             readyStatus,
				LastTransitionTime: metav1.NewTime(clock.Now().Add(-transitionTimeOffset)),
			})
```

Then each test case clones the `baseNode`, and update case specific parameters by wrapper functions in the following:

```go
baseNode.Clone().
	StatusConditions(xyz)
```

**Why is this needed**:

We should follow the DUMP principle instead of DRY principle in tests.

## Timeline

- 2025-07-31T15:36:49Z · @tenzen-y labels: added `kind/cleanup`

### 2025-07-31T15:37:02Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6333#issuecomment-3140436166)

cc @mimowo @PBundyra @pajakd

### 2025-07-31T15:40:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6333#issuecomment-3140448668)

Thank you for opening, yes it will benefit the project long term

### 2025-08-27T22:22:52Z · @olekzabl commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6333#issuecomment-3229917253)

/assign

- 2025-08-27T22:22:55Z · @k8s-ci-robot assigned @olekzabl
- 2025-08-28T00:11:05Z · @olekzabl referenced in PR [#6683](https://github.com/kubernetes-sigs/kueue/pull/6683)
- 2025-08-29T09:15:12Z · @k8s-ci-robot closed this (completed)
- 2025-11-12T23:57:40Z · @olekzabl referenced in kubernetes/org issue [#5977](https://github.com/kubernetes/org/issues/5977)
