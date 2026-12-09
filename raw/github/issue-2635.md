---
kind: issue
number: 2635
title: "Flaky Unit Test: deleted_unschedulable_pods_are_finalized"
url: "https://github.com/kubernetes-sigs/kueue/issues/2635"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-07-18T12:02:24Z
updated: 2024-07-19T10:58:06Z
closed: 2024-07-19T10:58:06Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["gabesaba", "mbobrovskyi", "mimowo"]
mentioned: ["alculquicondor", "mbobrovskyi", "mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2643]
reactions: 0
comments: 2
---

# Issue #2635: Flaky Unit Test: deleted_unschedulable_pods_are_finalized

## Description

**What happened**:
unit test flaked as a timestamp didn't match
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2633/pull-kueue-test-unit-main/1813897188141436928 during CI run on #2633

```
=== FAIL: pkg/controller/jobs/pod TestReconciler/deleted_unschedulable_pods_are_finalized (0.08s)
    reconciler.go:313: "level"=2 "msg"="Reconciling Job" "job"="group/ns/test-group" "gvk"="/v1, Kind=Pod"
    reconciler.go:454: "level"=2 "msg"="Job admitted, unsuspending" "job"="group/ns/test-group" "gvk"="/v1, Kind=Pod"
    pod_controller_test.go:4735: Pods after reconcile (-want,+got):
          []v1.Pod{
          	{ObjectMeta: {Name: "pod1", Namespace: "ns", UID: "test-uid", CreationTimestamp: {Time: s"2024-07-18 10:29:26 +0000 UTC"}, ...}, Spec: {Containers: {{Name: "c", Resources: {Requests: {s"cpu": {i: {...}, s: "1", Format: "DecimalSI"}}}}}, RestartPolicy: "Never"}, Status: {Phase: "Running"}},
          	{
          		... // 1 ignored field
          		ObjectMeta: v1.ObjectMeta{
          			... // 1 ignored and 5 identical fields
          			Generation:        0,
        - 			CreationTimestamp: v1.Time{Time: s"2024-07-18 11:29:27 +0000 UTC"},
        + 			CreationTimestamp: v1.Time{Time: s"2024-07-18 11:29:26 +0000 UTC"},
          			... // 1 ignored and 6 identical fields
          		},
          		Spec:   {Containers: {{Name: "c", Resources: {Requests: {s"cpu": {i: {...}, s: "1", Format: "DecimalSI"}}}}}, RestartPolicy: "Never"},
          		Status: {},
          	},
          }
=== FAIL: pkg/controller/jobs/pod TestReconciler (3.21s)
```

When fixing this bug, we should fix other places where this error could occur in the suite (or perhaps more globally)

cc @mimowo

## Timeline

- 2024-07-18T12:02:24Z · @gabesaba labels: added `kind/bug`

### 2024-07-18T12:07:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2635#issuecomment-2236333480)

/cc @alculquicondor @mbobrovskyi

### 2024-07-18T14:04:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2635#issuecomment-2236624701)

/assign

- 2024-07-18T14:04:44Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-18T17:18:49Z · @mbobrovskyi referenced in PR [#2643](https://github.com/kubernetes-sigs/kueue/pull/2643)
- 2024-07-19T10:58:06Z · @k8s-ci-robot closed this (completed)
