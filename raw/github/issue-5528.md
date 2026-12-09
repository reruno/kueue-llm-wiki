---
kind: issue
number: 5528
title: "Add Initial implementation of KEP-77: Elastic Jobs via WorkloadSlices"
url: "https://github.com/kubernetes-sigs/kueue/issues/5528"
state: closed
state_reason: completed
author: ichekrygin
author_association: MEMBER
created: 2025-06-05T23:01:43Z
updated: 2025-07-23T07:16:30Z
closed: 2025-07-23T07:16:30Z
labels: ["kind/feature"]
milestone: null
assignees: []
participants: ["ichekrygin", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5510]
reactions: 0
comments: 1
---

# Issue #5528: Add Initial implementation of KEP-77: Elastic Jobs via WorkloadSlices

## Description

**What would you like to be added**:

Initial implementation of KEP-77: Dynamically Sized Jobs via WorkloadSlices

**Why is this needed**:

This issue tracks the initial implementation of [KEP-77](https://github.com/kubernetes-sigs/kueue/tree/main/keps/77-dynamically-sized-jobs), which introduces support for dynamically resizing jobs in Kueue through the concept of WorkloadSlices.

**Completion requirements**:

- [ ] Implement creation of WorkloadSlice objects upon scaling events (e.g., parallelism change for batchv1/Job).
- [ ] Add pod scheduling gates to defer scheduling until slice admission.
- [ ] Implement admission logic for WorkloadSlices.
- [ ] Support deactivation and garbage collection of preempted slices.
- [ ] Update quota and PodSetAssignments to reflect slice scaling.
- [ ] Annotate relationships between new slices and the slices they preempt.
- [ ] Add feature gate (WorkloadSlices) and opt-in annotation mechanism.
- [ ] Ensure compatibility with existing batch/v1.Job semantics.
- [ ] Unit and integration test coverage for scale-up and scale-down flows.

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-06-05T23:01:45Z · @ichekrygin labels: added `kind/feature`
- 2025-06-06T15:20:08Z · @ichekrygin referenced in PR [#5510](https://github.com/kubernetes-sigs/kueue/pull/5510)
- 2025-06-23T09:37:35Z · @mimowo referenced in issue [#5713](https://github.com/kubernetes-sigs/kueue/issues/5713)

### 2025-07-08T16:57:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5528#issuecomment-3049669398)

/retitle Add Initial implementation of KEP-77: Elastic Jobs via WorkloadSlices

- 2025-07-08T16:57:53Z · @k8s-ci-robot changed the title from "Add Initial implementation of KEP-77: Dynamically Sized Jobs via WorkloadSlices"
- 2025-07-23T07:16:30Z · @k8s-ci-robot closed this (completed)
