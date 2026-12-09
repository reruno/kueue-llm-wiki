---
kind: issue
number: 2970
title: "[Flaky scalability test] TestScalability/ClusterQueueClasses"
url: "https://github.com/kubernetes-sigs/kueue/issues/2970"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-09-04T08:30:46Z
updated: 2024-09-11T08:37:12Z
closed: 2024-09-11T08:37:12Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["trasc"]
participants: ["mimowo", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: [3020]
reactions: 0
comments: 3
---

# Issue #2970: [Flaky scalability test] TestScalability/ClusterQueueClasses

## Description

/kind flake

**What happened**:

The `TestScalability/ClusterQueueClasses` test failed on the main periodic branch: https://prow.k8s.io/view/gs/kubernetes-jenkins/logs/periodic-kueue-test-scheduling-perf-main/1830620553732427776

**What you expected to happen**:

No random failures

**How to reproduce it (as minimally and precisely as possible)**:

Repeat the build on CI.

**Anything else we need to know?**:

```
{Failed  === RUN   TestScalability/ClusterQueueClasses/cq
    checker_test.go:103: Usage 54.71% is less then expected 55.00%
--- FAIL: TestScalability/ClusterQueueClasses/cq (0.00s)
}
```

## Timeline

- 2024-09-04T08:30:46Z · @mimowo labels: added `kind/bug`

### 2024-09-04T08:30:57Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2970#issuecomment-2328242238)

/assign @trasc

- 2024-09-04T08:30:59Z · @k8s-ci-robot assigned @trasc

### 2024-09-04T08:39:04Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2970#issuecomment-2328259150)

/kind flake

- 2024-09-04T08:39:06Z · @k8s-ci-robot labels: added `kind/flake`
- 2024-09-09T10:38:58Z · @trasc referenced in PR [#3020](https://github.com/kubernetes-sigs/kueue/pull/3020)

### 2024-09-09T10:42:56Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2970#issuecomment-2337769339)

There is no systematic performance decrease observed for repeated runs in a more stable test environment.

#3020 adds a retry mechanism that can help in avoiding this kind of false positive failures.

- 2024-09-11T08:37:12Z · @k8s-ci-robot closed this (completed)
