---
kind: issue
number: 2247
title: "kueuectl: \"Should stop a ClusterQueue Stop a ClusterQueue and let the admitted workloads finish\" flakes"
url: "https://github.com/kubernetes-sigs/kueue/issues/2247"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-21T08:45:52Z
updated: 2024-05-21T16:55:58Z
closed: 2024-05-21T16:55:56Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["tenzen-y", "trasc"]
mentioned: ["tenzen-y", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 3
---

# Issue #2247: kueuectl: "Should stop a ClusterQueue Stop a ClusterQueue and let the admitted workloads finish" flakes

## Description

/kind flake
**What happened**:
Integration test failed on the "Kueuectl Suite: [It] Kueuectl Stop when Stopping a ClusterQueue Should stop a ClusterQueue Stop a ClusterQueue and let the admitted workloads finish".

```shell
{Expected success, but got an error:
    <*errors.StatusError | 0xc000afdae0>: 
    clusterqueues.kueue.x-k8s.io "cq-2" already exists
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
            Message: "clusterqueues.kueue.x-k8s.io \"cq-2\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "cq-2",
                Group: "kueue.x-k8s.io",
                Kind: "clusterqueues",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000afdae0>: 
    clusterqueues.kueue.x-k8s.io "cq-2" already exists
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
            Message: "clusterqueues.kueue.x-k8s.io \"cq-2\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "cq-2",
                Group: "kueue.x-k8s.io",
                Kind: "clusterqueues",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/kueuectl/stop_test.go:87 @ 05/21/24 08:32:52.012
}
```

**What you expected to happen**:
https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2236/pull-kueue-test-integration-main/1792834177331105792

**How to reproduce it (as minimally and precisely as possible)**:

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

- 2024-05-21T08:45:52Z · @tenzen-y labels: added `kind/bug`
- 2024-05-21T08:45:55Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-21T08:46:40Z · @tenzen-y referenced in PR [#2236](https://github.com/kubernetes-sigs/kueue/pull/2236)

### 2024-05-21T13:29:59Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2247#issuecomment-2122644044)

@tenzen-y this looks to be a duplicate of #2245, Am I missing something?

### 2024-05-21T16:55:52Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2247#issuecomment-2123052946)

> @tenzen-y this looks to be a duplicate of #2245, Am I missing something?

@trasc Oh, it seems that both indicate the same verifications :)
Thank you for pointing this out!
/close

- 2024-05-21T16:55:56Z · @k8s-ci-robot closed this (completed)
- 2024-05-21T16:55:57Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2247#issuecomment-2123053109)
