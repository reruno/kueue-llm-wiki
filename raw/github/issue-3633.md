---
kind: issue
number: 3633
title: "[Flaky test] Using cohorts for sharing unused resources Should start workloads that are under ..."
url: "https://github.com/kubernetes-sigs/kueue/issues/3633"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-11-25T12:22:20Z
updated: 2024-12-09T16:00:05Z
closed: 2024-12-09T16:00:05Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mszadkow"]
participants: ["gabesaba", "mimowo", "mszadkow"]
mentioned: ["gabesaba", "mbobrovskyi", "mszadkow", "pbundyra"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3734]
reactions: 0
comments: 3
---

# Issue #3633: [Flaky test] Using cohorts for sharing unused resources Should start workloads that are under ...

## Description

/kind flake

**What happened**:

Failure https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/3632/pull-kueue-test-integration-main/1861018475376414720

**What you expected to happen**:

No failures

**How to reproduce it (as minimally and precisely as possible)**:

Repeat on CI

**Anything else we need to know?**:

```
{Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:248 with:
Not enough workloads were admitted
Expected
    <int>: 0
to equal
    <int>: 1 failed [FAILED] Timed out after 5.001s.
The function passed to Eventually failed at /home/prow/go/src/sigs.k8s.io/kueue/test/util/util.go:248 with:
Not enough workloads were admitted
Expected
    <int>: 0
to equal
    <int>: 1
In [It] at: /home/prow/go/src/sigs.k8s.io/kueue/test/integration/scheduler/scheduler_test.go:1271 @ 11/25/24 12:18:31.598
}
```

## Timeline

- 2024-11-25T12:22:20Z · @mimowo labels: added `kind/bug`
- 2024-11-25T12:22:23Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-11-25T12:22:59Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3633#issuecomment-2497873575)

cc @mbobrovskyi  @gabesaba

- 2024-11-25T12:24:00Z · @mimowo referenced in PR [#3632](https://github.com/kubernetes-sigs/kueue/pull/3632)
- 2024-12-04T10:19:56Z · @gabesaba referenced in issue [#3679](https://github.com/kubernetes-sigs/kueue/issues/3679)

### 2024-12-04T10:20:49Z · @gabesaba commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3633#issuecomment-2516864113)

cc @mszadkow  @PBundyra

### 2024-12-04T10:48:28Z · @mszadkow commented · [link](https://github.com/kubernetes-sigs/kueue/issues/3633#issuecomment-2516937948)

/assign

- 2024-12-04T10:48:30Z · @k8s-ci-robot assigned @mszadkow
- 2024-12-04T10:52:17Z · @mszadkow referenced in PR [#3734](https://github.com/kubernetes-sigs/kueue/pull/3734)
- 2024-12-05T14:34:32Z · @mimowo referenced in PR [#3673](https://github.com/kubernetes-sigs/kueue/pull/3673)
- 2024-12-09T16:00:05Z · @k8s-ci-robot closed this (completed)
