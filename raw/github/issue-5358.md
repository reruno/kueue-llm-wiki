---
kind: issue
number: 5358
title: "[flaky test] WaitForPodsReady has a tiny Timeout and no RecoveryTimeout should evict and requeue workload when pods readiness timeout is surpassed"
url: "https://github.com/kubernetes-sigs/kueue/issues/5358"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-05-26T15:32:12Z
updated: 2025-12-08T17:57:30Z
closed: 2025-12-08T17:57:30Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["sohankunkerkar"]
participants: ["mbobrovskyi", "mimowo", "sohankunkerkar", "tenzen-y"]
mentioned: ["mbobrovskyi", "mykysha", "sohankunkerkar"]
issue_type: null
parent: null
sub_issues: []
closed_by: [5685, 8111]
reactions: 0
comments: 8
---

# Issue #5358: [flaky test] WaitForPodsReady has a tiny Timeout and no RecoveryTimeout should evict and requeue workload when pods readiness timeout is surpassed

## Description

/kind flake

**What happened**:

failure on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5357/pull-kueue-test-e2e-customconfigs-main/1927021441526534144

**What you expected to happen**:

no failure

**How to reproduce it (as minimally and precisely as possible)**:
ci
**Anything else we need to know?**:
```
End To End Custom Configs handling Suite: kindest/node:v1.32.3: [It] ManageJobsWithoutQueueName when manageJobsWithoutQueueName=true and LocalQueueDefaulting=false should suspend a job expand_less	25s
{Expected success, but got an error:
    <*errors.StatusError | 0xc0008a26e0>: 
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
    <*errors.StatusError | 0xc0008a26e0>: 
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
In [BeforeEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:72 @ 05/26/25 15:27:15.647
```

## Timeline

- 2025-05-26T15:32:12Z · @mimowo labels: added `kind/bug`
- 2025-05-26T15:32:14Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-05-26T15:32:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-2910114547)

cc @mykysha @mbobrovskyi ptal

### 2025-05-26T15:59:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-2910170975)

/assign

- 2025-05-26T15:59:48Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-05-26T16:20:20Z · @mimowo referenced in PR [#5357](https://github.com/kubernetes-sigs/kueue/pull/5357)
- 2025-06-19T11:45:55Z · @mbobrovskyi referenced in PR [#5685](https://github.com/kubernetes-sigs/kueue/pull/5685)
- 2025-06-20T06:32:53Z · @k8s-ci-robot closed this (completed)

### 2025-08-14T06:11:39Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-3187091077)

/reopen

Even though we cherry-picked https://github.com/kubernetes-sigs/kueue/pull/5685 to release-0.12, we face this problem again.

- https://github.com/kubernetes-sigs/kueue/pull/6578
  - https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6578/pull-kueue-test-e2e-customconfigs-release-0-12/1955864994394411008

- 2025-08-14T06:11:43Z · @k8s-ci-robot (bot): @tenzen-y: Reopened this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-3187091255)
- 2025-08-14T06:11:43Z · @k8s-ci-robot reopened this

### 2025-08-14T06:11:56Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-3187091705)

@mbobrovskyi Could you check this?

- 2025-08-14T06:12:25Z · @tenzen-y referenced in PR [#6578](https://github.com/kubernetes-sigs/kueue/pull/6578)

### 2025-09-15T06:51:13Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-3290722429)

```

End To End Custom Configs handling Suite: kindest/node:v1.34.0: [It] WaitForPodsReady with tiny Timeout and no RecoveryTimeout should evict and requeue workload when pods readiness timeout is surpassed expand_less	50s
{Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/waitforpodsready_test.go:150 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc00084e500>: 
    workloads.kueue.x-k8s.io "job-job-timeout-fe254" not found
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
            Message: "workloads.kueue.x-k8s.io \"job-job-timeout-fe254\" not found",
            Reason: "NotFound",
            Details: {
                Name: "job-job-timeout-fe254",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Timed out after 10.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/waitforpodsready_test.go:150 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc00084e500>: 
    workloads.kueue.x-k8s.io "job-job-timeout-fe254" not found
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
            Message: "workloads.kueue.x-k8s.io \"job-job-timeout-fe254\" not found",
            Reason: "NotFound",
            Details: {
                Name: "job-job-timeout-fe254",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/waitforpodsready_test.go:152 @ 09/10/25 22:51:21.681

There were additional failures detected after the initial failure. These are visible in the timeline
}
```
This happened again here: https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-customconfigs-main/1965908579537915904

### 2025-12-05T16:45:18Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-3617674481)

/unassign

- 2025-12-05T16:45:20Z · @k8s-ci-robot unassigned @mbobrovskyi

### 2025-12-05T21:28:57Z · @sohankunkerkar commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5358#issuecomment-3618661746)

/assign @sohankunkerkar

- 2025-12-05T21:28:58Z · @k8s-ci-robot assigned @sohankunkerkar
- 2025-12-07T19:46:33Z · @sohankunkerkar referenced in PR [#8111](https://github.com/kubernetes-sigs/kueue/pull/8111)
- 2025-12-08T17:57:30Z · @k8s-ci-robot closed this (completed)
