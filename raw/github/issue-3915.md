---
kind: issue
number: 3915
title: "Flaky Test: Pod groups when Single CQ should allow to preempt the lower priority group"
url: "https://github.com/kubernetes-sigs/kueue/issues/3915"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-01-01T00:22:52Z
updated: 2025-01-06T20:38:32Z
closed: 2025-01-06T20:38:32Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [3921]
reactions: 0
comments: 1
---

# Issue #3915: Flaky Test: Pod groups when Single CQ should allow to preempt the lower priority group

## Description

**What happened**:
Flaky on "End To End Suite: kindest/node:v1.31.0: [It] Pod groups when Single CQ should allow to preempt the lower priority group"

```shell
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:505 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:505 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/e2e/singlecluster/pod_test.go:507 @ 12/30/24 19:35:24.733
}
```

**What you expected to happen**:
No errors.

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-e2e-main-1-31/1873812786023239680

<img width="970" alt="Screenshot 2025-01-01 at 9 22 07" src="https://github.com/user-attachments/assets/efb11a58-f541-4393-ad75-2e59fdfb184e" />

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

- 2025-01-01T00:22:52Z · @tenzen-y labels: added `kind/bug`

### 2025-01-01T00:22:59Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3915#issuecomment-2566768867)

/kind flake

- 2025-01-01T00:23:01Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-01-02T16:25:50Z · @mbobrovskyi referenced in PR [#3921](https://github.com/kubernetes-sigs/kueue/pull/3921)
- 2025-01-06T20:38:32Z · @k8s-ci-robot closed this (completed)
