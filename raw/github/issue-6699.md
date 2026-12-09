---
kind: issue
number: 6699
title: "Flaky E2E Test: ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods created by a StatefulSet in the test namespace without queue-name label"
url: "https://github.com/kubernetes-sigs/kueue/issues/6699"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-08-29T19:26:06Z
updated: 2025-10-23T12:21:50Z
closed: 2025-10-23T12:19:19Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["IrvingMg"]
participants: ["IrvingMg", "mimowo", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7028]
reactions: 0
comments: 10
---

# Issue #6699: Flaky E2E Test: ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods created by a StatefulSet in the test namespace without queue-name label

## Description

**What happened**:

`End To End Custom Configs handling Suite: kindest/node:v1.34.0: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true should suspend the pods created by a StatefulSet in the test namespace without queue-name label` failed in https://github.com/kubernetes-sigs/kueue/pull/6686

```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:648 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc0008886e0>: 
    workloads.kueue.x-k8s.io "statefulset-sts-18b6e" not found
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
            Message: "workloads.kueue.x-k8s.io \"statefulset-sts-18b6e\" not found",
            Reason: "NotFound",
            Details: {
                Name: "statefulset-sts-18b6e",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:648 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc0008886e0>: 
    workloads.kueue.x-k8s.io "statefulset-sts-18b6e" not found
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
            Message: "workloads.kueue.x-k8s.io \"statefulset-sts-18b6e\" not found",
            Reason: "NotFound",
            Details: {
                Name: "statefulset-sts-18b6e",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:650 @ 08/29/25 19:02:47.399
}
```

**What you expected to happen**:

No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6686/pull-kueue-test-e2e-customconfigs-main/1961500167513313280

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

- 2025-08-29T19:26:08Z · @tenzen-y labels: added `kind/bug`

### 2025-08-29T19:26:13Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3238005559)

/kind flake

- 2025-08-29T19:26:16Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-08-29T19:28:23Z · @tenzen-y referenced in PR [#6686](https://github.com/kubernetes-sigs/kueue/pull/6686)

### 2025-09-24T15:36:27Z · @IrvingMg commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3329502884)

/assign

- 2025-09-24T15:36:29Z · @k8s-ci-robot assigned @IrvingMg

### 2025-09-25T12:34:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3333723962)

https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6765/pull-kueue-test-e2e-customconfigs-main/1971185466099109888

- 2025-09-25T12:34:33Z · @mimowo referenced in PR [#6765](https://github.com/kubernetes-sigs/kueue/pull/6765)
- 2025-09-28T16:00:21Z · @IrvingMg referenced in PR [#7028](https://github.com/kubernetes-sigs/kueue/pull/7028)
- 2025-09-29T07:58:18Z · @k8s-ci-robot closed this (completed)

### 2025-10-23T11:29:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436447942)

This happened again.

https://github.com/kubernetes-sigs/kueue/pull/7356
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7356/pull-kueue-test-e2e-customconfigs-main/1981316427394584576

/reopen

- 2025-10-23T11:29:19Z · @k8s-ci-robot reopened this
- 2025-10-23T11:29:20Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436448274)
- 2025-10-23T11:29:38Z · @tenzen-y referenced in PR [#7356](https://github.com/kubernetes-sigs/kueue/pull/7356)

### 2025-10-23T11:35:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436471050)

It is the same test, but different assert, and I think a different root cause
```
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:657 with:
Expected
    <int32>: 0
to equal
    <int32>: 3 failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:657 with:
Expected
    <int32>: 0
to equal
    <int32>: 3
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:658 @ 10/23/25 11:18:28.239
}
```

### 2025-10-23T12:19:09Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436632302)

> It is the same test, but different assert, and I think a different root cause
> 
> ```
> {Timed out after 45.000s.
> The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:657 with:
> Expected
>     <int32>: 0
> to equal
>     <int32>: 3 failed [FAILED] Timed out after 45.000s.
> The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:657 with:
> Expected
>     <int32>: 0
> to equal
>     <int32>: 3
> In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:658 @ 10/23/25 11:18:28.239
> }
> ```

Good point, let me open another issue, thanks.

### 2025-10-23T12:19:14Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436632531)

/close

- 2025-10-23T12:19:19Z · @k8s-ci-robot closed this (completed)
- 2025-10-23T12:19:20Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436632825)

### 2025-10-23T12:21:50Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6699#issuecomment-3436641455)

Opened https://github.com/kubernetes-sigs/kueue/issues/7366
