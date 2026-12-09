---
kind: issue
number: 2920
title: "Flaky End To End Suite: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job"
url: "https://github.com/kubernetes-sigs/kueue/issues/2920"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-08-28T05:05:27Z
updated: 2024-08-28T15:43:04Z
closed: 2024-08-28T15:43:04Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2922]
reactions: 1
comments: 2
---

# Issue #2920: Flaky End To End Suite: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job

## Description

**What happened**:

Flaky End to End Test on "End To End Suite: kindest/node:v1.29.4: [It] Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue"

```shell
{Timed out after 5.001s.
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 5.001s.
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/visibility_test.go:174 @ 08/27/24 21:24:32.932
}
```

**What you expected to happen**:

Any errors have never been seen.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-e2e-main-1-29/1828542136862117888

<img width="1016" alt="Screenshot 2024-08-28 at 14 04 41" src="https://github.com/user-attachments/assets/a9bb8bd0-389f-49b5-93ba-831c1a5c2a19">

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

- 2024-08-28T05:05:28Z · @tenzen-y labels: added `kind/bug`

### 2024-08-28T05:05:35Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2920#issuecomment-2314324131)

/kind flake

- 2024-08-28T05:05:37Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-28T06:08:23Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2920#issuecomment-2314394540)

/assign

- 2024-08-28T06:08:25Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-08-28T07:11:00Z · @mbobrovskyi referenced in PR [#2922](https://github.com/kubernetes-sigs/kueue/pull/2922)
- 2024-08-28T12:07:02Z · @mbobrovskyi referenced in issue [#2924](https://github.com/kubernetes-sigs/kueue/issues/2924)
- 2024-08-28T15:43:04Z · @k8s-ci-robot closed this (completed)
