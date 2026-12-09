---
kind: issue
number: 4003
title: "Flaky Test: Multikueue no GC Should remove the worker's workload when AC is rejected (from ready)"
url: "https://github.com/kubernetes-sigs/kueue/issues/4003"
state: closed
state_reason: completed
author: "tenzen-y"
author_association: MEMBER
created: 2025-01-20T05:54:15Z
updated: 2025-01-20T07:31:22Z
closed: 2025-01-20T06:36:47Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "mszadkow", "tenzen-y"]
mentioned: ["mimowo", "mszadkow"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 6
---

# Issue #4003: Flaky Test: Multikueue no GC Should remove the worker's workload when AC is rejected (from ready)

## Description

**What happened**:

Failure on "Multikueue Suite: [It] Multikueue no GC Should remove the worker's workload when AC is rejected (from ready) [slow]".

```shell
{Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/multikueue_test.go:1754 with:
Error matcher expects an error.  Got:
    <nil>: nil failed [FAILED] Timed out after 45.000s.
The function passed to Eventually failed at /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/multikueue_test.go:1754 with:
Error matcher expects an error.  Got:
    <nil>: nil
In [It] at: /home/prow/go/src/kubernetes-sigs/kueue/test/integration/multikueue/multikueue_test.go:1755 @ 01/17/25 18:25:51.581
}
```

**What you expected to happen**:
Always succeeded

**How to reproduce it (as minimally and precisely as possible)**:

- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1880316928468193280
- https://prow.k8s.io/view/gs/kubernetes-ci-logs/logs/periodic-kueue-test-integration-main/1881041710994165760

<img width="1469" alt="Image" src="https://github.com/user-attachments/assets/f252f29c-c031-49e4-865f-048dd9b32b9f" />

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

- 2025-01-20T05:54:15Z · @tenzen-y labels: added `kind/bug`

### 2025-01-20T05:57:46Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601434875)

This case was added in https://github.com/kubernetes-sigs/kueue/pull/3938.
@mszadkow Could you investigate this?

This might affect on today's release schedule.
cc: @mimowo

### 2025-01-20T05:57:55Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601435037)

/kind flake

- 2025-01-20T05:57:58Z · @k8s-ci-robot labels: added `kind/flake`

### 2025-01-20T06:25:46Z · @mimowo commented · edited · [link](https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601468903)

This is a new test failing added recently https://github.com/kubernetes-sigs/kueue/pull/3938 and it has not been cherry-picked yet, so should not interfer with the release branches.

As for the main I think the flake demonstrates that actually the issue https://github.com/kubernetes-sigs/kueue/issues/3841 exists. I want to reopen the issue and rollback the PR adding the test.

Rollback of the PR will fix the flake and we will re add the test once the underlying issue is fixed.

- 2025-01-20T06:26:58Z · @mimowo referenced in issue [#3841](https://github.com/kubernetes-sigs/kueue/issues/3841)

### 2025-01-20T06:36:43Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601482454)

> This is a new test failing added recently [#3938](https://github.com/kubernetes-sigs/kueue/pull/3938) and it has not been cherry-picked yet, so should not interfer with the release branches.
> 
> As for the main I think the flake demonstrates that actually the issue [#3841](https://github.com/kubernetes-sigs/kueue/issues/3841) exists. I want to reopen the issue and rollback the PR adding the test.
> 
> Rollback of the PR will fix the flake and we will re add the test once the underlying issue is fixed.

That sounds great to me. Let me close this for now.
/close

- 2025-01-20T06:36:47Z · @k8s-ci-robot closed this (completed)
- 2025-01-20T06:36:48Z · @k8s-ci-robot (bot): @tenzen-y: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601482558)
- 2025-01-20T07:26:41Z · @mszadkow referenced in PR [#4005](https://github.com/kubernetes-sigs/kueue/pull/4005)

### 2025-01-20T07:31:21Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4003#issuecomment-2601621057)

Revert PR
https://github.com/kubernetes-sigs/kueue/pull/4005
