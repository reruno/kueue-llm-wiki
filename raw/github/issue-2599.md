---
kind: issue
number: 2599
title: "Flaky test: The workload's admission is removed Should restore the original node selectors"
url: "https://github.com/kubernetes-sigs/kueue/issues/2599"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-07-12T20:29:00Z
updated: 2024-07-15T15:19:11Z
closed: 2024-07-15T15:19:11Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2600]
reactions: 0
comments: 2
---

# Issue #2599: Flaky test: The workload's admission is removed Should restore the original node selectors

## Description

**What happened**:
PyTorchJob Controller Suite: [It] Job controller interacting with scheduler when The workload's admission is removed Should restore the original node selectors

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc002021540>: 
    object is being deleted: resourceflavors.kueue.x-k8s.io "spot-untainted" already exists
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
            Message: "object is being deleted: resourceflavors.kueue.x-k8s.io \"spot-untainted\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "spot-untainted",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc002021540>: 
    object is being deleted: resourceflavors.kueue.x-k8s.io "spot-untainted" already exists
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
            Message: "object is being deleted: resourceflavors.kueue.x-k8s.io \"spot-untainted\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "spot-untainted",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/pytorchjob/pytorchjob_controller_test.go:493 @ 07/12/24 20:11:04.513
}
```

**What you expected to happen**:
Never seen these errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2598/pull-kueue-test-integration-main/1811853301533118464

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

- 2024-07-12T20:29:00Z · @mbobrovskyi labels: added `kind/bug`
- 2024-07-12T20:29:28Z · @mbobrovskyi referenced in PR [#2598](https://github.com/kubernetes-sigs/kueue/pull/2598)

### 2024-07-12T20:30:59Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2599#issuecomment-2226311054)

/kind flake

- 2024-07-12T20:31:02Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-07-12T20:51:27Z · @mbobrovskyi referenced in PR [#2600](https://github.com/kubernetes-sigs/kueue/pull/2600)

### 2024-07-15T04:33:55Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2599#issuecomment-2227684751)

/assign

- 2024-07-15T04:33:57Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-07-15T15:19:12Z · @k8s-ci-robot closed this (completed)
