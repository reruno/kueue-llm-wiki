---
kind: issue
number: 3310
title: "[Flaky e2e test] Stateful set integration when Single CQ should admit group that fits"
url: "https://github.com/kubernetes-sigs/kueue/issues/3310"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-10-24T16:10:10Z
updated: 2024-10-29T07:44:56Z
closed: 2024-10-29T07:44:56Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3353]
reactions: 1
comments: 1
---

# Issue #3310: [Flaky e2e test] Stateful set integration when Single CQ should admit group that fits

## Description

/kind flake

**What happened**:

End To End Suite: kindest/node:v1.28.9: [It] Stateful set integration when Single CQ should admit group that fits expand_less | 18s

```
{Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc0006e22b0>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    } failed [FAILED] Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc0006e22b0>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/statefulset_test.go:130 @ 10/24/24 16:04:52.823
}

```

**What you expected to happen**:
no flakes

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3305/pull-kueue-test-e2e-main-1-28/1849479995282427904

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

- 2024-10-24T16:10:10Z · @mbobrovskyi labels: added `kind/bug`
- 2024-10-24T16:10:15Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-10-24T16:12:33Z · @mbobrovskyi referenced in PR [#3305](https://github.com/kubernetes-sigs/kueue/pull/3305)

### 2024-10-28T18:33:51Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3310#issuecomment-2442338469)

/assign

- 2024-10-28T18:33:53Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-10-29T06:45:38Z · @mbobrovskyi referenced in PR [#3353](https://github.com/kubernetes-sigs/kueue/pull/3353)
- 2024-10-29T07:44:56Z · @k8s-ci-robot closed this (completed)
