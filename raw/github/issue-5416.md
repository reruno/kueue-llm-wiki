---
kind: issue
number: 5416
title: "Flaky Integration Test: Topology Aware Scheduling when Single TAS Resource Flavor when Preemption is enabled within ClusterQueue should preempt the low and mid priority workloads to fit the high-priority workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/5416"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-05-30T05:59:57Z
updated: 2025-05-30T06:01:11Z
closed: 2025-05-30T06:01:10Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #5416: Flaky Integration Test: Topology Aware Scheduling when Single TAS Resource Flavor when Preemption is enabled within ClusterQueue should preempt the low and mid priority workloads to fit the high-priority workload

## Description

**What happened**:

Periodic Integration Test failed on `TopologyAwareScheduling Suite: [It] Topology Aware Scheduling when Single TAS Resource Flavor when Preemption is enabled within ClusterQueue should preempt the low and mid priority workloads to fit the high-priority workload`

```shell
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:365 with:
Not enough workloads are admitted
Expected
    <int>: 1
to equal
    <int>: 2 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:365 with:
Not enough workloads are admitted
Expected
    <int>: 1
to equal
    <int>: 2
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:1374 @ 05/29/25 18:41:09.282
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1928155106998489088

<img width="985" alt="Image" src="https://github.com/user-attachments/assets/6f7fe10e-5d96-4912-88bd-873c83e61546" />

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

- 2025-05-30T05:59:58Z · @tenzen-y labels: added `kind/bug`

### 2025-05-30T06:00:06Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5416#issuecomment-2921315748)

/kind flake

- 2025-05-30T06:00:09Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-05-30T06:01:05Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5416#issuecomment-2921317240)

Duplicated with https://github.com/kubernetes-sigs/kueue/issues/5395

/close

- 2025-05-30T06:01:10Z · @k8s-ci-robot closed this (completed)
- 2025-05-30T06:01:11Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5416#issuecomment-2921317386)
- 2025-05-30T06:01:38Z · @tenzen-y referenced in issue [#5395](https://github.com/kubernetes-sigs/kueue/issues/5395)
