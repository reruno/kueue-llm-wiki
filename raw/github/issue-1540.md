---
kind: issue
number: 1540
title: "integration test for MultiKueue is flaky"
url: "https://github.com/kubernetes-sigs/kueue/issues/1540"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-01-03T14:18:49Z
updated: 2024-01-11T15:49:59Z
closed: 2024-01-11T15:49:59Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [1569]
reactions: 0
comments: 4
---

# Issue #1540: integration test for MultiKueue is flaky

## Description

**What happened**:

Integration test "Multikueue Suite: [It] Multikueue when Using multiple clusters Cluster kubeconfig propagation worker1" 
fails occasionally on unrelated branches.

**Anything else we need to know?**:

Example failure: 
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1397/pull-kueue-test-integration-main/1742541526778515456

Details below in case the link expires.

```
{  &v1beta1.Workload{
  	TypeMeta: {},
  	ObjectMeta: v1.ObjectMeta{
  		... // 3 identical fields
  		SelfLink:          "",
  		UID:               "91e52491-ea73-4180-8069-10d9cf949772",
- 		ResourceVersion:   "218",
+ 		ResourceVersion:   "219",
  		Generation:        1,
  		CreationTimestamp: {Time: s"2024-01-03 13:56:17 +0000 UTC"},
  		... // 4 identical fields
  		OwnerReferences: nil,
  		Finalizers:      nil,
  		ManagedFields: []v1.ManagedFieldsEntry{
+ 			{
+ 				Manager:     "kueue-admission",
+ 				Operation:   "Apply",
+ 				APIVersion:  "kueue.x-k8s.io/v1beta1",
+ 				Time:        s"2024-01-03 13:56:17 +0000 UTC",
+ 				FieldsType:  "FieldsV1",
+ 				FieldsV1:    s`{"f:status":{"f:conditions":{"k:{\"type\":\"QuotaReserved\"}":{".":{},"f:lastTransitionTime":{},"f:message":{},"f:reason":{},"f:`...,
+ 				Subresource: "status",
+ 			},
  			{Manager: "multikueue.test", Operation: "Update", APIVersion: "kueue.x-k8s.io/v1beta1", Time: s"2024-01-03 13:56:17 +0000 UTC", ...},
  		},
  	},
  	Spec: {PodSets: {{Name: "main", Template: {Spec: {Containers: {{Name: "c"}}, RestartPolicy: "Never"}}, Count: 1}}, Active: &true},
  	Status: v1beta1.WorkloadStatus{
  		Admission:  nil,
- 		Conditions: nil,
+ 		Conditions: []v1.Condition{
+ 			{
+ 				Type:               "QuotaReserved",
+ 				Status:             "False",
+ 				LastTransitionTime: s"2024-01-03 13:56:17 +0000 UTC",
+ 				Reason:             "Inadmissible",
+ 				Message:            "LocalQueue  doesn't exist",
+ 			},
+ 		},
  		ReclaimablePods: nil,
  		AdmissionChecks: nil,
  	},
  }
 failed [FAILED]   &v1beta1.Workload{
  	TypeMeta: {},
  	ObjectMeta: v1.ObjectMeta{
  		... // 3 identical fields
  		SelfLink:          "",
  		UID:               "91e52491-ea73-4180-8069-10d9cf949772",
- 		ResourceVersion:   "218",
+ 		ResourceVersion:   "219",
  		Generation:        1,
  		CreationTimestamp: {Time: s"2024-01-03 13:56:17 +0000 UTC"},
  		... // 4 identical fields
  		OwnerReferences: nil,
  		Finalizers:      nil,
  		ManagedFields: []v1.ManagedFieldsEntry{
+ 			{
+ 				Manager:     "kueue-admission",
+ 				Operation:   "Apply",
+ 				APIVersion:  "kueue.x-k8s.io/v1beta1",
+ 				Time:        s"2024-01-03 13:56:17 +0000 UTC",
+ 				FieldsType:  "FieldsV1",
+ 				FieldsV1:    s`{"f:status":{"f:conditions":{"k:{\"type\":\"QuotaReserved\"}":{".":{},"f:lastTransitionTime":{},"f:message":{},"f:reason":{},"f:`...,
+ 				Subresource: "status",
+ 			},
  			{Manager: "multikueue.test", Operation: "Update", APIVersion: "kueue.x-k8s.io/v1beta1", Time: s"2024-01-03 13:56:17 +0000 UTC", ...},
  		},
  	},
  	Spec: {PodSets: {{Name: "main", Template: {Spec: {Containers: {{Name: "c"}}, RestartPolicy: "Never"}}, Count: 1}}, Active: &true},
  	Status: v1beta1.WorkloadStatus{
  		Admission:  nil,
- 		Conditions: nil,
+ 		Conditions: []v1.Condition{
+ 			{
+ 				Type:               "QuotaReserved",
+ 				Status:             "False",
+ 				LastTransitionTime: s"2024-01-03 13:56:17 +0000 UTC",
+ 				Reason:             "Inadmissible",
+ 				Message:            "LocalQueue  doesn't exist",
+ 			},
+ 		},
  		ReclaimablePods: nil,
  		AdmissionChecks: nil,
  	},
  }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/multikueue/multikueue_test.go:108 @ 01/03/24 13:56:17.995
}
```

## Timeline

- 2024-01-03T14:18:49Z · @mimowo labels: added `kind/bug`

### 2024-01-03T14:19:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1540#issuecomment-1875444304)

/kind flake

- 2024-01-03T14:19:24Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-01-03T14:19:34Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1540#issuecomment-1875444618)

cc @trasc

### 2024-01-05T04:16:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1540#issuecomment-1878099808)

I guess that this is similar to https://github.com/kubernetes-sigs/kueue/issues/1490.

### 2024-01-10T10:56:22Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1540#issuecomment-1884622552)

/assign @trasc

- 2024-01-10T10:56:24Z · @k8s-ci-robot assigned @trasc
- 2024-01-10T18:30:19Z · @alculquicondor referenced in PR [#1483](https://github.com/kubernetes-sigs/kueue/pull/1483)
- 2024-01-11T13:49:55Z · @trasc referenced in PR [#1569](https://github.com/kubernetes-sigs/kueue/pull/1569)
- 2024-01-11T15:49:59Z · @k8s-ci-robot closed this (completed)
