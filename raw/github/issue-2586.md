---
kind: issue
number: 2586
title: "Flaky Test: Kueue visibility server when A subject is bound to kueue-batch-admin-role Should return an appropriate error"
url: "https://github.com/kubernetes-sigs/kueue/issues/2586"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-07-11T16:52:55Z
updated: 2024-07-16T16:03:29Z
closed: 2024-07-16T16:03:29Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["alculquicondor", "mbobrovskyi", "tenzen-y"]
mentioned: ["pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2606]
reactions: 1
comments: 4
---

# Issue #2586: Flaky Test: Kueue visibility server when A subject is bound to kueue-batch-admin-role Should return an appropriate error

## Description

**What happened**:

The `End To End Suite: kindest/node:v1.30.0: [It] Kueue visibility server when A subject is bound to kueue-batch-admin-role Should return an appropriate error expand_less` failed.

```shell
{Expected
    <v1.StatusReason>: Forbidden
to equal
    <v1.StatusReason>: NotFound failed [FAILED] Expected
    <v1.StatusReason>: Forbidden
to equal
    <v1.StatusReason>: NotFound
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/visibility_test.go:506 @ 07/11/24 16:47:21.333
}
```

**What you expected to happen**:
Never seen these errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/mkubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2584/pull-kueue-test-e2e-main-1-30/1811439474740039680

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

- 2024-07-11T16:52:55Z · @tenzen-y labels: added `kind/bug`

### 2024-07-11T16:53:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2586#issuecomment-2223426619)

/kind flake

- 2024-07-11T16:53:06Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-07-11T16:54:20Z · @tenzen-y referenced in PR [#2584](https://github.com/kubernetes-sigs/kueue/pull/2584)

### 2024-07-11T17:17:00Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2586#issuecomment-2223480726)

cc @PBundyra

### 2024-07-12T13:55:40Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2586#issuecomment-2225641683)

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/directory/pull-kueue-test-e2e-main-1-27/1811394213485481984

### 2024-07-15T04:34:25Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2586#issuecomment-2227685083)

/assign

- 2024-07-15T04:34:26Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-15T04:45:17Z · @mbobrovskyi referenced in PR [#2606](https://github.com/kubernetes-sigs/kueue/pull/2606)
- 2024-07-16T16:03:29Z · @k8s-ci-robot closed this (completed)
