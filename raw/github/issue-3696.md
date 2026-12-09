---
kind: issue
number: 3696
title: "Fleky Test: TopologyAwareScheduling for MPIJob when Creating a MPIJob"
url: "https://github.com/kubernetes-sigs/kueue/issues/3696"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-12-02T06:57:33Z
updated: 2024-12-02T11:21:01Z
closed: 2024-12-02T11:21:01Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha", "tenzen-y"]
mentioned: ["mbobrovskyi", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3697]
reactions: 0
comments: 4
---

# Issue #3696: Fleky Test: TopologyAwareScheduling for MPIJob when Creating a MPIJob

## Description

**What happened**:

Periodic Tests failed on "End To End TAS Suite: kindest/node:v1.31.1: [It] TopologyAwareScheduling for MPIJob when Creating a MPIJob Should place pods based on the ranks-ordering".

```shell
{Expected success, but got an error:
    <*errors.StatusError | 0xc0002a99a0>: 
    resourceflavors.kueue.x-k8s.io "tas-flavor" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"tas-flavor\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "tas-flavor",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc0002a99a0>: 
    resourceflavors.kueue.x-k8s.io "tas-flavor" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"tas-flavor\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "tas-flavor",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [BeforeEach] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/tas/mpijob_test.go:65 @ 12/01/24 16:48:43.896
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-tas-e2e-main/1863261324973182976

**Anything else we need to know?**:

<img width="1212" alt="Screenshot 2024-12-02 at 15 55 06" src="https://github.com/user-attachments/assets/35379c08-9016-4d48-af45-3abfeb7d8617">

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-12-02T06:57:33Z · @tenzen-y labels: added `kind/bug`

### 2024-12-02T06:57:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3696#issuecomment-2510720608)

/kind flake

- 2024-12-02T06:57:41Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-12-02T07:20:23Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3696#issuecomment-2510754355)

/cc @mbobrovskyi @PBundyra

### 2024-12-02T07:20:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3696#issuecomment-2510755472)

Seem like this is just a consequence of the failed cleanup here https://github.com/kubernetes-sigs/kueue/issues/3695

### 2024-12-02T09:03:21Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3696#issuecomment-2510947609)

/assign

- 2024-12-02T09:03:23Z · @k8s-ci-robot assigned @mykysha
- 2024-12-02T10:00:17Z · @mykysha referenced in PR [#3697](https://github.com/kubernetes-sigs/kueue/pull/3697)
- 2024-12-02T11:21:01Z · @k8s-ci-robot closed this (completed)
