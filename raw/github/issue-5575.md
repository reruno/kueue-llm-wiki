---
kind: issue
number: 5575
title: "[Fleky Integration Test] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then reject AdmissionCheck if the second ProvisioningRequest fails"
url: "https://github.com/kubernetes-sigs/kueue/issues/5575"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-06-09T11:54:06Z
updated: 2025-06-09T11:54:45Z
closed: 2025-06-09T11:54:42Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #5575: [Fleky Integration Test] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then reject AdmissionCheck if the second ProvisioningRequest fails

## Description

/kind flake

**What happened**:

Provisioning admission check suite: [It] Provisioning when Workload uses a provision admission check with BackoffLimitCount=1 Should retry if a ProvisioningRequest fails, then reject AdmissionCheck if the second ProvisioningRequest fails

```
{Timed out after 10.007s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:1735 with:
Expected
    <v1beta1.CheckState>: Retry
to equal
    <v1beta1.CheckState>: Pending failed [FAILED] Timed out after 10.007s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:1735 with:
Expected
    <v1beta1.CheckState>: Retry
to equal
    <v1beta1.CheckState>: Pending
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/admissionchecks/provisioning/provisioning_test.go:1739 @ 06/09/25 11:49:00.349
}
```

**What you expected to happen**:
No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/5572/pull-kueue-test-integration-baseline-release-0-11/1932040894110765056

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

- 2025-06-09T11:54:07Z · @mbobrovskyi labels: added `kind/bug`
- 2025-06-09T11:54:09Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-06-09T11:54:38Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/5575#issuecomment-2955573388)

/close 

Duplicate of https://github.com/kubernetes-sigs/kueue/issues/5573.

- 2025-06-09T11:54:42Z · @k8s-ci-robot closed this (completed)
- 2025-06-09T11:54:43Z · @k8s-ci-robot (bot): @mbobrovskyi: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/5575#issuecomment-2955573586)
