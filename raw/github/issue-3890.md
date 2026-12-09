---
kind: issue
number: 3890
title: "[Flaky test]  Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack ..."
url: "https://github.com/kubernetes-sigs/kueue/issues/3890"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-12-19T10:26:17Z
updated: 2025-01-15T13:30:41Z
closed: 2025-01-15T13:30:41Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha", "tenzen-y"]
mentioned: ["mbobrovskyi", "mykysha", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3891, 3955]
reactions: 0
comments: 7
---

# Issue #3890: [Flaky test]  Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack ...

## Description

/kind flake
/kind bug

**What happened**:

test flaked: TopologyAwareScheduling Suite.[It] Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level should not admit the workload after the topology is deleted but should admit it after the topology is created

Failure on the 0.10 branch: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-10/1869374748694155264

Dashboard: https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-release-0-10

![image](https://github.com/user-attachments/assets/fb172b7a-54d4-4443-bf83-a4ca35656dba)

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

CI 

**Anything else we need to know?**:

```
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:94 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:94 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/tas/tas_test.go:585 @ 12/18/24 13:47:48.162
}
```

## Timeline

- 2024-12-19T10:26:17Z · @mimowo labels: added `kind/bug`
- 2024-12-19T10:26:21Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-12-19T10:26:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2553353295)

cc @PBundyra @mbobrovskyi PTAL

- 2024-12-19T10:27:05Z · @mimowo changed the title from "[Flaky test] "

### 2024-12-19T10:32:34Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2553367027)

/assign

- 2024-12-19T10:32:37Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-12-19T10:45:07Z · @mbobrovskyi referenced in PR [#3891](https://github.com/kubernetes-sigs/kueue/pull/3891)
- 2024-12-19T11:02:12Z · @k8s-ci-robot closed this (completed)

### 2024-12-23T05:38:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2558945672)

/reopen

It happens again https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3870/pull-kueue-test-integration-main/1871059509439369216.

- 2024-12-23T05:38:42Z · @k8s-ci-robot reopened this
- 2024-12-23T05:38:43Z · @k8s-ci-robot (bot): @mbobrovskyi: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2558945761)

### 2024-12-23T08:44:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2559219066)

/unassign

- 2024-12-23T08:44:40Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2024-12-23T09:25:50Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2559286708)

/assign @mykysha

- 2024-12-23T09:25:53Z · @k8s-ci-robot assigned @mykysha

### 2024-12-23T10:54:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3890#issuecomment-2559439291)

https://github.com/kubernetes-sigs/kueue/pull/3907
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3907/pull-kueue-test-integration-main/1871140236172464128

- 2024-12-23T10:54:53Z · @tenzen-y referenced in PR [#3907](https://github.com/kubernetes-sigs/kueue/pull/3907)
- 2025-01-10T09:58:10Z · @mykysha referenced in PR [#3955](https://github.com/kubernetes-sigs/kueue/pull/3955)
- 2025-01-15T13:30:41Z · @k8s-ci-robot closed this (completed)
