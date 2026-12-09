---
kind: issue
number: 6491
title: "ElasticJobs: evicted workload slice does not always reset status."
url: "https://github.com/kubernetes-sigs/kueue/issues/6491"
state: closed
state_reason: completed
author: ichekrygin
author_association: MEMBER
created: 2025-08-07T04:56:56Z
updated: 2025-08-11T16:27:08Z
closed: 2025-08-11T16:27:08Z
labels: ["kind/bug"]
milestone: null
assignees: ["ichekrygin"]
participants: ["ichekrygin"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6478]
reactions: 0
comments: 1
---

# Issue #6491: ElasticJobs: evicted workload slice does not always reset status.

## Description

**What happened**:

In Kueue, evicted or preempted workloads go through a **status reset** phase where their admission status and quota reservation are cleared. This reset logic is handled by the **Job reconciler**, which detects the `Evicted` condition when processing workloads for a given Job.

In the context of **ElasticJobs**, during a scale-up operation, it’s possible for the *old* workload slice to be evicted or preempted *before* the *new* slice is admitted. When this occurs, the old workload may fall **out of scope** for the Job controller (which only processes the current workload). As a result, the eviction finalization step is never executed, leaving the workload in a partially active state, with its admission and quota reservation still set.

This causes the system to treat the preempted workload as if it's still consuming queue resources, until it is eventually marked as `Finished`.

---

**What you expected to happen**:

The status of a preempted workload should be reset, clearing admission and quota reservation, regardless of whether it is part of an ElasticJob or a regular Job.

---

**How to reproduce it (as minimally and precisely as possible)**:

1. Create an ElasticJob and wait for its workload to be admitted.
2. Scale up the Job so that the resulting workload exceeds the nominal queue CPU capacity. This should cause the *new* workload slice to remain pending.
3. Create a second Job with a **higher** priority class to trigger preemption.
4. Observe that the *old* workload from the lower-priority Job is evicted or preempted.
5. Observe that its `admission` and `quotaReservation` fields are **not reset**, leaving the workload in a lingering, resource-claiming state.

--- 

Related to (and discovered by): #6366 and #6478

## Timeline

- 2025-08-07T04:56:57Z · @ichekrygin labels: added `kind/bug`
- 2025-08-07T04:57:19Z · @ichekrygin changed the title from "Evicted ElasticJob workload slice does not reset status."
- 2025-08-07T05:00:53Z · @ichekrygin referenced in PR [#6478](https://github.com/kubernetes-sigs/kueue/pull/6478)

### 2025-08-07T15:45:11Z · @ichekrygin commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6491#issuecomment-3164776949)

/assign

- 2025-08-07T15:45:13Z · @k8s-ci-robot assigned @ichekrygin
- 2025-08-11T16:27:08Z · @k8s-ci-robot closed this (completed)
