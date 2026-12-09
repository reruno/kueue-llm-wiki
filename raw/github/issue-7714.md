---
kind: issue
number: 7714
title: "[Flaky] Interacting with scheduler when the cluster queue has admission check and workload priority class Should readmit preempted Job with priorityClass in alternative flavor with admission check"
url: "https://github.com/kubernetes-sigs/kueue/issues/7714"
state: closed
state_reason: completed
author: mbobrovskyi
author_association: MEMBER
created: 2025-11-17T16:50:40Z
updated: 2025-11-18T08:11:41Z
closed: 2025-11-18T08:11:41Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [7720]
reactions: 0
comments: 4
---

# Issue #7714: [Flaky] Interacting with scheduler when the cluster queue has admission check and workload priority class Should readmit preempted Job with priorityClass in alternative flavor with admission check

## Description

/kind flake

**What happened**:

Job Controller Suite: [It] Interacting with scheduler when the cluster queue has admission check and workload priority class Should readmit preempted Job with priorityClass in alternative flavor with admission check 

```
{Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:615 with:
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 10.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:615 with:
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/singlecluster/controller/jobs/job/job_controller_test.go:2454 @ 11/17/25 15:58:38.058
}
```

**What you expected to happen**:

No errors

**How to reproduce it (as minimally and precisely as possible)**:
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7711/pull-kueue-test-integration-baseline-main/1990446599133728768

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

- 2025-11-17T16:50:41Z · @mbobrovskyi labels: added `kind/bug`
- 2025-11-17T16:50:43Z · @k8s-ci-robot labels: added `kind/flake`
- 2025-11-17T16:51:16Z · @mbobrovskyi referenced in PR [#7711](https://github.com/kubernetes-sigs/kueue/pull/7711)
- 2025-11-17T16:52:10Z · @mimowo referenced in issue [#7715](https://github.com/kubernetes-sigs/kueue/issues/7715)

### 2025-11-17T16:52:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7714#issuecomment-3542901898)

link to the failure
https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/7711/pull-kueue-test-integration-baseline-main/1990446599133728768

### 2025-11-17T17:12:29Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/7714#issuecomment-3543005257)

I'm not sure, but I suspect we may be setting the AdmissionCheck to ready too early here (before QuotaReservation): https://github.com/kubernetes-sigs/kueue/blob/d63846c9ef4c4c8244996e6f72b729b4ead6a0a4/test/integration/singlecluster/controller/jobs/job/job_controller_test.go#L2442-L2451

Maybe it could be then cleared by workload controller ? In any case setting the AC status before quota reservation may happen in this test, and then the behavior is undefined. 

So, while not 100% sure this would help I would add an interim step for waiting to get the quota, wdyt @mbobrovskyi ?

### 2025-11-18T07:18:22Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7714#issuecomment-3545819179)

/assign

- 2025-11-18T07:18:25Z · @k8s-ci-robot assigned @mbobrovskyi

### 2025-11-18T07:25:12Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/7714#issuecomment-3545868578)

Actually, I think what is happening is the scheduler racing with the test code. 
The test code sets admissionCheck.state=Ready, but scheduler on QuotaReservation does not know that yet, so it submits SSA request (loose) to update the workload state with admissionCheck.state=Pending.

To fix I think it is enough to wait in the test code for the quota reservation (for both workloads in the test in question).

- 2025-11-18T07:31:32Z · @mbobrovskyi referenced in PR [#7720](https://github.com/kubernetes-sigs/kueue/pull/7720)
- 2025-11-18T08:11:41Z · @k8s-ci-robot closed this (completed)
