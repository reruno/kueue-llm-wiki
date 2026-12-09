---
kind: issue
number: 6499
title: "[Flaky] ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/6499"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-08-08T06:22:03Z
updated: 2025-08-21T11:41:07Z
closed: 2025-08-21T11:41:07Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mykysha"]
participants: ["mimowo", "mykysha"]
mentioned: ["mbobrovskyi", "mykysha"]
issue_type: null
parent: null
sub_issues: []
closed_by: [6630]
reactions: 0
comments: 2
---

# Issue #6499: [Flaky] ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload

## Description

**What happened**:

failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-customconfigs-release-0-13/1953503393620168704

**What you expected to happen**:
no failure
**How to reproduce it (as minimally and precisely as possible)**:

ci

**Anything else we need to know?**:
```
End To End Custom Configs handling Suite: kindest/node:v1.33.1: [It] ObjectRetentionPolicies with TinyTimeout when workload has finished should delete the Workload expand_less	46s
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:194 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc0009943c0>: 
    workloads.kueue.x-k8s.io "job-job-cebd4" not found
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
            Message: "workloads.kueue.x-k8s.io \"job-job-cebd4\" not found",
            Reason: "NotFound",
            Details: {
                Name: "job-job-cebd4",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:194 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc0009943c0>: 
    workloads.kueue.x-k8s.io "job-job-cebd4" not found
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
            Message: "workloads.kueue.x-k8s.io \"job-job-cebd4\" not found",
            Reason: "NotFound",
            Details: {
                Name: "job-job-cebd4",
                Group: "kueue.x-k8s.io",
                Kind: "workloads",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/customconfigs/objectretentionpolicies_test.go:195 @ 08/07/25 17:22:35.035

There were additional failures detected after the initial failure. These are visible in the timeline
}
```

## Timeline

- 2025-08-08T06:22:05Z · @mimowo labels: added `kind/bug`

### 2025-08-08T06:22:20Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6499#issuecomment-3166710332)

/kind flake
cc @mykysha @mbobrovskyi

- 2025-08-08T06:22:23Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-08-19T15:01:36Z · @mykysha commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6499#issuecomment-3201122487)

/assign

- 2025-08-19T15:01:51Z · @k8s-ci-robot assigned @mykysha
- 2025-08-21T08:30:58Z · @mykysha referenced in PR [#6630](https://github.com/kubernetes-sigs/kueue/pull/6630)
- 2025-08-21T11:41:08Z · @k8s-ci-robot closed this (completed)
