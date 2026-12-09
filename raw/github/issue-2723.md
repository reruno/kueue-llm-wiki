---
kind: issue
number: 2723
title: "[scalability]  TestScalability/WorkloadClasses/large fails occasionally"
url: "https://github.com/kubernetes-sigs/kueue/issues/2723"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2024-07-30T09:44:53Z
updated: 2024-07-30T11:21:05Z
closed: 2024-07-30T11:21:03Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: []
participants: ["mimowo", "trasc"]
mentioned: ["trasc"]
issue_type: null
parent: null
sub_issues: []
closed_by: []
reactions: 0
comments: 4
---

# Issue #2723: [scalability]  TestScalability/WorkloadClasses/large fails occasionally

## Description

/kind flake

**What happened**:

The scalablity test fails occasionally. Example failed build: https://prow.k8s.io/view/gs/kubernetes-jenkins/pr-logs/pull/kubernetes-sigs_kueue/2642/pull-kueue-test-scheduling-perf-main/1816858084459417600

If this is not a systematic regression (it does not seem so), then probably bumping the threshold is ok,

**What you expected to happen**:

No random failures.

**How to reproduce it (as minimally and precisely as possible)**:

Probably run a branch build on CI.

**Anything else we need to know?**:

failure message:
```
{Failed  === RUN   TestScalability/WorkloadClasses/large
    checker_test.go:117: Average wait for admission 11213ms is more then expected 11000ms
--- FAIL: TestScalability/WorkloadClasses/large (0.00s)
```

## Timeline

- 2024-07-30T09:44:53Z · @mimowo labels: added `kind/bug`
- 2024-07-30T09:44:55Z · @k8s-ci-robot labels: added `kind/flake`

### 2024-07-30T09:45:33Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2723#issuecomment-2257934399)

/cc @trasc

### 2024-07-30T11:15:28Z · @trasc commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2723#issuecomment-2258103307)

This is a duplicate of #2708

### 2024-07-30T11:21:00Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/2723#issuecomment-2258113223)

Ah, I missed it, thanks
/close

- 2024-07-30T11:21:03Z · @k8s-ci-robot closed this (completed)
- 2024-07-30T11:21:04Z · @k8s-ci-robot (bot): @mimowo: Closing this issue. · [link](https://github.com/kubernetes-sigs/kueue/issues/2723#issuecomment-2258113318)
