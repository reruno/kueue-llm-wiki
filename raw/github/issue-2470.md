---
kind: issue
number: 2470
title: "Race condition when setting MaxRetries on provisioning controller"
url: "https://github.com/kubernetes-sigs/kueue/issues/2470"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2024-06-21T20:17:19Z
updated: 2024-06-25T21:32:39Z
closed: 2024-06-25T21:32:39Z
labels: ["kind/bug"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi"]
mentioned: ["alculquicondor"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2471]
reactions: 0
comments: 2
---

# Issue #2470: Race condition when setting MaxRetries on provisioning controller

## Description

**What happened**:
A race condition occurs when setting MaxRetries on provisioning controller.

**What you expected to happen**:
No race condition

**How to reproduce it (as minimally and precisely as possible)**:
GINKGO_ARGS=--race make test-integration

**Anything else we need to know?**:
```
WARNING: DATA RACE
  Write at 0x000003df1458 by goroutine 2233:
    sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning.init.func1.4.2()
        /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:1003 +0x70
    github.com/onsi/ginkgo/v2/internal.extractBodyFunction.func3()
        /home/prow/go/pkg/mod/github.com/onsi/ginkgo/v2@v2.19.0/internal/node.go:472 +0x2e
    github.com/onsi/ginkgo/v2/internal.(*Suite).runNode.func3()
        /home/prow/go/pkg/mod/github.com/onsi/ginkgo/v2@v2.19.0/internal/suite.go:894 +0x12b
  Previous read at 0x000003df1458 by goroutine 535:
    sigs.k8s.io/kueue/pkg/controller/admissionchecks/provisioning.(*Controller).syncOwnedProvisionRequest()
        /home/prow/go/src/sigs.k8s.io/kueue/pkg/controller/admissionchecks/provisioning/controller.go:218 +0x7f6
    sigs.k8s.io/kueue/pkg/controller/admissionchecks/provisioning.(*Controller).Reconcile()
        /home/prow/go/src/sigs.k8s.io/kueue/pkg/controller/admissionchecks/provisioning/controller.go:143 +0x8ed
    sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Reconcile()
        /home/prow/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:119 +0x1a1
    sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).reconcileHandler()
        /home/prow/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:316 +0x59a
    sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).processNextWorkItem()
        /home/prow/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:266 +0x338
    sigs.k8s.io/controller-runtime/pkg/internal/controller.(*Controller).Start.func2.2()
        /home/prow/go/pkg/mod/sigs.k8s.io/controller-runtime@v0.17.3/pkg/internal/controller/controller.go:227 +0xb2
```

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2468/pull-kueue-test-integration-main/1804230951551635456

**Environment**:
- Kubernetes version (use `kubectl version`):
- Kueue version (use `git describe --tags --dirty --always`):
- Cloud provider or hardware configuration:
- OS (e.g: `cat /etc/os-release`):
- Kernel (e.g. `uname -a`):
- Install tools:
- Others:

## Timeline

- 2024-06-21T20:17:19Z · @mbobrovskyi labels: added `kind/bug`

### 2024-06-21T20:17:26Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2470#issuecomment-2183395564)

/cc @alculquicondor

### 2024-06-24T05:11:03Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2470#issuecomment-2185619027)

/assign

- 2024-06-24T05:11:05Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-06-24T05:23:56Z · @mbobrovskyi referenced in PR [#2471](https://github.com/kubernetes-sigs/kueue/pull/2471)
- 2024-06-25T21:32:39Z · @k8s-ci-robot closed this (completed)
