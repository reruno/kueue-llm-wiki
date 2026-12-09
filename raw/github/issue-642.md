---
kind: issue
number: 642
title: "[Question] why we only consider workload's request when judging whether Flavor.Min is satisfied"
url: "https://github.com/kubernetes-sigs/kueue/issues/642"
state: closed
state_reason: completed
author: "KunWuLuan"
author_association: MEMBER
created: 2023-03-17T02:57:31Z
updated: 2023-03-17T13:07:51Z
closed: 2023-03-17T13:07:50Z
labels: ["kind/bug"]
milestone: null
assignees: []
participants: ["alculquicondor", "KunWuLuan"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #642: [Question] why we only consider workload's request when judging whether Flavor.Min is satisfied

## Description

we consider val instead of used+val when judging whether Flavor.Min is satisfied

https://github.com/kubernetes-sigs/kueue/blob/main/pkg/scheduler/flavorassigner/flavorassigner.go#L435
```
	if val <= flavor.Min {
		// The request can be satisfied by the min quota, assuming quota is
		// reclaimed from the cohort or assuming all active workloads in the
		// ClusterQueue are preempted.
		mode = Preempt
	}
```

## Timeline

- 2023-03-17T02:57:31Z · @KunWuLuan labels: added `kind/bug`

### 2023-03-17T13:07:46Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/642#issuecomment-1473817349)

This doesn't mean that the workload fits right away. It just means that it might fit if we preempt (remove) all the workloads that are currently running. That's why `used` doesn't matter.

/close

- 2023-03-17T13:07:50Z · @k8s-ci-robot (bot): @alculquicondor: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/642#issuecomment-1473817450)
- 2023-03-17T13:07:50Z · @k8s-ci-robot closed this (completed)
