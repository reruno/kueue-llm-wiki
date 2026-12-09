---
kind: issue
number: 3066
title: "TestUpdateClusterQueue brittle test"
url: "https://github.com/kubernetes-sigs/kueue/issues/3066"
state: closed
state_reason: completed
author: gabesaba
author_association: MEMBER
created: 2024-09-16T10:48:05Z
updated: 2024-09-24T08:52:01Z
closed: 2024-09-24T08:52:01Z
labels: ["kind/cleanup"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["gabesaba", "mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3124]
reactions: 0
comments: 1
---

# Issue #3066: TestUpdateClusterQueue brittle test

## Description

**What would you like to be cleaned**:
in `queue.manager_test.go`, we attempt to create inadmissible workloads, to verify that they are later active when updating a ClusterQueue. Observe that they are never inadmissible, by adding an assertion right after their creation

https://github.com/kubernetes-sigs/kueue/blob/d786072f994668c0240889d93c63f48a620ea6ad/pkg/queue/manager_test.go#L159-L165

```
// also, manager.DumpInadmissible() will be empty
activeWorkloads := manager.Dump()
wantActiveWorkloads := map[string]sets.String{}
if diff := cmp.Diff(wantActiveWorkloads, activeWorkloads); diff != "" {
  t.Errorf("Unexpected active workloads (-want +got):\n%s", diff)
}
```

**Why is this needed**:
Test still passes after deletion of this section:
https://github.com/kubernetes-sigs/kueue/blob/d786072f994668c0240889d93c63f48a620ea6ad/pkg/queue/manager_test.go#L167-L185

## Timeline

- 2024-09-16T10:48:05Z · @gabesaba labels: added `kind/cleanup`
- 2024-09-16T14:20:48Z · @gabesaba referenced in PR [#3070](https://github.com/kubernetes-sigs/kueue/pull/3070)

### 2024-09-20T07:30:06Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3066#issuecomment-2363020518)

/assign

- 2024-09-20T07:30:08Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-24T08:19:18Z · @mbobrovskyi referenced in PR [#3124](https://github.com/kubernetes-sigs/kueue/pull/3124)
- 2024-09-24T08:52:02Z · @k8s-ci-robot closed this (completed)
