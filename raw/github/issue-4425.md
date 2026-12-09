---
kind: issue
number: 4425
title: "[Flaky unit test]  TestPreemption/preempt_newer_workloads_with_the_same_priority"
url: "https://github.com/kubernetes-sigs/kueue/issues/4425"
state: closed
state_reason: completed
author: mimowo
author_association: MEMBER
created: 2025-02-27T09:20:48Z
updated: 2025-03-04T20:03:27Z
closed: 2025-03-04T16:57:47Z
labels: ["kind/bug", "kind/flake"]
milestone: null
assignees: ["mbobrovskyi"]
participants: ["mbobrovskyi", "mimowo", "tenzen-y"]
mentioned: ["mbobrovskyi"]
issue_type: null
parent: null
sub_issues: []
closed_by: [4476]
reactions: 0
comments: 3
---

# Issue #4425: [Flaky unit test]  TestPreemption/preempt_newer_workloads_with_the_same_priority

## Description

What happened**:

The unit test flaked on unrelated branch https://prow.k8s.io/view/gs/kubernetes-ci-logs/pr-logs/pull/kubernetes-sigs_kueue/4418/pull-kueue-test-unit-main/1895031429167845376

**What you expected to happen**:

No failures

**How to reproduce it (as minimally and precisely as possible)**:

**Anything else we need to know?**:

I tried locally to repro, but couldn't after 3k attempts (both local and the branch), using:

```
go test ./pkg/scheduler/preemption/ -race -c 
stress ./preemption.test -test.run TestPreemption
```

```
{Failed  === RUN   TestPreemption/preempt_newer_workloads_with_the_same_priority
    preemption_test.go:1562: Issued preemptions (-want,+got):
          sets.Set[string](
        - 	{"/wl2:InClusterQueue": {}},
        + 	{"/wl3:InClusterQueue": {}},
          )
--- FAIL: TestPreemption/preempt_newer_workloads_with_the_same_priority (0.09s)
}
```
Still, it failed once so it may repeat. I suppose the issue might be with rounding to 1s in the LastTransitionTime field. Maybe we just need to make 2s difference.

## Timeline

- 2025-02-27T09:20:48Z · @mimowo labels: added `kind/bug`

### 2025-02-27T09:20:55Z · @mimowo commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4425#issuecomment-2687361413)

cc @mbobrovskyi

- 2025-02-27T09:21:14Z · @mimowo referenced in PR [#4418](https://github.com/kubernetes-sigs/kueue/pull/4418)

### 2025-03-04T15:09:46Z · @mbobrovskyi commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4425#issuecomment-2697968021)

/assign

- 2025-03-04T15:09:48Z · @k8s-ci-robot assigned @mbobrovskyi
- 2025-03-04T15:29:46Z · @mbobrovskyi referenced in PR [#4476](https://github.com/kubernetes-sigs/kueue/pull/4476)
- 2025-03-04T16:57:47Z · @k8s-ci-robot closed this (completed)

### 2025-03-04T20:03:24Z · @tenzen-y commented · [link](https://github.com/kubernetes-sigs/kueue/issues/4425#issuecomment-2698774124)

/kind flake

- 2025-03-04T20:03:27Z · @k8s-ci-robot labels: added `kind/flake`
