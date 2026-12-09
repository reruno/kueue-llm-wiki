---
kind: issue
number: 3626
title: "[Flaky E2E] Deployment should admit workloads after change queue-name if AvailableReplicas = 0"
url: "https://github.com/kubernetes-sigs/kueue/issues/3626"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-11-25T10:27:47Z
updated: 2024-11-27T13:16:05Z
closed: 2024-11-25T15:40:57Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3634]
reactions: 0
comments: 4
---

# Issue #3626: [Flaky E2E] Deployment should admit workloads after change queue-name if AvailableReplicas = 0

## Description

**What happened**:
End To End Suite: kindest/node:v1.28.9: [It] Deployment should admit workloads after change queue-name if AvailableReplicas = 0

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc000996960>: 
    workloads.kueue.x-k8s.io "pod-deployment-6d47d84db6-89fv2-c7e95" not found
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
            Message: "workloads.kueue.x-k8s.io \"pod-deployment-6d47d84db6-89fv2-c7e95\" not found",
            Reason: "NotFound",
            Details: {
                Name: "pod-deployment-6d47d84db6-89fv2-c7e95",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000996960>: 
    workloads.kueue.x-k8s.io "pod-deployment-6d47d84db6-89fv2-c7e95" not found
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
            Message: "workloads.kueue.x-k8s.io \"pod-deployment-6d47d84db6-89fv2-c7e95\" not found",
            Reason: "NotFound",
            Details: {
                Name: "pod-deployment-6d47d84db6-89fv2-c7e95",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/singlecluster/deployment_test.go:202 @ 11/25/24 10:17:18.844
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3615/pull-kueue-test-e2e-main-1-28/1860988860012433408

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

- 2024-11-25T10:27:47Z · @mbobrovskyi labels: added `kind/bug`
- 2024-11-25T10:28:03Z · @mbobrovskyi referenced in PR [#3615](https://github.com/kubernetes-sigs/kueue/pull/3615)

### 2024-11-25T10:38:14Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3626#issuecomment-2497631028)

/assign @mbobrovskyi 
PTAL

- 2024-11-25T10:38:16Z · @k8s-ci-robot assigned @mbobrovskyi

### 2024-11-25T11:04:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3626#issuecomment-2497698088)

@mbobrovskyi the test fails pretty often, if the fix is not simple I propose to rollback the previous PR and work on it more

### 2024-11-25T12:01:29Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3626#issuecomment-2497826337)

another: https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3630/pull-kueue-test-e2e-main-1-29/1861011169054035968

- 2024-11-25T12:29:58Z · @mbobrovskyi referenced in PR [#3634](https://github.com/kubernetes-sigs/kueue/pull/3634)
- 2024-11-25T15:40:57Z · @k8s-ci-robot closed this (completed)

### 2024-11-27T13:16:03Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3626#issuecomment-2503854206)

/kind flake

- 2024-11-27T13:16:05Z · @k8s-ci-robot labels: added `kind/flake`
