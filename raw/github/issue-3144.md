---
kind: issue
number: 3144
title: "[Flaky integration test] RayCluster controller Should reconcile RayClusters"
url: "https://github.com/kubernetes-sigs/kueue/issues/3144"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-09-26T12:32:01Z
updated: 2024-09-30T07:32:04Z
closed: 2024-09-30T07:32:04Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["mbobrovskyi", "trasc"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3145]
reactions: 0
comments: 3
---

# Issue #3144: [Flaky integration test] RayCluster controller Should reconcile RayClusters

## Description

/kind flake

**What happened**:
Flaky test on pull-kueue-test-integration-main:

RayCluster Controller Suite: [It] RayCluster controller Should reconcile RayClusters

```
{Timed out after 5.001s.
Expected
    <bool>: false
to be true failed [FAILED] Timed out after 5.001s.
Expected
    <bool>: false
to be true
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/raycluster/raycluster_controller_test.go:192 @ 09/26/24 12:00:41.972
}
```

**What you expected to happen**:
No random failure.

**How to reproduce it (as minimally and precisely as possible)**:
Repeat the build: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3143/pull-kueue-test-integration-main/1839271461601153024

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

- 2024-09-26T12:32:01Z · @mbobrovskyi labels: added `kind/bug`
- 2024-09-26T12:32:04Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-09-26T12:32:28Z · @mbobrovskyi referenced in PR [#3143](https://github.com/kubernetes-sigs/kueue/pull/3143)

### 2024-09-26T12:54:28Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3144#issuecomment-2376873821)

/assign

- 2024-09-26T12:54:30Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-09-26T12:58:33Z · @mbobrovskyi referenced in PR [#3145](https://github.com/kubernetes-sigs/kueue/pull/3145)

### 2024-09-26T13:02:39Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3144#issuecomment-2376893450)

/unassign

- 2024-09-26T13:02:41Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2024-09-26T13:29:20Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3144#issuecomment-2376982217)

/assign

- 2024-09-26T13:29:23Z · @k8s-ci-robot assigned @trasc
- 2024-09-27T17:15:41Z · @tenzen-y referenced in PR [#3132](https://github.com/kubernetes-sigs/kueue/pull/3132)
- 2024-09-27T17:17:12Z · @mimowo referenced in issue [#3154](https://github.com/kubernetes-sigs/kueue/issues/3154)
- 2024-09-30T07:32:04Z · @k8s-ci-robot closed this (completed)
