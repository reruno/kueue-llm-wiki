---
kind: issue
number: 1663
title: "Fleky multikueue E2E tests"
url: "https://github.com/kubernetes-sigs/kueue/issues/1663"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-01-29T10:41:43Z
updated: 2024-02-05T10:24:32Z
closed: 2024-02-05T10:24:30Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["tenzen-y", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #1663: Fleky multikueue E2E tests

## Description

**What happened**:

The below error happened:

```shell
{Timed out after 30.000s.
Expected
    <nil>: nil
to be a NotFound error failed [FAILED] Timed out after 30.000s.
Expected
    <nil>: nil
to be a NotFound error
In [BeforeSuite] at: /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:74 @ 01/29/24 10:28:36.861
}
```

**What you expected to happen**:

No errors happened.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/1662/pull-kueue-test-e2e-main-1-29/1751913992147701760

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

- 2024-01-29T10:41:43Z · @tenzen-y labels: added `kind/bug`

### 2024-01-29T10:41:49Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1663#issuecomment-1914421691)

/kind flake

- 2024-01-29T10:41:52Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-01-29T10:42:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1663#issuecomment-1914423578)

cc: @trasc

- 2024-01-29T10:43:12Z · @tenzen-y referenced in PR [#1662](https://github.com/kubernetes-sigs/kueue/pull/1662)

### 2024-02-05T10:24:25Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/1663#issuecomment-1926657581)

/close

This happened because out of the two replicas of kueue-controller-manager the one that is not the leader finished seting up the certificates and is able to perform the webhook actions (including adding RF finalizers), but the leader is still waiting for the certificate generation hence is unable to remove the RF finalizers.

However the way we wait for kueue to be ready has changed in #1674

- 2024-02-05T10:24:30Z · @k8s-ci-robot (bot): @trasc: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/1663#issuecomment-1926657904)
- 2024-02-05T10:24:30Z · @k8s-ci-robot closed this (completed)
