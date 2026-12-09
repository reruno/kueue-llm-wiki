---
kind: issue
number: 7072
title: "[Flaky unit test] TestEnsureWorkloadSlices/OneWorkloadSlice_ReservedQuota_ScaleDown_MultiplePodSets"
url: "https://github.com/kubernetes-sigs/kueue/issues/7072"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-30T08:25:26Z
updated: 2025-09-30T10:30:20Z
closed: 2025-09-30T10:30:20Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["ichekrygin", "mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7073]
reactions: 0
comments: 2
---

# Issue #7072: [Flaky unit test] TestEnsureWorkloadSlices/OneWorkloadSlice_ReservedQuota_ScaleDown_MultiplePodSets

## Description

**What happened**:

failure on periodic build from main: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-unit-main/1972731321574756352

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:

```
sigs.k8s.io/kueue/pkg/workloadslicing: TestEnsureWorkloadSlices/OneWorkloadSlice_ReservedQuota_ScaleDown_MultiplePodSets expand_less
Run #0: Failed expand_less	0s
{Failed  === RUN   TestEnsureWorkloadSlices/OneWorkloadSlice_ReservedQuota_ScaleDown_MultiplePodSets
    workloadslicing_test.go:993: EnsureWorkloadSlices() (-want,+got):
          &v1beta1.Workload{
          	TypeMeta:   {},
          	ObjectMeta: {Name: "test-1", ResourceVersion: "2", OwnerReferences: {{APIVersion: "batch/v1", Kind: "Job", Name: "test", UID: "67455e46-645d-48c3-b3e8-3bdac9edece2", ...}}},
          	Spec:       {PodSets: {{Name: "scale-down", Template: {Spec: {Containers: {{Name: "c", Resources: {Requests: {s"cpu": {i: {...}, s: "1", Format: "DecimalSI"}}}}}, RestartPolicy: "Never"}}, Count: 1}, {Name: "stay-the-same", Template: {Spec: {Containers: {{Name: "c", Resources: {Requests: {s"cpu": {i: {...}, s: "1", Format: "DecimalSI"}}}}}, RestartPolicy: "Never"}}, Count: 3}}},
          	Status: v1beta1.WorkloadStatus{
          		Conditions: []v1.Condition{
          			{
          				Type:               "QuotaReserved",
          				Status:             "True",
          				ObservedGeneration: 0,
        - 				LastTransitionTime: v1.Time{Time: s"2025-09-29 18:51:41.000067302 +0000 UTC m=+0.244136162"},
        + 				LastTransitionTime: v1.Time{Time: s"2025-09-29 18:51:40 +0000 UTC"},
          				Reason:             "AdmittedByTest",
          				Message:            "Admitted by ClusterQueue default",
          			},
          		},
          		Admission:    &{ClusterQueue: "default", PodSetAssignments: {{Name: "scale-down", Flavors: {s"cpu": "default"}, ResourceUsage: {s"cpu": {i: {...}, s: "1", Format: "DecimalSI"}}, Count: &3, ...}, {Name: "stay-the-same", Flavors: {s"cpu": "default"}, ResourceUsage: {s"cpu": {i: {...}, s: "1", Format: "DecimalSI"}}, Count: &3, ...}}},
          		RequeueState: nil,
          		... // 8 identical fields
          	},
          }
--- FAIL: TestEnsureWorkloadSlices/OneWorkloadSlice_ReservedQuota_ScaleDown_MultiplePodSets (0.01s)
}
```

## Timeline

- 2025-09-30T08:25:28Z · @mimowo labels: added `kind/bug`

### 2025-09-30T08:25:51Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7072#issuecomment-3350645218)

/kind flake
seems like clock issue, cc @ichekrygin @mbobrovskyi ptal

- 2025-09-30T08:25:54Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-30T08:38:50Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7072#issuecomment-3350707999)

/assign

- 2025-09-30T08:38:53Z · @k8s-ci-robot assigned @mszadkow
- 2025-09-30T09:25:45Z · @mszadkow referenced in PR [#7073](https://github.com/kubernetes-sigs/kueue/pull/7073)
- 2025-09-30T10:30:20Z · @k8s-ci-robot closed this (completed)
