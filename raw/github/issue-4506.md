---
kind: issue
number: 4506
title: "Flaky Test: Topology Aware Scheduling when Delete Topology when ResourceFlavor exist should not allow to delete topology"
url: "https://github.com/kubernetes-sigs/kueue/issues/4506"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-03-05T19:41:50Z
updated: 2025-03-07T21:23:48Z
closed: 2025-03-07T21:23:48Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [4511]
reactions: 0
comments: 2
---

# Issue #4506: Flaky Test: Topology Aware Scheduling when Delete Topology when ResourceFlavor exist should not allow to delete topology

## Description

**What happened**:
Failed `TopologyAwareScheduling Suite: [It] Topology Aware Scheduling when Delete Topology when ResourceFlavor exist should not allow to delete topology` in periodic CI.

```shell
{Failed after 0.258s.
The function passed to Consistently failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:116 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc000d806e0>: 
    topologies.kueue.x-k8s.io "topology" not found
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
            Message: "topologies.kueue.x-k8s.io \"topology\" not found",
            Reason: "NotFound",
            Details: {
                Name: "topology",
                Group: "kueue.x-k8s.io",
                Kind: "topologies",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Failed after 0.258s.
The function passed to Consistently failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:116 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc000d806e0>: 
    topologies.kueue.x-k8s.io "topology" not found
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
            Message: "topologies.kueue.x-k8s.io \"topology\" not found",
            Reason: "NotFound",
            Details: {
                Name: "topology",
                Group: "kueue.x-k8s.io",
                Kind: "topologies",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/tas/tas_test.go:118 @ 03/05/25 18:31:18.676
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1897350448038285312

<img width="1315" alt="Image" src="https://github.com/user-attachments/assets/40f53d21-e068-44a9-bf4c-210243c217f6" />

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

- 2025-03-05T19:41:50Z · @tenzen-y labels: added `kind/bug`

### 2025-03-05T19:41:58Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4506#issuecomment-2701900440)

/kind flake

- 2025-03-05T19:42:00Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-03-06T09:44:34Z · @mbobrovskyi referenced in PR [#4511](https://github.com/kubernetes-sigs/kueue/pull/4511)

### 2025-03-06T10:11:35Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4506#issuecomment-2703395898)

/assign

- 2025-03-06T10:11:37Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-07T21:23:48Z · @k8s-ci-robot closed this (completed)
