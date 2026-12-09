---
kind: issue
number: 8033
title: "Add flavor information to workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/8033"
state: closed
state_reason: completed
author: "LarsSven"
author_association: CONTRIBUTOR
created: 2025-12-02T09:22:11Z
updated: 2025-12-19T09:43:04Z
closed: 2025-12-19T09:43:03Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["LarsSven", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #8033: Add flavor information to workload

## Description

**What would you like to be added**:
When Kueue admits a workload, it adds the name of the flavor to the status of the workload. We would however like to have other details of the flavor that the workload was admitted to added to the workload when it's admitted. This could for example be a label/annotation that we can add to a flavor, where if a workload gets admitted by that flavor, the label/annotation is also added to the workload.

**Why is this needed**:
We have a microservice that creates workloads, and sends gRPC requests when the workload is admitted. The host/port that the gRPC request should be sent to is however based on which flavor admits the workload, so we would like to communicate the hostname to the workload so that the service knows where to send the request.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [x] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-12-02T09:22:12Z · @LarsSven labels: added `kind/feature`

### 2025-12-02T09:36:42Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8033#issuecomment-3601101338)

The flavor assignment is per PodSet, not necessarily the entire workload. The name of the selected flavor is already under
Workload's [.status.admission.podSetAssignment[].flavors](https://github.com/kubernetes-sigs/kueue/blob/6e9e0a619af9eca2c8192dd6fa5e18b1360d8d8a/apis/kueue/v1beta2/workload_types.go#L258). Once you have the name of the flavor you can find all its details by lookup to the ResourceFlavor instance. 

It would be good to clarify if the above workflow is enough, or clarify why it is not enough.

### 2025-12-02T09:57:22Z · @LarsSven commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/8033#issuecomment-3601185455)

That's fair, technically it would work it's just that it's a very high throughput scenario where we get lots of workloads so doing an extra kubernetes lookup to the flavor is something we try to avoid, so that's why I wanted to propose this so we don't have to do an extra lookup of the ResourceFlavor, but I could also definitely understand that that's not enough reason to add something like this.

### 2025-12-02T10:06:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8033#issuecomment-3601223624)

Yeah, I would rather suggest using a cache for ResourceFlavor instances based on the List and Watch pattern in your external controller.

### 2025-12-02T10:07:47Z · @LarsSven commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8033#issuecomment-3601228302)

That may be a good idea, thanks for the suggestion.

### 2025-12-19T09:42:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/8033#issuecomment-3674320741)

/close
To avoid distractions. If you disagree feel free to re-open.

- 2025-12-19T09:43:03Z · @k8s-ci-robot closed this (completed)
- 2025-12-19T09:43:04Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/8033#issuecomment-3674321045)
