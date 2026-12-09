---
kind: issue
number: 7637
title: "[Flaky] End To End Custom Configs: conversion webhook for kueue.x-k8s.io/v1beta1 failed"
url: "https://github.com/kubernetes-sigs/kueue/issues/7637"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-11-13T12:06:41Z
updated: 2025-11-14T18:23:39Z
closed: 2025-11-14T18:23:39Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [7666]
reactions: 0
comments: 1
---

# Issue #7637: [Flaky] End To End Custom Configs: conversion webhook for kueue.x-k8s.io/v1beta1 failed

## Description

**What happened**:

```
{Expected success, but got an error:
    <*errors.StatusError | 0xc0001770e0>: 
    conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post "https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s": EOF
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
            Message: "conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post \"https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s\": EOF",
            Reason: "",
            Details: nil,
            Code: 500,
        },
    } failed [FAILED] Expected success, but got an error:
    <*errors.StatusError | 0xc0001770e0>: 
    conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post "https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s": EOF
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
            Message: "conversion webhook for kueue.x-k8s.io/v1beta1, Kind=LocalQueue failed: Post \"https://kueue-webhook-service.kueue-system.svc:443/convert?timeout=30s\": EOF",
            Reason: "",
            Details: nil,
            Code: 500,
        },
    }
In [AfterEach] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/customconfigs/managejobswithoutqueuename_test.go:85 @ 11/13/25 11:45:43.614
}
```

**What you expected to happen**:
No issue

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7636/pull-kueue-test-e2e-customconfigs-main/1988932518660804608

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

- 2025-11-13T12:06:42Z · @mbobrovskyi labels: added `kind/bug`

### 2025-11-13T12:06:48Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7637#issuecomment-3527509791)

/kind flake

- 2025-11-13T12:06:51Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-14T14:40:07Z · @mbobrovskyi referenced in PR [#7666](https://github.com/kubernetes-sigs/kueue/pull/7666)
- 2025-11-14T18:23:39Z · @k8s-ci-robot closed this (completed)
