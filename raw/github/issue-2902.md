---
kind: issue
number: 2902
title: "Flaky Job controller interacting with scheduler Should schedule updated job and update the workload"
url: "https://github.com/kubernetes-sigs/kueue/issues/2902"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-08-26T12:18:12Z
updated: 2024-09-02T15:09:16Z
closed: 2024-09-02T15:09:16Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["alculquicondor", "mbobrovskyi", "mszadkow", "tenzen-y"]
mentioned: ["mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2938]
reactions: 0
comments: 2
---

# Issue #2902: Flaky Job controller interacting with scheduler Should schedule updated job and update the workload

## Description

**What happened**:

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc00142b220>: 
    Operation cannot be fulfilled on jobs.batch "test-job": the object has been modified; please apply your changes to the latest version and try again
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
            Message: "Operation cannot be fulfilled on jobs.batch \"test-job\": the object has been modified; please apply your changes to the latest version and try again",
            Reason: "Conflict",
            Details: {Name: "test-job", Group: "batch", Kind: "jobs", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 409,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc00142b220>: 
    Operation cannot be fulfilled on jobs.batch "test-job": the object has been modified; please apply your changes to the latest version and try again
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
            Message: "Operation cannot be fulfilled on jobs.batch \"test-job\": the object has been modified; please apply your changes to the latest version and try again",
            Reason: "Conflict",
            Details: {Name: "test-job", Group: "batch", Kind: "jobs", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 409,
        },
    }
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/job/job_controller_test.go:1744 @ 08/26/24 09:49:03.539
}
```

**What you expected to happen**:

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/directory/pull-kueue-test-integration-main/1828004883333124096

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

- 2024-08-26T12:18:12Z · @alculquicondor labels: added `kind/bug`

### 2024-08-26T12:44:30Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2902#issuecomment-2310125212)

/kind flake

- 2024-08-26T12:44:32Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-26T14:16:09Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2902#issuecomment-2310327997)

/assign @mszadkow

- 2024-08-26T14:16:11Z · @k8s-ci-robot assigned @mszadkow
- 2024-08-30T11:52:15Z · @mszadkow referenced in PR [#2938](https://github.com/kubernetes-sigs/kueue/pull/2938)
- 2024-09-02T15:09:17Z · @k8s-ci-robot closed this (completed)
