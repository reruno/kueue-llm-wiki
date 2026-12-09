---
kind: issue
number: 5588
title: "[release-0.12] Flaky Integration Test: Scheduler when Scheduling workloads on clusterQueues Should admit workloads with admission checks"
url: "https://github.com/kubernetes-sigs/kueue/issues/5588"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-06-09T14:30:36Z
updated: 2025-06-17T11:49:01Z
closed: 2025-06-17T11:49:01Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [5671]
reactions: 0
comments: 2
---

# Issue #5588: [release-0.12] Flaky Integration Test: Scheduler when Scheduling workloads on clusterQueues Should admit workloads with admission checks

## Description

**What happened**:
```
Scheduler Suite: [It] Scheduler when Scheduling workloads on clusterQueues Should admit workloads with admission checks 

{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:478 with:
Expected object to be comparable, diff:   (*v1beta1.Admission)(
- 	&{
- 		ClusterQueue: "admission-check-cq",
- 		PodSetAssignments: []v1beta1.PodSetAssignment{
- 			{
- 				Name:          "main",
- 				Flavors:       map[v1.ResourceName]v1beta1.ResourceFlavorReference{...},
- 				ResourceUsage: v1.ResourceList{...},
- 				Count:         &1,
- 			},
- 		},
- 	},
+ 	nil,
  )
 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:478 with:
Expected object to be comparable, diff:   (*v1beta1.Admission)(
- 	&{
- 		ClusterQueue: "admission-check-cq",
- 		PodSetAssignments: []v1beta1.PodSetAssignment{
- 			{
- 				Name:          "main",
- 				Flavors:       map[v1.ResourceName]v1beta1.ResourceFlavorReference{...},
- 				ResourceUsage: v1.ResourceList{...},
- 				Count:         &1,
- 			},
- 		},
- 	},
+ 	nil,
  )
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/scheduler_test.go:477 @ 06/09/25 14:20:13.105
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5586/pull-kueue-test-integration-baseline-release-0-12/1932077407703928832

**Anything else we need to know?**:

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-06-09T14:30:37Z · @mbobrovskyi labels: added `kind/bug`

### 2025-06-09T14:30:43Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5588#issuecomment-2955972977)

/kind flake

- 2025-06-09T14:30:47Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-06-09T14:31:10Z · @mbobrovskyi referenced in PR [#5586](https://github.com/kubernetes-sigs/kueue/pull/5586)
- 2025-06-17T11:02:43Z · @mbobrovskyi changed the title from "[Flaky Integration test]: Scheduler when Scheduling workloads on clusterQueues Should admit workloads with admission checks"
- 2025-06-17T11:09:28Z · @mbobrovskyi changed the title from "[release-0-12] Flaky Integration Test: Scheduler when Scheduling workloads on clusterQueues Should admit workloads with admission checks"

### 2025-06-17T11:23:40Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5588#issuecomment-2979977792)

/assign

- 2025-06-17T11:23:42Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-06-17T11:25:28Z · @mbobrovskyi referenced in PR [#5671](https://github.com/kubernetes-sigs/kueue/pull/5671)
- 2025-06-17T11:49:01Z · @k8s-ci-robot closed this (completed)
