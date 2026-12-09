---
kind: issue
number: 6604
title: "[0.12] Flaky Integration Test: Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level should respect TAS usage by admitted workloads after reboot; second workload created before reboot"
url: "https://github.com/kubernetes-sigs/kueue/issues/6604"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-18T10:59:42Z
updated: 2025-12-01T14:54:54Z
closed: 2025-12-01T14:54:34Z
labels: ["kind/bug", "lifecycle/stale", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #6604: [0.12] Flaky Integration Test: Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level should respect TAS usage by admitted workloads after reboot; second workload created before reboot

## Description

**What happened**:

The `TopologyAwareScheduling Suite: [It] Topology Aware Scheduling when Single TAS Resource Flavor when Nodes are created before test with rack being the lowest level should respect TAS usage by admitted workloads after reboot; second workload created before reboot` case failed in periodic Job.

```shell
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:551 with:
pending_workloads with status=inadmissible
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/util/util.go:551 with:
pending_workloads with status=inadmissible
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:580 @ 08/18/25 07:44:42.779
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-12/1957343662291554304

<img width="1344" height="229" alt="Image" src="https://github.com/user-attachments/assets/b7d5527f-3e64-444b-9ca3-f1a6a60cd480" />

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

- 2025-08-18T10:59:43Z · @tenzen-y labels: added `kind/bug`

### 2025-08-18T10:59:47Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6604#issuecomment-3196180039)

/kind flake

- 2025-08-18T10:59:50Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-09-02T14:14:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6604#issuecomment-3245543181)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6631/pull-kueue-test-integration-baseline-main/1962875473557983232

- 2025-09-02T14:15:15Z · @mimowo referenced in PR [#6631](https://github.com/kubernetes-sigs/kueue/pull/6631)
- 2025-12-01T14:49:29Z · @k8s-triage-robot (bot): The Kubernetes project currently lacks enough contributors to adequately respond to all issues. This bot triages un-triaged issues according to the following rules: - After 90d of inactivity, `lifecycle/stale` is applied - After 30d of ina… · [link](https://github.com/kubernetes-sigs/kueue/issues/6604#issuecomment-3596963447)
- 2025-12-01T14:49:32Z · @k8s-ci-robot labels: added `lifecycle/stale`

### 2025-12-01T14:54:28Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6604#issuecomment-3596995525)

/close
we no longer have logs, but from the snippet it seems it is likely solved by https://github.com/kubernetes-sigs/kueue/pull/7845

This is because this PR still sets reason=inadmissible in case of a conflict:

- 2025-12-01T14:54:34Z · @k8s-ci-robot closed this (completed)
- 2025-12-01T14:54:35Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6604#issuecomment-3596996369)

### 2025-12-01T14:54:43Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6604#issuecomment-3596997263)

Let's re-open if it happens again, or open a new one
