---
kind: issue
number: 2799
title: "Partial Admission Preemption Panic"
url: "https://github.com/kubernetes-sigs/kueue/issues/2799"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-08-08T13:17:12Z
updated: 2024-09-23T17:18:01Z
closed: 2024-09-23T17:18:01Z
labels: ["kind/bug"]
milestone: null
assignees: ["trasc"]
participants: ["gabesaba", "mbobrovskyi", "trasc"]
mentioned: ["mbobrovskyi", "mimowo", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2826]
reactions: 0
comments: 2
---

# Issue #2799: Partial Admission Preemption Panic

## Description

**What happened**:
While refactoring `Preemptor.GetTargets`, I encountered a panic. Furthermore, I discovered that we are not exercising the PartialAdmission preemption logic in any of our tests, and it may be broken and panicking generally.

[This test](https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/scheduler_test.go#L1194) exits [here](https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/scheduler.go#L467-L469), as we find a preemption target above. The PartialAdmission preemption path is not tested.

[In this test](https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/scheduler_test.go#L1234), we exit [here](https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/preemption/preemption.go#L111). We panic when calling `assignment.TotalRequestsFor`, as [this map](https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/flavorassigner/flavorassigner.go#L166) is empty

**How to reproduce it (as minimally and precisely as possible)**:

Move this line to the top of `Preemptor.GetTargets` and observe a panic during [this test](https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/scheduler_test.go#L1234)
https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/preemption/preemption.go#L116

Delete these lines and observe that unit and integration tests still pass
https://github.com/kubernetes-sigs/kueue/blob/00111d9aada59e1a6d8d90b9847cf7451bc5be76/pkg/scheduler/scheduler.go#L477-L481

## Timeline

- 2024-08-08T13:17:12Z · @gabesaba labels: added `kind/bug`

### 2024-08-08T13:17:28Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2799#issuecomment-2275803586)

cc @mimowo @mbobrovskyi

### 2024-08-09T09:14:49Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2799#issuecomment-2277514716)

/assign @trasc

- 2024-08-09T09:14:51Z · @k8s-ci-robot assigned @trasc
- 2024-08-09T11:01:02Z · @gabesaba referenced in PR [#2809](https://github.com/kubernetes-sigs/kueue/pull/2809)
- 2024-08-12T16:10:07Z · @trasc referenced in PR [#2826](https://github.com/kubernetes-sigs/kueue/pull/2826)
- 2024-09-23T17:18:01Z · @k8s-ci-robot closed this (completed)
