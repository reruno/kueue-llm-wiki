---
kind: issue
number: 2245
title: "[kueuectl] Flaky test \"Should stop a ClusterQueue Stop a ClusterQueue and drain workloads\""
url: "https://github.com/kubernetes-sigs/kueue/issues/2245"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-05-21T07:58:12Z
updated: 2024-05-21T10:53:18Z
closed: 2024-05-21T10:53:18Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2250]
reactions: 0
comments: 1
---

# Issue #2245: [kueuectl] Flaky test "Should stop a ClusterQueue Stop a ClusterQueue and drain workloads"

## Description

**What happened**:

The test failed on unrelated branch https://github.com/kubernetes-sigs/kueue/pull/2239

**What you expected to happen**:

No failure

**How to reproduce it (as minimally and precisely as possible)**:

Probably just repeat the build

**Anything else we need to know?**:

```
Kueuectl Suite: [It] Kueuectl Stop when Stopping a ClusterQueue Should stop a ClusterQueue Stop a ClusterQueue and drain workloads expand_less	0s
{Expected success, but got an error:
    <*errors.StatusError | 0xc0005141e0>: 
    clusterqueues.kueue.x-k8s.io "cq-1" already exists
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
            Message: "clusterqueues.kueue.x-k8s.io \"cq-1\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "cq-1",
                Group: "kueue.x-k8s.io",
                Kind: "clusterqueues",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc0005141e0>: 
    clusterqueues.kueue.x-k8s.io "cq-1" already exists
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
            Message: "clusterqueues.kueue.x-k8s.io \"cq-1\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "cq-1",
                Group: "kueue.x-k8s.io",
                Kind: "clusterqueues",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/stop_test.go:87 @ 05/21/24 07:10:01.133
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

- 2024-05-21T07:58:12Z · @mimowo labels: added `kind/bug`

### 2024-05-21T07:58:49Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2245#issuecomment-2121998110)

/kind flake
/assign @trasc

- 2024-05-21T07:58:51Z · @k8s-ci-robot assigned @trasc
- 2024-05-21T07:58:52Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-21T08:46:40Z · @tenzen-y referenced in PR [#2236](https://github.com/kubernetes-sigs/kueue/pull/2236)
- 2024-05-21T09:49:01Z · @trasc referenced in PR [#2250](https://github.com/kubernetes-sigs/kueue/pull/2250)
- 2024-05-21T10:53:18Z · @k8s-ci-robot closed this (completed)
- 2024-05-21T13:29:59Z · @trasc referenced in issue [#2247](https://github.com/kubernetes-sigs/kueue/issues/2247)
