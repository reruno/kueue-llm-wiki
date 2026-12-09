---
kind: issue
number: 5571
title: "[TAS] Node failure controller should delete nodeToReplace annotation if a node recovers/reappears"
url: "https://github.com/kubernetes-sigs/kueue/issues/5571"
state: closed
state_reason: completed
author: "PBundyra"
author_association: MEMBER
created: 2025-06-09T11:40:38Z
updated: 2025-08-01T09:53:38Z
closed: 2025-08-01T09:53:38Z
labels: ["kind/bug"]
milestone: null
assignees: ["pajakd"]
participants: ["mimowo", "pajakd", "PBundyra"]
mentioned: ["mimowo", "mwysokin", "pajakd"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6325]
reactions: 1
comments: 7
---

# Issue #5571: [TAS] Node failure controller should delete nodeToReplace annotation if a node recovers/reappears

## Description

**What would you like to be added**:
Let's assume a Workload uses the whole capacity in a cluster. After node failure, a Workload gets annotated with nodeToReplace annotation. Let's say a node has then recovered and Workload can run as usual. After that Workload still have the annotation even if, there's no need to replace the node. It has a few consequences. First of all we waste scheduling cycle for a Workload that doesn't need the replacement. Secondly, if another node fails then the Workload will gets evicted while it shouldn't.

I'd like add a symmetric mechanism to current node failure controller, so it deletes the annotation if a node recovers/reappears.

**Why is this needed**:

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-09T11:40:40Z · @PBundyra labels: added `kind/feature`

### 2025-06-09T11:40:49Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-2955543342)

/kind bug
/remove label feature

- 2025-06-09T11:40:51Z · @k8s-ci-robot labels: added `kind/bug`

### 2025-06-09T11:41:23Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-2955544521)

/remove-kind feature

- 2025-06-09T11:41:25Z · @k8s-ci-robot labels: removed `kind/feature`

### 2025-06-09T11:41:45Z · @PBundyra commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-2955545349)

/cc @pajakd @mimowo @mwysokin

### 2025-06-09T11:55:35Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-2955575461)

+1

### 2025-06-09T12:21:27Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-2955635609)

Yes, definitely we have to fix this. One thing to keep in mind will be the time complexity -- in each reconcile of the node failure controller, we list all the workloads and if we will want to reconcile on each update of healthy nodes this might take some time. But overall I agree.

### 2025-06-09T12:28:17Z · @PBundyra commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-2955650597)

> Yes, definitely we have to fix this. One thing to keep in mind will be the time complexity -- in each reconcile of the node failure controller, we list all the workloads and if we will want to reconcile on each update of healthy nodes this might take some time. But overall I agree.

I'd say we should list only on an Update that changes status of a node from Ready=False -> Ready=True or on a Create event. In this case I think the time complexity is acceptable

- 2025-07-31T12:18:07Z · @pajakd referenced in PR [#6325](https://github.com/kubernetes-sigs/kueue/pull/6325)

### 2025-07-31T12:30:04Z · @pajakd commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5571#issuecomment-3139771790)

/assign

- 2025-07-31T12:30:06Z · @k8s-ci-robot assigned @pajakd
- 2025-08-01T09:53:38Z · @k8s-ci-robot closed this (completed)
