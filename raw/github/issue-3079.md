---
kind: issue
number: 3079
title: "[Flaky integration test] Provisioning when A workload is using a provision admission check Should set the condition rejected when the provision fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/3079"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-17T14:13:26Z
updated: 2024-10-01T16:05:52Z
closed: 2024-10-01T16:05:52Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3170]
reactions: 0
comments: 2
---

# Issue #3079: [Flaky integration test] Provisioning when A workload is using a provision admission check Should set the condition rejected when the provision fails

## Description

/kind flake

**What happened**:

An test failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/3078/pull-kueue-test-integration-main/1836042561878233088

**What you expected to happen**:

No random failure.

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build.

**Anything else we need to know?**:

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:471 with:
Expected
    <v1beta1.CheckState>: Pending
to equal
    <v1beta1.CheckState>: Rejected failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:471 with:
Expected
    <v1beta1.CheckState>: Pending
to equal
    <v1beta1.CheckState>: Rejected
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:472 @ 09/17/24 14:06:35.18
}
```

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-09-17T14:13:26Z · @mimowo labels: added `kind/bug`
- 2024-09-17T14:13:29Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-09-17T14:14:11Z · @mimowo referenced in PR [#3078](https://github.com/kubernetes-sigs/kueue/pull/3078)

### 2024-09-17T14:19:54Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3079#issuecomment-2355989837)

/cc @mbobrovskyi @trasc

### 2024-10-01T06:52:27Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3079#issuecomment-2384941155)

/assign

- 2024-10-01T06:52:29Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-01T11:16:03Z · @mbobrovskyi referenced in PR [#3170](https://github.com/kubernetes-sigs/kueue/pull/3170)
- 2024-10-01T16:05:52Z · @k8s-ci-robot closed this (completed)
