---
kind: issue
number: 4027
title: "Integration tests fail after upgrade to 1.32"
url: "https://github.com/kubernetes-sigs/kueue/issues/4027"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-01-21T08:14:25Z
updated: 2025-01-22T12:00:38Z
closed: 2025-01-22T12:00:38Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4029]
reactions: 1
comments: 2
---

# Issue #4027: Integration tests fail after upgrade to 1.32

## Description

**What happened**:

The integration tests fail due to new validation.

https://testgrid.k8s.io/sig-scheduling#periodic-kueue-test-integration-main

**What you expected to happen**:

The integration tests should pass.

**How to reproduce it (as minimally and precisely as possible)**:

Every periodic build will fail. Also, run locally the integration tests with;

INTEGRATION_NPROCS=4 INTEGRATION_TARGET=./test/integration/controller/jobs/job make test-integration

**Anything else we need to know?**:

The tests are marked as "slow" so didn't fail the attempt to merge.
When marking Job as complete we need to also set the StartTime, Completion time and the SuccessCriteriaMet condition. Some tests already do it.

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc0009443c0>: 
    Job.batch "test-job" is invalid: [status.completionTime: Required value: completionTime is required for Complete jobs, status.conditions: Invalid value: cannot set Complete=True condition without the SuccessCriteriaMet=true condition, status.startTime: Required value: startTime is required for finished job]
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
            Message: "Job.batch \"test-job\" is invalid: [status.completionTime: Required value: completionTime is required for Complete jobs, status.conditions: Invalid value: cannot set Complete=True condition without the SuccessCriteriaMet=true condition, status.startTime: Required value: startTime is required for finished job]",
            Reason: "Invalid",
            Details: {
                Name: "test-job",
                Group: "batch",
                Kind: "Job",
                UID: "",
                Causes: [
                    {
                        Type: "FieldValueRequired",
                        Message: "Required value: completionTime is required for Complete jobs",
                        Field: "status.completionTime",
                    },
                    {
                        Type: "FieldValueInvalid",
                        Message: "Invalid value: cannot set Complete=True condition without the SuccessCriteriaMet=true condition",
                        Field: "status.conditions",
                    },
                    {
                        Type: "FieldValueRequired",
                        Message: "Required value: startTime is required for finished job",
                        Field: "status.startTime",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 422,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc0009443c0>: 
    Job.batch "test-job" is invalid: [status.completionTime: Required value: completionTime is required for Complete jobs, status.conditions: Invalid value: cannot set Complete=True condition without the SuccessCriteriaMet=true condition, status.startTime: Required value: startTime is required for finished job]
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
            Message: "Job.batch \"test-job\" is invalid: [status.completionTime: Required value: completionTime is required for Complete jobs, status.conditions: Invalid value: cannot set Complete=True condition without the SuccessCriteriaMet=true condition, status.startTime: Required value: startTime is required for finished job]",
            Reason: "Invalid",
            Details: {
                Name: "test-job",
                Group: "batch",
                Kind: "Job",
                UID: "",
                Causes: [
                    {
                        Type: "FieldValueRequired",
                        Message: "Required value: completionTime is required for Complete jobs",
                        Field: "status.completionTime",
                    },
                    {
                        Type: "FieldValueInvalid",
                        Message: "Invalid value: cannot set Complete=True condition without the SuccessCriteriaMet=true condition",
                        Field: "status.conditions",
                    },
                    {
                        Type: "FieldValueRequired",
                        Message: "Required value: startTime is required for finished job",
                        Field: "status.startTime",
                    },
                ],
                RetryAfterSeconds: 0,
            },
            Code: 422,
        },
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/controller/jobs/job/job_controller_test.go:275 @ 01/21/25 06:18:52.853

```

## Timeline

- 2025-01-21T08:14:25Z · @mimowo labels: added `kind/bug`

### 2025-01-21T08:15:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4027#issuecomment-2603928967)

cc @mbobrovskyi

### 2025-01-21T08:55:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4027#issuecomment-2604026267)

/assign

- 2025-01-21T08:55:41Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-01-21T08:58:38Z · @mbobrovskyi referenced in PR [#4029](https://github.com/kubernetes-sigs/kueue/pull/4029)
- 2025-01-22T12:00:38Z · @k8s-ci-robot closed this (completed)
