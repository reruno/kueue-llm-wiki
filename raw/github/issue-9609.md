---
kind: issue
number: 9609
title: "[release-0.16] Flaky MPIJob E2E Test Job controller for workloads when only jobs with queue are managed Should suspend a job if the parent's workload does not exist or is not admitted"
url: "https://github.com/kubernetes-sigs/kueue/issues/9609"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2026-03-02T05:32:36Z
updated: 2026-03-03T15:41:34Z
closed: 2026-03-03T15:41:33Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["falconlee236"]
participants: ["falconlee236", "mimowo", "tenzen-y"]
mentioned: ["mimowo"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #9609: [release-0.16] Flaky MPIJob E2E Test Job controller for workloads when only jobs with queue are managed Should suspend a job if the parent's workload does not exist or is not admitted

## Description

**Which test is flaking?**:

MPIJob Controller Suite: [It] Job controller for workloads when only jobs with queue are managed Should suspend a job if the parent's workload does not exist or is not admitted

**Link to failed CI job or steps to reproduce locally**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-release-0-16/2027619659972349952

**Failure message or logs**:
```shell
{Expected success, but got an error:
    <*errors.StatusError | 0xc000580640>: 
    admission webhook "mjob.kb.io" denied the request: MPIJob.kubeflow.org "test-job-parent" not found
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
            Message: "admission webhook \"mjob.kb.io\" denied the request: MPIJob.kubeflow.org \"test-job-parent\" not found",
            Reason: "NotFound",
            Details: {
                Name: "test-job-parent",
                Group: "kubeflow.org",
                Kind: "MPIJob",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc000580640>: 
    admission webhook "mjob.kb.io" denied the request: MPIJob.kubeflow.org "test-job-parent" not found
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
            Message: "admission webhook \"mjob.kb.io\" denied the request: MPIJob.kubeflow.org \"test-job-parent\" not found",
            Reason: "NotFound",
            Details: {
                Name: "test-job-parent",
                Group: "kubeflow.org",
                Kind: "MPIJob",
                UID: "",
                Causes: nil,
                RetryAfterSeconds: 0,
            },
            Code: 404,
        },
    }
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/singlecluster/controller/jobs/mpijob/mpijob_controller_test.go:527 @ 02/28/26 05:54:52.453
}
```

**Anything else we need to know?**:

## Timeline

- 2026-03-02T05:32:37Z · @tenzen-y labels: added `kind/bug`, `kind/flake`

### 2026-03-02T09:49:38Z · @falconlee236 commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9609#issuecomment-3983288211)

Hi, I'm interested in this flaky test. 
I've been studying MPIJob and Kueue, and I'd like to investigate the cause.
/assign

- 2026-03-02T09:49:40Z · @k8s-ci-robot assigned @falconlee236

### 2026-03-02T10:18:01Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9609#issuecomment-3983439916)

I think this is very similar to https://github.com/kubernetes-sigs/kueue/issues/9504, and the fix could be similar as in https://github.com/kubernetes-sigs/kueue/pull/9571

- 2026-03-02T10:20:03Z · @mimowo referenced in PR [#9571](https://github.com/kubernetes-sigs/kueue/pull/9571)

### 2026-03-02T10:24:53Z · @falconlee236 commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/9609#issuecomment-3983473182)

Thanks for the hints, @mimowo
 
I'll take a look at #9571 and #9504, and try to refactor it using util.MustCreateWithRetry as suggested.

### 2026-03-02T13:46:48Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9609#issuecomment-3984511248)

sgtm

- 2026-03-03T13:21:30Z · @falconlee236 referenced in PR [#9653](https://github.com/kubernetes-sigs/kueue/pull/9653)

### 2026-03-03T15:41:27Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/9609#issuecomment-3991888150)

/close
as the fix pr is merged

- 2026-03-03T15:41:33Z · @k8s-ci-robot closed this (completed)
- 2026-03-03T15:41:34Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/9609#issuecomment-3991888957)
