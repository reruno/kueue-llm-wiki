---
kind: issue
number: 1455
title: "The scheduler unit test \"only one workload can borrow one resources from the same flavor...\" flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/1455"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2023-12-14T10:27:25Z
updated: 2023-12-14T17:17:51Z
closed: 2023-12-14T17:17:51Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["alculquicondor"]
participants: ["alculquicondor", "mimowo", "trasc"]
mentioned: ["alculquicondor", "tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1456]
reactions: 0
comments: 4
---

# Issue #1455: The scheduler unit test "only one workload can borrow one resources from the same flavor..." flakes

## Description

/kind bug
/kind flake

**What happened**:

Failed unit test: `sigs.k8s.io/kueue/pkg/scheduler: TestSchedule/only_one_workload_can_borrow_one_resources_from_the_same_flavor_in_the_same_cycle_if_cohort_quota_cannot_fit ` with output:

```
  scheduler_test.go:1120: Unexpected scheduled workloads (-want,+got):
          map[string]v1beta1.Admission{
        - 	"sales/wl1": {
        - 		ClusterQueue: "cq1",
        - 		PodSetAssignments: []v1beta1.PodSetAssignment{
        - 			{
        - 				Name:          "main",
        - 				Flavors:       map[v1.ResourceName]v1beta1.ResourceFlavorReference{...},
        - 				ResourceUsage: v1.ResourceList{...},
        - 				Count:         &1,
        - 			},
        - 		},
        - 	},
        + 	"sales/wl2": {
        + 		ClusterQueue: "cq2",
        + 		PodSetAssignments: []v1beta1.PodSetAssignment{
        + 			{
        + 				Name:          "main",
        + 				Flavors:       map[v1.ResourceName]v1beta1.ResourceFlavorReference{...},
        + 				ResourceUsage: v1.ResourceList{...},
        + 				Count:         &1,
        + 			},
        + 		},
        + 	},
          }
    scheduler_test.go:1145: Unexpected assigned clusterQueues in cache (-want,+got):
          map[string]v1beta1.Admission{
        - 	"sales/wl1": {
        - 		ClusterQueue: "cq1",
        - 		PodSetAssignments: []v1beta1.PodSetAssignment{
        - 			{
        - 				Name:          "main",
        - 				Flavors:       map[v1.ResourceName]v1beta1.ResourceFlavorReference{...},
        - 				ResourceUsage: v1.ResourceList{...},
        - 				Count:         &1,
        - 			},
        - 		},
        - 	},
        + 	"sales/wl2": {
        + 		ClusterQueue: "cq2",
        + 		PodSetAssignments: []v1beta1.PodSetAssignment{
        + 			{
        + 				Name:          "main",
        + 				Flavors:       map[v1.ResourceName]v1beta1.ResourceFlavorReference{...},
        + 				ResourceUsage: v1.ResourceList{...},
        + 				Count:         &1,
        + 			},
        + 		},
        + 	},
          }
    scheduler_test.go:1150: Unexpected elements left in the queue (-want,+got):
          map[string]sets.Set[string]{
        + 	"cq1": {"sales/wl1": {}},
        - 	"cq2": {"sales/wl2": {}},
          }
--- FAIL: TestSchedule/only_one_workload_can_borrow_one_resources_from_the_same_flavor_in_the_same_cycle_if_cohort_quota_cannot_fit (0.07s)
```

**What you expected to happen**:

No failure

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1405/pull-kueue-test-unit-main/1735227794121560064

**Anything else we need to know?**:

I think this is the second time I see it

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2023-12-14T10:27:25Z · @mimowo labels: added `kind/bug`
- 2023-12-14T10:27:28Z · @k8s-ci-robot labels: added `kind/flake`

### 2023-12-14T10:27:53Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1455#issuecomment-1855583532)

cc @alculquicondor @tenzen-y @trasc

### 2023-12-14T11:58:09Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1455#issuecomment-1855716412)

Seems to be failing rather often, other occurrences from various branches 
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1453/pull-kueue-test-unit-main/1735103635500568576
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1385/pull-kueue-test-unit-main/1735205083513098240
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1405/pull-kueue-test-unit-main/1734612685380653056
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1358/pull-kueue-test-unit-main/1734584641630769152

Looking at the job history the first failure for this reason was here Dec 12: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1428/pull-kueue-test-unit-main/1734553555177574400

### 2023-12-14T14:14:24Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1455#issuecomment-1855929974)

/assign @trasc

- 2023-12-14T14:14:27Z · @k8s-ci-robot assigned @trasc

### 2023-12-14T15:01:36Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1455#issuecomment-1856011358)

The dates point to #1406 as the culprit. We just need to enable the feature.

/assign
/unassign trasc

- 2023-12-14T15:01:39Z · @k8s-ci-robot unassigned @trasc
- 2023-12-14T15:01:40Z · @k8s-ci-robot assigned @alculquicondor
- 2023-12-14T15:33:17Z · @alculquicondor referenced in PR [#1456](https://github.com/kubernetes-sigs/kueue/pull/1456)
- 2023-12-14T17:17:51Z · @k8s-ci-robot closed this (completed)
