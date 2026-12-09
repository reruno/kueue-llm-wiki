---
kind: issue
number: 2483
title: "Flaky integration test for provisioning AdmissionCheck"
url: "https://github.com/kubernetes-sigs/kueue/issues/2483"
state: closed
state_reason: completed
author: alculquicondor
author_association: MEMBER
created: 2024-06-26T18:10:22Z
updated: 2024-06-27T15:57:18Z
closed: 2024-06-27T15:57:18Z
labels: ["kind/bug"]
milestone: null
assignees: ["PBundyra"]
participants: ["alculquicondor", "PBundyra", "trasc"]
mentioned: ["pbundyra", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2490]
reactions: 0
comments: 2
---

# Issue #2483: Flaky integration test for provisioning AdmissionCheck

## Description

**What happened**:

Test: `Provisioning when A workload is using a provision admission check Should not set AdmissionCheck status to Rejected, deactivate Workload, emit an event, and bump metrics when workloads is not Finished, and the ProvisioningRequest's condition is set to CapacityRevoked`

```
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:663 with:
Expected
    <v1beta1.CheckState>: Pending
to equal
    <v1beta1.CheckState>: Ready failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:663 with:
Expected
    <v1beta1.CheckState>: Pending
to equal
    <v1beta1.CheckState>: Ready
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/controller/admissionchecks/provisioning/provisioning_test.go:669 @ 06/26/24 17:35:44.329
}
```

**What you expected to happen**:

No flakiness

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-integration-main/1806017708857233408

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

- 2024-06-26T18:10:22Z · @alculquicondor labels: added `kind/bug`

### 2024-06-26T18:10:29Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2483#issuecomment-2192343179)

/assign @trasc

- 2024-06-26T18:10:31Z · @k8s-ci-robot assigned @trasc

### 2024-06-26T18:11:15Z · @alculquicondor commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2483#issuecomment-2192346982)

actually
/unassign trasc
/assign @PBundyra

- 2024-06-26T18:11:17Z · @k8s-ci-robot unassigned @trasc
- 2024-06-26T18:11:18Z · @k8s-ci-robot assigned @PBundyra
- 2024-06-27T12:24:27Z · @PBundyra referenced in PR [#2490](https://github.com/kubernetes-sigs/kueue/pull/2490)
- 2024-06-27T15:57:18Z · @k8s-ci-robot closed this (completed)
