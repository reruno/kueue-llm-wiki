---
kind: issue
number: 2621
title: "Flaky Test: Kueue when Creating a Job With Queueing Should readmit preempted job with workloadPriorityClass into a separate flavor"
url: "https://github.com/kubernetes-sigs/kueue/issues/2621"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-07-16T09:54:30Z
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

# Issue #2621: Flaky Test: Kueue when Creating a Job With Queueing Should readmit preempted job with workloadPriorityClass into a separate flavor

## Description

**What happened**:

Flaky Test for `End To End Suite: kindest/node:v1.29.4: [It] Kueue when Creating a Job With Queueing Should readmit preempted job with workloadPriorityClass into a separate flavor`.

```shell
{Expected success, but got an error:
    <*errors.StatusError | 0xc00029a820>: 
    resourceflavors.kueue.x-k8s.io "on-demand" already exists
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "resourceflavors.kueue.x-k8s.io \"on-demand\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "on-demand",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc00029a820>: 
    resourceflavors.kueue.x-k8s.io "on-demand" already exists
    {
        ErrStatus: {
            TypeMeta: {Kind: "", APIVersion: ""},
            ListMeta: {
                SelfLink: "",
                ResourceVersion: "",
                Continue: "",
                RemainingItemCount: nil,
            },
            Status: "Failure",
            Message: "resourceflavors.kueue.x-k8s.io \"on-demand\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "on-demand",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/e2e_test.go:99 @ 07/16/24 09:35:23.344
}
```

**What you expected to happen**:

Errors never has been seen.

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

- 2024-07-16T09:54:30Z · @tenzen-y labels: added `kind/bug`

### 2024-07-16T09:54:45Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2621#issuecomment-2230490755)

/kind flake

- 2024-07-16T09:54:48Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-07-16T09:55:17Z · @tenzen-y referenced in PR [#2619](https://github.com/kubernetes-sigs/kueue/pull/2619)
- 2024-07-16T10:22:02Z · @mbobrovskyi referenced in PR [#2623](https://github.com/kubernetes-sigs/kueue/pull/2623)

### 2024-07-16T10:25:08Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2621#issuecomment-2230549507)

/assign

- 2024-07-16T10:25:10Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-16T10:41:04Z · @k8s-ci-robot closed this (completed)
