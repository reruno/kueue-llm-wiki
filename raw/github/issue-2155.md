---
kind: issue
number: 2155
title: "Flaky Test: Job controller interacting with scheduler when waitForPodsReady enabled when workload evicted due pods ready timeout should requeued after job status ready"
url: "https://github.com/kubernetes-sigs/kueue/issues/2155"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2024-05-07T15:04:55Z
updated: 2024-05-08T08:46:22Z
closed: 2024-05-08T08:46:22Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "tenzen-y"]
mentioned: []
issue_type: null
parent: null
sub_issues: []
closed_by: [2158, 2161, 2190]
reactions: 0
comments: 1
---

# Issue #2155: Flaky Test: Job controller interacting with scheduler when waitForPodsReady enabled when workload evicted due pods ready timeout should requeued after job status ready

## Description

/kind flake
**What happened**:

Flaky Test, `Job controller interacting with scheduler when waitForPodsReady enabled when workload evicted due pods ready timeout should requeued after job status ready`:

```shell
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/job/job_controller_test.go:2007 with:
Expected
    <*int32 | 0xc000eb46e8>: 2
to equal
    <*int32 | 0xc000eb46ec>: 1 failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/job/job_controller_test.go:2007 with:
Expected
    <*int32 | 0xc000eb46e8>: 2
to equal
    <*int32 | 0xc000eb46ec>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/job/job_controller_test.go:2041 @ 05/07/24 12:58:46.121
}
```

**What you expected to happen**:

No happen

**How to reproduce it (as minimally and precisely as possible)**:

https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2151/pull-kueue-test-integration-main/1787828665795481600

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

- 2024-05-07T15:04:55Z · @tenzen-y labels: added `kind/bug`
- 2024-05-07T15:04:57Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-05-07T15:05:26Z · @tenzen-y referenced in PR [#2151](https://github.com/kubernetes-sigs/kueue/pull/2151)

### 2024-05-08T05:51:45Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2155#issuecomment-2099792121)

/assign

- 2024-05-08T05:51:47Z · @k8s-ci-robot assigned @mbobrovskyi
- 2024-05-08T06:39:29Z · @mbobrovskyi referenced in PR [#2158](https://github.com/kubernetes-sigs/kueue/pull/2158)
- 2024-05-08T08:46:22Z · @k8s-ci-robot closed this (completed)
- 2024-05-08T14:24:58Z · @mbobrovskyi referenced in PR [#2161](https://github.com/kubernetes-sigs/kueue/pull/2161)
- 2024-05-13T07:53:29Z · @mbobrovskyi referenced in PR [#2190](https://github.com/kubernetes-sigs/kueue/pull/2190)
