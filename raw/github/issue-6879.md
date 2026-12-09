---
kind: issue
number: 6879
title: "Flaky E2E Test: deployments.apps \"mpi-operator\" not found"
url: "https://github.com/kubernetes-sigs/kueue/issues/6879"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-09-17T07:37:10Z
updated: 2025-09-18T10:47:27Z
closed: 2025-09-18T10:47:26Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mbobrovskyi", "mimowo"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 2
---

# Issue #6879: Flaky E2E Test: deployments.apps "mpi-operator" not found

## Description

/kind flake

**What happened**:
End To End MultiKueue Suite: kindest/node:v1.34.0: [BeforeSuite]  deployments.apps "mpi-operator" not found

```
{Timed out after 300.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:262 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc0007f7c20>: 
    deployments.apps "mpi-operator" not found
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
            Message: "deployments.apps \"mpi-operator\" not found",
            Reason: "NotFound",
            Details: {Name: "mpi-operator", Group: "apps", Kind: "deployments", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 404,
        },
    } failed [FAILED] Timed out after 300.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/e2e.go:262 with:
Expected success, but got an error:
    <*errors.StatusError | 0xc0007f7c20>: 
    deployments.apps "mpi-operator" not found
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
            Message: "deployments.apps \"mpi-operator\" not found",
            Reason: "NotFound",
            Details: {Name: "mpi-operator", Group: "apps", Kind: "deployments", UID: "", Causes: nil, RetryAfterSeconds: 0},
            Code: 404,
        },
    }
In [BeforeSuite] at: /home/prow/go/src/sigs.k8s.io/kueue/test/e2e/multikueue/suite_test.go:305 @ 09/17/25 07:28:41.458
}
```

**What you expected to happen**:
No issues.

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/6876/pull-kueue-test-e2e-multikueue-main/1968211494675943424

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

- 2025-09-17T07:37:12Z · @mbobrovskyi labels: added `kind/bug`
- 2025-09-17T07:37:13Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-09-17T07:37:27Z · @mbobrovskyi referenced in PR [#6876](https://github.com/kubernetes-sigs/kueue/pull/6876)
- 2025-09-17T13:31:27Z · @mbobrovskyi referenced in issue [#6889](https://github.com/kubernetes-sigs/kueue/issues/6889)
- 2025-09-17T14:04:10Z · @mimowo referenced in PR [#6872](https://github.com/kubernetes-sigs/kueue/pull/6872)
- 2025-09-18T10:15:46Z · @mbobrovskyi referenced in PR [#6908](https://github.com/kubernetes-sigs/kueue/pull/6908)

### 2025-09-18T10:47:21Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/6879#issuecomment-3306773460)

/close
Looks like it should be addressed with https://github.com/kubernetes-sigs/kueue/issues/6889

- 2025-09-18T10:47:26Z · @k8s-ci-robot closed this (completed)
- 2025-09-18T10:47:27Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/6879#issuecomment-3306773840)
