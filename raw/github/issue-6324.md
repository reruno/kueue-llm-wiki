---
kind: issue
number: 6324
title: "[Flaky] Scheduler when Using AdmissionFairSharing at ClusterQueue level admits one workload from each LocalQueue when quota is limited"
url: "https://github.com/kubernetes-sigs/kueue/issues/6324"
state: closed
state_reason: completed
author: "IrvingMg"
author_association: MEMBER
created: 2025-07-31T11:49:36Z
updated: 2025-08-12T13:41:16Z
closed: 2025-08-12T13:41:16Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["IrvingMg", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [6556]
reactions: 0
comments: 1
---

# Issue #6324: [Flaky] Scheduler when Using AdmissionFairSharing at ClusterQueue level admits one workload from each LocalQueue when quota is limited

## Description

**What happened**:
Scheduler Fair Sharing Suite: [It] Scheduler when Using AdmissionFairSharing at ClusterQueue level admits one workload from each LocalQueue when quota is limited

```
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:355 with:
Not enough workloads are admitted
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:355 with:
Not enough workloads are admitted
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/scheduler/fairsharing/fair_sharing_test.go:575 @ 07/31/25 10:47:58.158
}
```

**What you expected to happen**:
No failures

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6297/pull-kueue-test-integration-baseline-main/1950867693955452928

**Anything else we need to know?**:

/kind flake

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2025-07-31T11:49:36Z · @IrvingMg labels: added `kind/bug`
- 2025-07-31T11:49:38Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-07-31T11:50:57Z · @IrvingMg referenced in issue [#6227](https://github.com/kubernetes-sigs/kueue/issues/6227)
- 2025-08-11T14:39:44Z · @tenzen-y referenced in PR [#6536](https://github.com/kubernetes-sigs/kueue/pull/6536)

### 2025-08-11T14:39:59Z · @tenzen-y commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/6324#issuecomment-3175168666)

We observed this again 
- https://github.com/kubernetes-sigs/kueue/pull/6536
- https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6536/pull-kueue-test-integration-baseline-main/1954911786192867328

- 2025-08-12T10:03:35Z · @PBundyra referenced in PR [#6556](https://github.com/kubernetes-sigs/kueue/pull/6556)
- 2025-08-12T13:41:17Z · @k8s-ci-robot closed this (completed)
