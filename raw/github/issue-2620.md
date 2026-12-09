---
kind: issue
number: 2620
title: "Flaky Test: Kueue when Creating a Job With Queueing Should readmit preempted job with priorityClass into a separate flavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/2620"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-07-16T09:51:07Z
updated: 2024-07-16T10:41:04Z
closed: 2024-07-16T10:41:04Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2623]
reactions: 0
comments: 2
---

# Issue #2620: Flaky Test: Kueue when Creating a Job With Queueing Should readmit preempted job with priorityClass into a separate flavor

## Description

**What happened**:

Flaky Test for `End To End Suite: kindest/node:v1.29.4: [It] Kueue when Creating a Job With Queueing Should readmit preempted job with priorityClass into a separate flavor`.

```shell
{Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc0008604b0>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    } failed [FAILED] Timed out after 5.001s.
The matcher passed to Eventually returned the following error:
    <*errors.errorString | 0xc0008604b0>: 
    NotFoundError expects an error
    {
        s: "NotFoundError expects an error",
    }
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/e2e_test.go:125 @ 07/16/24 09:35:23.309
}
```

**What you expected to happen**:

Errors have never been seen.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2619/pull-kueue-test-e2e-release-0-7-1-29/1813144006800969728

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

- 2024-07-16T09:51:07Z · @tenzen-y labels: added `kind/bug`

### 2024-07-16T09:51:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2620#issuecomment-2230484006)

/kind flake

- 2024-07-16T09:51:27Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-07-16T09:55:17Z · @tenzen-y referenced in PR [#2619](https://github.com/kubernetes-sigs/kueue/pull/2619)
- 2024-07-16T10:22:02Z · @mbobrovskyi referenced in PR [#2623](https://github.com/kubernetes-sigs/kueue/pull/2623)

### 2024-07-16T10:25:19Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2620#issuecomment-2230549805)

/assign

- 2024-07-16T10:25:21Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-16T10:41:04Z · @k8s-ci-robot closed this (completed)
