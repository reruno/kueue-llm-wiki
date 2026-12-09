---
kind: issue
number: 2581
title: "Flaky e2e: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job"
url: "https://github.com/kubernetes-sigs/kueue/issues/2581"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-07-11T11:39:16Z
updated: 2024-07-15T11:59:10Z
closed: 2024-07-15T11:59:10Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2608]
reactions: 0
comments: 3
---

# Issue #2581: Flaky e2e: Kueue visibility server when There are pending workloads due to capacity maxed by the admitted job

## Description

**What happened**:
```
{Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc000916e80>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    } failed [FAILED] Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc000916e80>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    }
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:133 @ 07/10/24 20:52:49.276
}
```

**What you expected to happen**:
No issue

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2553/pull-kueue-test-e2e-main-1-27/1811140041414545408
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2579/pull-kueue-test-e2e-main-1-29/1811357227194257408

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

- 2024-07-11T11:39:16Z · @mbobrovskyi labels: added `kind/bug`
- 2024-07-11T11:42:36Z · @mbobrovskyi changed the title from "Flaky e2e: ueue visibility server when There are pending workloads due to capacity maxed by the admitted job Should allow fetching information about pending workloads in ClusterQueue"
- 2024-07-11T11:43:13Z · @mbobrovskyi referenced in PR [#2553](https://github.com/kubernetes-sigs/kueue/pull/2553)
- 2024-07-11T11:50:22Z · @mbobrovskyi referenced in PR [#2579](https://github.com/kubernetes-sigs/kueue/pull/2579)
- 2024-07-11T13:48:48Z · @mbobrovskyi referenced in PR [#2578](https://github.com/kubernetes-sigs/kueue/pull/2578)

### 2024-07-11T13:53:27Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2581#issuecomment-2223002176)

cc @PBundyra

### 2024-07-11T16:53:32Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2581#issuecomment-2223427263)

/kind flake

- 2024-07-11T16:53:34Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-07-12T21:00:25Z · @mbobrovskyi referenced in PR [#2600](https://github.com/kubernetes-sigs/kueue/pull/2600)
- 2024-07-15T05:16:56Z · @mbobrovskyi referenced in PR [#2606](https://github.com/kubernetes-sigs/kueue/pull/2606)

### 2024-07-15T06:05:57Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2581#issuecomment-2227757267)

/assign

- 2024-07-15T06:05:59Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-15T06:06:11Z · @mbobrovskyi referenced in PR [#2608](https://github.com/kubernetes-sigs/kueue/pull/2608)
- 2024-07-15T11:59:11Z · @k8s-ci-robot closed this (completed)
