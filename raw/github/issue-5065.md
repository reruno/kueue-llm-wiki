---
kind: issue
number: 5065
title: "Add resource flavor usage to exposed metrics to improve observability"
url: "https://github.com/kubernetes-sigs/kueue/issues/5065"
state: closed
state_reason: completed
author: mwysokin
author_association: MEMBER
created: 2025-04-22T10:13:18Z
updated: 2025-05-06T12:37:35Z
closed: 2025-05-06T12:37:34Z
labels: ["kind/feature"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow", "mwysokin", "tenzen-y"]
mentioned: ["mimowo", "mszadkow", "mwysokin"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 11
---

# Issue #5065: Add resource flavor usage to exposed metrics to improve observability

## Description

**What would you like to be added**:

I'd like to request adding a new metric which would allow to track resource flavor usage in the system. Something similar to what Kueue has for Cluster Queues but in a form that's easily consumable by analytics and visualization tools such as grafana.

**Why is this needed**:

Adding this metrics will improve general observability and give a good overview of the state of the system especially at scale.

**Completion requirements**:

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-04-22T10:13:18Z · @mwysokin labels: added `kind/feature`

### 2025-04-22T10:14:37Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2820850220)

This could be potentially but not necessarily tackled as part of the same work as https://github.com/kubernetes-sigs/kueue/issues/5064.

### 2025-04-22T10:49:35Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2820932996)

This sounds like already exposed by the metrics: https://github.com/kubernetes-sigs/kueue/blob/3279d9c05817e465229fac6bdc64250c890ea7dd/pkg/metrics/metrics.go#L304-L318

EDIT: I believe grafana allows to aggregate the metrics by cluster_queue and cohort (sum over them).

### 2025-05-02T08:52:02Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2846699164)

/assign

- 2025-05-02T08:52:04Z · @k8s-ci-robot assigned @mszadkow

### 2025-05-02T08:52:30Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2846699976)

Checking the Grafana approach that @mimowo suggested.

### 2025-05-02T18:32:17Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2847848186)

@mszadkow could you check if @mimowo solutions works fine? If yes, we can close this one.

### 2025-05-05T07:19:45Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2850120958)

Yes, that's what I am working on

### 2025-05-05T12:26:41Z · @mszadkow commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2850832942)

IIUC I think this is possible.

Flavor X usage by cq:

![Image](https://github.com/user-attachments/assets/6e3aa13f-fe40-46d5-a56a-4b571bca6106)

Flavor X usage by cohort:

![Image](https://github.com/user-attachments/assets/27b1d1ff-7134-4839-b1e0-774bd7e60a7d)

### 2025-05-05T12:39:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2850864403)

iiuc the original description we would like to get the flavor usage aggregated across all cqs. Iiuc your functions aggregate over flavors to get aggregated results per CQ. I guess we would like to actually get a curve per flavor, and resource name.

### 2025-05-05T15:00:28Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2851289159)

ptal
sum(kueue_cluster_queue_resource_reservation) by (flavor, resource)
![Image](https://github.com/user-attachments/assets/39a74f89-3dc8-45ae-918b-8382b888a2d7)

### 2025-05-05T16:08:06Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2851497178)

> sum(kueue_cluster_queue_resource_reservation) by (flavor, resource)

Exactly, this is what I had in mind - aggregating across CQs and cohorts is easy formula and grafana, and so I'm not convinced we need another dedicated metric. wdyt @mwysokin ?

### 2025-05-06T12:37:34Z · @mwysokin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5065#issuecomment-2854418750)

I think that's exactly what I was looking for. Let's close the issue for now and if I come up with something that's not supported I'll either re-open or create a new issue. Thank you!

- 2025-05-06T12:37:34Z · @mwysokin closed this (completed)
- 2025-07-11T17:04:41Z · @mwysokin referenced in kubernetes/org issue [#5699](https://github.com/kubernetes/org/issues/5699)
