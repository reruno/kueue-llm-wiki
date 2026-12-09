---
kind: issue
number: 7082
title: "[flaky workload slicing unit test] sigs.k8s.io/kueue/pkg/workloadslicing: TestFinish/AlreadyFinishedWorkload"
url: "https://github.com/kubernetes-sigs/kueue/issues/7082"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-09-30T13:50:28Z
updated: 2025-10-01T09:46:20Z
closed: 2025-10-01T09:46:20Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["mimowo", "mszadkow"]
mentioned: ["ichekrygin", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7115]
reactions: 0
comments: 2
---

# Issue #7082: [flaky workload slicing unit test] sigs.k8s.io/kueue/pkg/workloadslicing: TestFinish/AlreadyFinishedWorkload

## Description

**What happened**:

failure on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7075/pull-kueue-test-unit-main/1973017516351426560

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
sigs.k8s.io/kueue/pkg/workloadslicing: TestFinish/AlreadyFinishedWorkload expand_less
Run #0: Failed expand_less	0s
{Failed  === RUN   TestFinish/AlreadyFinishedWorkload
    workloadslicing_test.go:377: Deactivated() (-want,+got):
          &v1beta1.Workload{
          	TypeMeta:   {},
          	ObjectMeta: {Name: "test", Namespace: "default", ResourceVersion: "1", CreationTimestamp: {Time: s"2025-09-30 13:48:12 +0000 UTC"}, ...},
          	Spec:       {PodSets: {{Name: "main", Template: {Spec: {Containers: {{Name: "c", Resources: {Requests: {s"cpu": {i: {...}, s: "100m", Format: "DecimalSI"}}}}}, RestartPolicy: "Never"}}, Count: 1}}},
          	Status: v1beta1.WorkloadStatus{
          		Conditions: []v1.Condition{
          			{
          				Type:               "Finished",
          				Status:             "True",
          				ObservedGeneration: 0,
        - 				LastTransitionTime: v1.Time{Time: s"2025-09-30 13:48:13.013682336 +0000 UTC m=+1.677315711"},
        + 				LastTransitionTime: v1.Time{Time: s"2025-09-30 13:48:12 +0000 UTC"},
          				Reason:             "ByTest",
          				Message:            "Finished by test",
          			},
          		},
          		Admission:    nil,
          		RequeueState: nil,
          		... // 8 identical fields
          	},
          }
--- FAIL: TestFinish/AlreadyFinishedWorkload (0.02s)
}
```

## Timeline

- 2025-09-30T13:50:29Z · @mimowo labels: added `kind/bug`

### 2025-09-30T13:50:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7082#issuecomment-3352282506)

/kind flake 
looks very similar to https://github.com/kubernetes-sigs/kueue/pull/7076
cc @mszadkow @ichekrygin ptal

- 2025-09-30T13:51:02Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-09-30T13:59:23Z · @IrvingMg referenced in PR [#7075](https://github.com/kubernetes-sigs/kueue/pull/7075)

### 2025-10-01T07:19:50Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7082#issuecomment-3355069557)

/assign

- 2025-10-01T07:19:52Z · @k8s-ci-robot assigned @mszadkow
- 2025-10-01T08:45:00Z · @mszadkow referenced in PR [#7115](https://github.com/kubernetes-sigs/kueue/pull/7115)
- 2025-10-01T09:46:20Z · @k8s-ci-robot closed this (completed)
- 2025-10-01T14:10:45Z · @tenzen-y referenced in PR [#7116](https://github.com/kubernetes-sigs/kueue/pull/7116)
