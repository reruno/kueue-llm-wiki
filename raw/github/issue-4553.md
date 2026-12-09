---
kind: issue
number: 4553
title: "Assert Snapshot Unmodified in scheduler/preemption tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/4553"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2025-03-11T09:53:43Z
updated: 2025-04-25T07:44:15Z
closed: 2025-04-25T07:44:14Z
labels: ["kind/feature"]
milestone: null
assignees: ["Horiodino"]
participants: ["gabesaba", "Horiodino"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #4553: Assert Snapshot Unmodified in scheduler/preemption tests

## Description

**What would you like to be added**:
We have an assertion in TestPreemption to make sure the snapshot was not modified
https://github.com/kubernetes-sigs/kueue/blob/6e8d4143e4969d424597d9a30c7672f6ea1210fc/pkg/scheduler/preemption/preemption_test.go#L1875-L1877

It is broken, as in snapCmpOpts, we are ignoring too much.

**Why is this needed**:
We have complex logic which adds and removes usage and workloads during preemption simulation. Without this assertion, it is possible that a branch misses restoring the snapshot properly, which could lead to wrong preemptions or admissions.

Additionally, these assertions can give us greater confidence that Add/Remove functions are proper inverses.

**Completion requirements**:
- Compare relevant fields in ClusterQueueSnapshot, CohortSnapshot, and potentially Snapshot itself
- Fix assertion in TestPreemption
- Add assertions in TestFairPreemptions

This enhancement requires the following artifacts:

- [ ] Design doc
- [ ] API change
- [ ] Docs update

The artifacts should be linked in subsequent comments.

## Timeline

- 2025-03-11T09:53:43Z · @gabesaba labels: added `kind/feature`

### 2025-03-17T03:54:13Z · @Horiodino commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4553#issuecomment-2728059936)

/assign

- 2025-03-17T03:54:15Z · @k8s-ci-robot assigned @Horiodino
- 2025-03-17T08:44:17Z · @Horiodino referenced in PR [#4635](https://github.com/kubernetes-sigs/kueue/pull/4635)
- 2025-03-17T15:43:43Z · @gabesaba referenced in PR [#4658](https://github.com/kubernetes-sigs/kueue/pull/4658)
- 2025-04-11T12:12:37Z · @gabesaba referenced in PR [#4930](https://github.com/kubernetes-sigs/kueue/pull/4930)

### 2025-04-25T07:44:14Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4553#issuecomment-2829627377)

/close

- 2025-04-25T07:44:14Z · @gabesaba closed this (completed)
