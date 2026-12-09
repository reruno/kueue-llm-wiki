---
kind: issue
number: 2885
title: "[Flaky test] E2E Pod groups when Single CQ Failed Pod can be replaced in group"
url: "https://github.com/kubernetes-sigs/kueue/issues/2885"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-08-23T21:48:26Z
updated: 2024-08-26T14:27:31Z
closed: 2024-08-26T14:27:31Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2887]
reactions: 0
comments: 2
---

# Issue #2885: [Flaky test] E2E Pod groups when Single CQ Failed Pod can be replaced in group

## Description

**What happened**:
Flaky E2E Pod groups when Single CQ Failed Pod can be replaced in group test.

```
{Timed out after 5.000s.
Expected
    <v1.PodPhase>: Running
to equal
    <v1.PodPhase>: Failed failed [FAILED] Timed out after 5.000s.
Expected
    <v1.PodPhase>: Running
to equal
    <v1.PodPhase>: Failed
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/pod_test.go:229 @ 08/23/24 21:40:10.786
}
```

**What you expected to happen**:
It never happened.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2884/pull-kueue-test-e2e-main-1-30/1827095865718738944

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

- 2024-08-23T21:48:26Z · @mbobrovskyi labels: added `kind/bug`
- 2024-08-23T21:49:38Z · @mbobrovskyi referenced in PR [#2884](https://github.com/kubernetes-sigs/kueue/pull/2884)
- 2024-08-23T23:51:36Z · @mbobrovskyi referenced in PR [#2887](https://github.com/kubernetes-sigs/kueue/pull/2887)

### 2024-08-23T23:52:54Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2885#issuecomment-2307935400)

/assign

- 2024-08-23T23:52:56Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-08-23T23:53:31Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2885#issuecomment-2307935694)

/kind flake

- 2024-08-23T23:53:33Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-08-26T14:27:31Z · @k8s-ci-robot closed this (completed)
- 2026-03-09T06:15:31Z · @sohankunkerkar referenced in issue [#9713](https://github.com/kubernetes-sigs/kueue/issues/9713)
