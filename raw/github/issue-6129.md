---
kind: issue
number: 6129
title: "[Flaky E2E] WaitForPodsReady with default Timeout and a tiny RecoveryTimeout should evict and requeue workload when pod failure causes recovery timeout"
url: "https://github.com/kubernetes-sigs/kueue/issues/6129"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-07-22T07:20:08Z
updated: 2025-08-21T11:41:08Z
closed: 2025-08-21T11:41:08Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mbobrovskyi", "mimowo", "mykysha", "tenzen-y"]
mentioned: ["mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6405, 6630]
reactions: 0
comments: 6
---

# Issue #6129: [Flaky E2E] WaitForPodsReady with default Timeout and a tiny RecoveryTimeout should evict and requeue workload when pod failure causes recovery timeout

## Description

**What happened**:

End To End Custom Configs handling Suite: kindest/node:v1.33.1: [It] WaitForPodsReady with default Timeout and a tiny RecoveryTimeout should evict and requeue workload when pod failure causes recovery timeout

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc0007a4460>: 
    resourceflavors.kueue.x-k8s.io "default" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"default\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "default",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc0007a4460>: 
    resourceflavors.kueue.x-k8s.io "default" already exists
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
            Message: "resourceflavors.kueue.x-k8s.io \"default\" already exists",
            Reason: "AlreadyExists",
            Details: {
                Name: "default",
                Group: "kueue.x-k8s.io",
                Kind: "resourceflavors",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 409,
        },
    }
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/waitforpodsready_test.go:265 @ 07/21/25 15:26:45.143
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6114/pull-kueue-test-e2e-customconfigs-main/1947314745077927936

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

- 2025-07-22T07:20:09Z · @mbobrovskyi labels: added `kind/bug`

### 2025-07-22T07:20:22Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6129#issuecomment-3101405652)

/kind flake

- 2025-07-22T07:20:25Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-07-22T07:20:48Z · @mbobrovskyi referenced in PR [#6114](https://github.com/kubernetes-sigs/kueue/pull/6114)
- 2025-07-25T16:57:36Z · @mimowo referenced in PR [#5782](https://github.com/kubernetes-sigs/kueue/pull/5782)

### 2025-07-25T16:57:44Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6129#issuecomment-3119479738)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5782/pull-kueue-test-e2e-customconfigs-main/1948784641288704000

### 2025-07-29T12:43:54Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6129#issuecomment-3132352482)

/assign

- 2025-07-29T12:43:56Z · @k8s-ci-robot assigned @mykysha
- 2025-08-04T08:04:42Z · @mykysha referenced in PR [#6405](https://github.com/kubernetes-sigs/kueue/pull/6405)
- 2025-08-04T09:05:48Z · @k8s-ci-robot closed this (completed)

### 2025-08-14T06:04:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6129#issuecomment-3187077237)

/reopen

Even though we cherry-pick https://github.com/kubernetes-sigs/kueue/pull/6405 to 0.12 and 0.13 branches, we face this problem again:

- https://github.com/kubernetes-sigs/kueue/pull/6579
  - https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6579/pull-kueue-test-e2e-customconfigs-release-0-13/1955865144248504320
- https://github.com/kubernetes-sigs/kueue/pull/6578
  - https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6578/pull-kueue-test-e2e-customconfigs-release-0-12/1955864994394411008

- 2025-08-14T06:04:59Z · @k8s-ci-robot reopened this
- 2025-08-14T06:05:00Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6129#issuecomment-3187077410)

### 2025-08-14T06:05:15Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6129#issuecomment-3187077915)

@mykysha, could you check this again?

- 2025-08-14T06:05:46Z · @tenzen-y referenced in PR [#6578](https://github.com/kubernetes-sigs/kueue/pull/6578)
- 2025-08-14T06:06:07Z · @tenzen-y referenced in PR [#6579](https://github.com/kubernetes-sigs/kueue/pull/6579)
- 2025-08-21T08:30:58Z · @mykysha referenced in PR [#6630](https://github.com/kubernetes-sigs/kueue/pull/6630)
- 2025-08-21T11:41:08Z · @k8s-ci-robot closed this (completed)
