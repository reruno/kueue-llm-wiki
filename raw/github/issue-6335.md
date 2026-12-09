---
kind: issue
number: 6335
title: "Add MultiKueue support for WorkloadSlices (KEP-77)"
url: "https://github.com/kubernetes-sigs/kueue/issues/6335"
state: closed
state_reason: completed
author: ichekrygin
author_association: MEMBER
created: 2025-07-31T16:41:35Z
updated: 2025-09-26T18:38:19Z
closed: 2025-09-26T18:38:19Z
labels: ["kind/feature"]
milestone: null
assignees: ["ichekrygin"]
participants: ["ichekrygin"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6445]
reactions: 0
comments: 1
---

# Issue #6335: Add MultiKueue support for WorkloadSlices (KEP-77)

## Description

**Description:**

Now that the core WorkloadSlices functionality has been introduced in Kueue (as part of [KEP-77](https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs)), we would like to extend this support to MultiKueue.

Currently, MultiKueue does not propagate or track `WorkloadSlice` objects, which limits the ability to:

* Manage elastic jobs and dynamically sized workloads across clusters
* Perform cluster-aware slicing, scaling, and preemption
* Support distributed scheduling decisions based on partial slices

**Proposal:**

Enhance MultiKueue to:

* Track and propagate `WorkloadSlice` objects between member clusters and the central MultiKueue controller
* Maintain appropriate relationships and status sync between `Workload` and `WorkloadSlice` in multi-cluster topology
* Enable routing and admission logic that respects slice granularity and cluster-specific constraints

**Motivation:**

Support for WorkloadSlices in MultiKueue is a natural next step in enabling:

* True multi-cluster elastic job scheduling
* Fine-grained quota enforcement and admission control across slices
* Better control over preemption and workload fragmentation at scale

This enhancement will also help validate and evolve the WorkloadSlice API in more dynamic, distributed configurations.

**Related Work:**

* [KEP-77: WorkloadSlices](https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs)
* Initial WorkloadSlice support in core Kueue (v0.13)
* Existing MultiKueue implementation and sync primitives

/kind feature

## Timeline

- 2025-07-31T16:41:38Z · @k8s-ci-robot labels: added `kind/feature`
- 2025-08-04T21:46:10Z · @ichekrygin referenced in PR [#6445](https://github.com/kubernetes-sigs/kueue/pull/6445)

### 2025-08-07T15:45:50Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6335#issuecomment-3164779819)

/assign

- 2025-08-07T15:45:53Z · @k8s-ci-robot assigned @ichekrygin
- 2025-08-08T07:24:32Z · @mimowo referenced in issue [#6498](https://github.com/kubernetes-sigs/kueue/issues/6498)
- 2025-09-26T18:38:19Z · @k8s-ci-robot closed this (completed)
- 2026-11-19T03:06:26Z · @HarryMWinters referenced in issue [#19105](https://github.com/kubernetes-sigs/kueue/issues/19105)
