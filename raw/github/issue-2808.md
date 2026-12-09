---
kind: issue
number: 2808
title: "[Flaky test] JobSet controller when basic setup Should finish the preemption when the jobset becomes inactive"
url: "https://github.com/kubernetes-sigs/kueue/issues/2808"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-08-09T10:59:29Z
updated: 2024-08-12T16:41:41Z
closed: 2024-08-12T16:41:41Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "trasc"]
mentioned: ["mbobrovskyi", "trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [2827]
reactions: 0
comments: 2
---

# Issue #2808: [Flaky test] JobSet controller when basic setup Should finish the preemption when the jobset becomes inactive

## Description

/kind flake 

**What happened**:

This test "JobSet controller when basic setup Should finish the preemption when the jobset becomes inactive" failed on unrelated branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2807/pull-kueue-test-integration-main/1821856009056948224
It passed after re-try.

**What you expected to happen**:

No random failures.

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build on CI.

**Anything else we need to know?**:

The error message:
```
{Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/jobset/jobset_controller_test.go:312 with:
Expected
    <bool>: false
to be true failed [FAILED] Timed out after 5.000s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/jobset/jobset_controller_test.go:312 with:
Expected
    <bool>: false
to be true
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/controller/jobs/jobset/jobset_controller_test.go:313 @ 08/09/24 10:36:28.164
}
```

## Timeline

- 2024-08-09T10:59:29Z · @mimowo labels: added `kind/bug`
- 2024-08-09T10:59:32Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-08-09T10:59:41Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2808#issuecomment-2277693900)

/cc @trasc @mbobrovskyi

### 2024-08-12T08:38:34Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2808#issuecomment-2283399969)

/assign

- 2024-08-12T08:38:36Z · @k8s-ci-robot assigned @trasc
- 2024-08-12T16:21:44Z · @trasc referenced in PR [#2827](https://github.com/kubernetes-sigs/kueue/pull/2827)
- 2024-08-12T16:41:41Z · @k8s-ci-robot closed this (completed)
